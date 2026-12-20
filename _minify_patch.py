import re

# ---------- 1) CSS minifier in build.py ----------
p = "/downloads/egyptianblindtech/build.py"
s = open(p, encoding="utf-8").read()
if "def minify_css" not in s:
    s = s.replace(
        'CSS = "/assets/style.css?v=%s" % _asset_version("style.css")',
        '''def minify_css(source_path, out_path):
    """يولّد نسخة CSS مصغّرة: يحذف التعليقات والمسافات الزائدة."""
    text = open(source_path, encoding="utf-8").read()
    text = re.sub(r"/\\*.*?\\*/", "", text, flags=re.S)
    text = re.sub(r"\\s+", " ", text)
    text = re.sub(r"\\s*([{}:;,>])\\s*", r"\\1", text)
    text = text.replace(";}", "}")
    open(out_path, "w", encoding="utf-8").write(text.strip())
    return out_path


CSS = "/assets/style.css?v=%s" % _asset_version("style.css")''',
    )
    s = s.replace("import build_db", "import build_db", 1)
    s = s.replace("import datetime\nimport hashlib", "import datetime\nimport hashlib\nimport re", 1)
    s = s.replace(
        '''    today = datetime.date.today().isoformat()
    db_path = build_db.build(os.path.join(out_dir, "site.db"))''',
        '''    today = datetime.date.today().isoformat()
    minify_css(
        os.path.join(out_dir, "assets", "style.source.css"),
        os.path.join(out_dir, "assets", "style.css"),
    )
    db_path = build_db.build(os.path.join(out_dir, "site.db"))''',
    )
    open(p, "w", encoding="utf-8").write(s)

# ---------- 2) HTML whitespace trim in renderer ----------
p = "/downloads/egyptianblindtech/renderer.py"
s = open(p, encoding="utf-8").read()
if "def trim_html" not in s:
    s = s.replace(
        "def page_url(mode, lang, page_key):",
        '''def trim_html(html):
    """يحذف المسافات وأسطر التنسيق بين الوسوم لتقليل حجم HTML."""
    saved = []

    def stash(match):
        saved.append(match.group(0))
        return "\\x00%d\\x00" % (len(saved) - 1)

    protected = PROTECT_RE.sub(stash, html)
    protected = re.sub(r">\\s+<", "><", protected)
    protected = re.sub(r"\\n\\s*", "", protected)
    for index, block in enumerate(saved):
        protected = protected.replace("\\x00%d\\x00" % index, block)
    return protected


def page_url(mode, lang, page_key):''',
    )
    s = s.replace(
        '''    for token, value in replacements.items():
        html = html.replace(token, value)
    return html''',
        '''    for token, value in replacements.items():
        html = html.replace(token, value)
    return trim_html(html)''',
    )
    open(p, "w", encoding="utf-8").write(s)

# ---------- 3) keep the readable source next to the minified one ----------
import shutil

shutil.copyfile(
    "/downloads/egyptianblindtech/assets/style.css",
    "/downloads/egyptianblindtech/assets/style.source.css",
)
print("minify + trim wired")
