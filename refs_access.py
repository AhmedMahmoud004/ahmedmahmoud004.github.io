# -*- coding: utf-8 -*-
"""مراجع الإتاحة والتقنيات المساعدة: كل رابط متحقَّق منه فعليًا بتاريخ ٢٣ ديسمبر ٢٠٢٦.

لا يُدرج هنا أي رابط لم يُفتح ويرجع محتوى حقيقيًا. تاريخ التحقق هو تاريخ آخر فحص،
وتاريخ النشر مذكور فقط حين يكون مقروءًا في الصفحة نفسها.
"""
from html import escape

CHECKED = "٢٣ ديسمبر ٢٠٢٦"
CHECKED_EN = "23 December 2026"

GROUPS = [
    {
        "ar": "المعايير والإرشادات",
        "en": "Standards and guidelines",
        "items": [
            ("WCAG 2.2 — إرشادات إتاحة محتوى الويب", "w3.org", "https://www.w3.org/TR/WCAG22/",
             "توصية W3C، آخر تحديث في الصفحة: ١٢ ديسمبر ٢٠٢٤",
             "W3C Recommendation, page shows 12 December 2024"),
            ("WCAG 2 — نظرة عامة", "w3.org", "https://www.w3.org/WAI/standards-guidelines/wcag/", "", ""),
            ("مبادئ الإتاحة الأربعة (WAI)", "w3.org", "https://www.w3.org/WAI/fundamentals/accessibility-principles/", "", ""),
            ("دروس WAI خطوة بخطوة", "w3.org", "https://www.w3.org/WAI/tutorials/", "", ""),
            ("دليل أنماط ARIA (APG)", "w3.org", "https://www.w3.org/WAI/ARIA/apg/", "", ""),
            ("ARIA في HTML", "w3.org", "https://www.w3.org/TR/html-aria/", "", ""),
            ("تقييم الإتاحة — نظرة عامة", "w3.org", "https://www.w3.org/WAI/test-evaluate/", "", ""),
            ("أداة تقرير WCAG-EM", "w3.org", "https://www.w3.org/WAI/eval/report-tool/", "", ""),
            ("Section 508 — المعيار الأمريكي", "section508.gov", "https://www.section508.gov/", "", ""),
            ("ETSI — معايير EN وTS وTR", "etsi.org", "https://www.etsi.org/standards-search",
             "يشمل EN 301 549 الخاص بالإتاحة في أوروبا", "includes EN 301 549"),
            ("إتاحة الويب على MDN", "developer.mozilla.org", "https://developer.mozilla.org/en-US/docs/Web/Accessibility", "", ""),
        ],
    },
    {
        "ar": "قارئات الشاشة",
        "en": "Screen readers",
        "items": [
            ("NVDA — قارئ الشاشة المجاني", "nvaccess.org", "https://www.nvaccess.org/", "", ""),
            ("دليل مستخدم NVDA", "nvaccess.org", "https://www.nvaccess.org/files/nvda/documentation/userGuide.html",
             "النسخة الظاهرة في الصفحة: 2026.3.3", "page shows 2026.3.3"),
            ("متجر إضافات NVDA", "addons.nvda-project.org", "https://addons.nvda-project.org/", "", ""),
            ("VoiceOver على Mac — دليل المستخدم", "support.apple.com", "https://support.apple.com/guide/voiceover/welcome/mac", "", ""),
            ("إتاحة أندرويد وTalkBack", "support.google.com", "https://support.google.com/accessibility/android", "", ""),
            ("Orca — قارئ الشاشة على لينكس", "help.gnome.org", "https://help.gnome.org/users/orca/stable/", "", ""),
            ("الدليل الكامل لـNarrator في ويندوز", "support.microsoft.com",
             "https://support.microsoft.com/en-us/windows/complete-guide-to-narrator-e4397a0d-ef4f-b386-d8ae-c172f109bdb1", "", ""),
        ],
    },
    {
        "ar": "أدوات فحص الإتاحة",
        "en": "Accessibility testing tools",
        "items": [
            ("axe — أدوات Deque", "deque.com", "https://www.deque.com/axe/", "", ""),
            ("WAVE — فحص صفحة", "wave.webaim.org", "https://wave.webaim.org/", "", ""),
            ("Lighthouse في كروم", "developer.chrome.com", "https://developer.chrome.com/docs/lighthouse/overview", "", ""),
            ("Pa11y", "pa11y.org", "https://pa11y.org/", "", ""),
            ("WebAIM — فاحص التباين", "webaim.org", "https://webaim.org/resources/contrastchecker/", "", ""),
        ],
    },
    {
        "ar": "مكتبات ومنظمات للمكفوفين",
        "en": "Libraries and organisations",
        "items": [
            ("DAISY Consortium", "daisy.org", "https://daisy.org/", "", ""),
            ("Bookshare — كتب لذوي إعاقات القراءة", "bookshare.org", "https://www.bookshare.org/", "", ""),
            ("Project Gutenberg — كتب مجانية", "gutenberg.org", "https://www.gutenberg.org/", "", ""),
            ("American Printing House", "aph.org", "https://www.aph.org/", "", ""),
            ("المجلس الدولي لبرايل الإنجليزي (ICEB)", "iceb.org", "https://iceb.org/", "", ""),
            ("HumanWare — أجهزة برايل", "humanware.com", "https://www.humanware.com/", "", ""),
            ("RNIB — المملكة المتحدة", "rnib.org.uk", "https://www.rnib.org.uk/", "", ""),
            ("AFB — أمريكا", "afb.org", "https://www.afb.org/", "", ""),
            ("ACB — المجلس الأمريكي للمكفوفين", "acb.org", "https://www.acb.org/", "", ""),
            ("CNIB — كندا", "cnib.ca", "https://www.cnib.ca/", "", ""),
            ("Vision Australia", "visionaustralia.org", "https://www.visionaustralia.org/", "", ""),
            ("Foundation Fighting Blindness", "fightingblindness.org", "https://www.fightingblindness.org/", "", ""),
            ("منظمة الصحة العالمية — العمى وضعف البصر", "who.int",
             "https://www.who.int/news-room/fact-sheets/detail/blindness-and-visual-impairment", "", ""),
        ],
    },
    {
        "ar": "مصادر عربية",
        "en": "Arabic sources",
        "items": [
            ("مركز مدى للإتاحة — قطر", "mada.org.qa", "https://mada.org.qa/", "", ""),
            ("مؤسسة بصيرة — مصر", "baseera.org", "https://baseera.org/", "", ""),
            ("مكتبة الإسكندرية", "bibalex.org", "https://www.bibalex.org/", "", ""),
            ("ترجمات WAI إلى العربية وغيرها", "w3.org", "https://www.w3.org/WAI/translations/", "", ""),
            ("الاتحاد الدولي للاتصالات — الإدماج الرقمي", "itu.int", "https://www.itu.int/en/ITU-D/Digital-Inclusion/", "", ""),
        ],
    },
    {
        "ar": "مراجع للتعلّم",
        "en": "Learning resources",
        "items": [
            ("Inclusive Components", "inclusive-components.design", "https://inclusive-components.design/", "", ""),
            ("The A11Y Project", "a11yproject.com", "https://www.a11yproject.com/", "", ""),
            ("مقدمة في الإتاحة — A11Y 101", "a11y-101.com", "https://www.a11y-101.com/", "", ""),
            ("فيديوهات WAI — الإتاحة في الممارسة", "w3.org", "https://www.w3.org/WAI/perspective-videos/", "", ""),
        ],
    },
]

HEADINGS = {
    "ar": {
        "section": "مراجع ومصادر الإتاحة",
        "lead": "كل مرجع هنا اتفتح فعليًا وتحقّقنا منه، مش مجرد اسم مكتوب. تاريخ التحقق مذكور مع كل مرجع.",
        "checked": "تاريخ التحقق",
        "note": "تاريخ التحقق هو يوم آخر فحص للرابط. الروابط بتتغيّر مع الوقت، فلو رابط ما فتحش عندك قول لنا ونراجعه.",
    },
    "en": {
        "section": "Accessibility references",
        "lead": "Every item here was opened and checked, not just listed. The verification date is given for each item.",
        "checked": "Checked",
        "note": "The verification date is the last time the link was opened. Links change over time; tell us if one no longer works.",
    },
}


def count():
    return sum(len(group["items"]) for group in GROUPS)


def render(lang="ar"):
    """يبني قسم المراجع كاملًا بلغة الصفحة، أو بالإنجليزية لو غير متوفرة."""
    text = HEADINGS.get(lang) or HEADINGS["en"]
    checked = CHECKED if lang == "ar" else CHECKED_EN
    parts = [
        '<h2>%s</h2>' % escape(text["section"]),
        '<p>%s</p>' % escape(text["lead"]),
    ]
    for group in GROUPS:
        title = group["ar"] if lang == "ar" else group["en"]
        parts.append('<h3>%s</h3>' % escape(title))
        parts.append('<ul class="link-list">')
        for item in group["items"]:
            name, domain, url = item[0], item[1], item[2]
            ar_note, en_note = (item[3], item[4]) if len(item) > 4 else ("", "")
            note = ar_note if lang == "ar" else en_note
            extra = ' <span class="link-note">%s</span>' % escape(note) if note else ""
            parts.append(
                '  <li><a href="%s" rel="noopener" target="_blank">%s</a>'
                ' <span class="link-source">(<bdi>%s</bdi>)</span>%s'
                ' <span class="link-checked">%s: %s</span></li>'
                % (escape(url), escape(name), escape(domain), extra, escape(text["checked"]), escape(checked))
            )
        parts.append("</ul>")
    parts.append('<p class="hint">%s</p>' % escape(text["note"]))
    return "\n".join(parts)
