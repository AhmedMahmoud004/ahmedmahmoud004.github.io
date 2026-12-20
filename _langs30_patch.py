import re

# ---------- site_names.py ----------
p = "/downloads/egyptianblindtech/site_names.py"
s = open(p, encoding="utf-8").read()
s = s.replace(
    '    "it": "Tecnologia per i ciechi egiziani",\n}',
    '''    "it": "Tecnologia per i ciechi egiziani",
    "de": "Technologie für blinde Ägypter",
    "pt": "Tecnologia para cegos egípcios",
    "ru": "Технологии для незрячих Египта",
    "ja": "エジプトの視覚障害者向けテクノロジー",
    "hi": "मिस्र के दृष्टिबाधित लोगों के लिए तकनीक",
    "ur": "مصر کے نابینا افراد کے لیے ٹیکنالوجی",
    "id": "Teknologi untuk Tunanetra Mesir",
    "nl": "Technologie voor blinde Egyptenaren",
    "el": "Τεχνολογία για τυφλούς της Αιγύπτου",
    "pl": "Technologia dla niewidomych w Egipcie",
    "sv": "Teknik för blinda i Egypten",
    "uk": "Технології для незрячих Єгипту",
    "bn": "মিশরের দৃষ্টিপ্রতিবন্ধী মানুষের জন্য প্রযুক্তি",
    "vi": "Công nghệ cho người khiếm thị Ai Cập",
    "th": "เทคโนโลยีสำหรับผู้พิการทางสายตาในอียิปต์",
    "ha": "Fasahar makafi a Masar",
    "am": "ለግብጽ ዓይነ ስውራን ቴክኖሎጂ",
    "ro": "Tehnologie pentru nevăzătorii din Egipt",
}''',
)
open(p, "w", encoding="utf-8").write(s)

# ---------- translations.py ----------
p = "/downloads/egyptianblindtech/translations.py"
s = open(p, encoding="utf-8").read()
s = s.rstrip() + '''

# ---- اللغات الثماني عشرة الجديدة (تُستخدم نصوص الإنجليزية مؤقتًا) ----
from extra_langs import EXTRA_LANGS  # noqa: E402

for _extra in EXTRA_LANGS:
    _code = _extra["code"]
    if _code in PAGES:
        continue
    LANGS.append(_extra)
    PAGES[_code] = {key: dict(value) for key, value in PAGES["en"].items()}
    UI[_code] = dict(UI["en"])
    NAV_LABELS[_code] = dict(NAV_LABELS["en"])
    for _k, _v in NAV_LABELS[_code].items():
        UI[_code]["nav_" + _k] = _v
'''
open(p, "w", encoding="utf-8").write(s)

# ---------- renderer: OG locales for new languages ----------
p = "/downloads/egyptianblindtech/renderer.py"
s = open(p, encoding="utf-8").read()
s = s.replace(
    '''    "it": "it_IT",
}''',
    '''    "it": "it_IT",
    "de": "de_DE",
    "pt": "pt_BR",
    "ru": "ru_RU",
    "ja": "ja_JP",
    "hi": "hi_IN",
    "ur": "ur_PK",
    "id": "id_ID",
    "nl": "nl_NL",
    "el": "el_GR",
    "pl": "pl_PL",
    "sv": "sv_SE",
    "uk": "uk_UA",
    "bn": "bn_BD",
    "vi": "vi_VN",
    "th": "th_TH",
    "ha": "ha_NG",
    "am": "am_ET",
    "ro": "ro_RO",
}''',
)
s = s.replace(
    'RTL_LANGS = ("ar", "fa", "he")',
    'RTL_LANGS = ("ar", "fa", "he", "ur")',
)
open(p, "w", encoding="utf-8").write(s)
print("30-language scaffold done")
