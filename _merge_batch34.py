# -*- coding: utf-8 -*-
"""دمج الدفعتين الثالثة والرابعة + تصحيح عدد اللغات في الصفحات القديمة."""
import io, re, sys

MODS3 = ["langs_batch3", "langs_batch3b", "langs_batch3c", "langs_batch3d", "langs_batch3e"]
MODS4 = ["langs_batch4", "langs_batch4b", "langs_batch4c"]
ALL = MODS3 + MODS4

def append_block(path, block, marker):
    s = io.open(path, encoding="utf-8").read()
    if marker in s:
        print("skip", path)
        return
    io.open(path, "w", encoding="utf-8").write(s.rstrip() + "\n" + block)

imports = "\n".join(
    "from %s import DATA as _M_%s  # noqa: E402" % (m, m.replace("langs_", "").upper())
    for m in ALL
)
chain = " + ".join("list(_M_%s.items())" % m.replace("langs_", "").upper() for m in ALL)

append_block("translations.py", '''
# ---- الدفعتان الثالثة والرابعة: sv, uk, bn, vi, th, ha, am, ro ----
%s

for _code, _data in %s:
    PAGES[_code] = _data["pages"]
    UI[_code] = dict(UI["en"])
    UI[_code].update(_data["ui"])
    NAV_LABELS[_code] = {
        _k[4:]: _v for _k, _v in _data["ui"].items() if _k.startswith("nav_")
    }
    for _k, _v in NAV_LABELS[_code].items():
        UI[_code]["nav_" + _k] = _v
''' % (imports, chain), "langs_batch3")

append_block("learn.py", '''
%s

for _code, _data in %s:
    LEARN[_code] = _data["learn"]
''' % (imports, chain), "langs_batch3")

append_block("source.py", '''
%s

for _code, _data in %s:
    SOURCE[_code] = _data["source"]
''' % (imports, chain), "langs_batch3")

# تصحيح عدد اللغات: من "اثنتي عشرة/doze/dodici..." إلى ثلاثين
FIX = {
    "باثنتي عشرة لغة": "بثلاثين لغة",
    "in twelve languages": "in thirty languages",
    "en douze langues": "en trente langues",
    "به دوازده زبان": "به سی زبان",
    "en doce idiomas": "en treinta idiomas",
    "on iki dilde": "otuz dilde",
    "בשתים עשרה שפות": "בשלושים שפות",
    "十二种语言": "三十种语言",
    "열두 개 언어": "서른 개 언어",
    "lugha kumi na mbili": "lugha thelathini",
    "ve dvanácti jazycích": "ve třiceti jazycích",
    "in dodici lingue": "in trenta lingue",
}
s = io.open("translations.py", encoding="utf-8").read()
n = 0
for a, b in FIX.items():
    c = s.count(a)
    if c:
        n += c
        s = s.replace(a, b)
io.open("translations.py", "w", encoding="utf-8").write(s)
print("count fixes applied:", n)
