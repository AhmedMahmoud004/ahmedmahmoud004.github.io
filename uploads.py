# -*- coding: utf-8 -*-
"""رفع ملفات المالك وإدارتها: حد ١٠ ميجا للملف و١٠٠ ميجا إجمالي، مع قائمة وعرض المساحة."""

import os
import secrets
import shutil
from html import escape

BASE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(BASE, "instance", "uploads")
MAX_FILE = 10 * 1024 * 1024
MAX_TOTAL = 100 * 1024 * 1024
ALLOWED_EXTRA = {"", "txt", "pdf", "docx", "doc", "xlsx", "xls", "pptx", "ppt", "csv", "zip", "png", "jpg", "jpeg", "gif", "svg", "mp3", "m4a", "wav", "ogg", "mp4", "webm", "json", "epub"}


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


def admin_body(ui, notice="", error=""):
    total = usage()
    parts = [
        "<h1>الملفات</h1>",
        '<p role="status" aria-live="polite" class="notice">%s</p>' % escape(notice or error),
        '<p>المستخدم من المساحة: <strong>%s</strong> من %s (الملفات فقط).</p>' % (human(total), human(MAX_TOTAL)),
        '<form class="site-form" method="post" action="/admin/files/upload" enctype="multipart/form-data">',
        '  <fieldset><legend>رفع ملف</legend>',
        '    <p><label for="up-file">الملف (حد ١٠ ميجا)</label><input id="up-file" name="file" type="file" required></p>',
        '    <p><button type="submit">ارفع</button></p>',
        "  </fieldset>",
        "</form>",
        "<h2>قائمة الملفات</h2>",
    ]
    items = listing()
    if not items:
        parts.append('<p class="notice">لا ملفات بعد.</p>')
    else:
        parts.append('<ul class="link-list">')
        for item in items:
            token = item["name"].split("-", 1)[0]
            parts.append(
                '<li><bdi>%s</bdi> — %s — <a href="/files/%s" rel="noopener">تحميل</a> — '
                '<a href="/files/%s">نسخ الرابط: /files/%s</a> — '
                '<form method="post" action="/admin/files/delete" style="display:inline">'
                '<input type="hidden" name="stored" value="%s"><button type="submit">حذف</button></form></li>'
                % (escape(item["name"].split("-", 1)[1] if "-" in item["name"] else item["name"]),
                   human(item["size"]), escape(token), escape(token), escape(token), escape(item["name"])))
        parts.append("</ul>")
    parts.append('<p><a href="/admin">رجوع إلى لوحة التحكم</a></p>')
    return "\n".join(parts)
