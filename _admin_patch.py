# -*- coding: utf-8 -*-
"""إضافة مسارات المقالات ولوحة التحكم إلى flask_app.py."""
import io

p = "flask_app.py"
s = io.open(p, encoding="utf-8").read()

if "/admin/login" in s:
    print("routes already present")
    raise SystemExit(0)

s = s.replace(
    "from flask import Flask, Response, abort, redirect, request",
    "from datetime import timedelta\n\nfrom flask import Flask, Response, abort, redirect, request, session",
    1,
)
s = s.replace(
    "import ai_chat\nimport db\nimport renderer",
    "import ai_chat\nimport articles\nimport db\nimport renderer",
    1,
)
if "\nimport re\n" not in s:
    s = s.replace("import os\n", "import os\nimport re\nimport secrets\n", 1)

anchor = 'app.config["MAX_CONTENT_LENGTH"] = 16 * 1024  # حد صغير لطلبات النماذج'
assert anchor in s
s = s.replace(
    anchor,
    anchor
    + '''
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=True,
    PERMANENT_SESSION_LIFETIME=timedelta(hours=8),
)''',
    1,
)

old_sitemap = "    resp = Response(body, mimetype=\"application/xml\")"
new_sitemap = '''    extra = []
    for item in articles.list_articles(only_published=True):
        url = "%s/%s/articles/%s" % (BASE_URL, item["lang"], item["slug"])
        stamp = (item["updated_at"] or "")[:10]
        extra.append(
            "  <url><loc>%s</loc><lastmod>%s</lastmod>"
            "<changefreq>monthly</changefreq><priority>0.6</priority></url>"
            % (url, stamp)
        )
    if extra:
        body = body.replace("</urlset>", "\\n".join(extra) + "\\n</urlset>")
    resp = Response(body, mimetype="application/xml")'''
assert old_sitemap in s
s = s.replace(old_sitemap, new_sitemap, 1)

routes = open("_routes_block.py", encoding="utf-8").read()
s = s.rstrip() + "\n\n" + routes
io.open(p, "w", encoding="utf-8").write(s)
print("routes added")
