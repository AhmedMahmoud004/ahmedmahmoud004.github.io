# -*- coding: utf-8 -*-
"""المقالات: تخزين في SQLite على السيرفر + تنقية HTML + صفحات اللوحة.

لا شيء من هذا الملف يُبنى في النسخة الثابتة؛ المقالات تُدار من تطبيق Flask فقط.
"""
import hashlib
import html
import json
import os
import re
import secrets
import sqlite3
import time
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
INSTANCE_DIR = os.path.join(HERE, "instance")
ARTICLES_DB = os.path.join(INSTANCE_DIR, "articles.db")
ADMIN_FILE = os.path.join(INSTANCE_DIR, "admin.json")

MAX_TITLE = 160
MAX_SUMMARY = 400
MAX_BODY = 20000
MAX_SLUG = 80

ALLOWED_TAGS = {"h2", "h3", "h4", "p", "ul", "ol", "li", "a", "strong", "em", "br", "blockquote"}
VOID_TAGS = {"br"}
SAFE_HREF = re.compile(r"^https?://[^\s<>\"']+$", re.I)


# ---------------- قاعدة البيانات ----------------

def _conn():
    os.makedirs(INSTANCE_DIR, exist_ok=True)
    conn = sqlite3.connect(ARTICLES_DB)
    conn.row_factory = sqlite3.Row
    conn.execute(
        """CREATE TABLE IF NOT EXISTS articles (
               id         INTEGER PRIMARY KEY AUTOINCREMENT,
               lang       TEXT NOT NULL,
               slug       TEXT NOT NULL,
               title      TEXT NOT NULL,
               summary    TEXT NOT NULL,
               body_html  TEXT NOT NULL,
               status     TEXT NOT NULL DEFAULT 'draft',
               created_at TEXT NOT NULL,
               updated_at TEXT NOT NULL,
               UNIQUE (lang, slug)
           )"""
    )
    conn.execute(
        "CREATE TABLE IF NOT EXISTS login_hits (ip TEXT NOT NULL, ts REAL NOT NULL)"
    )
    conn.commit()
    return conn


def _now():
    return time.strftime("%Y-%m-%dT%H:%M:%S")


def list_articles(lang=None, only_published=False):
    conn = _conn()
    try:
        sql = "SELECT * FROM articles"
        clauses, args = [], []
        if lang:
            clauses.append("lang = ?")
            args.append(lang)
        if only_published:
            clauses.append("status = 'published'")
        if clauses:
            sql += " WHERE " + " AND ".join(clauses)
        sql += " ORDER BY updated_at DESC"
        return [dict(row) for row in conn.execute(sql, args)]
    finally:
        conn.close()


def get_article(article_id):
    conn = _conn()
    try:
        row = conn.execute("SELECT * FROM articles WHERE id = ?", (article_id,)).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def get_by_slug(lang, slug, only_published=True):
    conn = _conn()
    try:
        sql = "SELECT * FROM articles WHERE lang = ? AND slug = ?"
        if only_published:
            sql += " AND status = 'published'"
        row = conn.execute(sql, (lang, slug)).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def _unique_slug(conn, lang, base, article_id=None):
    slug = base or "article"
    n = 1
    while True:
        sql = "SELECT id FROM articles WHERE lang = ? AND slug = ?"
        args = [lang, slug]
        if article_id:
            sql += " AND id <> ?"
            args.append(article_id)
        if not conn.execute(sql, args).fetchone():
            return slug
        n += 1
        slug = "%s-%d" % (base, n)


def slugify(title):
    text = (title or "").strip().lower()
    text = re.sub(r"[^\w\u0600-\u06FF\u0750-\u077F\u0400-\u04FF\u0590-\u05FF\u0900-\u097F\u0980-\u09FF\u0E00-\u0E7F\u4E00-\u9FFF\u3040-\u30FF\uAC00-\uD7AF-]+", "-", text, flags=re.U)
    text = re.sub(r"-{2,}", "-", text).strip("-")
    return text[:MAX_SLUG] or "article"


def save_article(data, article_id=None):
    """ينشئ أو يحدّث مقالًا. يعيد (id, أخطاء)."""
    errors = []
    lang = (data.get("lang") or "ar").strip()
    title = (data.get("title") or "").strip()
    summary = (data.get("summary") or "").strip()
    body = (data.get("body") or "").strip()
    status = "published" if data.get("status") == "published" else "draft"
    if not title:
        errors.append("العنوان مطلوب.")
    if len(title) > MAX_TITLE:
        errors.append("العنوان أطول من %d حرفًا." % MAX_TITLE)
    if len(summary) > MAX_SUMMARY:
        errors.append("الملخص أطول من %d حرفًا." % MAX_SUMMARY)
    if not body:
        errors.append("المحتوى مطلوب.")
    if len(body) > MAX_BODY:
        errors.append("المحتوى أطول من %d حرفًا." % MAX_BODY)
    if errors:
        return None, errors
    body_html = sanitize(body)
    if not body_html:
        return None, ["المحتوى فارغ بعد التنقية."]
    conn = _conn()
    try:
        if article_id:
            row = conn.execute("SELECT * FROM articles WHERE id = ?", (article_id,)).fetchone()
            if not row:
                return None, ["المقال غير موجود."]
            slug = _unique_slug(conn, lang, slugify(title), article_id)
            conn.execute(
                "UPDATE articles SET lang=?, slug=?, title=?, summary=?, body_html=?, status=?, updated_at=? WHERE id=?",
                (lang, slug, title, summary, body_html, status, _now(), article_id),
            )
            conn.commit()
            return article_id, []
        slug = _unique_slug(conn, lang, slugify(title))
        cur = conn.execute(
            "INSERT INTO articles (lang, slug, title, summary, body_html, status, created_at, updated_at)"
            " VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (lang, slug, title, summary, body_html, status, _now(), _now()),
        )
        conn.commit()
        return cur.lastrowid, []
    finally:
        conn.close()


def delete_article(article_id):
    conn = _conn()
    try:
        conn.execute("DELETE FROM articles WHERE id = ?", (article_id,))
        conn.commit()
    finally:
        conn.close()


# ---------------- تنقية HTML ----------------

SKIP_CONTENT = {"script", "style", "iframe", "object", "embed", "noscript", "template"}


class _Sanitizer(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.stack = []
        self.skipping = 0

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        if tag in SKIP_CONTENT:
            self.skipping += 1
            return
        if tag not in ALLOWED_TAGS:
            return
        if tag == "a":
            href = ""
            for name, value in attrs:
                if name.lower() == "href" and value:
                    href = value.strip()
            if not SAFE_HREF.match(href):
                return
            self.parts.append('<a href="%s" rel="noopener">' % html.escape(href, quote=True))
            self.stack.append("a")
            return
        self.parts.append("<%s>" % tag)
        if tag not in VOID_TAGS:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        if tag.lower() in VOID_TAGS:
            self.parts.append("<%s>" % tag.lower())

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag in SKIP_CONTENT:
            self.skipping = max(0, self.skipping - 1)
            return
        if tag in VOID_TAGS or tag not in ALLOWED_TAGS:
            return
        if self.stack and self.stack[-1] == tag:
            self.stack.pop()
            self.parts.append("</%s>" % tag)

    def handle_data(self, data):
        if self.skipping:
            return
        self.parts.append(html.escape(data))

    def result(self):
        out = "".join(self.parts)
        for tag in reversed(self.stack):
            out += "</%s>" % tag
        return out.strip()


def sanitize(raw):
    """يسمح بعنوان/فقرة/قائمة/رابط فقط، ويحوّل النص العادي إلى فقرات."""
    raw = (raw or "").strip()
    if not raw:
        return ""
    if not re.search(r"<[a-zA-Z/]", raw):
        paragraphs = [p.strip() for p in re.split(r"\n\s*\n", raw) if p.strip()]
        return "\n".join("<p>%s</p>" % html.escape(p).replace("\n", "<br>") for p in paragraphs)
    parser = _Sanitizer()
    parser.feed(raw)
    return parser.result()


# ---------------- كلمة سر اللوحة والجلسة ----------------

ITERATIONS = 200000


def admin_exists():
    return os.path.exists(ADMIN_FILE)


def set_admin_password(password):
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, ITERATIONS)
    data = {
        "salt": salt.hex(),
        "hash": digest.hex(),
        "iterations": ITERATIONS,
        "secret": secrets.token_hex(32),
        "created_at": _now(),
    }
    os.makedirs(INSTANCE_DIR, exist_ok=True)
    with open(ADMIN_FILE, "w", encoding="utf-8") as fh:
        json.dump(data, fh)
    os.chmod(ADMIN_FILE, 0o600)
    return True


def _admin_data():
    try:
        with open(ADMIN_FILE, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def verify_password(password):
    data = _admin_data()
    if not data:
        return False
    try:
        salt = bytes.fromhex(data["salt"])
        expected = bytes.fromhex(data["hash"])
        iterations = int(data.get("iterations", ITERATIONS))
    except (KeyError, ValueError):
        return False
    digest = hashlib.pbkdf2_hmac("sha256", (password or "").encode("utf-8"), salt, iterations)
    return secrets.compare_digest(digest, expected)


def session_secret():
    data = _admin_data()
    if not data:
        return None
    return data.get("secret")


LOGIN_WINDOW = 900  # ١٥ دقيقة
LOGIN_MAX = 5


def login_allowed(ip):
    conn = _conn()
    try:
        now = time.time()
        conn.execute("DELETE FROM login_hits WHERE ts < ?", (now - LOGIN_WINDOW,))
        count = conn.execute(
            "SELECT COUNT(*) FROM login_hits WHERE ip = ? AND ts > ?", (ip, now - LOGIN_WINDOW)
        ).fetchone()[0]
        conn.commit()
        return count < LOGIN_MAX
    finally:
        conn.close()


def record_login_failure(ip):
    conn = _conn()
    try:
        conn.execute("INSERT INTO login_hits (ip, ts) VALUES (?, ?)", (ip, time.time()))
        conn.commit()
    finally:
        conn.close()


def clear_login_failures(ip):
    conn = _conn()
    try:
        conn.execute("DELETE FROM login_hits WHERE ip = ?", (ip,))
        conn.commit()
    finally:
        conn.close()


# ---------------- صفحات اللوحة (HTML) ----------------

def _esc(value):
    return html.escape(str(value or ""))


def admin_layout(title, body_html, nav="", notice=""):
    notice_html = (
        '<p class="form-notice" role="status" aria-live="polite">%s</p>' % _esc(notice)
        if notice
        else '<p class="form-notice" role="status" aria-live="polite"></p>'
    )
    return """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>%(title)s — لوحة التحكم</title>
<link rel="stylesheet" href="/assets/style.css">
</head>
<body class="admin">
<a class="skip-link" href="#main">تخطَّ إلى المحتوى الرئيسي</a>
<header class="site-header">
  <p class="brand"><span class="brand-name">لوحة تحكم الموقع</span></p>
  %(nav)s
</header>
<main id="main" tabindex="-1">
<h1>%(title)s</h1>
%(notice)s
%(body)s
</main>
<footer class="site-footer">
  <p>هذه الصفحة خاصة بأحمد، ولا تظهر في محركات البحث.</p>
  <p><a href="/ar/">العودة إلى الموقع</a></p>
</footer>
</body>
</html>
""" % {"title": _esc(title), "body": body_html, "nav": nav, "notice": notice_html}


def admin_nav(csrf=""):
    return (
        '<nav aria-label="قائمة اللوحة"><ul class="nav-list">'
        '<li><a href="/admin">المقالات</a></li>'
        '<li><a href="/admin/articles/new">مقال جديد</a></li>',
        '<li><a href="/admin/pages">الصفحات</a></li>'
        '<li><a href="/admin/media">مكتبة الوسائط</a></li>'
        '<li><a href="/admin/nav">ترتيب القوائم</a></li>'
        '<li><a href="/admin/log">سجل التغييرات</a></li>'
        '<li><a href="/admin/danger">حذف جماعي</a></li>'
        '<li><a href="/admin/files">الملفات والمساحة</a></li>'
        '<li><form method="post" action="/admin/logout" class="inline-form">'
        '<input type="hidden" name="csrf" value="%s">'
        '<button type="submit">خروج</button></form></li>'
        "</ul></nav>" % _esc(csrf)
    )


def login_form(csrf, error="", notice=""):
    error_html = (
        '<p class="form-error" role="alert">%s</p>' % _esc(error) if error else ""
    )
    body = """%(error)s
<form class="site-form" method="post" action="/admin/login">
  <input type="hidden" name="csrf" value="%(csrf)s">
  <p>
    <label for="password">كلمة السر</label>
    <input id="password" name="password" type="password" required autocomplete="current-password" aria-describedby="pw-help">
  </p>
  <p id="pw-help" class="hint">خمس محاولات كل ربع ساعة، بعدها ينتظر تسجيل الدخول قليلًا.</p>
  <p><button type="submit">دخول</button></p>
</form>""" % {"error": error_html, "csrf": _esc(csrf)}
    return admin_layout("دخول لوحة التحكم", body, nav="", notice=notice)


def article_form(article, csrf, languages, error_list=None, notice=""):
    a = article or {}
    errors_html = ""
    if error_list:
        errors_html = (
            '<div class="form-error" role="alert"><p>لم يُحفظ المقال:</p><ul>'
            + "".join("<li>%s</li>" % _esc(e) for e in error_list)
            + "</ul></div>"
        )
    options = "".join(
        '<option value="%s"%s>%s</option>'
        % (_esc(code), " selected" if a.get("lang", "ar") == code else "", _esc(name))
        for code, name in languages
    )
    status_options = "".join(
        '<option value="%s"%s>%s</option>'
        % (value, " selected" if a.get("status", "draft") == value else "", label)
        for value, label in (("draft", "مسودة"), ("published", "منشور"))
    )
    action = "/admin/articles/%d/edit" % a["id"] if a.get("id") else "/admin/articles/new"
    body = """%(errors)s
<form class="site-form" method="post" action="%(action)s">
  <input type="hidden" name="csrf" value="%(csrf)s">
  <p>
    <label for="title">العنوان</label>
    <input id="title" name="title" type="text" required maxlength="%(mt)d" value="%(title)s" aria-describedby="title-help">
  </p>
  <p id="title-help" class="hint">حتى %(mt)d حرفًا. هذا ما يقرأه الزائر أولًا.</p>
  <p>
    <label for="summary">الملخص</label>
    <input id="summary" name="summary" type="text" maxlength="%(ms)d" value="%(summary)s" aria-describedby="summary-help">
  </p>
  <p id="summary-help" class="hint">جملة أو جملتان، حتى %(ms)d حرفًا.</p>
  <p>
    <label for="body">المحتوى</label>
    <textarea id="body" name="body" rows="14" required maxlength="%(mb)d" aria-describedby="body-help">%(body)s</textarea>
  </p>
  <p id="body-help" class="hint">يُسمح بعناصر بسيطة فقط: عناوين فرعية، فقرات، قوائم، روابط، تأكيد. أي شيء آخر يُزال تلقائيًا (لا سكربت ولا إطار). يمكنك كتابة نص عادي بدون وسوم.</p>
  <p>
    <label for="lang">اللغة</label>
    <select id="lang" name="lang">%(options)s</select>
  </p>
  <p>
    <label for="status">الحالة</label>
    <select id="status" name="status">%(status_options)s</select>
  </p>
  <p><button type="submit">حفظ</button></p>
</form>
<p><a href="/admin">رجوع إلى قائمة المقالات</a></p>""" % {
        "errors": errors_html,
        "action": action,
        "csrf": _esc(csrf),
        "mt": MAX_TITLE,
        "ms": MAX_SUMMARY,
        "mb": MAX_BODY,
        "title": _esc(a.get("title", "")),
        "summary": _esc(a.get("summary", "")),
        "body": _esc(a.get("body_html", "")),
        "options": options,
        "status_options": status_options,
    }
    heading = "تعديل مقال" if a.get("id") else "مقال جديد"
    return admin_layout(heading, body, nav=admin_nav(csrf), notice=notice)


def articles_list(articles, csrf, notice=""):
    if not articles:
        body = '<p>لا توجد مقالات بعد. <a href="/admin/articles/new">أنشئ أول مقال</a>.</p>'
        return admin_layout("المقالات", body, nav=admin_nav(csrf), notice=notice)
    items = []
    for a in articles:
        state = "منشور" if a["status"] == "published" else "مسودة"
        items.append(
            "<li><h2>%s</h2>"
            '<p class="hint">%s · %s · آخر تحديث %s</p>'
            '<p><a href="/admin/articles/%d/edit">تعديل</a> · '
            '<a href="/admin/articles/%d/delete">حذف</a></p></li>'
            % (
                _esc(a["title"]),
                _esc(a["lang"]),
                _esc(state),
                _esc(a["updated_at"].replace("T", " ")),
                a["id"],
                a["id"],
            )
        )
    body = '<p><a href="/admin/articles/new">مقال جديد</a></p>\n<ul class="admin-list">\n%s\n</ul>' % "\n".join(items)
    return admin_layout("المقالات", body, nav=admin_nav(csrf), notice=notice)


def delete_confirm(article, csrf):
    body = """<p>سيُحذف هذا المقال نهائيًا، ولا يمكن التراجع.</p>
<ul class="admin-list"><li><h2>%(title)s</h2><p class="hint">%(lang)s · %(state)s</p></li></ul>
<form class="site-form" method="post" action="/admin/articles/%(id)d/delete">
  <input type="hidden" name="csrf" value="%(csrf)s">
  <p><button type="submit" class="danger">نعم، احذف المقال نهائيًا</button></p>
</form>
<p><a href="/admin">لا، ارجع إلى قائمة المقالات</a></p>""" % {
        "title": _esc(article["title"]),
        "lang": _esc(article["lang"]),
        "state": "منشور" if article["status"] == "published" else "مسودة",
        "id": article["id"],
        "csrf": _esc(csrf),
    }
    return admin_layout("تأكيد حذف المقال", body, nav=admin_nav(csrf))


# ---------------- صفحات المقالات العامة ----------------

def public_list_body(ui, articles):
    parts = ['<p class="lead">%s</p>' % _esc(ui.get("articles_desc", ""))]
    if not articles:
        parts.append("<p>%s</p>" % _esc(ui.get("articles_empty", "")))
    else:
        items = []
        for a in articles:
            href = "/%s/articles/%s" % (a["lang"], a["slug"])
            summary = a.get("summary") or ""
            items.append(
                '<li><h2><a href="%s">%s</a></h2>%s</li>'
                % (_esc(href), _esc(a["title"]), "<p>%s</p>" % _esc(summary) if summary else "")
            )
        parts.append("<ul>\n%s\n</ul>" % "\n".join(items))
    return "\n".join(parts)


def public_article_body(ui, article):
    back = "/%s/articles" % article["lang"]
    return (
        '<h1>%s</h1>\n<p class="lead">%s</p>\n%s\n<p><a href="%s">%s</a></p>'
        % (
            _esc(article["title"]),
            _esc(article.get("summary", "")),
            article["body_html"],
            _esc(back),
            _esc(ui.get("article_back", "")),
        )
    )


# ---------------- روابط الدخول السحرية ----------------

MAGIC_MINUTES = 15


def _token_hash(token):
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def _tokens_table(conn):
    conn.execute(
        """CREATE TABLE IF NOT EXISTS magic_tokens (
               token_hash TEXT PRIMARY KEY,
               created_at REAL NOT NULL,
               expires_at REAL NOT NULL,
               used       INTEGER NOT NULL DEFAULT 0
           )"""
    )


def create_magic_token():
    token = secrets.token_urlsafe(32)
    conn = _conn()
    try:
        _tokens_table(conn)
        now = time.time()
        conn.execute("DELETE FROM magic_tokens WHERE expires_at < ?", (now - 3600,))
        conn.execute(
            "INSERT INTO magic_tokens (token_hash, created_at, expires_at, used) VALUES (?, ?, ?, 0)",
            (_token_hash(token), now, now + MAGIC_MINUTES * 60),
        )
        conn.commit()
    finally:
        conn.close()
    return token


def consume_magic_token(token):
    if not token:
        return False
    conn = _conn()
    try:
        _tokens_table(conn)
        digest = _token_hash(token)
        row = conn.execute(
            "SELECT used, expires_at FROM magic_tokens WHERE token_hash = ?", (digest,)
        ).fetchone()
        if not row or row["used"] or row["expires_at"] < time.time():
            return False
        conn.execute("UPDATE magic_tokens SET used = 1 WHERE token_hash = ?", (digest,))
        conn.commit()
        return True
    finally:
        conn.close()


REQUEST_WINDOW = 3600
REQUEST_MAX = 5


def link_requests_allowed(ip):
    conn = _conn()
    try:
        now = time.time()
        conn.execute("DELETE FROM login_hits WHERE ts < ?", (now - REQUEST_WINDOW,))
        count = conn.execute(
            "SELECT COUNT(*) FROM login_hits WHERE ip = ? AND ts > ?", (ip, now - REQUEST_WINDOW)
        ).fetchone()[0]
        conn.commit()
        return count < REQUEST_MAX
    finally:
        conn.close()


def record_link_request(ip):
    conn = _conn()
    try:
        conn.execute("INSERT INTO login_hits (ip, ts) VALUES (?, ?)", (ip, time.time()))
        conn.commit()
    finally:
        conn.close()


def login_form_email(csrf, message="", error=False):
    cls = "form-error" if error else "form-notice"
    role = ' role="alert"' if error else ' role="status" aria-live="polite"'
    message_html = (
        '<p class="%s"%s>%s</p>' % (cls, role, _esc(message))
        if message
        else '<p class="form-notice" role="status" aria-live="polite"></p>'
    )
    body = """<p class="lead">لوحة التحكم للمالك فقط. الدخول برابط يُرسل إلى بريدك، والرابط صالح ١٥ دقيقة ويُستخدم مرة واحدة.</p>
<ol class="link-list">
  <li>اكتب بريدك الإلكتروني واضغط «أرسل رابط الدخول».</li>
  <li>افتح الرسالة من بريدك واضغط الرابط.</li>
  <li>لو الرابط استُخدم من قبل أو انتهت مدته، ارجع إلى هذه الصفحة واطلب رابطًا جديدًا بنفس الخطوات.</li>
</ol>
%(message)s
<form class="site-form" method="post" action="/admin/login">
  <input type="hidden" name="csrf" value="%(csrf)s">
  <p>
    <label for="email">البريد الإلكتروني</label>
    <input id="email" name="email" type="email" required autocomplete="email" aria-describedby="email-help">
  </p>
  <p id="email-help" class="hint">سنرسل رابط دخول صالحًا ١٥ دقيقة ويُستخدم مرة واحدة. خمس محاولات في الساعة. الرابط لا يُخزَّن ولا يُعرض في الصفحة.</p>
  <p><button type="submit">أرسل رابط الدخول</button></p>
</form>""" % {"message": message_html, "csrf": _esc(csrf)}
    return admin_layout("دخول لوحة التحكم", body)


# ---------------- توكن الدخول المباشر (بلا بريد) ----------------

ENTER_DAYS = 365


def _enter_table(conn):
    conn.execute(
        """CREATE TABLE IF NOT EXISTS enter_tokens (
               token_hash TEXT PRIMARY KEY,
               created_at REAL NOT NULL,
               used       INTEGER NOT NULL DEFAULT 0
           )"""
    )


def create_enter_token():
    token = secrets.token_urlsafe(48)
    conn = _conn()
    try:
        _enter_table(conn)
        conn.execute(
            "INSERT INTO enter_tokens (token_hash, created_at, used) VALUES (?, ?, 0)",
            (_token_hash(token), time.time()),
        )
        conn.commit()
    finally:
        conn.close()
    return token


def consume_enter_token(token):
    if not token:
        return False
    conn = _conn()
    try:
        _enter_table(conn)
        digest = _token_hash(token)
        row = conn.execute(
            "SELECT used FROM enter_tokens WHERE token_hash = ?", (digest,)
        ).fetchone()
        if not row or row["used"]:
            return False
        conn.execute("UPDATE enter_tokens SET used = 1 WHERE token_hash = ?", (digest,))
        conn.commit()
        return True
    finally:
        conn.close()
