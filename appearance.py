# -*- coding: utf-8 -*-
"""صفحة «الشكل والمظهر»: لوحات ألوان وخطوط وحركة، تُحفظ في المتصفح وتُطبّق على كل الصفحات."""

from html import escape

COLOR_FIELDS = [
    ("bg", "الخلفية", "ap-bg"),
    ("fg", "النص", "ap-fg"),
    ("muted", "النص الثانوي", "ap-muted"),
    ("link", "الروابط", "ap-link"),
    ("surface", "خلفية البطاقات", "ap-surface"),
    ("rule", "الحدود", "ap-rule"),
    ("focus", "التركيز", "ap-focus"),
    ("headerBg", "خلفية الترويسة", "ap-header-bg"),
    ("headerFg", "نص الترويسة", "ap-header-fg"),
]

PALETTES = [
    ("light", "فاتح"), ("dark", "داكن"), ("contrast", "تباين عالي"), ("warm", "دافئ"),
    ("cool", "بارد"), ("eye", "مريح للعين"), ("night", "ليل هادئ"), ("sepia", "سيبيا"),
    ("green", "أخضر"), ("violet", "بنفسجي"), ("sand", "رملي"), ("ocean", "محيطي"),
    ("rose", "وردي"), ("mono", "رمادي هادئ"),
]

FONTS = [("system", "خط النظام"), ("naskh", "نسخ (Traditional Arabic)"), ("amiri", "أميري"),
         ("cairo", "القاهرة"), ("mono", "ثابت العرض")]

ANIMATIONS = [("none", "بدون حركة"), ("fade", "تلاشي"), ("slide", "انزلاق"),
              ("zoom", "تكبير"), ("blur", "وضوح تدريجي"), ("bounce", "ارتداد")]


def page_body(ui, lang):
    parts = [
        "<h1>%s</h1>" % escape(ui.get("ap_h1", "الشكل والمظهر")),
        '<p class="lead">%s</p>' % escape(ui.get("ap_lead", "")),
        '<p class="notice" role="status" id="ap-status" aria-live="polite"></p>',
        '<form class="site-form" id="ap-form" novalidate>',

        '<fieldset><legend>%s</legend>' % escape(ui.get("ap_mode_legend", "الوضع الافتراضي")),
        '  <p><label for="ap-mode">%s</label><select id="ap-mode" name="mode">'
        '<option value="auto">%s</option><option value="light">%s</option><option value="dark">%s</option>'
        '<option value="custom">%s</option></select></p>'
        % (escape(ui.get("ap_mode_label", "طريقة اختيار الألوان")), escape(ui.get("ap_mode_auto", "حسب إعداد الجهاز")),
           escape(ui.get("ap_mode_light", "فاتح دائمًا")), escape(ui.get("ap_mode_dark", "داكن دائمًا")),
           escape(ui.get("ap_mode_custom", "ألوان أختارها أنا"))),
        '  <p class="hint">%s</p>' % escape(ui.get("ap_mode_hint", "")),
        "</fieldset>",

        '<fieldset><legend>%s</legend>' % escape(ui.get("ap_palettes", "لوحات جاهزة")),
        '  <div class="ap-palettes">',
    ]
    for key, label in PALETTES:
        parts.append('    <button type="button" class="ap-palette" data-palette="%s">%s</button>' % (key, escape(label)))
    parts += [
        "  </div>",
        '  <p><button type="button" id="ap-reset">%s</button></p>' % escape(ui.get("ap_reset", "إعادة ضبط")),
        "</fieldset>",

        '<fieldset><legend>%s</legend>' % escape(ui.get("ap_colors", "ألوان مخصّصة")),
    ]
    for key, label, dom_id in COLOR_FIELDS:
        parts.append('  <p><label for="%s">%s</label> <input id="%s" type="color" name="%s" value="%s"></p>'
                     % (dom_id, escape(label), dom_id, key, {"bg": "#ffffff", "fg": "#12213a", "muted": "#38465c",
                        "link": "#0b4f9e", "surface": "#eef2f7", "rule": "#b9c6d8", "focus": "#12213a",
                        "headerBg": "#0b2f5e", "headerFg": "#ffffff"}[key]))
    parts += [
        '  <p class="hint" id="ap-contrast" role="status" aria-live="polite">%s</p>' % escape(ui.get("ap_contrast_hint", "")),
        "</fieldset>",

        '<fieldset><legend>%s</legend>' % escape(ui.get("ap_typography", "الخطوط والنص")),
        '  <p><label for="ap-font">%s</label><select id="ap-font" name="font">%s</select></p>'
        % (escape(ui.get("ap_font", "الخط")), "".join('<option value="%s">%s</option>' % (k, escape(v)) for k, v in FONTS)),
        '  <p><label for="ap-size">%s</label><input id="ap-size" type="range" min="12" max="32" step="1" value="16"></p>'
        % escape(ui.get("ap_size", "حجم الخط (١٢–٣٢)")),
        '  <p><label for="ap-weight">%s</label><select id="ap-weight" name="weight">%s</select></p>'
        % (escape(ui.get("ap_weight", "وزن الخط")),
           "".join('<option value="%s">%s</option>' % (v, v) for v in ("300", "400", "500", "600", "700"))),
        '  <p><label for="ap-line">%s</label><input id="ap-line" type="range" min="1.2" max="2.4" step="0.1" value="1.7"></p>'
        % escape(ui.get("ap_line", "تباعد الأسطر")),
        '  <p><label for="ap-letters">%s</label><input id="ap-letters" type="range" min="0" max="3" step="0.25" value="0"></p>'
        % escape(ui.get("ap_letters", "تباعد الحروف")),
        '  <p><label for="ap-width">%s</label><input id="ap-width" type="range" min="640" max="1200" step="20" value="880"></p>'
        % escape(ui.get("ap_width", "عرض المحتوى")),
        "</fieldset>",

        '<fieldset><legend>%s</legend>' % escape(ui.get("ap_motion", "الحركة")),
        '  <p><label for="ap-anim">%s</label><select id="ap-anim" name="anim">%s</select></p>'
        % (escape(ui.get("ap_anim", "نوع الحركة")), "".join('<option value="%s">%s</option>' % (k, escape(v)) for k, v in ANIMATIONS)),
        '  <p><label for="ap-speed">%s</label><input id="ap-speed" type="range" min="120" max="900" step="20" value="300"></p>'
        % escape(ui.get("ap_speed", "سرعة الحركة (مللي ثانية)")),
        '  <p><label><input id="ap-reduce" type="checkbox" name="reduceMotion"> %s</label></p>' % escape(ui.get("ap_reduce", "أوقف كل الحركة")),
        "</fieldset>",

        '<fieldset><legend>%s</legend>' % escape(ui.get("ap_save", "الحفظ والتصدير")),
        '  <p><button type="submit">%s</button></p>' % escape(ui.get("ap_apply", "تطبيق وحفظ")),
        '  <p><button type="button" id="ap-export">%s</button> <label for="ap-import" class="ap-file-label">%s</label>'
        ' <input id="ap-import" type="file" accept="application/json,.json"></p>'
        % (escape(ui.get("ap_export", "صدّر الإعدادات (JSON)")), escape(ui.get("ap_import", "استورد إعدادات"))),
        "</fieldset>",
        "</form>",
        '<script src="/assets/appearance.js" defer></script>',
        '<script src="/assets/appearance-panel.js" defer></script>',
    ]
    return "\n".join(parts)
