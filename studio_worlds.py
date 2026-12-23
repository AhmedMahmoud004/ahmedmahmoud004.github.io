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
    "semiotics": {
        "ar": {
            "world": "العالم عند السيميائية علامات: كل شيء يحمل دلالة لأنه يحيل إلى غيره، والمعنى نتيجة قراءة لا خاصية في الشيء. النص نسيج علامات، والقارئ طرف في إنتاجها.",
            "tools": [
                "افصل الدال عن المدلول في أهم لفظة في نصك، ثم ابحث عن دال آخر يحمل المدلول نفسه.",
                "عدّ العلامات الثقافية في المشهد: الملابس، المكان، الأسماء، الوقت، واسأل ماذا تقول بغير أن تُقال.",
                "اختبر ما يحدث للمعنى لو غيّرت علامة واحدة في المشهد وأبقيت الباقي.",
            ],
            "questions": [
                "إلى ماذا يحيل هذا التفصيل في نصي، ولمن يحيل؟",
                "هل دلالة المشهد واضحة لأنها مكتوبة، أم لأن القارئ يفترضها؟",
                "أي علامة أكررها حتى صارت غير مرئية؟",
            ],
        },
        "en": {
            "world": "For semiotics the world is signs: everything means because it points elsewhere, and meaning is a reading rather than a property of the thing. A text is a web of signs, and the reader is part of producing it.",
            "tools": [
                "Separate signifier from signified in your key word, then find another signifier carrying the same signified.",
                "Count the cultural signs in a scene: clothes, place, names, time, and ask what they say without saying it.",
                "Test what happens to the meaning if you change one sign in the scene and keep the rest.",
            ],
            "questions": [
                "What does this detail in my text point to, and for whom?",
                "Is the scene's meaning written, or only assumed by the reader?",
                "Which sign do I repeat until it became invisible?",
            ],
        },
        "source": "تشارلز ساندرز بيرس، كتاباته عن العلامة؛ أومبرتو إيكو، «نظرية التأويل» (1990).",
        "source_en": "Charles Sanders Peirce, writings on the sign; Umberto Eco, The Limits of Interpretation (1990).",
    },
    "pragmatics": {
        "ar": {
            "world": "العالم عند التداولية أفعال: الكلام يفعل شيئًا — يَعِد، يأمر، يعتذر، يكشف. المعنى يتحدد بمقام القول وبالقصد وبما يفترضه المتكلم في مستمعه.",
            "tools": [
                "حدّد الفعل الذي تريده من كل مشهد: هل أُخبر، أم أُقنع، أم أُغيّر موقفًا؟",
                "اكتب الجملة نفسها لثلاثة مقامات مختلفة، ولاحظ ما يجب أن يتغيّر فيها.",
                "افحص الافتراضات المسبقة في حوارك: ما الذي يفترضه المتكلم بلا أن يقوله؟",
            ],
            "questions": [
                "ماذا أريد أن يفعل القارئ بعد هذه الفقرة بالضبط؟",
                "ما الذي يفترضه نصي عن قارئه، وهل الافتراض في محله؟",
                "أي جملة تقول أكثر مما تقصد، وأخرى تقول أقل؟",
            ],
        },
        "en": {
            "world": "For pragmatics the world is acts: speech does something — promises, orders, apologises, reveals. Meaning is fixed by situation, intention, and what the speaker assumes of the listener.",
            "tools": [
                "Name the act you want from each scene: to inform, to persuade, or to change a position?",
                "Write the same sentence for three different situations and note what must change.",
                "Examine presuppositions in your dialogue: what does the speaker assume without saying it?",
            ],
            "questions": [
                "What exactly do I want the reader to do after this paragraph?",
                "What does my text assume about its reader, and is the assumption fair?",
                "Which sentence says more than I mean, and which says less?",
            ],
        },
        "source": "جون أوستن، «كيف نفعل الأشياء بالكلمات» (1962)؛ جون سيرل، «أفعال الكلام» (1969).",
        "source_en": "J. L. Austin, How to Do Things with Words (1962); John Searle, Speech Acts (1969).",
    },
    "narratology_anglo": {
        "ar": {
            "world": "العالم عند السرديات الأنجلوأمريكية علاقة بين مؤلف ضمني وقارئ: النص بلاغة تُوجّه الحكم والانحياز والمسافة. الراوي ليس محايدًا، والسخرية مسافة تُبنى بعناية.",
            "tools": [
                "حدّد أين يريد الراوي من القارئ أن يقف: مع من، وضد من؟",
                "اختبر المسافة: هل نعرف ما تشعر به الشخصية أم نُحكم عليها من خارج؟",
                "اقرأ مشهدًا واحدًا بافتراض أن الراوي كاذب، وسجّل ما يتغيّر في المعنى.",
            ],
            "questions": [
                "أي حكم أريد من القارئ أن يصدره، ومتى أصدره بالفعل؟",
                "هل أثق براويي؟ ولماذا يثق به القارئ أو لا يثق؟",
                "أين أضحك القارئ على شخصية كنت أنوي أن أرحمها؟",
            ],
        },
        "en": {
            "world": "For Anglo-American narratology the world is a relation between an implied author and a reader: the text is rhetoric that steers judgement, allegiance and distance. The narrator is never neutral.",
            "tools": [
                "Decide where the narrator wants the reader to stand: with whom, against whom?",
                "Test the distance: do we know what the character feels, or only judge them from outside?",
                "Read one scene assuming the narrator is lying, and record what changes.",
            ],
            "questions": [
                "What judgement do I want from the reader, and when do they actually make it?",
                "Do I trust my narrator, and why would the reader trust or distrust them?",
                "Where do I make the reader laugh at a character I meant to pity?",
            ],
        },
        "source": "واين بوث، «بلاغة الرواية» (1961)؛ جيرالد برنس، «قاموس السرديات» (1987).",
        "source_en": "Wayne Booth, The Rhetoric of Fiction (1961); Gerald Prince, A Dictionary of Narratology (1987).",
    },
    "postmodern": {
        "ar": {
            "world": "العالم عند ما بعد الحداثة بلا مركز ولا سردية كبرى تُفسّره: الحقيقة متعددة، والتاريخ قابل لإعادة الكتابة، والنص يعرف أنه نص. اللعب هنا موقف معرفي لا زخرفة.",
            "tools": [
                "أدخل نصًا آخر في نصك بوعي، واجعل التناص ظاهرًا لا مخفيًا.",
                "امزج جنسين في فصل واحد، ودع القارئ يحس بالخياطة بينهما.",
                "اكتب نهاية تعرف أنها نهاية، واتركها تسأل عن نفسها.",
            ],
            "questions": [
                "أي سردية كبرى أفترضها في نصي بلا أن أنتبه؟",
                "ما الذي يخسره النص لو صدّقناه حرفيًا؟",
                "هل اللعب يخدم السؤال، أم يهرب منه؟",
            ],
        },
        "en": {
            "world": "For postmodernism the world has no centre and no grand narrative to explain it: truth is plural, history is rewritable, and the text knows it is a text. Play is an epistemic stance, not decoration.",
            "tools": [
                "Bring another text into yours knowingly, and let the intertext show rather than hide.",
                "Mix two genres in one chapter and let the reader feel the seam.",
                "Write an ending that knows it is an ending, and let it question itself.",
            ],
            "questions": [
                "Which grand narrative do I assume without noticing?",
                "What does the text lose if we take it literally?",
                "Does the play serve the question, or run from it?",
            ],
        },
        "source": "جان فرانسوا ليوتار، «الوضع ما بعد الحداثي» (1979)؛ ليندا هاتشون، «شعرية ما بعد الحداثة» (1988).",
        "source_en": "Jean-François Lyotard, The Postmodern Condition (1979); Linda Hutcheon, A Poetics of Postmodernism (1988).",
    },
    "cultural": {
        "ar": {
            "world": "العالم عند النقد الثقافي علاقات سلطة تُنتَج في الثقافة اليومية: من يُرى، ومن يُسكت، وما يُقدَّم كطبيعي. النص جزء من خطاب أوسع، لا جزيرة مستقلة.",
            "tools": [
                "اسأل: من غائب عن هذا المشهد، وماذا يعني غيابه؟",
                "ابحث عن الكلمة التي تبدو بديهية في نصك، وتتبّع من أين جاءت.",
                "اقرأ نصك كأنه يُنشر في زمن آخر، وسجّل ما يتغيّر في حكمه.",
            ],
            "questions": [
                "أي خطاب أكرّره في نصي بغير أن أقصد؟",
                "من يملك الوقت والصوت في هذا العالم الذي أكتبه؟",
                "ماذا يُقدَّم في نصي على أنه طبيعي، ولمن هذا التقديم؟",
            ],
        },
        "en": {
            "world": "For cultural criticism the world is power produced in everyday culture: who is seen, who is silenced, what passes as natural. A text is part of a wider discourse, not an island.",
            "tools": [
                "Ask who is absent from the scene, and what that absence does.",
                "Find the word in your text that seems obvious, and trace where it came from.",
                "Read your text as if published in another era, and note how its judgement shifts.",
            ],
            "questions": [
                "Which discourse am I repeating without intending to?",
                "Who holds time and voice in the world I am writing?",
                "What does my text present as natural, and for whom?",
            ],
        },
        "source": "ريموند ويليامز، «الثقافة والمجتمع» (1958)؛ ستيوارت هول، أعماله في التمثيل والخطاب.",
        "source_en": "Raymond Williams, Culture and Society (1958); Stuart Hall, work on representation and discourse.",
    },
    "ecocriticism": {
        "ar": {
            "world": "العالم عند النقد الإيكولوجي شبكة متصلة لا خلفية للأحداث: المكان كائن له تاريخ، والإنسان عنصر في المنظومة لا مركزها. النص يُقرأ بحسب ما يفعله بالبيئة التي يتحدث عنها.",
            "tools": [
                "أعطِ المكان سطرًا يصف حاله لا ديكوره: ما الذي تغيّر فيه قبل أن يصل إليه أحد؟",
                "اسأل عن كل كائن غير بشري في المشهد: هل هو فاعل أم زينة؟",
                "اقرأ وصفك واحذف كل صفة تجميلية، ولاحظ ما يبقى من المكان.",
            ],
            "questions": [
                "هل المكان في نصي خلفية أم طرف في الحدث؟",
                "ماذا يقول نصي عن الماء والهواء والأرض بغير أن يذكرها؟",
                "أي حياة غير بشرية أسكتها نصي؟",
            ],
        },
        "en": {
            "world": "For ecocriticism the world is a connected web, not a backdrop: place has a history, and the human is one element rather than the centre. A text is read by what it does to the environment it speaks of.",
            "tools": [
                "Give the place a line describing its own state, not its décor: what changed before anyone arrived?",
                "Ask of every non-human in the scene: agent or ornament?",
                "Read your description, cut every decorative adjective, and see what remains of the place.",
            ],
            "questions": [
                "Is place in my text a backdrop or a party to the event?",
                "What does my text say about water, air and land without naming them?",
                "Which non-human life has my text silenced?",
            ],
        },
        "source": "تشيريل جلوتفيلتي وهارولد فروم، «النقد الإيكولوجي» (1996)؛ لورانس بيويل، «الإيكولوجية البيئية» (1999).",
        "source_en": "Cheryll Glotfelty & Harold Fromm, The Ecocriticism Reader (1996); Lawrence Buell, The Environmental Imagination (1999).",
    },
    "arabic_modern": {
        "ar": {
            "world": "العالم عند المناهج العربية الحديثة تراث يُقرأ بعين ناقدة: ليس نقلاً ولا قطعًا، بل مساءلة لما قيل وكيف قيل. النص الجديد يُقاس بموقعه من هذا التراث لا بمدى مشابهته له.",
            "tools": [
                "ارجع إلى أصل عربي واحد في موضوع نصك، واكتب ما يوافقه وما يخالفه.",
                "افصل بين ما هو قديم في نصك لأنه أصيل، وما هو قديم لأنه عادة.",
                "اقرأ مسودتك بصوت عالٍ، واسأل: هل هذه لغتي أم لغة كُتبت قبلي؟",
            ],
            "questions": [
                "ما موقفي من التراث الذي أكتب داخله؟",
                "أي حكم نقدي أكرّره لأني سمعته، لا لأني فحصته؟",
                "ما الذي أضيفه إلى ما قيل، وما الذي أكرره فقط؟",
            ],
        },
        "en": {
            "world": "For modern Arabic criticism the world is a tradition read critically: neither copied nor cut off, but questioned in what was said and how. A new text is measured by its position within that tradition, not by resemblance to it.",
            "tools": [
                "Go back to one Arabic source on your subject and write what it agrees with and what it contradicts.",
                "Separate what is old in your text because it is rooted from what is old because it is habit.",
                "Read your draft aloud and ask: is this my language, or language written before me?",
            ],
            "questions": [
                "Where do I stand in the tradition I write within?",
                "Which critical judgement do I repeat because I heard it rather than tested it?",
                "What do I add to what was said, and what do I merely restate?",
            ],
        },
        "source": "طه حسين، «في الأدب الجاهلي» (1927)؛ محمد مندور، «النقد المنهجي عند العرب» (1955)؛ شكري عياد، «موسوعة النقد الأدبي».",
        "source_en": "Taha Hussein, On Pre-Islamic Literature (1927); Muhammad Mandur, Methodical Criticism among the Arabs (1955); Shukri Ayyad, Encyclopedia of Literary Criticism.",
    },
    "arabic_classical": {
        "ar": {
            "world": "العالم عند نظريات السرد العربي القديم بلاغة تُبنى بالتفصيل: الحكاية تُحكم بالمقابلة والتشبيه وحسن الابتداء، والقيمة في الصنعة التي تُخفي نفسها. الحكاية عندهم بنية تُقاس، لا انفعال يُترك.",
            "tools": [
                "افتح نصك بمقابلة واحدة واضحة بين حالين، ثم اتركها تتضح على مهل.",
                "اقرأ مشهدًا وصفًا وقصّر الجمل، ثم أطلها، وانظر أي الإيقاعين يخدم الحدث.",
                "احذف كل تشبيه لا يضيف معنى جديدًا، وأبقِ ما يفتح صورة.",
            ],
            "questions": [
                "هل بداية نصي تفتح بابًا أم تشرح ما سيأتي؟",
                "أي صورة في نصي تكرر ما قبلها بغير إضافة؟",
                "لو حكى راوٍ قديم هذا الحدث، ما الذي كان سيحذفه أولًا؟",
            ],
        },
        "en": {
            "world": "For classical Arabic narrative theory the world is rhetoric built in detail: a tale is governed by parallelism, simile and a well-made opening, and value lies in craft that hides itself. Narrative is a structure to be measured, not a feeling left loose.",
            "tools": [
                "Open your text with one clear parallel between two states, and let it unfold slowly.",
                "Read a descriptive scene with short sentences, then long, and see which rhythm serves the event.",
                "Cut every simile that adds no new meaning, and keep the ones that open an image.",
            ],
            "questions": [
                "Does my opening open a door, or explain what comes next?",
                "Which image in my text repeats what precedes it without adding anything?",
                "If an old narrator told this event, what would they cut first?",
            ],
        },
        "source": "قدامة بن جعفر، «نقد النثر»؛ ابن طباطبا، «عيار الشعر»؛ عبد الفتاح كيليطو، «العين والإبرة» (1992)؛ سعيد يقطين، أعماله في السرد العربي.",
        "source_en": "Qudama ibn Ja'far, Naqd al-Nathr; Ibn Tabataba, Iyar al-Shi'r; Abdelfattah Kilito, The Eye and the Needle (1992); Said Yaktine, work on Arabic narrative.",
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

import studio_worlds_extra as _extra

WORLDS.update(_extra.WORLDS_EXTRA)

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
