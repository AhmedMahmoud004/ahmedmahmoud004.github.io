p = "/downloads/egyptianblindtech/renderer.py"
s = open(p, encoding="utf-8").read()

s = s.replace("import datetime\nimport json", "import datetime\nimport json\nimport re", 1)

helper = '''
RTL_LANGS = ("ar", "fa", "he")
LATIN_RE = re.compile(r"[A-Za-z][A-Za-z0-9+.#_\\-/:]*")
PROTECT_RE = re.compile(
    r"<(pre|code|textarea|script)\\b[^>]*>.*?</\\1>", re.S | re.I
)


def bdi_text(text):
    """يلف كل كلمة لاتينية داخل نص عربي/عبري/فارسي بوسم <bdi> لضبط الاتجاه."""
    return LATIN_RE.sub(lambda m: "<bdi>%s</bdi>" % m.group(0), text)


def bdi_html(html, lang):
    """يطبّق bdi_text على عقد النص فقط، ويحمي بلوكات الكود والحقول والسكربتات."""
    if lang not in RTL_LANGS:
        return html
    saved = []

    def stash(match):
        saved.append(match.group(0))
        return "\\x00%d\\x00" % (len(saved) - 1)

    protected = PROTECT_RE.sub(stash, html)
    parts = re.split(r"(<[^>]+>)", protected)
    out = []
    for part in parts:
        if part.startswith("<") and part.endswith(">"):
            out.append(part)
        else:
            out.append(bdi_text(part))
    result = "".join(out)
    for index, block in enumerate(saved):
        result = result.replace("\\x00%d\\x00" % index, block)
    return result

'''

s = s.replace("def page_url(mode, lang, page_key):", helper + "\ndef page_url(mode, lang, page_key):", 1)

# apply to body html right before template substitution
s = s.replace(
    '''    for key, value in (extras or {}).items():
        body_html = body_html.replace("{%s}" % key, str(value))''',
    '''    for key, value in (extras or {}).items():
        body_html = body_html.replace("{%s}" % key, str(value))
    body_html = bdi_html(body_html, lang)''',
)

# footer links labels
s = s.replace(
    '''    return "\\n".join(
        '      <li><a href="%s" rel="noopener">%s</a></li>' % (href, label)
        for href, label in rows
    )''',
    '''    return "\\n".join(
        '      <li><a href="%s" rel="noopener">%s</a></li>'
        % (href, bdi_text(label) if lang in RTL_LANGS else label)
        for href, label in rows
    )''',
)

# nav labels
s = s.replace(
    '''        items.append(
            '          <li><a href="%s"%s>%s</a></li>' % (page_url(mode, lang, key), current, label)
        )''',
    '''        if lang in RTL_LANGS:
            label = bdi_text(label)
        items.append(
            '          <li><a href="%s"%s>%s</a></li>' % (page_url(mode, lang, key), current, label)
        )''',
)
open(p, "w", encoding="utf-8").write(s)
print("renderer patched")
