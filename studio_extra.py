# -*- coding: utf-8 -*-
"""توسيع استوديو الكتابة: أجناس سردية إضافية، ومناهج ونظريات، ومستويات لغوية أعمق.

كل بند مكتوب بالعربية والإنجليزية، ومصادر كل منهج من نصوصه التأسيسية.
هذا الملف يُدمج في writing_studio و studio_worlds عند التحميل، فلا تُفقد البيانات القديمة.
"""

# ---------------------------------------------------------------------------
# أجناس سردية إضافية (١٢ جنسًا، ليكتمل العدد إلى ٣٠)
# ---------------------------------------------------------------------------
GENRES_EXTRA = [
    {
        "key": "science_fiction",
        "ar": "الخيال العلمي",
        "en": "Science fiction",
        "desc_ar": "سرد يبني عالمًا على قاعدة علمية أو تقنية واحدة، ثم يتبع نتائجها على البشر.",
        "extra_ar": "عناصره: القاعدة الواحدة، اتساق العالم، السؤال الأخلاقي، شخصية تكتشف القاعدة وتدفع ثمنها.",
        "desc_en": "A narrative that builds a world on one scientific or technical premise, then follows its consequences for people.",
        "extra_en": "Its parts: the single premise, the world's consistency, the ethical question, a character who discovers the premise and pays for it.",
    },
    {
        "key": "fantasy",
        "ar": "الفانتازيا",
        "en": "Fantasy",
        "desc_ar": "عالم بقوانين خارقة للطبيعة، لكنها قوانين ثابتة يحترمها النص ولا يخالفها لمصلحة الحدث.",
        "extra_ar": "عناصره: نظام الخارق وحدوده، الجغرافيا، الرحلة، الصراع بين نظامين، الثمن الذي يدفعه البطل.",
        "desc_en": "A world with supernatural laws, but laws that are fixed and that the text respects.",
        "extra_en": "Its parts: the system of the supernatural and its limits, geography, the journey, the clash of two orders, the price the hero pays.",
    },
    {
        "key": "children",
        "ar": "أدب الطفل",
        "en": "Children's literature",
        "desc_ar": "نص مكتوب لقارئ في سن محددة، بلغة وجملة ومفردات تناسب قدرته على القراءة أو الاستماع.",
        "extra_ar": "عناصره: عمر القارئ، جملة قصيرة، تكرار محبب، شخصية قريبة منه، نهاية آمنة أو تفتح سؤالًا.",
        "desc_en": "A text written for a reader of a defined age, in language, sentence length and vocabulary that fit that reader.",
        "extra_en": "Its parts: the reader's age, short sentences, welcome repetition, a character near the reader, a safe or wondering ending.",
    },
    {
        "key": "poetry",
        "ar": "الشعر",
        "en": "Poetry",
        "desc_ar": "نص يقوم على الإيقاع والصورة والتكثيف، بوزن خليلي أو بإيقاع داخلي.",
        "extra_ar": "عناصره: الوزن أو الإيقاع، الصورة، القافية اختيارية، الوحدة العضوية، القفلة.",
        "desc_en": "A text built on rhythm, image and condensation, in classical metre or in an inner rhythm.",
        "extra_en": "Its parts: metre or rhythm, image, optional rhyme, organic unity, the closing turn.",
    },
    {
        "key": "crime",
        "ar": "الأدب البوليسي",
        "en": "Crime and detective fiction",
        "desc_ar": "جريمة وسؤال من فعلها، وبنية تكشف تدريجيًا وتُخفي عن القارئ بعدل لا بخداع.",
        "extra_ar": "عناصره: الجريمة، المحقق، الأدلة، المشتبهون، الخيوط المزروعة، حل مبرَّر بما سبق.",
        "desc_en": "A crime and the question of who did it, with a structure that reveals gradually and hides fairly, not by cheating.",
        "extra_en": "Its parts: the crime, the investigator, evidence, suspects, planted clues, a solution justified by what came before.",
    },
    {
        "key": "historical",
        "ar": "الرواية التاريخية",
        "en": "Historical fiction",
        "desc_ar": "سرد يضع شخصيات متخيلة في زمن حقيقي، بلا تحريف للوقائع ولا مسخ للأشخاص الحقيقيين.",
        "extra_ar": "عناصره: الحدث التاريخي، التفاصيل اليومية، الشخصية المتخيلة، المسافة بين زمن الكتابة وزمن الحكاية.",
        "desc_en": "A narrative that places invented characters in a real period, without distorting the record.",
        "extra_en": "Its parts: the historical event, everyday detail, the invented character, the distance between the writing present and the narrated past.",
    },
    {
        "key": "magical_realism",
        "ar": "الواقعية السحرية",
        "en": "Magical realism",
        "desc_ar": "عالم واقعي تمامًا يحدث فيه الخارق بلا تفسير وبلا دهشة من الشخصيات.",
        "extra_ar": "عناصره: الخارق المعتاد، النبرة الهادئة، الذاكرة الجماعية، السياسة غير المباشرة.",
        "desc_en": "A fully realistic world in which the extraordinary happens with no explanation and no surprise from the characters.",
        "extra_en": "Its parts: the ordinary supernatural, the calm tone, collective memory, indirect politics.",
    },
    {
        "key": "graphic_novel",
        "ar": "الرواية المصورة",
        "en": "Graphic novel",
        "desc_ar": "سرد بالصورة والكلمة معًا، يُكتب كسيناريو للرسام لا كنص نهائي للقارئ.",
        "extra_ar": "عناصره: تقسيم الصفحة، تسلسل الإطارات، الحوار، وصف المرسوم، إيقاع القلب بين الصفحات.",
        "desc_en": "A narrative carried by image and word together, written as a script for an artist.",
        "extra_en": "Its parts: page layout, panel sequence, dialogue, description of the drawing, the pace of the page turn.",
    },
    {
        "key": "radio_drama",
        "ar": "الدراما الصوتية",
        "en": "Audio and radio drama",
        "desc_ar": "نص للسمع وحده: كل ما يحتاجه المستمع يُقال أو يُسمَع، ولا صورة تحمل عنه.",
        "extra_ar": "عناصره: الحوار، المؤثرات الصوتية، الصمت، صوت مميز لكل شخصية، مشهد يُعرَّف بالأذن.",
        "desc_en": "A text for the ear alone: everything the listener needs is said or heard, with no image to carry it.",
        "extra_en": "Its parts: dialogue, sound effects, silence, a distinct voice per character, a scene established by ear.",
    },
    {
        "key": "biography",
        "ar": "السيرة الغيرية",
        "en": "Biography",
        "desc_ar": "حياة شخص آخر مكتوبة بضمير الغائب، بمصادر ومسافة نقدية بين الكاتب وموضوعه.",
        "extra_ar": "عناصره: المصادر، التسلسل الزمني، الاختيار والطيّ، العلاقة بين الكاتب والشخصية.",
        "desc_en": "Another person's life told in the third person, with sources and critical distance.",
        "extra_en": "Its parts: sources, chronology, what is chosen and what is folded away, the relation between writer and subject.",
    },
    {
        "key": "satire",
        "ar": "الهجاء والسخرية",
        "en": "Satire",
        "desc_ar": "نقد بالضحك: تكبير العيب حتى يظهر، بلا إهانة لقارئ ولا لشخص بعينه بلا سبب.",
        "extra_ar": "عناصره: الهدف، المفارقة، المبالغة، الصوت الساخر، الضحية التي لا تُجرح.",
        "desc_en": "Criticism through laughter: magnify the fault until it shows, without insulting the reader.",
        "extra_en": "Its parts: the target, irony, exaggeration, the satirical voice, the victim who is not wounded.",
    },
    {
        "key": "documentary",
        "ar": "السرد الوثائقي والشهادة",
        "en": "Documentary and testimony narrative",
        "desc_ar": "سرد من الشهادات والوثائق، بضمير الشاهد أو بتركيب أصوات متعددة.",
        "extra_ar": "عناصره: الشهادة، الوثيقة، تعدد الأصوات، المسافة بين الراوي والحدث، ما لا يُروى.",
        "desc_en": "A narrative built from testimonies and documents, in the witness's voice or as a composition of voices.",
        "extra_en": "Its parts: testimony, document, multiple voices, distance between narrator and event, what cannot be told.",
    },
]

# ---------------------------------------------------------------------------
# مناهج ونظريات إضافية (١٣ منهجًا، ليكتمل العدد إلى ٢٧)
# ---------------------------------------------------------------------------
THEORIES_EXTRA = [
    {
        "key": "modernism",
        "ar": "الحداثة الأدبية",
        "en": "Modernism",
        "desc_ar": "تقطع مع الواقعية المباشرة، وتُعنى بالوعي الداخلي والتجريب في الشكل والزمن والصوت.",
        "extra_ar": "مصادرها: فرجينيا وولف، «الرواية الحديثة» (1919). ت. س. إليوت، «التقليد والموهبة الفردية» (1919).",
        "desc_en": "A break with plain realism, concerned with inner consciousness and with experiment in form, time and voice.",
        "extra_en": "Sources: Virginia Woolf, Modern Fiction (1919). T. S. Eliot, Tradition and the Individual Talent (1919).",
    },
    {
        "key": "realism",
        "ar": "الواقعية",
        "en": "Realism",
        "desc_ar": "تصوير الحياة كما هي: أشخاص عاديون في زمنهم ومكانهم، بلا تجميل ولا تهويل.",
        "extra_ar": "مصادرها: جورج لوكاتش، «دراسات في الواقعية الأوروبية» (1948). إريك أورباخ، «محاكاة: تصوير الواقع في الأدب الغربي» (1946).",
        "desc_en": "Depicting life as it is: ordinary people in their own time and place, without embellishment.",
        "extra_en": "Sources: Georg Lukács, Studies in European Realism (1948). Erich Auerbach, Mimesis (1946).",
    },
    {
        "key": "reader_response",
        "ar": "نظرية التلقي",
        "en": "Reader-response theory",
        "desc_ar": "المعنى يتحقق في القراءة لا في النص وحده، وللقارئ دور في إنتاجه.",
        "extra_ar": "مصادرها: فولفغانغ إيزر، «فعل القراءة» (1978). هانز روبرت ياوس، «نحو جمالية التلقي» (1982). ستانلي فيش، «هل يوجد نص في هذا الصف؟» (1980).",
        "desc_en": "Meaning is realised in reading, not in the text alone, and the reader takes part in producing it.",
        "extra_en": "Sources: Wolfgang Iser, The Act of Reading (1978). Hans Robert Jauss, Toward an Aesthetic of Reception (1982). Stanley Fish, Is There a Text in This Class? (1980).",
    },
    {
        "key": "psychoanalytic",
        "ar": "النقد النفسي",
        "en": "Psychoanalytic criticism",
        "desc_ar": "تقرأ النص كحياة نفسية: الرغبة، الكبت، الحلم، اللاوعي، وما يقوله النص بلا أن يقصده.",
        "extra_ar": "مصادرها: سيغموند فرويد، «تفسير الأحلام» (1900). جاك لاكان، «كتابات» (1966).",
        "desc_en": "Reads the text as psychic life: desire, repression, dream, the unconscious, what it says without meaning to.",
        "extra_en": "Sources: Sigmund Freud, The Interpretation of Dreams (1900). Jacques Lacan, Écrits (1966).",
    },
    {
        "key": "marxist",
        "ar": "النقد الماركسي",
        "en": "Marxist criticism",
        "desc_ar": "تقرأ النص داخل علاقات الإنتاج والطبقة والأيديولوجيا، ومن يقف وراء المعنى.",
        "extra_ar": "مصادرها: كارل ماركس وفريدريك إنجلز، «الأيديولوجيا الألمانية» (1846). جورج لوكاتش، «التاريخ والوعي الطبقي» (1923). تيري إيجلتون، «الماركسية والنقد الأدبي» (1976).",
        "desc_en": "Reads the text within relations of production, class and ideology, and asks who stands behind meaning.",
        "extra_en": "Sources: Karl Marx and Friedrich Engels, The German Ideology (1846). Georg Lukács, History and Class Consciousness (1923). Terry Eagleton, Marxism and Literary Criticism (1976).",
    },
    {
        "key": "new_historicism",
        "ar": "التاريخانية الجديدة",
        "en": "New historicism",
        "desc_ar": "تقرأ النص كحدث داخل شبكة خطابات زمنه وعلاقات قوته، لا كمرآة لزمنه.",
        "extra_ar": "مصادرها: ستيفن غرينبلات، «تشكيل الذات في عصر النهضة» (1980).",
        "desc_en": "Reads the text as an event inside the discourses and power relations of its time, not as a mirror of it.",
        "extra_en": "Source: Stephen Greenblatt, Renaissance Self-Fashioning (1980).",
    },
    {
        "key": "stylistics",
        "ar": "الأسلوبية",
        "en": "Stylistics",
        "desc_ar": "تدرس الاختيار اللغوي الذي يصنع الأسلوب، بوصف قابل للفحص لا بالانطباع.",
        "extra_ar": "مصادرها: شارل بالي، «بحث في الأسلوبية الفرنسية» (1909). ميشيل ريفاتير، «مقالات في الأسلوبية البنيوية» (1971).",
        "desc_en": "Studies the linguistic choices that make a style, by description rather than impression.",
        "extra_en": "Sources: Charles Bally, Traité de stylistique française (1909). Michael Riffaterre, Essais de stylistique structurale (1971).",
    },
    {
        "key": "comparative",
        "ar": "الأدب المقارن",
        "en": "Comparative literature",
        "desc_ar": "تقرأ الأدب عبر اللغات والثقافات: التأثير، الاستقبال، الترجمة، والصورة المتبادلة.",
        "extra_ar": "مصادرها: رينيه ويليك وأوستن وارن، «نظرية الأدب» (1949). ماريوس فرانسوا جيار، «الأدب المقارن» (1951).",
        "desc_en": "Reads literature across languages and cultures: influence, reception, translation, mutual images.",
        "extra_en": "Sources: René Wellek and Austin Warren, Theory of Literature (1949). Marius-François Guyard, La littérature comparée (1951).",
    },
    {
        "key": "genre_theory",
        "ar": "نظرية الأجناس",
        "en": "Genre theory",
        "desc_ar": "تسأل ما يجعل نصًا ينتمي إلى جنس، وكيف تتغيّر الأجناس وتتهجّن وتتولّد.",
        "extra_ar": "مصادرها: نورثروب فراي، «تشريح النقد» (1957). ميخائيل باختين، «مشكلة أنواع الكلام» (1986).",
        "desc_en": "Asks what makes a text belong to a genre, and how genres change, hybridise and give birth to others.",
        "extra_en": "Sources: Northrop Frye, Anatomy of Criticism (1957). Mikhail Bakhtin, The Problem of Speech Genres (1986).",
    },
    {
        "key": "arabic_mahjar",
        "ar": "أدب المهجر",
        "en": "Mahjar literature",
        "desc_ar": "كتابة عربية خارج الوطن، بوعي الاغتراب واللغة المزدوجة والوطن الذي في الذاكرة.",
        "extra_ar": "مصادره: ميخائيل نعيمة، «الغربال» (1923). جبران خليل جبران، «النبي» (1923).",
        "desc_en": "Arabic writing outside the homeland, aware of exile, of a double language, and of the remembered country.",
        "extra_en": "Sources: Mikhail Naimy, al-Ghirbal (1923). Kahlil Gibran, The Prophet (1923).",
    },
    {
        "key": "arabic_free_verse",
        "ar": "الشعر الحر وقصيدة النثر",
        "en": "Free verse and the Arabic prose poem",
        "desc_ar": "خروج عن العمودي إلى السطر الشعري والإيقاع الداخلي، ثم إلى قصيدة النثر.",
        "extra_ar": "مصادره: نازك الملائكة، «قضايا الشعر المعاصر» (1962). أدونيس، «مقدمة للشعر العربي» (1971). مجلة «شعر» (1957).",
        "desc_en": "A departure from the classical column into the verse line and inner rhythm, then into the prose poem.",
        "extra_en": "Sources: Nazik al-Malaika, Qadaya al-shi'r al-mu'asir (1962). Adonis, Introduction to Arabic Poetry (1971). The journal Shi'r (1957).",
    },
    {
        "key": "cognitive",
        "ar": "الشعرية المعرفية",
        "en": "Cognitive poetics",
        "desc_ar": "تدرس كيف يقرأ العقل النص: الاستعارة، الانتباه، الذاكرة، العاطفة، والبناء الذهني للعالم.",
        "extra_ar": "مصادرها: روفين تسور، «نحو شعرية معرفية» (1992). بيتر ستوكويل، «الشعرية المعرفية: مقدمة» (2002).",
        "desc_en": "Studies how the mind reads: metaphor, attention, memory, emotion, and the mental building of a world.",
        "extra_en": "Sources: Reuven Tsur, Toward a Theory of Cognitive Poetics (1992). Peter Stockwell, Cognitive Poetics: An Introduction (2002).",
    },
    {
        "key": "translation_studies",
        "ar": "الدراسات الترجمية",
        "en": "Translation studies",
        "desc_ar": "تقرأ الترجمة كاختيار ثقافي لا نقل لغوي فقط: ما يُترجم، وكيف، ولمن.",
        "extra_ar": "مصادرها: رومان ياكوبسون، «في الجوانب اللغوية للترجمة» (1959). لورنس فينوتي، «شفافية المترجم» (1995).",
        "desc_en": "Reads translation as a cultural choice, not only a linguistic transfer: what is translated, how, and for whom.",
        "extra_en": "Sources: Roman Jakobson, On Linguistic Aspects of Translation (1959). Lawrence Venuti, The Translator's Invisibility (1995).",
    },
]

# ---------------------------------------------------------------------------
# مستويات لغوية إضافية (٣ مستويات، ليكتمل العدد إلى ٨)
# ---------------------------------------------------------------------------
LEVELS_EXTRA = [
    {
        "key": "phonology",
        "ar": "المستوى الصوتي",
        "en": "Phonology",
        "desc_ar": "أصوات الكلمة والجملة: الإيقاع، التوازي الصوتي، الفواصل، وجرس الحروف.",
        "extra_ar": "ما يُراعى: اقرأ النص بصوت عالٍ أو بقارئ الشاشة، تجنّب التقاء الساكنين، وحافظ على نبر واحد.",
        "desc_en": "The sounds of word and sentence: rhythm, sound parallelism, line endings, the ring of letters.",
        "extra_en": "What to watch: read it aloud or with a screen reader, avoid clashing consonants, keep one stress pattern.",
    },
    {
        "key": "lexical",
        "ar": "المستوى المعجمي",
        "en": "Lexis",
        "desc_ar": "اختيار المفردة من المعجم: الفصيح والعامي، القديم والمعاصر، الحقيقي والمجازي.",
        "extra_ar": "ما يُراعى: مستوى اللغة وثباته، تكرار المفردة بلا داعٍ، ملاءمة المصطلح للمقام، وتجنّب الغريب بلا سبب.",
        "desc_en": "Choosing the word from the lexicon: formal or colloquial, old or current, literal or figurative.",
        "extra_en": "What to watch: a steady register, needless repetition, terms that fit the occasion, no strange word without cause.",
    },
    {
        "key": "textual",
        "ar": "المستوى النصي",
        "en": "Text linguistics",
        "desc_ar": "تماسك النص: الإحالة، الوصل، ترتيب المعلومات، الفقرة، والعنوان الذي يعمل.",
        "extra_ar": "ما يُراعى: فقرة واحدة لفكرة واحدة، انتقال معلن، اتساق الضمائر، وخاتمة تُغلق ما فتحته البداية.",
        "desc_en": "The cohesion of the text: reference, connection, information order, paragraphing, a title that works.",
        "extra_en": "What to watch: one paragraph per idea, announced transitions, consistent pronouns, an ending that closes what the opening began.",
    },
]

# إضافة عمق للمستويات الخمسة القائمة: سطر ثالث لكل مستوى (أخطاء شائعة)
LEVELS_DEEPEN = {
    "grammar": "خطأ شائع: جملة واحدة تحمل ثلاثة أفعال بلا رابط، فيتوه القارئ. اجعل لكل جملة فعلًا رئيسًا واحدًا.",
    "morphology": "خطأ شائع: مصدر ثقيل مكان فعل بسيط، فيصير الأسلوب تقريريًا. الفعل أقوى من المصدر في السرد.",
    "semantics": "خطأ شائع: مترادفات متلاصقة بلا فرق، فتضعف الدلالة. اختر الكلمة الأدق وحدها.",
    "rhetoric": "خطأ شائع: صورتان لنفس المعنى في فقرة، فتصير الثانية تكرارًا لا إضافة. احتفظ بالأقوى.",
    "discourse": "خطأ شائع: خاتمة تعيد المقدمة بلا جواب. اختم بالإجابة على السؤال الذي فتحته.",
}


def genres():
    """أجناس إضافية بالشكل الذي يتوقعه writing_studio: (key, ar, en, desc_ar, extra_ar)."""
    return [(g["key"], g["ar"], g["en"], g["desc_ar"], g["extra_ar"]) for g in GENRES_EXTRA]


def theories():
    return [(t["key"], t["ar"], t["en"], t["desc_ar"], t["extra_ar"]) for t in THEORIES_EXTRA]


def levels():
    return [(l["key"], l["ar"], l["en"], l["desc_ar"], l["extra_ar"]) for l in LEVELS_EXTRA]


def english_texts():
    """نصوص إنجليزية لكل بند (قديم وجديد) لتُستخدم في الصفحات غير العربية."""
    data = {}
    for group in (GENRES_EXTRA, THEORIES_EXTRA, LEVELS_EXTRA):
        for item in group:
            data[item["key"]] = {
                "label": item["en"],
                "desc": item["desc_en"],
                "extra": item["extra_en"],
            }
    return data
