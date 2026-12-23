# -*- coding: utf-8 -*-
"""استوديو الكتابة: أنواع أدبية، ومناهج نظرية، ومستويات لغوية، مع مصدر لكل نص نظري.

المرحلة الأولى: الهيكل والاختيارات. الصفحة تُبنى بلا جداول، وكل اختيار في مجموعته
بعنوان ووصف، حتى يقرأه قارئ الشاشة عنصرًا عنصرًا.
"""
from html import escape

GENRES = [
    ("novel", "رواية", "Novel",
     "عمل سردي طويل، تتشعّب فيه الشخصيات والأحداث، ويعتمد على البناء على مراحل.",
     "عناصره: الشخصية، الحدث، الزمن، المكان، وجهة النظر، الحبكة، الفكرة."),
    ("short_story", "قصة قصيرة", "Short story",
     "سرد مركّز حول لحظة أو حدث واحد، يبدأ قريبًا من الذروة وينتهي بوقع واحد.",
     "عناصره: لحظة واحدة، شخصية محورية، Economy في الوصف، نهاية مفتوحة أو صادمة."),
    ("flash", "قصة قصيرة جدًا", "Flash fiction",
     "نص لا يتجاوز صفحات قليلة، يعتمد على الإيحاء وما يُترك خارج النص.",
     "عناصره: التكثيف، الجملة الواحدة الحاملة، الفراغ الدلالي المقصود."),
    ("novelette", "أقصوصة مطوّلة / نوفيلا", "Novella",
     "بين القصة القصيرة والرواية، تسمح بتطوير شخصية أو فكرة واحدة بعمق.",
     "عناصره: محور واحد، شخصيتان أو ثلاث، تطوير داخلي أكثر من الحدث الخارجي."),
    ("bio", "سيرة ذاتية", "Autobiography",
     "حكاية الكاتب لحياته، بضمير المتكلم، مع مسافة تأملية بين التجربة والكتابة.",
     "عناصره: الصدق المرجعي، تسلسل زمني واعٍ، صوت شخصي، اختيار ما يُروى وما يُطوى."),
    ("memoir", "مذكرات", "Memoir",
     "شريحة من الحياة حول موضوع أو فترة، لا الحياة كلها.",
     "عناصره: موضوع جامع، ذاكرة انتقائية، شهادة على زمن، علاقة القارئ بالكاتب."),
    ("travel", "أدب رحلات", "Travel writing",
     "سرد الانتقال بين الأمكنة، حيث المكان شخصية والرحلة بنية.",
     "عناصره: المكان، الحركة، المفارقة الثقافية، عين الملاحظة، الحكاية الجانبية."),
    ("letters", "رسائل", "Epistolary writing",
     "بناء على مخاطبة مباشرة لمتلقٍّ محدّد، أو بناء عمل كامل من رسائل.",
     "عناصره: المرسل والمرسل إليه، الصوت الخاص، الوقت المتفاوت بين الرسائل."),
    ("diary", "يوميات", "Diary",
     "تدوين متتابع بتأريخ، يعتمد على الآنية واليومي.",
     "عناصره: التاريخ، الآنية، التفاصيل الصغيرة، التحول التدريجي في الصوت."),
    ("folktale", "حكاية شعبية", "Folktale",
     "حكاية متوارثة شفاهة، لها صيغ متعددة وبُنى متكررة.",
     "عناصره: الافتتاح التقليدي، الشخصيات النمطية، العدد الرمزي، العبرة أو الخاتمة."),
    ("myth", "أسطورة", "Myth",
     "حكاية تفسّر الأصل أو المقدّس، وتتحرك في زمن أولي.",
     "عناصره: البطل الأسطوري، التفسير الكوني، الطقس، اللغة الرمزية."),
    ("epic", "ملحمة", "Epic",
     "عمل طويل في بطولة جماعية أو قومية، بمقاطع ونظام وزني أو إيقاعي.",
     "عناصره: البطل، الرحلة، التدخل الإلهي أو الخارق، الافتتاح بالاستهلال."),
    ("play", "مسرح", "Theatre play",
     "نص للحوار والتمثيل، يُبنى على الفعل الدرامي لا على الوصف.",
     "عناصره: الحوار، الصراع، الفصول والمشاهد، الإرشادات المسرحية، الفعل الصاعد."),
    ("screenplay", "سيناريو", "Screenplay",
     "نص سينمائي مبني على المشهد والصورة والحركة، بمعايير صناعة الفيلم.",
     "عناصره: المشهد، الوصف البصري، الحوار المقتصد، البنية في ثلاثة فصول."),
    ("interactive", "نص تفاعلي", "Interactive narrative",
     "نص يتغيّر حسب اختيار القارئ، فتصير القراءة مسارًا.",
     "عناصره: العقد، الاختيارات، الحالات، النهايات المتعددة."),
    ("essay", "مقال أدبي", "Literary essay",
     "نص فكري شخصي، يزاوج بين الرأي والأسلوب والأدلة.",
     "عناصره: الطرح، الحجة، الشاهد، الصوت، الخاتمة التي تفتح لا تُغلق."),
    ("critique", "نقد أدبي", "Literary criticism",
     "قراءة منهجية لنص أدبي، تشرح كيف يعمل لا ماذا يقول فقط.",
     "عناصره: المنهج المعلن، الشاهد النصي، التحليل، الحكم المبرَّر."),
    ("prose_poem", "قصيدة نثر", "Prose poem",
     "نص يجمع إيقاع الشعر ونثر الجملة، بلا وزن خليلي ملزم.",
     "عناصره: الصورة، الإيقاع الداخلي، التكثيف، القفلة."),
]

THEORIES = [
    ("structuralism", "البنيوية", "Structuralism",
     "تقرأ النص كنظام علاقات بين عناصر، لا كمجموع معانٍ. تسأل: كيف يعمل النص؟",
     "فرديناند دو سوسور، «دروس في اللسانيات العامة» (1916). رولان بارت، «الدرجة الصفر للكتابة» (1953)."),
    ("formalism", "الشكلانية الروسية", "Russian formalism",
     "تفصل الشكل عن المادة، وتدرس ما يجعل النص أدبيًا: التغريب، البناء، الأسلوب.",
     "فيكتور شكولوفسكي، «الفن كأسلوب» (1917). بوريس إيخنباوم، «نظرية المنهج الشكلي» (1925)."),
    ("semiotics", "السيميائية", "Semiotics",
     "تتعامل مع النص كعلامات: دالّ ومدلول، ودلالة صريحة وأخرى مؤجلة.",
     "تشارلز ساندرز بيرس، كتاباته عن العلامة. أومبرتو إيكو، «نظرية التأويل» (1990)."),
    ("pragmatics", "التداولية", "Pragmatics",
     "تدرس ما يفعله الكلام لا ما يقوله فقط: القصد، الافتراض المسبق، أفعال الكلام.",
     "جون أوستن، «كيف نفعل الأشياء بالكلمات» (1962). جون سيرل، «أفعال الكلام» (1969)."),
    ("narratology_fr", "السرديات الفرنسية", "French narratology",
     "تحليل بنية الحكي: الزمن، الصيغة، الصوت، المستوى السردي.",
     "جيرار جينيت، «خطاب الحكاية» (1972). تزفيتان تودوروف، «الشعرية» (1968)."),
    ("narratology_anglo", "السرديات الأنجلوأمريكية", "Anglo-American narratology",
     "تدرس الراوي والمسافة والبلاغة السردية وعلاقة القارئ بالنص.",
     "واين بوث، «بلاغة الرواية» (1961). جيرالد برنس، «قاموس السرديات» (1987)."),
    ("deconstruction", "التفكيك", "Deconstruction",
     "تكشف ما يخفيه النص من تناقضات وثنائيات، وتفكّك مركزية المعنى الواحد.",
     "جاك دريدا، «في الكتابة والاختلاف» (1967)."),
    ("postmodern", "ما بعد الحداثة", "Postmodernism",
     "تشكّك في السرديات الكبرى، وتلعب بالتناص والتهجين والسخرية.",
     "جان فرانسوا ليوتار، «الوضع ما بعد الحداثي» (1979). ليندا هاتشون، «شعرية ما بعد الحداثة» (1988)."),
    ("cultural", "النقد الثقافي", "Cultural criticism",
     "تقرأ النص داخل علاقات السلطة والتمثيل والهوية والخطاب.",
     "ريموند ويليامز، «الثقافة والمجتمع» (1958). ستيوارت هول، أعماله في التمثيل والخطاب."),
    ("postcolonial", "ما بعد الاستعماري", "Postcolonial criticism",
     "تفحص تمثيل المستعمَر، والهوية، واللغة، والمقاومة في النص.",
     "إدوارد سعيد، «الاستشراق» (1978). غاياتري سبيفاك، «هل يستطيع التابع أن يتكلم؟» (1988)."),
    ("feminist", "النقد النسوي", "Feminist criticism",
     "تسأل عن موقع المرأة في النص واللغة والتمثيل، وعن الكتابة الأنثوية.",
     "سيمون دي بوفوار، «الجنس الآخر» (1949). إلين شوولتر، «مكتبتنا الخاصة» (1977)."),
    ("ecocriticism", "النقد الإيكولوجي", "Ecocriticism",
     "تدرس علاقة النص بالبيئة والمكان واللامركزيّة البشرية.",
     "تشيريل جلوتفيلتي وهارولد فروم، «النقد الإيكولوجي» (1996). لورانس بيويل، «الإيكولوجية البيئية» (1999)."),
    ("arabic_modern", "المناهج العربية الحديثة", "Modern Arabic criticism",
     "مناهج عربية حديثة في النقد الأدبي: منهجي، تاريخي، تطبيقي.",
     "طه حسين، «في الأدب الجاهلي» (1927). محمد مندور، «النقد المنهجي عند العرب» (1955). شكري عياد، «موسوعة النقد الأدبي»."),
    ("arabic_classical", "نظريات السرد العربي القديم", "Classical Arabic narrative theory",
     "بلاغة عربية قديمة في بناء الحكاية والوصف والمقابلة والتشبيه.",
     "قدامة بن جعفر، «نقد النثر». ابن طباطبا، «عيار الشعر». عبد الفتاح كيليطو، «العين والإبرة» (1992). سعيد يقطين، أعماله في السرد العربي."),
]

LEVELS = [
    ("grammar", "المستوى النحوي", "Grammar",
     "بناء الجملة: مواقع الإعراب، ترتيب العناصر، التقديم والتأخير، الحذف.",
     "ما يُراعى: طول الجملة، تسلسل الأفعال، اتساق الزمن، سلامة الإحالة."),
    ("morphology", "المستوى الصرفي", "Morphology",
     "بنية الكلمة: الأوزان، الاشتقاق، الجمع، الصيغ الفعلية والاسمية.",
     "ما يُراعى: اختيار الوزن المناسب للمعنى، تجنّب التكرار الصرفي الثقيل، انسجام الصيغ."),
    ("semantics", "المستوى الدلالي", "Semantics",
     "المعنى: الترادف، التضاد، الحقول الدلالية، الانزياح عن المعنى الحرفي.",
     "ما يُراعى: دقة الكلمة، الاتساق الدلالي، الفروق الدقيقة بين المترادفات."),
    ("rhetoric", "المستوى البلاغي", "Rhetoric",
     "الصورة والتشبيه والاستعارة والكناية والطباق والجناس.",
     "ما يُراعى: ألا تطغى الصورة على المعنى، وأن يكون التكرار البلاغي مقصودًا."),
    ("discourse", "المستوى التداولي", "Discourse",
     "مقام الكلام: القارئ المفترض، القصد، الحجاج، ترابط النص.",
     "ما يُراعى: وضوح القصد، مناسبة الأسلوب للمقام، اتساق المرجعيات، خاتمة تُنجز ما وعدت به."),
]

import studio_extra as _extra

GENRES = GENRES + _extra.genres()
THEORIES = THEORIES + _extra.theories()
LEVELS = [
    (key, ar, en, desc, extra + (" " + _extra.LEVELS_DEEPEN[key] if key in _extra.LEVELS_DEEPEN else ""))
    for (key, ar, en, desc, extra) in (LEVELS + _extra.levels())
]

_EN = _extra.english_texts()


def _text_for(key, lang, label, desc, extra):
    """نص البند باللغة المطلوبة: العربية مؤلَّفة، والإنجليزية مؤلَّفة، وغيرها من ملف الترجمة."""
    if lang != "ar":
        try:
            import studio_i18n

            item = studio_i18n.text(lang, key)
        except Exception:  # noqa: BLE001
            item = None
        if item:
            return item.get("label", label), item.get("desc", desc), item.get("extra", extra)
        eng = _EN.get(key)
        if eng:
            return eng["label"], eng["desc"], eng["extra"]
    return label, desc, extra


T = {
    "ar": {
        "h1": "استوديو الكتابة",
        "lead": "اختر النوع الأدبي، والمنهج النظري، والمستوى اللغوي، واكتب فكرتك، ونعرض لك خطة كتابة مبنية على اختيارك، مع مصدر كل منهج.",
        "genre": "النوع الأدبي",
        "theory": "المنهج النظري",
        "level": "المستوى اللغوي",
        "idea": "فكرة النص",
        "idea_hint": "سطر أو سطران: عن إيه النص، ومين بطله، وإيه اللي عايز القارئ يخرج بيه.",
        "submit": "اعرض خطة الكتابة",
        "required": "اختر نوعًا واحدًا، ومنهجًا واحدًا، ومستوى واحدًا.",
        "plan_h": "خطة الكتابة",
        "plan_genre": "النوع",
        "plan_theory": "المنهج",
        "plan_level": "المستوى",
        "plan_source": "المصدر",
        "plan_idea": "فكرتك",
        "plan_steps": "خطوات عملية",
        "back": "تعديل الاختيارات",
        "note": "الخطة تُبنى من اختياراتك مباشرة، بلا خدمة خارجية. النصوص النظرية مذكورة بمصادرها.",
    },
    "en": {
        "h1": "Writing studio",
        "lead": "Choose a genre, a theoretical approach and a language level, write your idea, and get a writing plan built from your choices, with the source of each approach.",
        "genre": "Genre",
        "theory": "Theoretical approach",
        "level": "Language level",
        "idea": "Your idea",
        "idea_hint": "One or two lines: what the text is about, who carries it, and what the reader should leave with.",
        "submit": "Show the writing plan",
        "required": "Choose one genre, one approach and one level.",
        "plan_h": "Writing plan",
        "plan_genre": "Genre",
        "plan_theory": "Approach",
        "plan_level": "Level",
        "plan_source": "Source",
        "plan_idea": "Your idea",
        "plan_steps": "Practical steps",
        "back": "Change the choices",
        "note": "The plan is built from your choices directly, with no external service. Theory is cited with its source.",
    },
}


def _group(name, legend, items, lang, checked=None, hint_key=None, text=None):
    """مجموعة اختيار من نوع radio، بلا جداول."""
    rows = []
    for key, ar, en, desc, extra in items:
        label, desc, extra = _text_for(key, lang, ar if lang == "ar" else en, desc, extra)
        value = "%s — %s" % (label, desc)
        if extra:
            value += " " + extra
        rows.append(
            '  <p class="choice"><label for="%s-%s">'
            '<input type="radio" id="%s-%s" name="%s" value="%s"%s> '
            '<span class="choice-name">%s</span>'
            '<span class="choice-desc">%s</span>%s</label></p>'
            % (
                name, key, name, key, name, escape(key),
                " checked" if checked == key else "",
                escape(label), escape(desc),
                (' <span class="choice-extra">%s</span>' % escape(extra)) if extra else "",
            )
        )
    return (
        '<fieldset class="studio-group"><legend>%s</legend>%s%s</fieldset>'
        % (escape(legend), text or "", "\n".join(rows))
    )


def form(lang="ar", error=""):
    text = T.get(lang)
    if not text:
        try:
            import studio_i18n

            text = studio_i18n.ui(lang)
        except Exception:  # noqa: BLE001
            text = None
        text = text or T["en"]
    parts = [
        "<h1>%s</h1>" % escape(text["h1"]),
        '<p class="lead">%s</p>' % escape(text["lead"]),
    ]
    if error:
        parts.append('<div class="form-error" role="alert"><p>%s</p></div>' % escape(error))
    parts.append('<form method="post" class="studio-form">')
    parts.append(_group("genre", text["genre"], GENRES, lang))
    parts.append(_group("theory", text["theory"], THEORIES, lang))
    parts.append(_group("level", text["level"], LEVELS, lang))
    parts.append(
        '<fieldset class="studio-group"><legend>%s</legend>'
        '<p><label for="idea">%s</label><br>'
        '<textarea id="idea" name="idea" rows="4" aria-describedby="idea-hint"></textarea><br>'
        '<span id="idea-hint" class="note">%s</span></p></fieldset>'
        % (escape(text["idea"]), escape(text["idea"]), escape(text["idea_hint"]))
    )
    parts.append('<p><button type="submit">%s</button></p>' % escape(text["submit"]))
    parts.append("</form>")
    parts.append('<p class="hint">%s</p>' % escape(text["note"]))
    return "\n".join(parts)


def _find(items, key):
    for item in items:
        if item[0] == key:
            return item
    return None


def plan(lang, genre_key, theory_key, level_key, idea):
    """يبني خطة الكتابة من الاختيارات، بلا أي خدمة خارجية."""
    text = T.get(lang)
    if not text:
        try:
            import studio_i18n

            text = studio_i18n.ui(lang)
        except Exception:  # noqa: BLE001
            text = None
        text = text or T["en"]
    genre = _find(GENRES, genre_key)
    theory = _find(THEORIES, theory_key)
    level = _find(LEVELS, level_key)
    if not genre or not theory or not level:
        return None
    g_label, g_desc, g_extra = _text_for(genre[0], lang, genre[1] if lang == "ar" else genre[2], genre[3], genre[4])
    t_label, t_desc, t_extra = _text_for(theory[0], lang, theory[1] if lang == "ar" else theory[2], theory[3], theory[4])
    l_label, l_desc, l_extra = _text_for(level[0], lang, level[1] if lang == "ar" else level[2], level[3], level[4])
    steps_ar = [
        "اكتب في سطر واحد ما تريده من النص: الفكرة، والشعور، والسؤال.",
        "حدّد الصوت السردي ووجهة النظر قبل أول جملة، والتزم بهما.",
        "ارسم البناء في نقاط: البداية، نقطة التحول، الذروة، الخاتمة.",
        "اكتب مسودة أولى بلا توقف، ثم راجعها على المستوى اللغوي الذي اخترته.",
        "اقرأ النص بصوت عالٍ أو بقارئ الشاشة: الأذن تكشف ما تخفيه العين.",
        "راجع الحبكة على المنهج المختار: هل كل عنصر يخدم الفكرة؟",
    ]
    steps_en = [
        "Write one line on what you want: the idea, the feeling, the question.",
        "Fix the narrative voice and point of view before the first sentence.",
        "Sketch the structure: opening, turn, climax, ending.",
        "Write a first draft without stopping, then revise at your chosen level.",
        "Read it aloud or with a screen reader; the ear catches what the eye hides.",
        "Check the whole against your chosen approach: does every part serve the idea?",
    ]
    steps = steps_ar if lang == "ar" else steps_en
    parts = [
        "<h1>%s</h1>" % escape(text["plan_h"]),
        '<p class="lead">%s</p>' % escape(text["plan_genre"] + ": " + g_label),
        "<h2>%s</h2>" % escape(text["plan_genre"]),
        "<p>%s</p>" % escape(g_desc),
        "<p>%s</p>" % escape(g_extra),
        "<h2>%s</h2>" % escape(text["plan_theory"]),
        "<p>%s</p>" % escape(t_desc),
        "<p><strong>%s:</strong> %s</p>" % (escape(text["plan_source"]), escape(t_extra)),
        '<p><a href="/%s/references#theory-%s">%s</a></p>'
        % (escape(lang), escape(theory[0]), escape("المراجع الكاملة لهذا المنهج" if lang == "ar" else "Full references for this approach")),
        "<h2>%s</h2>" % escape(text["plan_level"]),
        "<p>%s</p>" % escape(l_desc),
        "<p>%s</p>" % escape(l_extra),
    ]
    if idea.strip():
        parts.append("<h2>%s</h2>" % escape(text["plan_idea"]))
        parts.append("<p>%s</p>" % escape(idea.strip()))
    import studio_worlds

    layers = studio_worlds.layers(theory_key, lang)
    lw = studio_worlds.LABELS.get(lang) or studio_worlds.LABELS["en"]
    if layers:
        parts.append("<h2>%s</h2>" % escape(lw["h_world"]))
        parts.append("<p>%s</p>" % escape(layers["world"]))
        parts.append("<h2>%s</h2>" % escape(lw["h_tools"]))
        parts.append("<ol>%s</ol>" % "".join("<li>%s</li>" % escape(t) for t in layers["tools"]))
        parts.append("<h2>%s</h2>" % escape(lw["h_questions"]))
        parts.append("<ol>%s</ol>" % "".join("<li>%s</li>" % escape(q) for q in layers["questions"]))
        parts.append("<p><strong>%s:</strong> %s</p>" % (escape(lw["h_source"]), escape(layers["source"])))
    else:
        parts.append('<p class="note">%s</p>' % escape(lw["missing"]))
    parts.append("<h2>%s</h2>" % escape(text["plan_steps"]))
    parts.append("<ol>%s</ol>" % "".join("<li>%s</li>" % escape(s) for s in steps))
    parts.append('<p><a href="/%s/writings">%s</a></p>' % (escape(lang), escape(text["back"])))
    return "\n".join(parts)
