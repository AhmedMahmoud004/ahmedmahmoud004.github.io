p = "/downloads/egyptianblindtech/renderer.py"
s = open(p, encoding="utf-8").read()

s = s.replace("import learn\nimport tool_texts", "import learn\nimport source\nimport tool_texts", 1)

s = s.replace(
    'SLUGS = {"learn": "learn-code"}',
    'SLUGS = {"learn": "learn-code", "source": "source"}',
)
s = s.replace(
    'NAV_PAGES = ["home", "about", "learn", "chat", "tools", "contact"]',
    'NAV_PAGES = ["home", "about", "learn", "chat", "tools", "source", "contact"]',
)
s = s.replace(
    '''        label = ui.get("nav_" + key) or learn.LEARN.get(lang, {}).get("nav", key)''',
    '''        label = (
            ui.get("nav_" + key)
            or learn.LEARN.get(lang, {}).get("nav")
            or source.SOURCE.get(lang, {}).get("nav")
            or key
        )''',
)

# footer links block in the template
s = s.replace(
    '''    <p><a href="{{CONTACT}}">{{FOOTCONTACT}}</a></p>''',
    '''    <p><a href="{{CONTACT}}">{{FOOTCONTACT}}</a></p>
    <ul class="site-links">
{{SITELINKS}}
    </ul>''',
)
s = s.replace(
    '''        "{{FOOTCONTACT}}": ui["footer_contact"],''',
    '''        "{{FOOTCONTACT}}": ui["footer_contact"],
        "{{SITELINKS}}": site_links(lang),''',
)

# helpers + source page builder
s = s.replace(
    "def code_blocks_html(lang):",
    '''def site_links(lang):
    """روابط المواقع الثلاثة في الفوتر، بنص واضح لكل رابط."""
    data = source.SOURCE.get(lang) or source.SOURCE["en"]
    rows = [
        ("%s" % source.WORDPRESS, data["f_wp"]),
        ("%s" % source.REPO, data["f_repo"]),
        ("%s" % source.APP, data["f_app"]),
    ]
    return "\\n".join(
        '      <li><a href="%s" rel="noopener">%s</a></li>' % (href, label)
        for href, label in rows
    )


def source_page(lang):
    """صفحة كود المشروع: مفتوح المصدر + المستودع + بنية المشروع."""
    data = source.SOURCE.get(lang) or source.SOURCE["en"]
    items = "\\n".join(
        "  <h3>%s</h3>\\n  <p>%s</p>" % (head, text) for head, text in data["items"]
    )
    body = (
        "<h1>%s</h1>\\n"
        '<p class="lead">%s</p>\\n'
        "<h2>%s</h2>\\n"
        '<p><a class="contact-link" href="%s" rel="noopener"><span lang="en" dir="ltr">%s</span></a></p>\\n'
        "<h2>%s</h2>\\n%s"
        % (
            data["nav"],
            data["intro"],
            data["repo_line"].rstrip(":："),
            source.REPO,
            source.REPO,
            data["structure_title"],
            items,
        )
    )
    return {"title": data["title"], "description": data["desc"], "body": body}


def code_blocks_html(lang):''',
)

s = s.replace(
    '''    for page_key in ("home", "about", "learn", "chat", "tools", "contact"):''',
    '''    for page_key in ("home", "about", "learn", "chat", "tools", "source", "contact"):''',
)
open(p, "w", encoding="utf-8").write(s)

# ---------- build.py ----------
p = "/downloads/egyptianblindtech/build.py"
s = open(p, encoding="utf-8").read()
s = s.replace('    "learn": "learn-code.html",', '    "learn": "learn-code.html",\n    "source": "source.html",')
s = s.replace(
    '''                page_override=renderer.learn_page(code) if page_key == "learn" else None,''',
    '''                page_override=(
                    renderer.learn_page(code)
                    if page_key == "learn"
                    else renderer.source_page(code)
                    if page_key == "source"
                    else None
                ),''',
)
open(p, "w", encoding="utf-8").write(s)

# ---------- flask_app.py ----------
p = "/downloads/egyptianblindtech/flask_app.py"
s = open(p, encoding="utf-8").read()
s = s.replace(
    '''# ---------------- صفحة الأدوات ----------------''',
    '''# ---------------- كود المشروع ----------------

@app.route("/<lang>/source", methods=["GET"])
def source_code(lang):
    if lang not in _langs():
        abort(404)
    conn = _conn()
    try:
        html = renderer.render_page(
            conn,
            lang,
            "source",
            BASE_URL,
            mode="app",
            css_href=CSS,
            favicon_href=FAVICON,
            page_override=renderer.source_page(lang),
        )
    finally:
        conn.close()
    return _html(html, lang=lang)


# ---------------- صفحة الأدوات ----------------''',
)
open(p, "w", encoding="utf-8").write(s)
print("patched")
