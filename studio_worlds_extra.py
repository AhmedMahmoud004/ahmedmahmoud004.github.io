# -*- coding: utf-8 -*-
"""طبقات المناهج الإضافية: العالم والأدوات والأسئلة والمصدر، بالعربية والإنجليزية.

كل بند مصدره من النصوص التأسيسية نفسها المذكورة في studio_extra.THEORIES_EXTRA.
"""

WORLDS_EXTRA = {
    "modernism": {
        "ar": {
            "world": "العالم عند الحداثة وعي داخلي أكثر من حكاية: الشخصية تُروى من داخل ذهنها، "
                     "والزمن يتفتّت، والتفاصيل الصغيرة تحمل ما كانت تحمله الأحداث الكبيرة.",
            "tools": [
                "ابدأ من لحظة عادية في يوم عادي، ودع الوعي هو ما يتحرك لا الحدث.",
                "اكسر التسلسل الزمني بوعي: قفزة إلى ذكرى تُغيّر معنى الحاضر.",
                "اجعل الجملة نفسها تحمل الحالة النفسية: قصرها أو طولها أو انقطاعها.",
            ],
            "questions": [
                "ما الذي يعرفه القارئ عن الشخصية أكثر مما تعرفه الشخصية عن نفسها؟",
                "أي تفصيل صغير يستطيع أن يحمل معنى الفقد أو الانتظار بدل أن أشرحه؟",
                "هل الزمن في نصي خط مستقيم لأن الحكاية تحتاج ذلك، أم لأنني لم أفكر؟",
            ],
        },
        "en": {
            "world": "In modernism the world is consciousness more than plot: the character is told from inside, "
                     "time fractures, and small details carry what large events once carried.",
            "tools": [
                "Begin from an ordinary moment in an ordinary day, and let consciousness move instead of event.",
                "Break chronology deliberately: a jump to memory that changes the meaning of the present.",
                "Let the sentence carry the psychic state: shorten it, stretch it, break it.",
            ],
            "questions": [
                "What does the reader know about the character that the character does not know?",
                "Which small detail can carry loss or waiting instead of my explaining it?",
                "Is time in my text a straight line because the story needs it, or because I never thought?",
            ],
        },
        "source": "فرجينيا وولف، «الرواية الحديثة» (1919)؛ ت. س. إليوت، «التقليد والموهبة الفردية» (1919).",
        "source_en": "Virginia Woolf, Modern Fiction (1919); T. S. Eliot, Tradition and the Individual Talent (1919).",
    },
    "realism": {
        "ar": {
            "world": "العالم عند الواقعية عالم مشترك يمكن التحقق منه: العمل، والمال، والبيت، والمرض، "
                     "والطبقة. الشخص العادي جدير بالحكاية، والتفصيل المادي دليل لا زينة.",
            "tools": [
                "اكتب ما يفعله الشخص بيده وجيبه لا ما يشعر به فقط.",
                "اربط الحدث الخاص بالشرط العام: عمل، سكن، سعر، قانون.",
                "احذف كل تفصيل لا يستطيع القارئ أن يتخيله ماديًا.",
            ],
            "questions": [
                "من أين يأتي مال شخصياتي، وكيف يغيّر ذلك خياراتها؟",
                "أي تفصيل مادي يجعل الزمن والمكان محدَّدين بلا تاريخ مكتوب؟",
                "هل أنا أجمّل الفقر أو العمل بدل أن أصفهما؟",
            ],
        },
        "en": {
            "world": "In realism the world is shared and checkable: work, money, housing, illness, class. "
                     "An ordinary person deserves the story, and material detail is evidence, not decoration.",
            "tools": [
                "Write what the character does with hands and pocket, not only what they feel.",
                "Tie the private event to the general condition: work, rent, price, law.",
                "Cut any detail the reader cannot picture materially.",
            ],
            "questions": [
                "Where does my character's money come from, and how does that shape their choices?",
                "Which material detail fixes time and place without a written date?",
                "Am I beautifying poverty or work instead of describing it?",
            ],
        },
        "source": "جورج لوكاتش، «دراسات في الواقعية الأوروبية» (1948)؛ إريك أورباخ، «محاكاة» (1946).",
        "source_en": "Georg Lukács, Studies in European Realism (1948); Erich Auerbach, Mimesis (1946).",
    },
    "reader_response": {
        "ar": {
            "world": "العالم عند نظرية التلقي أن النص جزء من عملية: فيه فراغات يقصدها الكاتب أو يتركها، "
                     "والقارئ يملؤها من خبرته. المعنى لا يُسلَّم، بل يُنتَج في القراءة.",
            "tools": [
                "حدّد الفراغات في نصك: ما الذي تتركه للقارئ ليكمله؟",
                "اكتب توقّع القارئ ثم اختر مكانًا تخالفه فيه مخالفة مفهومة.",
                "اسأل قارئًا حقيقيًا ما فهمه، وسجّل الفرق بين ما قصدته وما وصل.",
            ],
            "questions": [
                "أين يتوقف القارئ ليكمل المعنى، وهل التوقف مقصود؟",
                "ما خبر القارئ الذي أفترضه، وهل النص يعطيه ما يحتاجه؟",
                "هل أشرح أكثر من اللازم، فأقتل مشاركة القارئ؟",
            ],
        },
        "en": {
            "world": "For reader-response theory a text is part of a process: it has gaps the writer intends or leaves, "
                     "and the reader fills them from experience. Meaning is produced in reading, not handed over.",
            "tools": [
                "Mark the gaps in your text: what do you leave the reader to complete?",
                "Write the reader's expectation, then choose one place to break it understandably.",
                "Ask a real reader what they understood, and record the gap between intent and arrival.",
            ],
            "questions": [
                "Where does the reader pause to complete the meaning, and is the pause intended?",
                "Which reader's experience do I assume, and does the text give them what they need?",
                "Am I explaining so much that the reader has nothing left to do?",
            ],
        },
        "source": "فولفغانغ إيزر، «فعل القراءة» (1978)؛ هانز روبرت ياوس، «نحو جمالية التلقي» (1982)؛ ستانلي فيش (1980).",
        "source_en": "Wolfgang Iser, The Act of Reading (1978); Hans Robert Jauss, Toward an Aesthetic of Reception (1982); Stanley Fish (1980).",
    },
    "psychoanalytic": {
        "ar": {
            "world": "العالم عند النقد النفسي أن للكلام طبقة أخرى: ما يُقال يحمل ما لا يُقال. الرغبة والكبت "
                     "والحلم والتكرار تظهر في النص كأعراض، لا كموضوعات معلنة.",
            "tools": [
                "تتبّع التكرار: ما الذي يعود في نصك بلا سبب ظاهر؟",
                "اقرأ الحوار كأنه حلم: ما الذي يخافه المتكلم أكثر مما يقول؟",
                "ابحث عن الشخصية التي تُذكر ولا تظهر، والحدث الذي يُشار إليه ولا يُروى.",
            ],
            "questions": [
                "ما الذي يتجنبه نصي بلا أن أقرر تجنّبه؟",
                "أي رغبة تُحقَّق في النص، وأي رغبة تُعاقَب؟",
                "لماذا يكرّر راوي هذه الكلمة بعينها؟",
            ],
        },
        "en": {
            "world": "For psychoanalytic criticism speech has a second layer: what is said carries what is not. "
                     "Desire, repression, dream and repetition show up as symptoms rather than declared themes.",
            "tools": [
                "Track repetition: what returns in your text without an apparent reason?",
                "Read the dialogue as a dream: what does the speaker fear more than they say?",
                "Look for the character mentioned but never shown, the event pointed at but never told.",
            ],
            "questions": [
                "What does my text avoid without my deciding to avoid it?",
                "Which desire is fulfilled in the text, and which is punished?",
                "Why does the narrator repeat this one word?",
            ],
        },
        "source": "سيغموند فرويد، «تفسير الأحلام» (1900)؛ جاك لاكان، «كتابات» (1966).",
        "source_en": "Sigmund Freud, The Interpretation of Dreams (1900); Jacques Lacan, Écrits (1966).",
    },
    "marxist": {
        "ar": {
            "world": "العالم عند النقد الماركسي أن النص نتاج زمنه المادي: من يملك، ومن يعمل، ومن يُقرأ له. "
                     "الأيديولوجيا تعمل في النص كبديهيات لا تُناقش، لا كشعارات تُرفع.",
            "tools": [
                "اسأل عن العمل والمال في النص: من ينتج، ومن يأخذ، ومن لا يظهر في الحساب.",
                "اكشف البديهيات: ما الذي يعتبره النص طبيعيًا وهو تاريخي؟",
                "افحص من يقرأ النص أصلًا، ومن هو خارج قارئه المفترض.",
            ],
            "questions": [
                "من يعمل في نصي، ومن يحصل على ما يُنتج؟",
                "أي ترتيب اجتماعي يعرضه النص كأنه قدر لا اختيار؟",
                "لمن أكتب فعلًا، وما الذي أسلّمه له بلا سؤال؟",
            ],
        },
        "en": {
            "world": "For Marxist criticism a text is a product of its material time: who owns, who works, who is read. "
                     "Ideology works in the text as unargued common sense, not as a raised slogan.",
            "tools": [
                "Ask about work and money: who produces, who takes, who is left out of the account?",
                "Expose the obvious: what does the text treat as natural that is historical?",
                "Examine who actually reads the text, and who is outside its assumed reader.",
            ],
            "questions": [
                "Who works in my text, and who receives what is produced?",
                "Which social order does the text present as fate rather than choice?",
                "Whom do I really write for, and what do I hand them without asking?",
            ],
        },
        "source": "ماركس وإنجلز، «الأيديولوجيا الألمانية» (1846)؛ جورج لوكاتش، «التاريخ والوعي الطبقي» (1923)؛ تيري إيجلتون، «الماركسية والنقد الأدبي» (1976).",
        "source_en": "Marx and Engels, The German Ideology (1846); Georg Lukács, History and Class Consciousness (1923); Terry Eagleton, Marxism and Literary Criticism (1976).",
    },
    "new_historicism": {
        "ar": {
            "world": "العالم عند التاريخانية الجديدة شبكة خطابات: النص حدث بين أحداث، يشارك في تشكيل القوة "
                     "التي تحيط به، لا يعكسها فقط.",
            "tools": [
                "ضع النص بجانب وثيقة من زمنه: قانون، خطبة، عقد، خبر — وانظر ما يتشاركانه.",
                "ابحث عن الحد الذي يقف عنده النص: ما الذي لا يستطيع قوله في زمنه؟",
                "اقرأ الحاشية والشخصية الثانوية بقدر ما تقرأ البطل.",
            ],
            "questions": [
                "أي خطاب في زمن النص يقوّيه نصي أو يخفيه؟",
                "ما الذي كان النص مضطرًا إلى السكوت عنه؟",
                "من يمنح النص سلطة أن يُقال، ومن يحرم منها؟",
            ],
        },
        "en": {
            "world": "In new historicism the world is a web of discourses: a text is an event among events, "
                     "taking part in shaping the power around it rather than merely reflecting it.",
            "tools": [
                "Set the text beside a document from its time: a law, a sermon, a contract, a report.",
                "Find the line the text cannot cross: what could it not say in its time?",
                "Read the footnote and the minor character as closely as the hero.",
            ],
            "questions": [
                "Which discourse of its time does my text strengthen or hide?",
                "What was the text obliged to keep silent about?",
                "Who grants a text the authority to be said, and who is denied it?",
            ],
        },
        "source": "ستيفن غرينبلات، «تشكيل الذات في عصر النهضة» (1980).",
        "source_en": "Stephen Greenblatt, Renaissance Self-Fashioning (1980).",
    },
    "stylistics": {
        "ar": {
            "world": "العالم عند الأسلوبية أن الأسلوب اختيار: من بين بدائل اللغة يختار الكاتب واحدًا، "
                     "والاختيار قابل للوصف والعدّ، لا للانطباع فقط.",
            "tools": [
                "خُذ جملة من نصك واكتب لها ثلاث صيغ بديلة، ثم قل ماذا يخسر كل بديل.",
                "عدّ ما يتكرر: طول الجملة، الفعل أو الاسم، النفي أو الإثبات، الضمير.",
                "قارن نصك بنص كاتب تحبه في الموضوع نفسه، وسمِّ الفرق بلفظ لغوي لا بلفظ ذوق.",
            ],
            "questions": [
                "ما الاختيار اللغوي الذي يصنع صوتي، وهل هو مقصود؟",
                "أي عادة لغوية تتكرر عندي بلا وظيفة؟",
                "لو غيّرت الضمير أو الزمن، ما الذي يتغيّر في المعنى؟",
            ],
        },
        "en": {
            "world": "In stylistics style is choice: among the alternatives a language offers, the writer picks one, "
                     "and the choice can be described and counted, not only felt.",
            "tools": [
                "Take a sentence and write three alternatives, then say what each one loses.",
                "Count what repeats: sentence length, verbs or nouns, negation, pronouns.",
                "Compare your text with a writer you admire on the same subject, and name the difference in linguistic terms.",
            ],
            "questions": [
                "Which linguistic choice makes my voice, and is it deliberate?",
                "Which language habit of mine repeats with no function?",
                "If I change the pronoun or the tense, what changes in the meaning?",
            ],
        },
        "source": "شارل بالي، «بحث في الأسلوبية الفرنسية» (1909)؛ ميشيل ريفاتير، «مقالات في الأسلوبية البنيوية» (1971).",
        "source_en": "Charles Bally, Traité de stylistique française (1909); Michael Riffaterre, Essais de stylistique structurale (1971).",
    },
    "comparative": {
        "ar": {
            "world": "العالم عند الأدب المقارن أن الآداب تتحاور: نص يُترجم، يُقلَّد، يُرفض، يُعاد كتابته في لغة أخرى. "
                     "لا أدب جزيرة، والترجمة حدث ثقافي.",
            "tools": [
                "ابحث عن الأصل الذي يقف خلف تقنية تستخدمها: من أين وصلت إليك؟",
                "قارن نصين من لغتين في الموضوع نفسه، وسمِّ ما يخص الثقافة وما يخص الإنسان.",
                "اقرأ ترجمة لنصك إن وُجدت: ماذا تغيّر في الصوت والمعنى؟",
            ],
            "questions": [
                "أي تقليد أدبي أُعيد كتابته في نصي بلا أن أسمّيه؟",
                "ما الذي يخص لغتي وثقافتي في هذا النص، وما الذي يخص البشر عمومًا؟",
                "هل ما أعتبره عالميًا هو في الحقيقة محلي مترجَم؟",
            ],
        },
        "en": {
            "world": "In comparative literature literatures converse: a text is translated, imitated, refused, rewritten in another language. "
                     "No literature is an island, and translation is a cultural event.",
            "tools": [
                "Trace the origin behind a technique you use: where did it reach you from?",
                "Compare two texts from two languages on the same subject, and name what is cultural and what is human.",
                "Read a translation of your own text if one exists: what changed in voice and meaning?",
            ],
            "questions": [
                "Which literary tradition am I rewriting without naming it?",
                "What in this text belongs to my language and culture, and what belongs to people generally?",
                "Is what I take as universal actually local, translated?",
            ],
        },
        "source": "رينيه ويليك وأوستن وارن، «نظرية الأدب» (1949)؛ ماريوس فرانسوا جيار، «الأدب المقارن» (1951).",
        "source_en": "René Wellek and Austin Warren, Theory of Literature (1949); Marius-François Guyard, La littérature comparée (1951).",
    },
    "genre_theory": {
        "ar": {
            "world": "العالم عند نظرية الأجناس أن الجنس ليس قالبًا بل اتفاقًا متغيرًا بين كاتب وقارئ: "
                     "وعود تُقطع في أول صفحة، وتوقعات تُحقَّق أو تُخالف.",
            "tools": [
                "اكتب ما يوعد به نصك في أول فقرة: أي جنس يعلن نفسه؟",
                "اختر عُرفًا من عُرف الجنس واخرقه خرقة واحدة مفهومة.",
                "انظر كيف يتهجّن جنسك: ما الذي أخذه من جنس آخر؟",
            ],
            "questions": [
                "أي جنس يظن القارئ أنه يقرأه، ومتى أخذ يخالفه؟",
                "ما العُرف الذي أتبعه بلا حاجة؟",
                "هل التهجين في نصي إضافة أم تشتيت؟",
            ],
        },
        "en": {
            "world": "In genre theory a genre is not a mould but a changing agreement between writer and reader: "
                     "promises made on the first page, expectations met or broken.",
            "tools": [
                "Write what your text promises in its first paragraph: which genre announces itself?",
                "Pick one convention of the genre and break it once, understandably.",
                "See how your genre hybridises: what has it taken from another?",
            ],
            "questions": [
                "Which genre does the reader think they are reading, and when does it start to differ?",
                "Which convention am I following for no reason?",
                "Is the hybridity in my text an addition or a distraction?",
            ],
        },
        "source": "نورثروب فراي، «تشريح النقد» (1957)؛ ميخائيل باختين، «مشكلة أنواع الكلام» (1986).",
        "source_en": "Northrop Frye, Anatomy of Criticism (1957); Mikhail Bakhtin, The Problem of Speech Genres (1986).",
    },
    "arabic_mahjar": {
        "ar": {
            "world": "العالم عند أدب المهجر وطنان: وطن تُرك، ووطن يُبنى بالكتابة. اللغة تصير بيتًا، "
                     "والاغتراب يصير موضوعًا وصوتًا لا مجرد تفصيل سيرة.",
            "tools": [
                "اكتب عن المكان الذي لا تستطيع العودة إليه بوصفه تفصيلًا ماديًا: صوت، رائحة، طريق.",
                "اجعل اللغة نفسها غريبة: مفردة من وطن، ومفردة من منفى، في الجملة نفسها.",
                "افصل بين الحنين والتحليل: ما الذي أتذكره، وما الذي أضفته الذاكرة؟",
            ],
            "questions": [
                "أي وطن يكتبه نصي: الذي كان أم الذي أتمناه؟",
                "ما الذي تفعله الغربة في لغتي: تُفقرها أم تُغنيها؟",
                "لمن أوجّه نصي: لمن في الوطن أم لمن في المنفى؟",
            ],
        },
        "en": {
            "world": "In Mahjar writing there are two homelands: one left, one built by writing. Language becomes a house, "
                     "and exile becomes subject and voice, not a biographical detail.",
            "tools": [
                "Write about the place you cannot return to as a material detail: a sound, a smell, a road.",
                "Make the language itself foreign: one word from home, one from exile, in the same sentence.",
                "Separate longing from analysis: what do I remember, and what has memory added?",
            ],
            "questions": [
                "Which homeland does my text write: the one that was, or the one I wish?",
                "What does exile do to my language: impoverish it or enrich it?",
                "Whom do I address: those at home or those in exile?",
            ],
        },
        "source": "ميخائيل نعيمة، «الغربال» (1923)؛ جبران خليل جبران، «النبي» (1923).",
        "source_en": "Mikhail Naimy, al-Ghirbal (1923); Kahlil Gibran, The Prophet (1923).",
    },
    "arabic_free_verse": {
        "ar": {
            "world": "العالم عند الشعر الحر أن الوزن ليس قيدًا خارجيًا بل إيقاعًا داخليًا: السطر وحدة، "
                     "والتفعيلة تتحرك، والنَفَس هو ما يحدد الطول.",
            "tools": [
                "اقرأ السطر بصوت عالٍ واقطع حيث ينقطع نَفَسك، لا حيث ينتهي المعنى فقط.",
                "جرّب الموضوع نفسه في سطر شعري وفي فقرة نثرية، وانظر أيهما يحتمل.",
                "احتفظ بتفعيلة واحدة ظاهرة وأخفِ الباقي: الإيقاع يُسمَع ولا يُعَدّ.",
            ],
            "questions": [
                "أي إيقاع أسمعه في نصي، وهل هو مقصود أم عادة؟",
                "هل السطر ينتهي حيث يجب، أم حيث سهل عليّ؟",
                "ما الذي تضيفه القافية هنا: ضرورة أم ملء فراغ؟",
            ],
        },
        "en": {
            "world": "In free verse metre is not an external constraint but an inner rhythm: the line is the unit, "
                     "the foot moves, and breath sets the length.",
            "tools": [
                "Read the line aloud and break it where your breath breaks, not only where the meaning ends.",
                "Try the same subject as a verse line and as a prose paragraph, and see which it survives.",
                "Keep one visible foot and hide the rest: rhythm is heard, not counted.",
            ],
            "questions": [
                "What rhythm do I hear in my text, and is it chosen or habitual?",
                "Does the line end where it must, or where it was easy?",
                "What does rhyme add here: necessity or filler?",
            ],
        },
        "source": "نازك الملائكة، «قضايا الشعر المعاصر» (1962)؛ أدونيس، «مقدمة للشعر العربي» (1971).",
        "source_en": "Nazik al-Malaika, Qadaya al-shi'r al-mu'asir (1962); Adonis, Introduction to Arabic Poetry (1971).",
    },
    "cognitive": {
        "ar": {
            "world": "العالم عند الشعرية المعرفية أن القراءة فعل عقلي: الانتباه يختار، والذاكرة تربط، "
                     "والاستعارة تُنقل من مجال محسوس إلى مجال مجرّد.",
            "tools": [
                "افحص استعاراتك: من أي مجال حسّي أخذتها، وهل القارئ يعرف ذلك المجال؟",
                "اختبر الانتباه: ما أول ما يلتقطه القارئ في الفقرة؟ ضعه حيث تريده أن يكون.",
                "اجعل المجرّد محسوسًا: اكتب الفكرة كحركة أو وزن أو مسافة.",
            ],
            "questions": [
                "أي استعارة تحمل نصي، وهل يعرف قارئي مجالها الأصلي؟",
                "أين سيتشتت انتباه القارئ، ولماذا هناك؟",
                "هل أطلب من القارئ أن يتخيل ما لا صورة له؟",
            ],
        },
        "en": {
            "world": "In cognitive poetics reading is a mental act: attention selects, memory links, "
                     "and metaphor carries meaning from a bodily domain to an abstract one.",
            "tools": [
                "Examine your metaphors: which sensory domain do they come from, and does the reader know it?",
                "Test attention: what does the reader catch first in the paragraph? Put it where you want it.",
                "Make the abstract tangible: write the idea as movement, weight or distance.",
            ],
            "questions": [
                "Which metaphor carries my text, and does my reader know its source domain?",
                "Where will the reader's attention scatter, and why there?",
                "Am I asking the reader to imagine what has no image?",
            ],
        },
        "source": "روفين تسور، «نحو شعرية معرفية» (1992)؛ بيتر ستوكويل، «الشعرية المعرفية» (2002).",
        "source_en": "Reuven Tsur, Toward a Theory of Cognitive Poetics (1992); Peter Stockwell, Cognitive Poetics (2002).",
    },
    "translation_studies": {
        "ar": {
            "world": "العالم عند الدراسات الترجمية أن كل نص مترجم: بين لغتين، أو بين زمنين، أو بين قارئين. "
                     "الترجمة اختيار: ما يُنقل، وما يُحذف، وما يُقحَم.",
            "tools": [
                "اقرأ نصك كأنك تترجمه إلى لغة أخرى: ما الذي لا يُترجَم فيه؟",
                "حدّد ما هو محلي في نصك، وقرر: أشرحه أم أتركه للقارئ؟",
                "قارن نسختين من ترجمة عمل تعرفه، وسمِّ ما تغيّر في كل واحدة.",
            ],
            "questions": [
                "ما الذي في نصي لا يمكن أن يعبر إلى لغة أخرى بلا خسارة؟",
                "هل أكتب لقارئ محلي أم لقارئ مفترض عالمي؟",
                "ما الذي أضفته في الترجمة من ثقافتي بلا أن أقصد؟",
            ],
        },
        "en": {
            "world": "In translation studies every text is translated: between two languages, two times, two readerships. "
                     "Translation is choice: what is carried, what is dropped, what is forced in.",
            "tools": [
                "Read your text as if translating it into another language: what will not cross?",
                "Mark what is local in your text, then decide: explain it or leave it to the reader?",
                "Compare two translations of a work you know, and name what changed in each.",
            ],
            "questions": [
                "What in my text cannot cross into another language without loss?",
                "Do I write for a local reader or an assumed global one?",
                "What did I import from my own culture without meaning to?",
            ],
        },
        "source": "رومان ياكوبسون، «في الجوانب اللغوية للترجمة» (1959)؛ لورنس فينوتي، «شفافية المترجم» (1995).",
        "source_en": "Roman Jakobson, On Linguistic Aspects of Translation (1959); Lawrence Venuti, The Translator's Invisibility (1995).",
    },
}
