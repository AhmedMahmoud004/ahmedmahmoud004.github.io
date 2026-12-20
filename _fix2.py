p = "/downloads/egyptianblindtech/renderer.py"
s = open(p, encoding="utf-8").read()

# 1) merge adjacent Latin words (with single spaces) into one isolate
s = s.replace(
    'LATIN_RE = re.compile(r"[A-Za-z][A-Za-z0-9+.#_\\-/:]*")',
    'LATIN_RE = re.compile(\n    r"[A-Za-z][A-Za-z0-9+.#_\\-/:]*(?:[ \\t]+[A-Za-z][A-Za-z0-9+.#_\\-/:]*)*"\n)',
)

# 2) correct nav label per page key (learn vs source)
old = '''        label = (
            ui.get("nav_" + key)
            or learn.LEARN.get(lang, {}).get("nav")
            or source.SOURCE.get(lang, {}).get("nav")
            or key
        )'''
new = '''        label = ui.get("nav_" + key)
        if not label:
            if key == "learn":
                label = learn.LEARN.get(lang, {}).get("nav")
            elif key == "source":
                label = source.SOURCE.get(lang, {}).get("nav")
            label = label or key'''
assert old in s
s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
print("bidi + nav fixed")
