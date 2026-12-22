# -*- coding: utf-8 -*-
"""طبقات الاستوديو: لكل منهج، العالم الذي يفترضه، وأدواته، وأسئلته، مع مصدره.

الترتيب الذي يطلبه صاحب الموقع: الجنس ← المدرسة ← العالم ← الأدوات ← الأسئلة.
كل بند هنا مصدره من النصوص التأسيسية نفسها المذكورة في writing_studio.THEORIES،
ولا تُضاف مدرسة إلا بمصدرها. ما لا مصدر له لا يُكتب.
"""

WORLDS = {
    "structuralism": {
        "ar": {
            "world": "العالم عند البنيوية نظام علاقات: لا معنى في عنصر منفرد، بل في الفرق بينه وبين غيره. "
                     "النص شبكة قواعد تُنتج المعنى، والكاتب يعمل داخل نظام لا خارجه.",
            "tools": [
                "افصل بين مستوى القصة (ما حدث) ومستوى الخطاب (كيف رُوي).",
                "ابحث عن الثنائيات التي يقوم عليها نصك، ثم اسأل أيها مُقدَّم وأيها مُهمَّش.",
                "جرّد البناء إلى وظائف متكررة، وانظر ما يتغيّر إذا بدّلت موضع وظيفة.",
            ],
            "questions": [
                "ما القاعدة التي تجعل هذا النص مفهومًا لقارئه؟",
                "أي عنصر لو حُذف لانهار البناء كله؟",
                "ما الفرق الذي يصنعه هذا العنصر ولا يصنعه غيره؟",
            ],
        },
        "en": {
            "world": "For structuralism the world is a system of relations: no element means anything alone, "
                     "only through difference from the others. A text is a set of rules that produces meaning.",
            "tools": [
                "Separate story level (what happened) from discourse level (how it is told).",
                "List the binary oppositions your text rests on, then ask which side is privileged.",
                "Reduce the structure to recurring functions and swap one to see what changes.",
            ],
            "questions": [
                "What rule makes this text readable for its reader?",
                "Which element, removed, would collapse the whole structure?",
                "What difference does this element make that no other makes?",
            ],
        },
        "source": "فرديناند دو سوسور، «دروس في اللسانيات العامة» (1916)؛ رولان بارت، «الدرجة الصفر للكتابة» (1953).",
        "source_en": "Ferdinand de Saussure, Course in General Linguistics (1916); Roland Barthes, Writing Degree Zero (1953).",
    },
    "formalism": {
        "ar": {
            "world": "العالم عند الشكلانية مادة تُصنَّع بالفن: اللغة العادية معتادة ومستهلكة، والأدب يجعلها غريبة مرة أخرى. "
                     "الأدبية ليست في الموضوع بل في طريقة عرضه.",
            "tools": [
                "خُذ جملة عادية وأعد كتابتها بحيث يتوقف القارئ عندها: صوّرها أو اعكس ترتيبها.",
                "افصل الشكل عن المادة، ثم غيّر الشكل وحدَه وانظر كيف يتغيّر المعنى.",
                "عدّ التكرارات والانزياحات في نصك: كل خروج عن المألوف له وظيفة.",
            ],
            "questions": [
                "أين يتوقف القارئ في نصي، ولماذا هناك بالتحديد؟",
                "ما الذي يجعل هذا النص أدبًا لا خبرًا؟",
                "أي عادة لغوية أكرّرها بلا حاجة؟",
            ],
        },
        "en": {
            "world": "For the formalists the world is material shaped by art: ordinary language is habitual, "
                     "and literature makes it strange again. Literariness lies in presentation, not subject.",
            "tools": [
                "Take a plain sentence and rewrite it so the reader stops: image it, or invert its order.",
                "Separate form from material, change only the form, and watch the meaning shift.",
                "Count repetitions and deviations: every departure from the familiar has a job.",
            ],
            "questions": [
                "Where does the reader stop in my text, and why exactly there?",
                "What makes this text literature rather than a report?",
                "Which language habit am I repeating for nothing?",
            ],
        },
        "source": "فيكتور شكولوفسكي، «الفن كأسلوب» (1917)؛ بوريس إيخنباوم، «نظرية المنهج الشكلي» (1925).",
        "source_en": "Viktor Shklovsky, Art as Technique (1917); Boris Eikhenbaum, The Theory of the Formal Method (1925).",
    },
    "narratology_fr": {
        "ar": {
            "world": "العالم عند السرديات الفرنسية بناء زمني: الحكاية تُعيد ترتيب الزمن، وتختار مسافة، وتُوكّل الروي لصوت. "
                     "كل قرار سردي قرار في الزمن والصيغة والصوت.",
            "tools": [
                "ارسم خطًا لزمن القصة، وخطًا آخر لزمن الخطاب، وسجّل الفروق بينهما.",
                "حدّد المسافة: كم تفصيلًا يقدّمه الراوي عن وعي الشخصية؟",
                "اختبر الصوت: من يرى؟ ومن يحكي؟ وهل هما شخص واحد؟",
            ],
            "questions": [
                "من الذي يحكي، ومن الذي يرى، وهل يفترقان؟",
                "لماذا بدأت الحكاية من هذه اللحظة لا من غيرها؟",
                "ما الذي يعرفه القارئ ولا تعرفه الشخصية، والعكس؟",
            ],
        },
        "en": {
            "world": "For French narratology the world is a temporal construction: narrative reorders time, "
                     "chooses a distance, and assigns voice. Every narrative choice is a choice of time, mood and voice.",
            "tools": [
                "Draw the story timeline and the discourse timeline; record the gaps between them.",
                "Set the distance: how much detail does the narrator give about the character's awareness?",
                "Test the voice: who sees, who speaks, and are they the same person?",
            ],
            "questions": [
                "Who speaks, who sees, and do the two diverge?",
                "Why does the story start at this moment rather than another?",
                "What does the reader know that the character does not, and the reverse?",
            ],
        },
        "source": "جيرار جينيت، «خطاب الحكاية» (1972)؛ تزفيتان تودوروف، «الشعرية» (1968).",
        "source_en": "Gérard Genette, Narrative Discourse (1972); Tzvetan Todorov, Poetics (1968).",
    },
    "deconstruction": {
        "ar": {
            "world": "العالم عند التفكيك كتابة لا تُغلق: المعنى مؤجَّل، وكل نص يحمل نقيضه في داخله. "
                     "القراءة تكشف ما يخفيه النص عن نفسه، لا ما يقصده مؤلفه.",
            "tools": [
                "ابحث في نصك عن الكلمة التي تحمل معنيين متعارضين، ثم اترك التعارض ظاهرًا.",
                "خذ ثنائية (حاضر/غائب، طبيعي/غريب) واقلب مركزها في منتصف النص.",
                "اقرأ مسودتك باحثًا عن الجملة التي تنقض ما قبلها، ولا تُصلحها فورًا.",
            ],
            "questions": [
                "ما الذي ينفيه نصي وهو يؤكده في السطر التالي؟",
                "أي طرف من الثنائية يبدو طبيعيًا، ولماذا يبدو كذلك؟",
                "ماذا يبقى خارج النص، وماذا يحدث لو دخل؟",
            ],
        },
        "en": {
            "world": "For deconstruction the world is writing that never closes: meaning is deferred, "
                     "and every text carries its opposite inside it. Reading exposes what the text hides from itself.",
            "tools": [
                "Find the word in your text that carries two opposed senses, and leave the tension visible.",
                "Take a binary (present/absent, native/foreign) and invert its centre mid-text.",
                "Read your draft hunting the sentence that contradicts the one before it; do not fix it at once.",
            ],
            "questions": [
                "What does my text deny while asserting it in the next line?",
                "Which side of the binary looks natural, and why does it look that way?",
                "What stays outside the text, and what happens if it enters?",
            ],
        },
        "source": "جاك دريدا، «في الكتابة والاختلاف» (1967).",
        "source_en": "Jacques Derrida, Writing and Difference (1967).",
    },
    "postcolonial": {
        "ar": {
            "world": "العالم عند ما بعد الاستعماري علاقات قوة مكتوبة: من يملك حق الحكاية، وبأي لغة، وبأي صورة يظهر الآخر. "
                     "النص موقع نزاع على التمثيل لا انعكاس محايد للواقع.",
            "tools": [
                "اسأل عن كل شخصية: من يراها؟ وهل تُرى أم تُحكى عنها؟",
                "افحص اللغة: أي كلمات تأتي من الماضي الاستعماري وتُستخدم اليوم بلا مساءلة؟",
                "أعطِ الصوت لمن كان صامتًا في النسخة الأولى من نصك، واكتب المشهد من موقعه.",
            ],
            "questions": [
                "من يحكي عن من في نصي، ولماذا هو لا هي؟",
                "أي صورة نمطية أقترب منها بغير قصد؟",
                "أي لغة أكتب بها، وماذا يعني ذلك لقارئي؟",
            ],
        },
        "en": {
            "world": "For postcolonial criticism the world is written power relations: who owns the right to tell, "
                     "in which language, and in whose image the other appears. The text is a site of struggle over representation.",
            "tools": [
                "Ask of each character: who sees them, and are they seen or only spoken about?",
                "Examine the language: which words come from a colonial past and pass unexamined today?",
                "Give voice to whoever was silent in your first draft and rewrite the scene from their place.",
            ],
            "questions": [
                "Who tells about whom in my text, and why is that narrator the one who speaks?",
                "Which stereotype am I approaching without meaning to?",
                "In which language do I write, and what does that mean for my reader?",
            ],
        },
        "source": "إدوارد سعيد، «الاستشراق» (1978)؛ غاياتري سبيفاك، «هل يستطيع التابع أن يتكلم؟» (1988).",
        "source_en": "Edward Said, Orientalism (1978); Gayatri Spivak, Can the Subaltern Speak? (1988).",
    },
    "feminist": {
        "ar": {
            "world": "العالم عند النقد النسوي تجربة مقسومة بغير عدل: اللغة نفسها تحمل مواقع للنساء وللرجال. "
                     "الكتابة فعل إعادة توزيع للصوت لا مجرد موضوع عن المرأة.",
            "tools": [
                "اعكس موقع الراوي في مشهد واحد، وسجّل ما يتغيّر في اللغة لا في الحدث.",
                "ابحث عن الأفعال والصفات التي تُلصق بالشخصيات بحسب جنسها، وبدّلها.",
                "اكتب الجملة نفسها بصوتين مختلفين، وقارن ما تفعله كل صيغة بالقارئ.",
            ],
            "questions": [
                "من يملك الفعل في نصي، ومن يملك الوصف؟",
                "هل الشخصية النسائية تُكتب أم تُوصف من الخارج؟",
                "أي فرض عن الجسد والعمل والوقت أفترضه بلا أن أقوله؟",
            ],
        },
        "en": {
            "world": "For feminist criticism the world is experience divided unequally: the language itself "
                     "carries positions for women and men. Writing redistributes voice, not merely takes a subject.",
            "tools": [
                "Reverse the narrator's position in one scene and record what changes in language, not event.",
                "Find the verbs and adjectives attached to characters by gender, and swap them.",
                "Write the same sentence in two voices and compare what each does to the reader.",
            ],
            "questions": [
                "Who holds the action in my text, and who holds the description?",
                "Is the woman character written, or only described from outside?",
                "What assumptions about body, work and time do I make without stating them?",
            ],
        },
        "source": "سيمون دي بوفوار، «الجنس الآخر» (1949)؛ إلين شوولتر، «مكتبتنا الخاصة» (1977).",
        "source_en": "Simone de Beauvoir, The Second Sex (1949); Elaine Showalter, A Literature of Their Own (1977).",
    },
}

LABELS = {
    "ar": {
        "h_world": "العالم الذي يفترضه هذا المنهج",
        "h_tools": "أدوات تعمل بها",
        "h_questions": "أسئلة تسألها لنصك",
        "h_source": "المصدر",
        "missing": "الطبقات التفصيلية لهذا المنهج لسه بتتكتب بمصادرها، والخطة الحالية كاملة بدونه.",
    },
    "en": {
        "h_world": "The world this approach assumes",
        "h_tools": "Tools you work with",
        "h_questions": "Questions to ask your text",
        "h_source": "Source",
        "missing": "Detailed layers for this approach are still being written with their sources; the plan above stands without them.",
    },
}


def layers(theory_key, lang="ar"):
    """يعيد طبقات العالم والأدوات والأسئلة لمنهج، أو None لو لسه ما اكتملتش."""
    item = WORLDS.get(theory_key)
    if not item:
        return None
    text = item.get(lang) or item["en"]
    source = item.get("source") if lang == "ar" else item.get("source_en")
    return {
        "world": text["world"],
        "tools": list(text["tools"]),
        "questions": list(text["questions"]),
        "source": source or item.get("source", ""),
    }


def coverage():
    """أي المناهج عندها طبقات كاملة، وأيها لسه."""
    return sorted(WORLDS.keys())
