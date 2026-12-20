# -*- coding: utf-8 -*-
"""يبني صفحات موقع Egyptian Blind Technology الثابتة لـ GitHub Pages.

يقرأ المحتوى من قاعدة بيانات SQLite (site.db) ويولّد:
صفحة اختيار اللغة في الجذر، ومجلدًا لكل لغة فيه index.html وabout.html وcontact.html،
وصفحة 404، وsitemap.xml، وrobots.txt.

التشغيل:  python3 build.py [عنوان-الموقع]
مثال:    python3 build.py https://ahmedmahmoud004.github.io
"""
import datetime
import hashlib
import os
import sys

import build_db
import db
import renderer

DEFAULT_BASE = "https://ahmedmahmoud004.github.io"
HERE = os.path.dirname(os.path.abspath(__file__))


def _asset_version(name):
    with open(os.path.join(HERE, "assets", name), "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()[:8]


CSS = "/assets/style.css?v=%s" % _asset_version("style.css")
FAVICON = "/assets/favicon.svg"
PAGE_FILES = {"home": "index.html", "about": "about.html", "contact": "contact.html"}


def build(base_url=DEFAULT_BASE, out_dir=HERE):
    base_url = base_url.rstrip("/")
    today = datetime.date.today().isoformat()
    db_path = build_db.build(os.path.join(out_dir, "site.db"))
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
            )
            with open(os.path.join(lang_dir, filename), "w", encoding="utf-8") as fh:
                fh.write(html)
            written.append("%s/%s" % (code, filename))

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

    with open(os.path.join(out_dir, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write(renderer.robots_txt(base_url))
    written.append("robots.txt")

    open(os.path.join(out_dir, ".nojekyll"), "w", encoding="utf-8").close()
    written.append(".nojekyll")

    conn.close()
    return written


if __name__ == "__main__":
    base = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_BASE
    files = build(base)
    print("بُني الموقع على العنوان:", base)
    print("عدد الملفات:", len(files))
