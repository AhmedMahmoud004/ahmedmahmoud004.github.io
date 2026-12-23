# -*- coding: utf-8 -*-
"""صفحة «دورات مجانية»: منصات فيها محتوى مجاني حقيقي. كل رابط متحقَّق (٢١ ديسمبر ٢٠٢٦).

free: مفتاح وصف ما هو مجاني. cert: مفتاح حالة الشهادة.
"""

from html import escape

FREE = {
    "full": "free_full",
    "audit": "free_audit",
    "limited": "free_limited",
    "docs": "free_docs",
}

CERT = {
    "free": "cert_free",
    "paid": "cert_paid",
    "none": "cert_none",
    "check": "cert_check",
}

SECTIONS = [
    ("cs", "courses_sec_cs", [
        ("freeCodeCamp", "freecodecamp.org", "https://www.freecodecamp.org/", "full", "free"),
        ("CS50 من هارفارد", "cs50.harvard.edu", "https://cs50.harvard.edu/x/", "full", "free"),
        ("Exercism", "exercism.org", "https://exercism.org/", "full", "none"),
        ("The Odin Project", "theodinproject.com", "https://www.theodinproject.com/", "full", "none"),
        ("roadmap.sh", "roadmap.sh", "https://roadmap.sh/", "docs", "none"),
        ("Scrimba", "scrimba.com", "https://scrimba.com/", "limited", "paid"),
    ]),
    ("os", "courses_sec_os", [
        ("Linux Journey", "linuxjourney.com", "https://linuxjourney.com/", "full", "none"),
        ("دروس Ubuntu", "ubuntu.com", "https://ubuntu.com/tutorials", "docs", "none"),
        ("وثائق Fedora", "docs.fedoraproject.org", "https://docs.fedoraproject.org/en-US/fedora/latest/", "docs", "none"),
        ("Arch Wiki", "wiki.archlinux.org", "https://wiki.archlinux.org/", "docs", "none"),
        ("وثائق Debian", "debian.org", "https://www.debian.org/doc/", "docs", "none"),
        ("دليل Linux Mint", "linuxmint.com", "https://www.linuxmint.com/documentation.php", "docs", "none"),
    ]),
    ("security", "courses_sec_security", [
        ("TryHackMe", "tryhackme.com", "https://tryhackme.com/", "limited", "paid"),
        ("Cybrary", "cybrary.it", "https://www.cybrary.it/", "limited", "paid"),
        ("PortSwigger Web Security Academy", "portswigger.net", "https://portswigger.net/web-security", "full", "none"),
        ("Cisco Skills for All", "skillsforall.com", "https://www.skillsforall.com/", "full", "free"),
        ("OWASP Top 10", "owasp.org", "https://owasp.org/projects/top-ten", "docs", "none"),
    ]),
    ("db", "courses_sec_db", [
        ("SQLBolt", "sqlbolt.com", "https://sqlbolt.com/", "full", "none"),
        ("وثائق PostgreSQL", "postgresql.org", "https://www.postgresql.org/docs/", "docs", "none"),
        ("وثائق SQLite", "sqlite.org", "https://www.sqlite.org/docs.html", "docs", "none"),
        ("Kaggle Learn — SQL", "kaggle.com", "https://www.kaggle.com/learn", "full", "none"),
    ]),
    ("ai", "courses_sec_ai", [
        ("Kaggle Learn", "kaggle.com", "https://www.kaggle.com/learn", "full", "none"),
        ("DeepLearning.AI", "deeplearning.ai", "https://www.deeplearning.ai/courses", "audit", "paid"),
        ("Hugging Face Learn", "huggingface.co", "https://huggingface.co/learn", "full", "none"),
        ("fast.ai", "fast.ai", "https://www.fast.ai/", "full", "none"),
        ("Elements of AI", "elementsofai.com", "https://www.elementsofai.com/", "full", "free"),
    ]),
    ("web", "courses_sec_web", [
        ("MDN — مسار التعلّم", "developer.mozilla.org", "https://developer.mozilla.org/en-US/docs/Learn", "docs", "none"),
        ("web.dev Learn", "web.dev", "https://web.dev/learn", "full", "none"),
        ("دورات Android", "developer.android.com", "https://developer.android.com/courses", "full", "none"),
        ("React — التعلّم", "react.dev", "https://react.dev/learn", "docs", "none"),
    ]),
    ("marketing", "courses_sec_marketing", [
        ("Google Skillshop", "skillshop.withgoogle.com", "https://skillshop.withgoogle.com/", "full", "free"),
        ("HubSpot Academy", "academy.hubspot.com", "https://academy.hubspot.com/", "full", "free"),
        ("Figma — مكتبة الموارد", "figma.com", "https://www.figma.com/resource-library/", "docs", "none"),
    ]),
    ("freelance", "courses_sec_freelance", [
        ("OpenLearn", "open.edu", "https://www.open.edu/openlearn/", "full", "free"),
        ("Saylor Academy", "learn.saylor.org", "https://learn.saylor.org/", "full", "free"),
        ("edX", "edx.org", "https://www.edx.org/", "audit", "paid"),
    ]),
    ("design", "courses_sec_design", [
        ("Figma — تعلّم التصميم", "figma.com", "https://www.figma.com/resource-library/", "docs", "none"),
        ("Figma Community", "figma.com", "https://www.figma.com/community", "docs", "none"),
        ("The Futur", "thefutur.com", "https://www.thefutur.com/", "limited", "paid"),
        ("Nielsen Norman Group — مقالات", "nngroup.com", "https://www.nngroup.com/", "docs", "none"),
        ("Smashing Magazine", "smashingmagazine.com", "https://www.smashingmagazine.com/", "docs", "none"),
        ("Canva — مدونة التعلّم", "canva.com", "https://www.canva.com/learn/", "docs", "none"),
    ]),
    ("video", "courses_sec_video", [
        ("تدريب DaVinci Resolve", "blackmagicdesign.com", "https://www.blackmagicdesign.com/products/davinciresolve/training", "full", "none"),
        ("OBS Studio — أدلة", "obsproject.com", "https://obsproject.com/", "docs", "none"),
        ("Audacity — أدلة", "audacityteam.org", "https://www.audacityteam.org/", "docs", "none"),
    ]),
    ("arabic", "courses_sec_arabic", [
        ("إدراك", "edraak.org", "https://www.edraak.org/", "limited", "paid"),
        ("رواق", "rwaq.org", "https://www.rwaq.org/", "full", "none"),
        ("تعلّم العربية — الجزيرة", "learning.aljazeera.net", "https://learning.aljazeera.net/", "full", "none"),
    ]),
    ("languages", "courses_sec_languages", [
        ("BBC Learning English", "bbc.co.uk", "https://www.bbc.co.uk/learningenglish/", "full", "none"),
        ("DW — تعلّم الألمانية", "learngerman.dw.com", "https://learngerman.dw.com/", "full", "free"),
        ("Duolingo", "duolingo.com", "https://www.duolingo.com/", "limited", "none"),
    ]),
    ("translation", "courses_sec_translation", [
        ("Translators without Borders", "translatorswithoutborders.org", "https://translatorswithoutborders.org/", "docs", "none"),
        ("GALA — الجمعية الدولية للتوطين", "gala-global.org", "https://www.gala-global.org/", "docs", "none"),
        ("DeepL", "deepl.com", "https://www.deepl.com/translator", "docs", "none"),
        ("Linguee", "linguee.com", "https://www.linguee.com/", "docs", "none"),
        ("WordReference", "wordreference.com", "https://www.wordreference.com/", "docs", "none"),
        ("Glosbe", "glosbe.com", "https://glosbe.com/", "docs", "none"),
        ("UNTERM — الأمم المتحدة", "unterm.un.org", "https://unterm.un.org/", "docs", "none"),
        ("American Translators Association", "atanet.org", "https://www.atanet.org/", "docs", "check"),
        ("ProZ.com", "proz.com", "https://www.proz.com/", "limited", "check"),
    ]),
    ("a11y", "courses_sec_a11y", [
        ("NV Access — NVDA", "nvaccess.org", "https://www.nvaccess.org/download/", "full", "none"),
        ("WebAIM — مقالات", "webaim.org", "https://webaim.org/articles/", "docs", "none"),
        ("Deque University", "dequeuniversity.com", "https://dequeuniversity.com/", "limited", "paid"),
        ("وصولية Apple", "apple.com", "https://www.apple.com/accessibility/", "docs", "none"),
    ]),
    ("office", "courses_sec_office", [
        ("GCFGlobal", "learnfree.org", "https://www.learnfree.org/", "full", "none"),
        ("Microsoft Learn", "learn.microsoft.com", "https://learn.microsoft.com/", "full", "free"),
    ]),
    ("math", "courses_sec_math", [
        ("MIT OpenCourseWare", "ocw.mit.edu", "https://ocw.mit.edu/", "full", "none"),
        ("OpenStax", "openstax.org", "https://openstax.org/", "full", "none"),
        ("Khan Academy", "khanacademy.org", "https://www.khanacademy.org/", "full", "none"),
    ]),
]


def count_platforms():
    return sum(len(items) for _key, _heading, items in SECTIONS)


def page_body(ui, lang="ar"):
    parts = [
        "<h1>%s</h1>" % escape(ui.get("courses_h1", "")),
        '<p class="lead">%s</p>' % escape(ui.get("courses_lead", "")),
        '<div class="notice">%s</div>' % escape(ui.get("courses_check", "")),
    ]
    for _key, heading_key, items in SECTIONS:
        _heading = ui.get(heading_key) or HEADING_FALLBACK.get(heading_key, {}).get(
            "ar" if lang == "ar" else "en", "")
        parts.append("<h2>%s</h2>" % escape(_heading))
        parts.append('<ul class="course-list">')
        for name, domain, url, free_key, cert_key in items:
            parts.append(
                '  <li><a href="%s" rel="noopener" target="_blank">%s</a>'
                ' <span class="link-source">(<bdi>%s</bdi>)</span>'
                ' — %s، %s</li>'
                % (
                    escape(url),
                    escape(name),
                    escape(domain),
                    escape(ui.get(FREE.get(free_key, "free_full"), "")),
                    escape(ui.get(CERT.get(cert_key, "cert_check"), "")),
                )
            )
        parts.append("</ul>")
    parts.append('<p class="hint">%s</p>' % escape(ui.get("res_note", "")))
    return "\n".join(parts)


# إضافات متحقَّقة (فحص ٢٣ ديسمبر ٢٠٢٦): منصات مجانية في الأقسام الخفيفة.
_COURSE_ADDITIONS = {
    "marketing": [
        ('Semrush Academy', 'semrush.com', 'https://www.semrush.com/academy/', 'full', 'free'),
        ('Ahrefs Academy', 'ahrefs.com', 'https://ahrefs.com/academy', 'full', 'free'),
        ('Meta Blueprint', 'facebook.com', 'https://www.facebook.com/business/learn', 'full', 'check'),
        ('Moz — مدونة التعلّم', 'moz.com', 'https://moz.com/learn/seo', 'docs', 'none'),
    ],
    "freelance": [
        ('Saylor — ريادة الأعمال', 'learn.saylor.org', 'https://learn.saylor.org/course/index.php?categoryid=5', 'full', 'free'),
    ],
    "office": [
        ('مركز تعلّم Google Workspace', 'support.google.com', 'https://support.google.com/a/users', 'docs', 'none'),
        ('أدلة LibreOffice', 'documentation.libreoffice.org', 'https://documentation.libreoffice.org/en/english-documentation/', 'docs', 'none'),
    ],
    "video": [
        ('أدلة Shotcut', 'shotcut.org', 'https://www.shotcut.org/tutorials/', 'docs', 'none'),
        ('YouTube Creator Academy', 'creatoracademy.youtube.com', 'https://creatoracademy.youtube.com/', 'full', 'none'),
    ],
    "languages": [
        ('Language Transfer', 'languagetransfer.org', 'https://www.languagetransfer.org/', 'full', 'none'),
        ('Coffee Break Languages', 'coffeebreaklanguages.com', 'https://coffeebreaklanguages.com/', 'limited', 'none'),
    ],
    "arabic": [
        ('Madinah Arabic', 'madinaharabic.com', 'https://www.madinaharabic.com/', 'full', 'none'),
        ('معجم الدوحة التاريخي', 'dohadictionary.org', 'https://www.dohadictionary.org/', 'docs', 'none'),
    ],
}

SECTIONS = [
    (key, heading, items + _COURSE_ADDITIONS.get(key, []))
    for key, heading, items in SECTIONS
]


# قسم «الأدب والكتابة»: موارد ودورات مجانية، كل لينك متحقَّق (فحص ٢٣ ديسمبر ٢٠٢٦).
_LIT_SECTION = ("lit", "courses_sec_lit", [
    ('Yale Open Courses — الأدب', 'oyc.yale.edu', 'https://oyc.yale.edu/', 'full', 'none'),
    ('MIT OpenCourseWare — الأدب', 'ocw.mit.edu', 'https://ocw.mit.edu/search/?t=Literature', 'full', 'none'),
    ('Poetry Foundation — التعلّم', 'poetryfoundation.org', 'https://www.poetryfoundation.org/learn', 'docs', 'none'),
    ('Reedsy Learning', 'reedsy.com', 'https://reedsy.com/learning', 'full', 'none'),
    ('BBC Writers Room', 'bbc.co.uk', 'https://www.bbc.co.uk/writersroom', 'docs', 'none'),
    ('Purdue OWL — الكتابة', 'owl.purdue.edu', 'https://owl.purdue.edu/', 'docs', 'none'),
    ('LibriVox — كتب صوتية', 'librivox.org', 'https://librivox.org/', 'full', 'none'),
    ('edX — الأدب', 'edx.org', 'https://www.edx.org/learn/literature', 'audit', 'paid'),
    ('مؤسسة هنداوي — كتب مجانية', 'hindawi.org', 'https://www.hindawi.org/', 'full', 'none'),
    ('شبكة الألوكة — اللغة والأدب', 'alukah.net', 'https://www.alukah.net/literature_language/', 'docs', 'none'),
    ('NaNoWriMo — موارد الكتابة', 'nanowrimo.org', 'https://nanowrimo.org/', 'docs', 'none'),
])

SECTIONS = SECTIONS + [_LIT_SECTION]

HEADING_FALLBACK = {
    "courses_sec_lit": {
        "ar": "الأدب والكتابة",
        "en": "Literature and writing",
    },
}
