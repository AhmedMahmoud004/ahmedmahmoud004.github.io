# -*- coding: utf-8 -*-
"""صفحة «كتابة المقالات والقصص والمسرح»: أنواع الكتابة، تقنيات السرد، المسرح، قوالب، ومساعد كتابة."""

import re
from html import escape

import ai_chat
import docbuild

TYPES = [
    ("article", "مقال", "رأي أو تحليل بفكرة واحدة واضحة، مقدمة وعرض وخاتمة، طوله من ٦٠٠ إلى ١٥٠٠ كلمة."),
    ("news", "خبر", "إجابة الأسئلة الستة: من، ماذا، متى، أين، لماذا، كيف، بأسلوب مباشر يبدأ بالأهم."),
    ("investigation", "تحقيق", "تجميع وقائع من مصادر متعددة مع مقارنتها وإظهار ما تأكد وما بقي موضع سؤال."),
    ("flash", "قصة قصيرة جدًا (ومضة)", "من ٥٠ إلى ٣٠٠ كلمة، لحظة واحدة وضربة نهاية."),
    ("short_short", "أقصوصة", "من ٣٠٠ إلى ١٠٠٠ كلمة، حدث واحد وشخصية واحدة وتكثيف."),
    ("short_story", "قصة قصيرة", "من ١٠٠٠ إلى ٧٥٠٠ كلمة، حبكة وشخصيات وتطور ونهاية."),
    ("novel", "رواية", "عمل طويل متعدد الفصول والشخصيات، حبكة رئيسية وخطوط ثانوية."),
    ("play", "مسرحية", "نص للحوار والحركة على خشبة المسرح، صراع ظاهر وبنية مشاهد."),
]

TECHNIQUES = [
    ("ضمير المتكلم", "السارد مشارك في الحدث، يقرّب القارئ ويحدّ معرفته بما يعرفه السارد فقط."),
    ("ضمير الغائب", "السارد خارج الحدث، يمنح اتساعًا ورؤية أوسع."),
    ("أنماط الرؤية", "مع الشخصية، من خلفها، أو من خارجها: يحدد ما يعرفه القارئ ومتى."),
    ("المونولوج الداخلي", "حديث الشخصية لنفسها يكشف ما لا تقوله."),
    ("تيار الوعي", "تدفق الأفكار والذكريات بلا ترتيب منطقي صارم."),
    ("الاسترجاع والاستباق", "القفز إلى الماضي أو المستقبل لتفسير الحاضر أو تشويقه."),
    ("الوصف", "بناء المكان والحواس بما يخدم الجو ولا يوقف الحركة."),
    ("الحوار", "يكشف الشخصية والصراع، ويُفضَّل أن يبدو مسموعًا لا مكتوبًا."),
    ("الإيقاع", "توزيع المشاهد الطويلة والقصيرة للتحكم في سرعة القراءة."),
    ("البناء الدرامي", "تدرّج من التوازن إلى التعقيد ثم الذروة ثم الحل."),
    ("الشخصيات", "مسطحة تُبنى بسمة واحدة، ومدورة تتغير أمام القارئ."),
    ("الزمان والمكان", "اختيار اللحظة والبقعة اللتين تجعلان الحدث ممكنًا ومؤثرًا."),
]

THEATRE = [
    ("البنية", "فصول ومناظر، ولكل منظر وحدة مكان وزمن."),
    ("الحوار المسرحي", "منطوق ومقروء بصوت، ويحمل المعلومة والصراع معًا."),
    ("الصراع", "تصادم إرادتين على هدف واحد، وهو محرك العرض."),
    ("الحبكة", "سلسلة أسباب ونتائج لا مصادفات."),
    ("الإرشادات المسرحية", "ما يراه الممثل والمخرج: الحركة والإضاءة والمكان."),
    ("المسرح العربي", "مارون النقاش في الترجمة والاقتباس، توفيق الحكيم في المسرح الذهني، سعد الله ونوس في المسرح السياسي."),
]

TEMPLATES = [
    ("هيكل مقال", "مقدمة: الفكرة في ثلاثة أسطر. عرض: ثلاث حجج بدليل لكل واحدة. خاتمة: خلاصة ودعوة."),
    ("هيكل قصة قصيرة", "حالة أولى، حادث يقلبها، محاولة، ذروة، أثر باقٍ."),
    ("مخطط رواية", "فكرة في سطر، شخصيات رئيسية بأهدافها، خط حبكة رئيسي وثلاثة ثانوية، تقسيم فصول بالهدف."),
    ("مشهد مسرحي", "المكان والزمان، الشخصيات، الهدف في المشهد، حوار متصاعد، إرشادات الحركة، نقطة تحول."),
]

REFERENCES = [
    ("ألف ليلة وليلة", "https://ar.wikisource.org/wiki/ألف_ليلة_وليلة"),
    ("مقامات الحريري", "https://ar.wikisource.org/wiki/مقامات_الحريري"),
    ("دلائل الإعجاز — عبد القاهر الجرجاني", "https://ar.wikisource.org/wiki/دلائل_الإعجاز"),
    ("أسرار البلاغة — عبد القاهر الجرجاني", "https://ar.wikisource.org/wiki/أسرار_البلاغة"),
    ("البيان والتبيين — الجاحظ", "https://ar.wikisource.org/wiki/البيان_والتبيين"),
    ("الكامل في اللغة والأدب — المبرد", "https://ar.wikisource.org/wiki/الكامل_في_اللغة_والأدب"),
]

SYSTEM = (
    "أنت مساعد كتابة عربي. تلتزم بالنوع المطلوب وبنيته، وتكتب بلغة سليمة. "
    "لا تنسب اقتباسًا إلى كتاب أو كاتب غير موجود، ولا تخترع أسماء مصادر."
)

PROMPT = (
    "النوع: %s\nالفكرة: %s\nالطول المطلوب: %s\nالأسلوب: %s\n\n"
    "أعطني ثلاثة أقسام بهذا الترتيب وبلا مقدمات:\n"
    "=== المخطط ===\n(نقاط البناء)\n=== المطلع ===\n(فقرة افتتاحية)\n=== مشهد ===\n(مشهد أو مقطع نموذجي)"
)

LENGTHS = [("short", "قصير"), ("medium", "متوسط"), ("long", "طويل")]
STYLES = [("plain", "واضح مباشر"), ("literary", "أدبي"), ("journalistic", "صحفي"), ("dramatic", "درامي")]


TYPE_TITLES = {key: title for key, title, _desc in TYPES}


def generate(kind, idea, length, style):
    label = TYPE_TITLES.get(kind, kind)
    answer = ai_chat.ask(PROMPT % (label, idea, dict(LENGTHS).get(length, length), dict(STYLES).get(style, style)),
                         max_tokens=1800, system=SYSTEM)
    raw = answer.get("text", "")
    raw = re.sub(r"&\s*(?:amp\s*;\s*)?quot\s*;", '"', raw)
    raw = re.sub(r"&\s*amp\s*;", "&", raw)
    parts = {"plan": "", "opening": "", "scene": ""}
    for key, marker in (("plan", "=== المخطط ==="), ("opening", "=== المطلع ==="), ("scene", "=== مشهد ===")):
        if marker in raw:
            after = raw.split(marker, 1)[1]
            for other in ("=== المخطط ===", "=== المطلع ===", "=== مشهد ==="):
                if other in after:
                    after = after.split(other, 1)[0]
            parts[key] = after.strip()
    if not any(parts.values()):
        parts["plan"] = raw.strip()
    return {"parts": parts, "provider": answer.get("provider", ""), "kind": label,
            "text": "\n\n".join(x for x in (parts["plan"], parts["opening"], parts["scene"]) if x)}


def page_body(ui, lang, form=None, result=None, error=""):
    _studio = (
        '<p class="contact-link-row"><a class="contact-link" href="/%s/writings">'
        "كتابات منشورة</a></p>" % lang
        if lang == "ar" else
        '<p class="contact-link-row"><a class="contact-link" href="/%s/writings">'
        "Published writings</a></p>" % lang
    )
    _refs = (
        '<p class="contact-link-row"><a class="contact-link" href="/%s/references">'
        "المراجع والمصادر</a></p>" % lang
        if lang == "ar" else
        '<p class="contact-link-row"><a class="contact-link" href="/%s/references">'
        "References and sources</a></p>" % lang
    )
    form = form or {}
    parts = [
        "<h1>%s</h1>" % escape(ui.get("wr_h1", "")),
        '<p class="lead">%s</p>' % escape(ui.get("wr_lead", "")),
        _studio,
        _refs,

        '<section><h2>%s</h2><ul class="link-list">' % escape(ui.get("wr_types", "")),
    ]
    for _key, title, desc in TYPES:
        parts.append("<li><strong>%s</strong>: %s</li>" % (escape(title), escape(desc)))
    parts.append("</ul></section>")

    parts.append('<section><h2>%s</h2><ul class="link-list">' % escape(ui.get("wr_techniques", "")))
    for title, desc in TECHNIQUES:
        parts.append("<li><strong>%s</strong>: %s</li>" % (escape(title), escape(desc)))
    parts.append("</ul></section>")

    parts.append('<section><h2>%s</h2><ul class="link-list">' % escape(ui.get("wr_theatre", "")))
    for title, desc in THEATRE:
        parts.append("<li><strong>%s</strong>: %s</li>" % (escape(title), escape(desc)))
    parts.append("</ul></section>")

    parts.append('<section><h2>%s</h2><ul class="link-list">' % escape(ui.get("wr_templates", "")))
    for title, desc in TEMPLATES:
        parts.append("<li><strong>%s</strong>: %s</li>" % (escape(title), escape(desc)))
    parts.append("</ul></section>")

    parts.append('<section><h2>%s</h2><ul class="link-list">' % escape(ui.get("wr_references", "")))
    for title, url in REFERENCES:
        parts.append('<li><a href="%s" rel="noopener">%s</a></li>' % (escape(url), escape(title)))
    parts.append("</ul></section>")

    parts += [
        '<section><h2>%s</h2>' % escape(ui.get("wr_assistant", "")),
        '<form class="site-form" method="post" action="/%s/writing#wr-result">' % escape(lang),
        '  <fieldset><legend>%s</legend>' % escape(ui.get("wr_assistant", "")),
        '    <p><label for="wr-kind">%s</label><select id="wr-kind" name="kind">%s</select></p>'
        % (escape(ui.get("wr_kind", "")),
           "".join('<option value="%s">%s</option>' % (k, escape(t)) for k, t, _d in TYPES)),
        '    <p><label for="wr-idea">%s</label><textarea id="wr-idea" name="idea" rows="3" maxlength="800">%s</textarea></p>'
        % (escape(ui.get("wr_idea", "")), escape(form.get("idea", ""))),
        '    <p><label for="wr-length">%s</label><select id="wr-length" name="length">%s</select></p>'
        % (escape(ui.get("wr_length", "")),
           "".join('<option value="%s">%s</option>' % (k, escape(t)) for k, t in LENGTHS)),
        '    <p><label for="wr-style">%s</label><select id="wr-style" name="style">%s</select></p>'
        % (escape(ui.get("wr_style", "")),
           "".join('<option value="%s">%s</option>' % (k, escape(t)) for k, t in STYLES)),
        "  </fieldset>",
        '  <p><button type="submit">%s</button></p>' % escape(ui.get("wr_go", "")),
        "</form>",
        '<p id="wr-status" role="status" aria-live="polite" class="notice">%s</p>' % escape(error),
        '<div id="wr-result" role="region" aria-live="polite" tabindex="-1">',
    ]
    if result:
        parts.append("<h3>%s — %s</h3>" % (escape(result.get("kind", "")), escape(ui.get("wr_result", ""))))
        for key, label in (("plan", ui.get("wr_plan", "")), ("opening", ui.get("wr_opening", "")), ("scene", ui.get("wr_scene", ""))):
            if result["parts"].get(key):
                parts.append("<h4>%s</h4>" % escape(label))
                for line in result["parts"][key].split("\n\n"):
                    parts.append('<p dir="auto">%s</p>' % escape(line.strip()))
        if result.get("token"):
            parts.append('<ul class="tool-actions" role="group" aria-label="%s">' % escape(ui.get("wr_downloads", "")))
            for ext, label in (("docx", ui.get("wr_dl_docx", "")), ("txt", ui.get("wr_dl_txt", ""))):
                parts.append('  <li><a href="/%s/writing/download/%s.%s" rel="noopener">%s</a></li>'
                             % (escape(lang), escape(result["token"]), ext, escape(label)))
            parts.append("</ul>")
    parts.append("</div></section>")
    return "\n".join(parts)
