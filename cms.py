# -*- coding: utf-8 -*-
"""لوحة إدارة المحتوى: صفحات ومكوّنات ووسائط وقوائم وسجل تغييرات.

المحتوى يُخزَّن في site.db (نفس قاعدة محتوى الموقع) حتى ينتشر تلقائيًا مع النشر.
كل الشاشات HTML عادي: تسميات مرتبطة بالحقول، ملخص أخطاء، تأكيد قبل الحذف.
"""
import datetime
import os
import re
import sqlite3
from html import escape

import db

HERE = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(HERE, "site.db")
MEDIA_DIR = os.path.join(HERE, "assets", "media")
PRIVATE_MEDIA_DIR = os.path.join(HERE, "instance", "media_private")
MAX_MEDIA_BYTES = 12 * 1024 * 1024

KINDS = {
    "heading": "عنوان",
    "paragraph": "فقرة",
    "list": "قائمة",
    "image": "صورة",
    "icon": "أيقونة",
    "link": "رابط أو زر",
    "video": "فيديو",
    "download": "ملف تنزيل",
}

IMAGE_TYPES = {
    "png": "image/png",
    "jpg": "image/jpeg",
    "jpeg": "image/jpeg",
    "webp": "image/webp",
    "gif": "image/gif",
}

# أنواع الوسائط المسموحة: الامتداد -> (نوع MIME، التصنيف، البايتات الأولى المميزة)
MEDIA_TYPES = {
    "png": ("image/png", "image", (b"\x89PNG\r\n\x1a\n",)),
    "jpg": ("image/jpeg", "image", (b"\xff\xd8\xff",)),
    "jpeg": ("image/jpeg", "image", (b"\xff\xd8\xff",)),
    "gif": ("image/gif", "image", (b"GIF87a", b"GIF89a")),
    "webp": ("image/webp", "image", (b"RIFF",)),
    "mp3": ("audio/mpeg", "audio", (b"ID3", b"\xff\xfb", b"\xff\xf3", b"\xff\xf2")),
    "m4a": ("audio/mp4", "audio", (b"\x00\x00\x00",)),
    "ogg": ("audio/ogg", "audio", (b"OggS",)),
    "oga": ("audio/ogg", "audio", (b"OggS",)),
    "wav": ("audio/wav", "audio", (b"RIFF",)),
    "mp4": ("video/mp4", "video", (b"\x00\x00\x00",)),
    "webm": ("video/webm", "video", (b"\x1aE\xdf\xa3",)),
    "pdf": ("application/pdf", "document", (b"%PDF-",)),
    "docx": ("application/vnd.openxmlformats-officedocument.wordprocessingml.document", "document", (b"PK\x03\x04",)),
    "xlsx": ("application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", "document", (b"PK\x03\x04",)),
    "pptx": ("application/vnd.openxmlformats-officedocument.presentationml.presentation", "document", (b"PK\x03\x04",)),
    "epub": ("application/epub+zip", "document", (b"PK\x03\x04",)),
    "txt": ("text/plain", "document", ()),
}

VISIBILITY = ("private", "public")
KIND_LABELS = {"image": "صورة", "audio": "صوت", "video": "فيديو", "document": "مستند"}


def media_dir(visibility):
    return MEDIA_DIR if visibility == "public" else PRIVATE_MEDIA_DIR


def sniff_kind(ext, data):
    """يتحقق من النوع الحقيقي بالبايتات الأولى، لا بالامتداد وحده."""
    info = MEDIA_TYPES.get(ext)
    if not info:
        return None
    marks = info[2]
    if not marks:
        try:
            data[:4096].decode("utf-8")
        except UnicodeDecodeError:
            return None
        return info
    if any(data.startswith(mark) for mark in marks):
        return info
    return None


def media_path(row):
    return os.path.join(media_dir(row["visibility"]), row["filename"])


def _now():
    return datetime.datetime.utcnow().replace(microsecond=0).isoformat() + "Z"


def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


SCHEMA = """
CREATE TABLE IF NOT EXISTS cms_pages (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    lang        TEXT NOT NULL,
    slug        TEXT NOT NULL,
    title       TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    status      TEXT NOT NULL DEFAULT 'draft',
    created_at  TEXT NOT NULL,
    updated_at  TEXT NOT NULL,
    UNIQUE (lang, slug)
);
CREATE TABLE IF NOT EXISTS cms_blocks (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    page_id    INTEGER NOT NULL,
    position   INTEGER NOT NULL DEFAULT 0,
    kind       TEXT NOT NULL,
    text       TEXT NOT NULL DEFAULT '',
    url        TEXT NOT NULL DEFAULT '',
    alt        TEXT NOT NULL DEFAULT '',
    level      INTEGER NOT NULL DEFAULT 2,
    created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS cms_media (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    name       TEXT NOT NULL,
    filename   TEXT NOT NULL,
    mime       TEXT NOT NULL,
    bytes      INTEGER NOT NULL DEFAULT 0,
    alt        TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS cms_nav (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    slot     TEXT NOT NULL,
    label    TEXT NOT NULL,
    href     TEXT NOT NULL,
    position INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS cms_log (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    ts      TEXT NOT NULL,
    action  TEXT NOT NULL,
    target  TEXT NOT NULL,
    summary TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS cms_redirects (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    lang       TEXT NOT NULL,
    old_path   TEXT NOT NULL,
    new_path   TEXT NOT NULL,
    created_at TEXT NOT NULL
);
"""


def ensure(conn=None):
    own = conn is None
    if own:
        conn = connect()
    try:
        conn.executescript(SCHEMA)
        _migrate_media(conn)
        conn.commit()
    finally:
        if own:
            conn.close()


def _migrate_media(conn):
    """أعمدة مكتبة الوسائط الجديدة على قاعدة قائمة (بدون فقدان صفوف)."""
    have = {r[1] for r in conn.execute("PRAGMA table_info(cms_media)")}
    for name, ddl in (
        ("title", "TEXT NOT NULL DEFAULT ''"),
        ("kind", "TEXT NOT NULL DEFAULT 'image'"),
        ("visibility", "TEXT NOT NULL DEFAULT 'public'"),
        ("sha256", "TEXT NOT NULL DEFAULT ''"),
    ):
        if name not in have:
            conn.execute("ALTER TABLE cms_media ADD COLUMN %s %s" % (name, ddl))


def log(conn, action, target, summary):
    conn.execute(
        "INSERT INTO cms_log (ts, action, target, summary) VALUES (?, ?, ?, ?)",
        (_now(), action, target, summary),
    )


def slugify(text):
    value = (text or "").strip().lower()
    value = re.sub(r"[^\w\u0600-\u06ff\- ]+", "", value, flags=re.UNICODE)
    value = re.sub(r"\s+", "-", value)
    value = re.sub(r"-{2,}", "-", value).strip("-")
    return value or "page"


# ---------------- الصفحات ----------------

def pages(conn):
    return conn.execute(
        "SELECT * FROM cms_pages ORDER BY lang, title COLLATE NOCASE"
    ).fetchall()


def page(conn, page_id):
    return conn.execute("SELECT * FROM cms_pages WHERE id = ?", (page_id,)).fetchone()


def published_pages(conn, lang=None):
    if lang:
        return conn.execute(
            "SELECT * FROM cms_pages WHERE status = 'published' AND lang = ? ORDER BY title COLLATE NOCASE",
            (lang,),
        ).fetchall()
    return conn.execute(
        "SELECT * FROM cms_pages WHERE status = 'published' ORDER BY lang, title COLLATE NOCASE"
    ).fetchall()


def public_page(conn, lang, slug):
    return conn.execute(
        "SELECT * FROM cms_pages WHERE lang = ? AND slug = ? AND status = 'published'",
        (lang, slug),
    ).fetchone()


def redirect_target(conn, lang, slug):
    row = conn.execute(
        "SELECT new_path FROM cms_redirects WHERE lang = ? AND old_path = ? ORDER BY id DESC LIMIT 1",
        (lang, slug),
    ).fetchone()
    return row["new_path"] if row else None


def save_page(conn, data, page_id=None):
    """ينشئ صفحة أو يحدّثها. يرجّع (id, errors)."""
    errors = []
    lang = (data.get("lang") or "").strip()
    title = (data.get("title") or "").strip()
    slug = slugify(data.get("slug") or title)
    status = data.get("status") if data.get("status") in ("draft", "published") else "draft"
    description = (data.get("description") or "").strip()
    if not lang:
        errors.append("اللغة مطلوبة.")
    if not title:
        errors.append("العنوان مطلوب.")
    if errors:
        return None, errors
    now = _now()
    try:
        if page_id:
            old = page(conn, page_id)
            conn.execute(
                "UPDATE cms_pages SET lang=?, slug=?, title=?, description=?, status=?, updated_at=? WHERE id=?",
                (lang, slug, title, description, status, now, page_id),
            )
            if old and (old["slug"] != slug or old["lang"] != lang):
                conn.execute(
                    "INSERT INTO cms_redirects (lang, old_path, new_path, created_at) VALUES (?, ?, ?, ?)",
                    (old["lang"], old["slug"], slug, now),
                )
            log(conn, "page.update", "%s/%s" % (lang, slug), "تعديل الصفحة «%s»" % title)
            new_id = page_id
        else:
            cur = conn.execute(
                "INSERT INTO cms_pages (lang, slug, title, description, status, created_at, updated_at)"
                " VALUES (?, ?, ?, ?, ?, ?, ?)",
                (lang, slug, title, description, status, now, now),
            )
            new_id = cur.lastrowid
            log(conn, "page.create", "%s/%s" % (lang, slug), "صفحة جديدة «%s»" % title)
        conn.commit()
        return new_id, []
    except sqlite3.IntegrityError:
        conn.rollback()
        return None, ["المسار «%s» مستخدم بالفعل في هذه اللغة. اختر مسارًا آخر." % slug]


def delete_page(conn, page_id):
    row = page(conn, page_id)
    if not row:
        return False
    conn.execute("DELETE FROM cms_blocks WHERE page_id = ?", (page_id,))
    conn.execute("DELETE FROM cms_pages WHERE id = ?", (page_id,))
    log(conn, "page.delete", "%s/%s" % (row["lang"], row["slug"]), "حذف الصفحة «%s»" % row["title"])
    conn.commit()
    return True


# ---------------- المكوّنات ----------------

def blocks(conn, page_id):
    return conn.execute(
        "SELECT * FROM cms_blocks WHERE page_id = ? ORDER BY position, id", (page_id,)
    ).fetchall()


def add_block(conn, page_id, data):
    kind = data.get("kind") if data.get("kind") in KINDS else None
    if not kind:
        return None, ["نوع المكوّن غير معروف."]
    text = (data.get("text") or "").strip()
    url = (data.get("url") or "").strip()
    alt = (data.get("alt") or "").strip()
    level = data.get("level")
    try:
        level = int(level) if level else 2
    except (TypeError, ValueError):
        level = 2
    if level not in (2, 3, 4):
        level = 2
    if kind in ("heading", "paragraph", "list") and not text:
        return None, ["النص مطلوب لهذا النوع."]
    if kind in ("image", "icon") and not url:
        return None, ["الصورة مطلوبة: ارفع صورة أولًا من مكتبة الوسائط واخترها."]
    if kind in ("image", "icon") and not alt:
        return None, ["الوصف البديل مطلوب لكل صورة، حتى يقرأه قارئ الشاشة."]
    if kind in ("link", "video", "download") and not url:
        return None, ["الرابط مطلوب لهذا النوع."]
    if kind == "link" and not text:
        return None, ["نص الرابط مطلوب حتى يعرف القارئ إلى أين يؤدي."]
    row = conn.execute("SELECT COALESCE(MAX(position), 0) FROM cms_blocks WHERE page_id = ?", (page_id,)).fetchone()
    position = (row[0] or 0) + 1
    conn.execute(
        "INSERT INTO cms_blocks (page_id, position, kind, text, url, alt, level, created_at)"
        " VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (page_id, position, kind, text, url, alt, level, _now()),
    )
    log(conn, "block.add", "page:%s" % page_id, "إضافة %s" % KINDS[kind])
    conn.commit()
    return position, []


def delete_block(conn, block_id):
    row = conn.execute("SELECT * FROM cms_blocks WHERE id = ?", (block_id,)).fetchone()
    if not row:
        return False
    conn.execute("DELETE FROM cms_blocks WHERE id = ?", (block_id,))
    log(conn, "block.delete", "page:%s" % row["page_id"], "حذف مكوّن")
    conn.commit()
    return True


def move_block(conn, block_id, direction):
    row = conn.execute("SELECT * FROM cms_blocks WHERE id = ?", (block_id,)).fetchone()
    if not row:
        return False
    rows = blocks(conn, row["page_id"])
    index = [r["id"] for r in rows].index(block_id)
    target = index - 1 if direction == "up" else index + 1
    if target < 0 or target >= len(rows):
        return False
    order = [r["id"] for r in rows]
    order[index], order[target] = order[target], order[index]
    for position, bid in enumerate(order, start=1):
        conn.execute("UPDATE cms_blocks SET position = ? WHERE id = ?", (position, bid))
    log(conn, "block.move", "page:%s" % row["page_id"], "تغيير ترتيب مكوّن")
    conn.commit()
    return True


def block_html(row):
    """يحوّل مكوّنًا إلى HTML آمن."""
    kind = row["kind"]
    text = row["text"] or ""
    url = row["url"] or ""
    alt = row["alt"] or ""
    if kind == "heading":
        level = row["level"] if row["level"] in (2, 3, 4) else 2
        return "<h%d>%s</h%d>" % (level, escape(text), level)
    if kind == "paragraph":
        return "<p>%s</p>" % escape(text)
    if kind == "list":
        items = [line.strip() for line in text.splitlines() if line.strip()]
        return "<ul>\n%s\n</ul>" % "\n".join("  <li>%s</li>" % escape(item) for item in items)
    if kind in ("image", "icon"):
        return '<p><img src="%s" alt="%s" loading="lazy"></p>' % (escape(url, quote=True), escape(alt, quote=True))
    if kind == "link":
        return '<p><a class="contact-link" href="%s" rel="noopener">%s</a></p>' % (
            escape(url, quote=True),
            escape(text),
        )
    if kind == "video":
        return '<p><a class="contact-link" href="%s" rel="noopener">مشاهدة الفيديو</a></p>' % escape(url, quote=True)
    if kind == "download":
        return '<p><a class="contact-link" href="%s" download>%s</a></p>' % (
            escape(url, quote=True),
            escape(text or "تنزيل الملف"),
        )
    return ""


def page_body(conn, row):
    parts = ["<h1>%s</h1>" % escape(row["title"])]
    if row["description"]:
        parts.append('<p class="lead">%s</p>' % escape(row["description"]))
    for block in blocks(conn, row["id"]):
        html = block_html(block)
        if html:
            parts.append(html)
    return "\n".join(parts)


# ---------------- الوسائط ----------------

def media(conn):
    return conn.execute("SELECT * FROM cms_media ORDER BY id DESC").fetchall()


def save_media(conn, filename, data, title="", alt="", visibility="private"):
    """يرفع ملفًا بعد التحقق من نوعه الحقيقي وحجمه، باسم مولّد لا ينفّذ."""
    import hashlib
    import secrets

    filename = (filename or "").replace("\\", "/").rsplit("/", 1)[-1]
    ext = (filename.rsplit(".", 1)[-1] if "." in filename else "").lower()
    info = sniff_kind(ext, data)
    if not info:
        allowed = "، ".join(sorted(MEDIA_TYPES))
        return None, ["نوع الملف غير مدعوم أو لا يطابق محتواه امتداده. المسموح: %s." % allowed]
    mime, kind, _ = info
    if not data:
        return None, ["الملف فاضي."]
    if len(data) > MAX_MEDIA_BYTES:
        return None, ["الحجم أكبر من الحد (%d ميجابايت)." % (MAX_MEDIA_BYTES // (1024 * 1024))]
    alt = (alt or "").strip()
    if not alt:
        return None, ["الوصف البديل مطلوب: اكتب سطرًا يوصف الملف لقارئ الشاشة."]
    visibility = visibility if visibility in VISIBILITY else "private"
    safe = "m-%s.%s" % (secrets.token_hex(8), ext)
    folder = media_dir(visibility)
    os.makedirs(folder, exist_ok=True)
    while os.path.exists(os.path.join(folder, safe)):
        safe = "m-%s.%s" % (secrets.token_hex(8), ext)
    with open(os.path.join(folder, safe), "wb") as fh:
        fh.write(data)
    digest = hashlib.sha256(data).hexdigest()
    conn.execute(
        "INSERT INTO cms_media (name, filename, mime, bytes, alt, created_at, title, kind, visibility, sha256)"
        " VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (title.strip() or filename, safe, mime, len(data), alt, _now(), title.strip(), kind, visibility, digest),
    )
    log(conn, "media.add", safe, "رفع %s (%s)" % (safe, KIND_LABELS.get(kind, kind)))
    conn.commit()
    return safe, []


def set_media_visibility(conn, media_id, visibility):
    """ينقل الملف بين المجلد العام والخاص ويحدّث حالته."""
    if visibility not in VISIBILITY:
        return False, "حالة ظهور غير معروفة."
    row = conn.execute("SELECT * FROM cms_media WHERE id = ?", (media_id,)).fetchone()
    if not row:
        return False, "الملف غير موجود."
    if row["visibility"] == visibility:
        return True, ""
    src = media_path(row)
    dst = os.path.join(media_dir(visibility), row["filename"])
    os.makedirs(media_dir(visibility), exist_ok=True)
    if os.path.exists(src):
        os.replace(src, dst)
    conn.execute("UPDATE cms_media SET visibility = ? WHERE id = ?", (visibility, media_id))
    log(conn, "media.visibility", row["filename"], "تغيير الظهور إلى %s" % visibility)
    conn.commit()
    return True, ""


def delete_media(conn, media_id):
    row = conn.execute("SELECT * FROM cms_media WHERE id = ?", (media_id,)).fetchone()
    if not row:
        return False
    try:
        os.remove(media_path(row))
    except OSError:
        pass
    conn.execute("DELETE FROM cms_media WHERE id = ?", (media_id,))
    log(conn, "media.delete", row["filename"], "حذف صورة %s" % row["filename"])
    conn.commit()
    return True


# ---------------- القوائم ----------------

def nav_items(conn, slot=None):
    if slot:
        return conn.execute("SELECT * FROM cms_nav WHERE slot = ? ORDER BY position, id", (slot,)).fetchall()
    return conn.execute("SELECT * FROM cms_nav ORDER BY slot, position, id").fetchall()


def add_nav(conn, slot, label, href):
    label = (label or "").strip()
    href = (href or "").strip()
    if not label or not href:
        return None, ["الاسم والرابط مطلوبان."]
    if slot not in ("header", "footer"):
        return None, ["مكان القائمة غير معروف."]
    row = conn.execute("SELECT COALESCE(MAX(position), 0) FROM cms_nav WHERE slot = ?", (slot,)).fetchone()
    conn.execute(
        "INSERT INTO cms_nav (slot, label, href, position) VALUES (?, ?, ?, ?)",
        (slot, label, href, (row[0] or 0) + 1),
    )
    log(conn, "nav.add", slot, "إضافة رابط «%s»" % label)
    conn.commit()
    return True, []


def delete_nav(conn, item_id):
    row = conn.execute("SELECT * FROM cms_nav WHERE id = ?", (item_id,)).fetchone()
    if not row:
        return False
    conn.execute("DELETE FROM cms_nav WHERE id = ?", (item_id,))
    log(conn, "nav.delete", row["slot"], "حذف رابط «%s»" % row["label"])
    conn.commit()
    return True


def move_nav(conn, item_id, direction):
    row = conn.execute("SELECT * FROM cms_nav WHERE id = ?", (item_id,)).fetchone()
    if not row:
        return False
    rows = nav_items(conn, row["slot"])
    ids = [r["id"] for r in rows]
    index = ids.index(item_id)
    target = index - 1 if direction == "up" else index + 1
    if target < 0 or target >= len(ids):
        return False
    ids[index], ids[target] = ids[target], ids[index]
    for position, nid in enumerate(ids, start=1):
        conn.execute("UPDATE cms_nav SET position = ? WHERE id = ?", (position, nid))
    log(conn, "nav.move", row["slot"], "تغيير ترتيب روابط القائمة")
    conn.commit()
    return True


def log_rows(conn, limit=100):
    return conn.execute("SELECT * FROM cms_log ORDER BY id DESC LIMIT ?", (limit,)).fetchall()


TABLES = ("cms_pages", "cms_blocks", "cms_media", "cms_nav", "cms_log", "cms_redirects")


def dump(db_path):
    """يقرأ محتوى اللوحة قبل إعادة بناء site.db في النسخة الثابتة."""
    if not os.path.exists(db_path):
        return {}
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    out = {}
    try:
        for table in TABLES:
            try:
                out[table] = [dict(row) for row in conn.execute("SELECT * FROM %s" % table)]
            except sqlite3.OperationalError:
                out[table] = []
    finally:
        conn.close()
    return out


def restore(db_path, data):
    """يعيد محتوى اللوحة إلى site.db بعد إعادة بنائه، بنفس المعرّفات."""
    if not data:
        return
    conn = sqlite3.connect(db_path)
    try:
        conn.executescript(SCHEMA)
        for table in TABLES:
            rows = data.get(table) or []
            for row in rows:
                columns = ", ".join(row.keys())
                marks = ", ".join("?" for _ in row)
                conn.execute(
                    "INSERT OR REPLACE INTO %s (%s) VALUES (%s)" % (table, columns, marks),
                    tuple(row.values()),
                )
        conn.commit()
    finally:
        conn.close()
