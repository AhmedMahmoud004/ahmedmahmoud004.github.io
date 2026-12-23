# -*- coding: utf-8 -*-
"""يبني صفحات موقع Egyptian Blind Technology الثابتة لـ GitHub Pages.

يقرأ المحتوى من قاعدة بيانات SQLite (site.db) ويولّد:
صفحة اختيار اللغة في الجذر، ومجلدًا لكل لغة فيه index/about/chat/tools/contact،
وصفحة 404، وsitemap.xml، وrobots.txt.

المساعد الذكي ونموذج الرسالة يعملان على نسخة Flask؛ وفي النسخة الثابتة
يظهر بدلهما رابط مباشر إلى النسخة التي تعمل.
"""
import datetime
import hashlib
import re
import os
import sys

import build_db
import cms
import db
import renderer
import site_names

DEFAULT_BASE = "https://ahmedmahmoud004.github.io"
APP_BASE = "https://ahmedmahmoud2005.pythonanywhere.com"
WHATSAPP = "https://wa.me/201119085934"
HERE = os.path.dirname(os.path.abspath(__file__))
PAGE_FILES = {
    "home": "index.html",
    "author": "author.html",
    "about": "about.html",
    "chat": "chat.html",
    "tools": "tools.html",
    "learn": "learn-code.html",
    "source": "source.html",
    "resources": "resources.html",
    "translate": "translate.html",
    "courses": "free-courses.html",
    "proofread": "proofread.html",
    "search": "search.html",
    "appearance": "appearance.html",
    "audio": "audio.html",
    "open": "open.html",
    "download": "download.html",
    "writings": "writings.html",
    "contact": "contact.html",
    "updates": "updates.html",
    "status": "status.html",
    "references": "references.html",
}


def _asset_version(name):
    with open(os.path.join(HERE, "assets", name), "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()[:8]


def minify_css(source_path, out_path):
    """يولّد نسخة CSS مصغّرة: يحذف التعليقات والمسافات الزائدة."""
    text = open(source_path, encoding="utf-8").read()
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"\s*([{}:;,>])\s*", r"\1", text)
    text = text.replace(";}", "}")
    open(out_path, "w", encoding="utf-8").write(text.strip())
    return out_path


CSS = "/assets/style.css?v=%s" % _asset_version("style.css")
FAVICON = "/assets/favicon.svg"


def _extras(conn, lang, page_key):
    """بدائل النسخة الثابتة: لا خادم هنا، فتُعرض روابط مباشرة بدل النموذج."""
    if page_key == "tools":
        ui = db.ui(conn, lang)
        link = "%s/%s/tools" % (APP_BASE, lang)
        return {
            "chat_form": (
                '<p class="answer"><a class="contact-link" href="%s">%s</a></p>'
                % (link, ui["nav_chat"])
            )
        }
    if page_key == "chat":
        ui = db.ui(conn, lang)
        link = "%s/%s/chat" % (APP_BASE, lang)
        return {
            "chat_form": (
                '<p class="answer"><a class="contact-link" href="%s">%s</a></p>'
                % (link, ui["nav_chat"])
            ),
            "limit": 20,
        }
    if page_key == "contact":
        ui = db.ui(conn, lang)
        email = db.setting(conn, "email")
        return {
            "contact_form": (
                '<p><a class="contact-link" href="mailto:%s">%s</a></p>\n'
                '<p><a class="contact-link" href="%s">%s</a></p>\n'
                '<p class="note">%s</p>'
                % (
                    email,
                    ui["contact_send_mail"],
                    WHATSAPP,
                    ui["contact_send_wa"],
                    ui["contact_form_note"],
                )
            )
        }
    return None



import re as _re


def _text_of(html):
    """نص الصفحة كما يقرأه القارئ، لمقارنة ما قبل التصغير وما بعده."""
    body = _re.sub(r"<(script|style)\b[^>]*>.*?</\1>", " ", html, flags=_re.S | _re.I)
    text = _re.sub(r"<[^>]+>", " ", body)
    return " ".join(text.split())


def _minify(html):
    """يحذف المسافات الزائدة بين الوسوم فقط، ويتحقق أن النص لم يتغير حرفيًا."""
    before = _text_of(html)
    out = _re.sub(r">\s*\n\s*<", "><", html)
    out = _re.sub(r"\n\s*\n+", "\n", out)
    out = _re.sub(r"[ \t]{2,}", " ", out)
    out = _re.sub(r' rel="noopener"(?![^>]*target="_blank")', "", out)
    if _text_of(out) != before:
        return html
    return out


def build(base_url=DEFAULT_BASE, out_dir=HERE):
    base_url = base_url.rstrip("/")
    today = datetime.date.today().isoformat()
    minify_css(
        os.path.join(out_dir, "assets", "style.source.css"),
        os.path.join(out_dir, "assets", "style.css"),
    )
    site_db = os.path.join(out_dir, "site.db")
    cms_data = cms.dump(site_db)
    db_path = build_db.build(site_db)
    cms.restore(db_path, cms_data)
    conn = db.connect(db_path)
    written = []

    for lang in db.languages(conn):
        code = lang["code"]
        lang_dir = os.path.join(out_dir, code)
        os.makedirs(lang_dir, exist_ok=True)
        for page_key, filename in PAGE_FILES.items():
            html = renderer.render_page(
                conn,
                code,
                page_key,
                base_url,
                mode="static",
                css_href=CSS,
                favicon_href=FAVICON,
                today=today,
                extras=_extras(conn, code, page_key),
                page_override=(
                    renderer.learn_page(code)
                    if page_key == "learn"
                    else renderer.source_page(code)
                    if page_key == "source"
                    else None
                ),
            )
            with open(os.path.join(lang_dir, filename), "w", encoding="utf-8") as fh:
                fh.write(_minify(html))
            written.append("%s/%s" % (code, filename))
        import lite_page as _lite

        with open(os.path.join(lang_dir, "lite.html"), "w", encoding="utf-8") as fh:
            fh.write(_lite.page(code))
        written.append("%s/lite.html" % code)

        cms_dir = os.path.join(lang_dir, "p")
        for cms_row in cms.published_pages(conn, code):
            os.makedirs(cms_dir, exist_ok=True)
            slug = cms_row["slug"]
            cms_html = renderer.render_page(
                conn,
                code,
                "cms",
                base_url,
                mode="static",
                css_href=CSS,
                favicon_href=FAVICON,
                today=today,
                page_override={
                    "path": "/%s/p/%s.html" % (code, slug),
                    "title": "%s — %s" % (
                        cms_row["title"],
                        site_names.SITE_NAMES.get(code, site_names.LATIN_NAME),
                    ),
                    "description": cms_row["description"],
                    "body": cms.page_body(conn, cms_row),
                },
            )
            with open(os.path.join(cms_dir, slug + ".html"), "w", encoding="utf-8") as fh:
                fh.write(_minify(cms_html))
            written.append("%s/p/%s.html" % (code, slug))

    with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(renderer.render_chooser(conn, base_url, css_href=CSS, favicon_href=FAVICON))
    written.append("index.html")

    default_lang = db.default_language(conn)
    with open(os.path.join(out_dir, "404.html"), "w", encoding="utf-8") as fh:
        fh.write(
            renderer.render_page(
                conn,
                default_lang,
                "notfound",
                base_url,
                mode="static",
                css_href=CSS,
                favicon_href=FAVICON,
                today=today,
            )
        )
    written.append("404.html")

    with open(os.path.join(out_dir, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write(renderer.sitemap_xml(conn, base_url, mode="static", today=today))
    written.append("sitemap.xml")

    with open(os.path.join(out_dir, "b7f3c9a2e5d6481f9a0c3b7d2e6f4a81.txt"), "w", encoding="utf-8") as fh:
        fh.write("b7f3c9a2e5d6481f9a0c3b7d2e6f4a81")
    written.append("indexnow-key")

    with open(os.path.join(out_dir, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write(renderer.robots_txt(base_url))
    written.append("robots.txt")

    open(os.path.join(out_dir, ".nojekyll"), "w", encoding="utf-8").close()
    written.append(".nojekyll")

    import verification

    written.extend(verification.write_static_files(out_dir))

    conn.close()
    return written


if __name__ == "__main__":
    base = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_BASE
    files = build(base)
    print("بُني الموقع على العنوان:", base)
    print("عدد الملفات:", len(files))
