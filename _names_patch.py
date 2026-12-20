p = "/downloads/egyptianblindtech/renderer.py"
s = open(p, encoding="utf-8").read()

s = s.replace("import learn\nimport source", "import learn\nimport site_names\nimport source", 1)

# header brand + footer name
s = s.replace(
    '''      <a href="{{HOME}}"><span lang="en" dir="ltr">Egyptian Blind Technology</span></a>''',
    '''      <a href="{{HOME}}">{{SITENAME}}</a>''',
)
s = s.replace(
    '''    <p><span lang="en" dir="ltr">Egyptian Blind Technology</span> — {{TAGLINE}}</p>''',
    '''    <p>{{SITENAME}} — {{TAGLINE}}</p>''',
)
s = s.replace(
    '''<meta property="og:site_name" content="Egyptian Blind Technology">''',
    '''<meta property="og:site_name" content="{{SITENAME}}">''',
)

# localized site name used in title/description
s = s.replace(
    '''    page = page_override or db.page(conn, lang, page_key)''',
    '''    page = page_override or db.page(conn, lang, page_key)
    site_name = site_names.SITE_NAMES.get(lang, site_names.LATIN_NAME)
    page = {
        "title": page["title"].replace(site_names.LATIN_NAME, site_name),
        "description": page["description"].replace(site_names.LATIN_NAME, site_name),
        "body": page["body"],
    }''',
)

# schema name / alternateName
s = s.replace(
    '''    site = {
        "@type": "WebSite",
        "name": "Egyptian Blind Technology",''',
    '''    site = {
        "@type": "WebSite",
        "name": site_names.SITE_NAMES.get(lang, site_names.LATIN_NAME),
        "alternateName": (
            site_names.LATIN_NAME
            if lang != "en"
            else site_names.SITE_NAMES["ar"]
        ),''',
)
s = s.replace(
    '''        data["publisher"] = {
            "@type": "Organization",
            "name": "Egyptian Blind Technology",
            "url": base_url.rstrip("/") + "/",
        }''',
    '''        data["publisher"] = {
            "@type": "Organization",
            "name": site_names.SITE_NAMES.get(lang, site_names.LATIN_NAME),
            "url": base_url.rstrip("/") + "/",
        }''',
)

# template replacements
s = s.replace(
    '''        "{{TAGLINE}}": ui["brand_tagline"],''',
    '''        "{{SITENAME}}": (
            bdi_text(site_name) if lang in RTL_LANGS else site_name
        ),
        "{{TAGLINE}}": ui["brand_tagline"],''',
)

# chooser page name
s = s.replace(
    '''    <p class="brand"><span lang="en" dir="ltr">Egyptian Blind Technology</span></p>''',
    '''    <p class="brand">تكنولوجيا الكفيف المصري</p>''',
)
s = s.replace(
    '''    <p><span lang="en" dir="ltr">Egyptian Blind Technology</span></p>''',
    '''    <p>تكنولوجيا الكفيف المصري</p>''',
)
s = s.replace(
    '''<title>اختر اللغة — Egyptian Blind Technology</title>''',
    '''<title>اختر اللغة — تكنولوجيا الكفيف المصري</title>''',
)
open(p, "w", encoding="utf-8").write(s)
print("names patched")
