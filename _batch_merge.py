# merge batch translations into the app

p = "/downloads/egyptianblindtech/translations.py"
s = open(p, encoding="utf-8").read()
if "langs_batch1" not in s:
    s = s.rstrip() + '''

# ---- دفعة الترجمة الأولى: de, pt, ru, ja, hi ----
from langs_batch1 import DATA as _BATCH_A  # noqa: E402
from langs_batch1b import DATA as _BATCH_B  # noqa: E402

BATCH = {}
BATCH.update(_BATCH_A)
BATCH.update(_BATCH_B)

for _code, _data in BATCH.items():
    PAGES[_code] = _data["pages"]
    UI[_code] = dict(UI["en"])
    UI[_code].update(_data["ui"])
    NAV_LABELS[_code] = {
        _k[4:]: _v for _k, _v in _data["ui"].items() if _k.startswith("nav_")
    }
    for _k, _v in NAV_LABELS[_code].items():
        UI[_code]["nav_" + _k] = _v
'''
    open(p, "w", encoding="utf-8").write(s)

p = "/downloads/egyptianblindtech/learn.py"
s = open(p, encoding="utf-8").read()
if "langs_batch1" not in s:
    s = s.rstrip() + '''

# ---- دفعة الترجمة الأولى ----
from langs_batch1 import DATA as _BA  # noqa: E402
from langs_batch1b import DATA as _BB  # noqa: E402

for _code, _data in list(_BA.items()) + list(_BB.items()):
    LEARN[_code] = _data["learn"]
'''
    open(p, "w", encoding="utf-8").write(s)

p = "/downloads/egyptianblindtech/source.py"
s = open(p, encoding="utf-8").read()
if "langs_batch1" not in s:
    s = s.rstrip() + '''

# ---- دفعة الترجمة الأولى ----
from langs_batch1 import DATA as _SA  # noqa: E402
from langs_batch1b import DATA as _SB  # noqa: E402

for _code, _data in list(_SA.items()) + list(_SB.items()):
    SOURCE[_code] = _data["source"]
'''
    open(p, "w", encoding="utf-8").write(s)
print("batch merged")
