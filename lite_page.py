# -*- coding: utf-8 -*-
"""وضع خفيف للشبكات الضعيفة: صفحة نصية واحدة، بلا صور ولا خطوط خارجية ولا جافاسكريبت.

تُبنى كملف HTML مستقل لكل لغة، حجمها أقل من ١٠ كيلوبايت، وتُفتح في طلب واحد
(كل الأنماط داخلها). الرابط ظاهر في فوتر كل صفحة.
"""
from html import escape

import site_names

TEXT = {
    "ar": {
        "title": "الوضع الخفيف",
        "lead": "نسخة نصية من الموقع، بلا صور ولا جافاسكريبت، تفتح بسرعة على الشبكات الضعيفة.",
        "sections": "أقسام الموقع",
        "contact": "التواصل",
        "back": "العودة للنسخة الكاملة",
        "note": "الصفحة دي نسخة مختصرة. النسخة الكاملة فيها الصوت والبحث والمزيد.",
    },
    "en": {
        "title": "Lite mode",
        "lead": "A text-only copy of the site: no images, no JavaScript, fast on slow networks.",
        "sections": "Site sections",
        "contact": "Contact",
        "back": "Back to the full site",
        "note": "This is a short copy. The full site has audio, search and more.",
    },
}

LINKS = (
    ("home", "/%s/"),
    ("about", "/%s/about.html"),
    ("resources", "/%s/resources.html"),
    ("courses", "/%s/free-courses.html"),
    ("tools", "/%s/tools.html"),
    ("learn", "/%s/learn-code.html"),
    ("writings", "/%s/writings.html"),
    ("updates", "/%s/updates.html"),
    ("status", "/%s/status.html"),
    ("contact", "/%s/contact.html"),
)

LABELS = {
    "ar": ["الرئيسية", "عن الموقع", "المصادر والمراجع", "دورات مجانية", "الأدوات",
           "تعلم البرمجة", "الكتابات المنشورة", "آخر التحديثات", "حالة الموقع", "تواصل"],
    "en": ["Home", "About", "Resources", "Free courses", "Tools",
           "Learn coding", "Published writings", "Updates", "Site status", "Contact"],
}


def page(lang="ar"):
    text = TEXT.get(lang) or TEXT["en"]
    labels = LABELS.get(lang) or LABELS["en"]
    site = site_names.SITE_NAMES.get(lang) or site_names.SITE_NAMES["en"]
    items = []
    for (key, pattern), label in zip(LINKS, labels):
        href = pattern % lang
        items.append('<li><a href="%s">%s</a></li>' % (escape(href), escape(label)))
    import verification as _verification

    return """<!DOCTYPE html>
<html lang="{lang}" dir="{dir}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — {site}</title>
<meta name="description" content="{lead}">
<meta name="ahrefs-site-verification" content="02968b394627d2b62df80c38cf43ef5a2fa88339fdf84cc07d5b90fcd66ec16e">
{verify}
<style>
body{{font-family:system-ui,serif;max-width:38em;margin:1em auto;padding:0 1em;line-height:1.7;color:#111;background:#fff}}
h1{{font-size:1.5em}}
ul{{padding-inline-start:1.2em}}
a{{color:#0645ad}}
li{{margin:.35em 0}}
.note{{color:#444}}
</style>
</head>
<body>
<h1>{title}</h1>
<p>{lead}</p>
<h2>{sections}</h2>
<ul>
{items}
</ul>
<p class="note">{note}</p>
<p><a href="/{lang}/">{back}</a></p>
</body>
</html>
""".format(
        lang=escape(lang),
        dir="rtl" if lang in ("ar", "fa", "he", "ur") else "ltr",
        title=escape(text["title"]),
        site=escape(site),
        lead=escape(text["lead"]),
        sections=escape(text["sections"]),
        items="\n".join(items),
        note=escape(text["note"]),
        back=escape(text["back"]),
        verify=_verification.meta_tags(),
    )
