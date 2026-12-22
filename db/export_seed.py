# -*- coding: utf-8 -*-
"""يصدّر صفحات الموقع الثابت إلى db/seed.sql لتغذية D1 بمحتوى مطابق.

القراءة فقط من ملفات HTML المبنية: العنوان، وصف البحث، والنص المرئي.
لا يكتب على الموقع ولا يمسّ site.db.
"""
import glob
import html
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "db", "seed.sql")

TITLE_RE = re.compile(r"<title>(.*?)</title>", re.S)
DESC_RE = re.compile(r'<meta name="description" content="(.*?)"', re.S)
MAIN_RE = re.compile(r"<main\b.*?>(.*?)</main>", re.S)
TAG_RE = re.compile(r"<[^>]+>")
SCRIPT_RE = re.compile(r"<(script|style)\b.*?</\1>", re.S)


def text_of(fragment):
    fragment = SCRIPT_RE.sub(" ", fragment)
    fragment = TAG_RE.sub(" ", fragment)
    fragment = html.unescape(fragment)
    return re.sub(r"\s+", " ", fragment).strip()


def quote(value):
    return "'" + (value or "").replace("'", "''") + "'"


def main():
    rows = []
    for path in sorted(glob.glob(os.path.join(ROOT, "*", "*.html"))):
        lang = os.path.basename(os.path.dirname(path))
        if len(lang) > 8 or lang in ("assets", "dist", "instance", "functions", "db"):
            continue
        raw = io.open(path, encoding="utf-8").read()
        title = text_of(TITLE_RE.search(raw).group(1)) if TITLE_RE.search(raw) else ""
        desc_m = DESC_RE.search(raw)
        desc = html.unescape(desc_m.group(1)) if desc_m else ""
        main_m = MAIN_RE.search(raw)
        body = text_of(main_m.group(1)) if main_m else ""
        if not title:
            continue
        page_path = "/%s/%s" % (lang, os.path.basename(path))
        rows.append((lang, page_path, title[:300], desc[:500], body[:20000]))
    with io.open(OUT, "w", encoding="utf-8") as fh:
        fh.write("-- مولّد آليًا من db/export_seed.py. لا تحرّره بيدك.\n")
        fh.write("DELETE FROM pages;\n")
        for lang, page_path, title, desc, body in rows:
            fh.write(
                "INSERT INTO pages (lang, path, title, description, body_text, updated_at) VALUES (%s,%s,%s,%s,%s,%s);\n"
                % (quote(lang), quote(page_path), quote(title), quote(desc), quote(body), quote("2026-12-23T00:00:00Z"))
            )
    print("pages exported: %d -> %s" % (len(rows), OUT))


if __name__ == "__main__":
    sys.exit(main())
