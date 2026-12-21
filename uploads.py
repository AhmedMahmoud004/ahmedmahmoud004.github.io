# -*- coding: utf-8 -*-
"""رفع ملفات المالك وإدارتها: حد ١٠ ميجا للملف و١٠٠ ميجا إجمالي، مع قائمة وعرض المساحة."""

import json
import os
import secrets
import shutil
import time
from html import escape

BASE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(BASE, "instance", "uploads")
MAX_FILE = 10 * 1024 * 1024
MAX_TOTAL = 100 * 1024 * 1024
ALLOWED_EXTRA = {"", "txt", "pdf", "docx", "doc", "xlsx", "xls", "pptx", "ppt", "csv", "zip", "png", "jpg", "jpeg", "gif", "svg", "mp3", "m4a", "wav", "ogg", "mp4", "webm", "json", "epub"}


INDEX = os.path.join(BASE, "instance", "uploads.json")


def _index_read():
    try:
        with open(INDEX, encoding="utf-8") as handle:
            return json.load(handle)
    except (OSError, ValueError):
        return []


def _index_write(rows):
    with open(INDEX, "w", encoding="utf-8") as handle:
        json.dump(rows, handle, ensure_ascii=False, indent=1)


def add_link(name, url, size=0, provider="cloud", file_id=""):
    """يسجّل ملفًا موجودًا على خدمة سحابية برابطه، بلا رفع ولا صلاحيات."""
    rows = _index_read()
    rows.insert(0, {"kind": "link", "name": name, "url": url, "size": size, "provider": provider,
                    "file_id": file_id, "added": time.time()})
    _index_write(rows)
    return True


def set_shared(stored, value=True):
    rows = _index_read()
    changed = False
    for row in rows:
        if row.get("stored") == stored:
            row["shared"] = bool(value)
            changed = True
    if changed:
        _index_write(rows)
    return changed


def row_for(stored):
    for row in _index_read():
        if row.get("stored") == stored:
            return row
    return None


def is_shared(stored):
    row = row_for(stored)
    return bool(row and row.get("shared"))


def links():
    return [row for row in _index_read() if row.get("kind") == "link"]


def ensure():
    os.makedirs(DIR, exist_ok=True)


def usage():
    ensure()
    total = 0
    for name in os.listdir(DIR):
        path = os.path.join(DIR, name)
        if os.path.isfile(path):
            total += os.path.getsize(path)
    return total


def listing():
    ensure()
    items = []
    for name in sorted(os.listdir(DIR)):
        path = os.path.join(DIR, name)
        if os.path.isfile(path):
            items.append({"name": name, "size": os.path.getsize(path), "mtime": os.path.getmtime(path)})
    items.sort(key=lambda item: item["mtime"], reverse=True)
    return items


def human(size):
    if size >= 1024 * 1024:
        return "%.1f ميجا" % (size / (1024 * 1024))
    if size >= 1024:
        return "%.0f كيلو" % (size / 1024)
    return "%d بايت" % size


def save(filename, data):
    """يحفظ ملفًا ويعيد (token, error). error أحد: too_big، total_full، bad_ext."""
    ensure()
    ext = (filename.rsplit(".", 1)[-1] if "." in filename else "").lower()
    if ext not in ALLOWED_EXTRA:
        return None, "bad_ext"
    if len(data) > MAX_FILE:
        return None, "too_big"
    if usage() + len(data) > MAX_TOTAL:
        return None, "total_full"
    token = secrets.token_urlsafe(10)
    safe = "".join(ch for ch in filename if ch.isalnum() or ch in "._- ")[:80].strip() or "file"
    stored = "%s-%s" % (token, safe)
    with open(os.path.join(DIR, stored), "wb") as handle:
        handle.write(data)
    rows = _index_read()
    rows.insert(0, {"kind": "file", "stored": stored, "name": filename, "size": len(data),
                    "provider": "local", "added": time.time()})
    _index_write(rows)
    return stored, None


def path_for(token):
    ensure()
    for name in os.listdir(DIR):
        if name.startswith(token + "-"):
            return os.path.join(DIR, name)
    return None


def delete(stored):
    path = os.path.join(DIR, os.path.basename(stored))
    if os.path.isfile(path):
        os.remove(path)
        return True
    return False


def admin_body(ui, notice="", error="", connected=False):
    total = usage()
    parts = [
        "<h1>الملفات</h1>",
        '<p role="status" aria-live="polite" class="notice">%s</p>' % escape(notice or error),
        '<p>المستخدم من المساحة: <strong>%s</strong> من %s (الملفات فقط).</p>' % (human(total), human(MAX_TOTAL)),
        '<p><a class="button" href="/admin/oauth/google/start">%s</a></p>' % ("اربط جوجل درايف" if not connected else "جوجل درايف مربوط — إعادة الربط"),
        '<form class="site-form" method="post" action="/admin/files/upload" enctype="multipart/form-data">',
        '  <fieldset><legend>رفع ملف</legend>',
        '    <p><label for="up-file">الملف (حد ١٠ ميجا)</label><input id="up-file" name="file" type="file" required></p>',
        '    <p><label for="up-dest">الوجهة</label><select id="up-dest" name="dest">'
        '<option value="local">السيرفر (حتى ١٠ ميجا للملف)</option>'
        '<option value="drive">جوجل درايف (حتى ١٠ ميجا، يُنشأ في مجلد «موقع تكنولوجيا الكفيف المصري»)</option>'
        '<option value="github">GitHub (يحتاج توكن — غير مُعدّ بعد)</option></select></p>',
        '    <p><button type="submit">ارفع</button></p>',
        "  </fieldset>",
        "</form>",
        '<form class="site-form" method="post" action="/admin/files/link">',
        '  <fieldset><legend>إضافة رابط سحابي (درايف/دروبوكس/غيره)</legend>',
        '    <p><label for="lk-name">اسم الملف</label><input id="lk-name" name="name" type="text" required></p>',
        '    <p><label for="lk-url">الرابط</label><input id="lk-url" name="url" type="url" inputmode="url" placeholder="https://" required></p>',
        '    <p><label for="lk-size">الحجم بالكيلوبايت (اختياري)</label><input id="lk-size" name="size" type="number" min="0" step="1"></p>',
        '    <p><button type="submit">أضف الرابط</button></p>',
        "  </fieldset>",
        "</form>",
        "<h2>قائمة الملفات</h2>",
    ]
    cloud = links()
    if cloud:
        parts.append("<h2>ملفات على خدمات سحابية</h2><ul class=\"link-list\">")
        for row in cloud:
            parts.append('<li><bdi>%s</bdi> — %s — <a href="%s" rel="noopener">فتح في %s</a></li>'
                         % (escape(row.get("name", "")), human(int(row.get("size") or 0) * 1024),
                            escape(row.get("url", "")), escape(row.get("provider", "cloud"))))
        parts.append("</ul>")
    items = listing()
    if not items:
        parts.append('<p class="notice">لا ملفات بعد.</p>')
    else:
        parts.append('<ul class="link-list">')
        for item in items:
            token = item["name"].split("-", 1)[0]
            row = row_for(item["name"]) or {}
            shared = bool(row.get("shared"))
            status = "مشاركة عامة" if shared else "خاص (يحتاج جلسة المالك)"
            share_button = (
                '<form method="post" action="/admin/files/share" style="display:inline">'
                '<input type="hidden" name="stored" value="%s"><input type="hidden" name="action" value="%s">'
                '<button type="submit">%s</button></form>'
                % (escape(item["name"]), "unshare" if shared else "share",
                   "إلغاء المشاركة" if shared else "إنشاء رابط مشاركة"))
            public = ('<a href="/s/%s">رابط المشاركة: /s/%s</a>' % (escape(token), escape(token))) if shared else ""
            parts.append(
                '<li><bdi>%s</bdi> — %s — %s — <a href="/files/%s">تحميل (للمالك)</a> — %s %s '
                '<form method="post" action="/admin/files/delete" style="display:inline">'
                '<input type="hidden" name="stored" value="%s"><button type="submit">حذف</button></form></li>'
                % (escape(item["name"].split("-", 1)[1] if "-" in item["name"] else item["name"]),
                   human(item["size"]), status, escape(token), share_button, public, escape(item["name"])))
        parts.append("</ul>")
    parts.append('<p><a href="/admin">رجوع إلى لوحة التحكم</a></p>')
    return "\n".join(parts)
