import re

# ---------- renderer.py ----------
p = "/downloads/egyptianblindtech/renderer.py"
s = open(p, encoding="utf-8").read()

s = s.replace("import db\nimport tool_texts", "import db\nimport learn\nimport tool_texts", 1)

s = s.replace(
    'NAV_PAGES = ["home", "about", "chat", "tools", "contact"]',
    'NAV_PAGES = ["home", "about", "learn", "chat", "tools", "contact"]\n\nSLUGS = {"learn": "learn-code"}',
)

s = s.replace(
    '''def page_url(mode, lang, page_key):
    """مسار الصفحة داخل الموقع: نسبي من جذر الموقع."""
    if page_key == "home":
        return "/%s/" % lang
    if mode == "static":
        return "/%s/%s.html" % (lang, page_key)
    return "/%s/%s" % (lang, page_key)''',
    '''def page_url(mode, lang, page_key):
    """مسار الصفحة داخل الموقع: نسبي من جذر الموقع."""
    if page_key == "home":
        return "/%s/" % lang
    slug = SLUGS.get(page_key, page_key)
    if mode == "static":
        return "/%s/%s.html" % (lang, slug)
    return "/%s/%s" % (lang, slug)''',
)

# nav label fallback for learn
s = s.replace(
    '''        label = ui["nav_" + key]''',
    '''        label = ui.get("nav_" + key) or learn.LEARN.get(lang, {}).get("nav", key)''',
)

# page_override support
s = s.replace(
    '''    today=None,
    extras=None,
):''',
    '''    today=None,
    extras=None,
    page_override=None,
):''',
)
s = s.replace(
    '''    page = db.page(conn, lang, page_key)''',
    '''    page = page_override or db.page(conn, lang, page_key)''',
)

# code blocks + learn body
s = s.replace(
    "def tools_list_html(ui, lang=\"ar\"):",
    '''def code_blocks_html(lang):
    """بلوكات كود نصية: pre + code مع aria-label باسم اللغة، بلا صور ولا جداول."""
    rows = []
    note = learn.LEARN.get(lang, learn.LEARN["en"])["note"]
    for name, code in learn.CODE:
        rows.append(
            '  <h2><span lang="en" dir="ltr">%s</span></h2>\\n'
            '  <p>%s</p>\\n'
            '  <pre class="code" dir="ltr" tabindex="0"><code aria-label="%s" lang="en">%s</code></pre>'
            % (name, note, name, code.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
        )
    return "\\n".join(rows)


def learn_page(lang):
    """يبني قاموس صفحة تعلّم البرمجة بلغة الصفحة."""
    data = learn.LEARN.get(lang) or learn.LEARN["en"]
    body = (
        "<h1>%s</h1>\\n<p class=\\"lead\\">%s</p>\\n%s\\n<h2>%s</h2>\\n<p>%s</p>"
        % (
            data["nav"],
            data["intro"],
            code_blocks_html(lang),
            "المقارنة" if lang == "ar" else "Comparison",
            data["compare"],
        )
    )
    return {"title": data["title"], "description": data["desc"], "body": body}


def tools_list_html(ui, lang="ar"):''',
)

# sitemap page list
s = s.replace(
    '''    for page_key in ("home", "about", "contact"):''',
    '''    for page_key in ("home", "about", "learn", "chat", "tools", "contact"):''',
)

open(p, "w", encoding="utf-8").write(s)

# ---------- build.py ----------
p = "/downloads/egyptianblindtech/build.py"
s = open(p, encoding="utf-8").read()
s = s.replace(
    '''    "tools": "tools.html",''',
    '''    "tools": "tools.html",
    "learn": "learn-code.html",''',
)
s = s.replace(
    '''                extras=_extras(conn, code, page_key),''',
    '''                extras=_extras(conn, code, page_key),
                page_override=renderer.learn_page(code) if page_key == "learn" else None,''',
)
open(p, "w", encoding="utf-8").write(s)

# ---------- flask_app.py ----------
p = "/downloads/egyptianblindtech/flask_app.py"
s = open(p, encoding="utf-8").read()
s = s.replace(
    '''# ---------------- صفحة الأدوات ----------------''',
    '''# ---------------- تعلّم البرمجة ----------------

@app.route("/<lang>/learn-code", methods=["GET"])
def learn_code(lang):
    if lang not in _langs():
        abort(404)
    conn = _conn()
    try:
        html = renderer.render_page(
            conn,
            lang,
            "learn",
            BASE_URL,
            mode="app",
            css_href=CSS,
            favicon_href=FAVICON,
            page_override=renderer.learn_page(lang),
        )
    finally:
        conn.close()
    return _html(html, lang=lang)


# ---------------- صفحة الأدوات ----------------''',
)
open(p, "w", encoding="utf-8").write(s)
print("patched renderer/build/flask")
