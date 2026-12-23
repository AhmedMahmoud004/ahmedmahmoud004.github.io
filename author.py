# -*- coding: utf-8 -*-
"""صاحب الموقع: اسمه بكل صيغه ولغاته، وصفحة التعريف به، وبيانات Person.

الصفحة تُبنى من الكود لا من قاعدة البيانات (مثل صفحتي «تعلّم البرمجة» و«كود
المشروع»)، فتظهر في النسختين: تطبيق Flask والنسخة الثابتة، وبكل لغات الموقع.
"""
import re
import unicodedata

from html import escape

LATIN = "Ahmed Mahmoud"
LATIN_FULL = "Ahmed Mahmoud Abdelmaksoud"
ARABIC = "أحمد محمود"
ARABIC_FULL = "أحمد محمود عبد المقصود"

# الاسم بالحروف الأصلية لكل لغة من لغات الموقع
NAMES = {
    "ar": "أحمد محمود",
    "en": "Ahmed Mahmoud",
    "fr": "Ahmed Mahmoud",
    "de": "Ahmed Mahmoud",
    "es": "Ahmed Mahmoud",
    "it": "Ahmed Mahmoud",
    "pt": "Ahmed Mahmoud",
    "nl": "Ahmed Mahmoud",
    "sv": "Ahmed Mahmoud",
    "ro": "Ahmed Mahmoud",
    "vi": "Ahmed Mahmoud",
    "id": "Ahmed Mahmoud",
    "sw": "Ahmed Mahmoud",
    "ha": "Ahmed Mahmoud",
    "pl": "Ahmed Mahmud",
    "cs": "Ahmed Mahmud",
    "tr": "Ahmed Mahmud",
    "ru": "Ахмед Махмуд",
    "uk": "Ахмед Махмуд",
    "fa": "احمد محمود",
    "ur": "احمد محمود",
    "he": "אחמד מחמוד",
    "el": "Αχμέντ Μαχμούντ",
    "hi": "अहमद महमूद",
    "bn": "আহমেদ মাহমুদ",
    "zh": "艾哈迈德·马哈茂德",
    "ja": "アハメド・マフムード",
    "ko": "아흐메드 마흐무드",
    "th": "อาเหม็ด มาห์มูด",
    "am": "አህመድ መህሙድ",
}

RTL_LANGS = ("ar", "fa", "he", "ur")

# كل الصيغ التي يجب أن يجدها بحث الموقع
ALIASES = [
    ARABIC,
    ARABIC_FULL,
    "أحمد محمود عبدالمقصود",
    "أحمد محمود عبد المقصود أحمد",
    "أحمد محمود 2005",
    "احمد محمود",
    "احمد محمود 2005",
    "احمد محمود عبد المقصود",
    LATIN,
    LATIN_FULL,
    LATIN + " 2005",
    "Ahmad Mahmoud",
    "Ahmad Mahmoud 2005",
    "Ahmed Mahmud",
    "Ahmad Mahmud",
    "Ahmed Mahmoud Abd El-Maksoud",
    "Ahmed Mahmoud Abd El Maksoud",
    "Ahmed Mahmoud Abdel Maksoud",
    "Ahmed Mahmoud Abdel-Maksoud",
    "Ahmed Mahmoud Abdelmaksoud Ahmed",
]

for _code, _name in NAMES.items():
    if _name not in ALIASES:
        ALIASES.append(_name)

_EXTRA_ALIASES = [
    "Ахмед Махмуд Абдельмаксуд",
    "Ахмад Махмуд",
    "Ахмед Махмуд 2005",
    "احمد محمود ۲۰۰۵",
    "艾哈迈德 马哈茂德",
    "艾哈迈德·马哈茂德 2005",
    "アハメド マフムード",
    "아흐메드 마흐무드 2005",
    "אחמד מחמוד 2005",
    "Αχμέντ Μαχμούντ 2005",
    "अहमद महमूद 2005",
    "আহমেদ মাহমুদ 2005",
    "อาเหม็ด มาห์มูด 2005",
    "አህመድ መህሙድ 2005",
]
ALIASES.extend(_EXTRA_ALIASES)

# صيغ الاسم القصير مع السنة: «أحمد 2005» وما يقابلها بكل حرف وأرقام.
_SHORT_YEAR = [
    "أحمد 2005",
    "أحمد ٢٠٠٥",
    "احمد 2005",
    "احمد ٢٠٠٥",
    "Ahmed 2005",
    "Ahmad 2005",
    "AHMED 2005",
    "AHMAD 2005",
    "Ahmed ٢٠٠٥",
    "Ахмед 2005",
    "Ахмад 2005",
    "אחמד 2005",
    "Αχμέντ 2005",
    "अहमद 2005",
    "আহমেদ 2005",
    "艾哈迈德 2005",
    "アハメド 2005",
    "아흐메드 2005",
    "อาเหม็ด 2005",
    "አህመድ 2005",
    "احمد ۲۰۰۵",
    "أحمد محمود ٢٠٠٥",
    "احمد محمود ٢٠٠٥",
]
_FULL_YEAR = [
    "أحمد محمود عبد المقصود 2005",
    "أحمد محمود عبد المقصود أحمد 2005",
    "أحمد محمود عبدالمقصود 2005",
    "احمد محمود عبد المقصود 2005",
    "Ahmed Mahmoud Abdelmaksoud Ahmed 2005",
    "Ahmed Mahmoud Abdelmaksoud 2005",
    "Ahmed Mahmoud Abdel Maksoud 2005",
    "Ahmad Mahmoud 2005",
]
for _alias in _FULL_YEAR:
    if _alias not in ALIASES:
        ALIASES.append(_alias)

for _alias in _SHORT_YEAR:
    if _alias not in ALIASES:
        ALIASES.append(_alias)

TOPICS_AR = "تكنولوجيا الكفيف المصري، تقنيات المكفوفين، قارئ الشاشة، NVDA، طريقة برايل، إتاحة، مصر"
TOPICS_EN = "Egyptian Blind Technology, blind technology, screen reader, NVDA, Braille, accessibility, Egypt"

_AR_MARKS = re.compile(r"[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u0640]")
_NON_WORD = re.compile(r"[^\w\s]+", re.UNICODE)


def norm(text):
    """تطبيع نص للمقارنة: حروف موحّدة، بلا تشكيل ولا علامات ولا مسافات زائدة."""
    value = unicodedata.normalize("NFKC", text or "").lower()
    value = _AR_MARKS.sub("", value)
    for old, new in (
        ("أ", "ا"),
        ("إ", "ا"),
        ("آ", "ا"),
        ("ٱ", "ا"),
        ("ى", "ي"),
        ("ئ", "ي"),
        ("ؤ", "و"),
        ("ة", "ه"),
        ("ۀ", "ه"),
        ("\u06a9", "\u0643"),
        ("\u06cc", "\u064a"),
    ):
        value = value.replace(old, new)
    value = _NON_WORD.sub(" ", value)
    return " ".join(value.split())


_NORM_ALIASES = [norm(item) for item in ALIASES]


def matches(query):
    """هل الاستعلام هو أحد صيغ الاسم؟"""
    q = norm(query)
    if not q:
        return False
    tokens = q.split()
    for alias in _NORM_ALIASES:
        if q == alias:
            return True
        alias_tokens = alias.split()
        if len(tokens) <= len(alias_tokens) and all(t in alias_tokens for t in tokens):
            return True
    return False


def name(lang):
    return NAMES.get(lang, LATIN)


def _has_name(text):
    flat = norm(text)
    return bool(flat) and norm(name("ar")) in flat or norm(LATIN) in norm(text)


def title_with_name(title, lang):
    """يضيف اسم صاحب الموقع إلى عنوان الصفحة مرة واحدة."""
    if not title:
        return name(lang)
    flat = norm(title)
    for candidate in (name(lang), ARABIC, LATIN):
        needle = norm(candidate)
        if needle and needle in flat:
            return title
    return "%s · %s" % (title, name(lang))


def description_with_name(description, lang):
    if not description:
        return name(lang)
    if norm(LATIN) in norm(description) or norm(ARABIC) in norm(description):
        return description
    native = name(lang)
    suffix = native if native == LATIN else "%s · %s" % (native, LATIN)
    return "%s — %s" % (description, suffix)


PHONE_FORMS = (
    "+201119085934",
    "00201119085934",
    "01119085934",
    "0111 908 5934",
    "201119085934",
)
EMAIL = "almhtrflltqnyt96@gmail.com"
ADDRESS_AR = "القلج، الخانكة، القليوبية، مصر"
ADDRESS_EN = "El-Qalag, El-Khanka, Qalyubia, Egypt"


def site_name_forms():
    """اسم الموقع بكل اللغات المدعومة، عربي وإنجليزي الأول."""
    import site_names

    seen = []
    for code in ("ar", "en"):
        name = site_names.SITE_NAMES.get(code)
        if name and name not in seen:
            seen.append(name)
    for name in site_names.SITE_NAMES.values():
        if name not in seen:
            seen.append(name)
    return seen


def contact_forms():
    return list(PHONE_FORMS) + [EMAIL, ADDRESS_AR, ADDRESS_EN]


def keywords():
    """كل صيغ الاسم واسم الموقع والتواصل والموضوعات، لوسم keywords."""
    seen = []
    for item in list(ALIASES) + site_name_forms() + contact_forms() + [TOPICS_AR, TOPICS_EN]:
        for part in (item,):
            if part and part not in seen:
                seen.append(part)
    return "، ".join(seen)


TEXT = {
    "ar": {
        "label": "صاحب الموقع",
        "lead": "أحمد محمود، صاحب موقع تكنولوجيا الكفيف المصري.",
        "h_about": "نبذة",
        "about": [
            "طالب في السنة الرابعة بقسم اللغة العربية وآدابها بكلية الألسن، جامعة عين شمس. كفيف، ويعتمد في الدراسة والعمل على قارئ الشاشة NVDA.",
            "يهتم بالتقنيات المساعدة للمكفوفين، وباللغة العربية واللسانيات والمعاجم، وبالترجمة، وبالبرمجة وتطوير الويب.",
            "أنشأ هذا الموقع ليكون مساحة عربية تُشرح فيها تقنيات المكفوفين: قارئات الشاشة، وطريقة برايل، وأدوات الدراسة والعمل، وكيف تُبنى المواقع والبرامج بحيث تعمل مع قارئ الشاشة.",
        ],
        "h_names": "صيغ الاسم",
        "names_hint": "بهذه الصيغ يمكن أن تجد صاحب الموقع، في بحث الموقع وفي محركات البحث.",
        "h_links": "روابط",
        "link_home": "الصفحة الرئيسية",
        "link_contact": "تواصل مع صاحب الموقع",
        "link_repo": "كود المشروع على GitHub",
        "link_app": "نسخة PythonAnywhere",
        "link_download": "تطبيق الأندرويد",
        "link_facebook": "صفحة فيسبوك",
        "footer_link": "صاحب الموقع: أحمد محمود",
        "home_link": "أحمد محمود، صاحب الموقع: نبذة عنه",
        "result_title": "أحمد محمود، صاحب الموقع",
        "result_snippet": "نبذة عن أحمد محمود، صاحب موقع تكنولوجيا الكفيف المصري: طالب أدب عربي بكلية الألسن، ومهتم بالتقنيات المساعدة واللغة العربية والترجمة والبرمجة.",
        "lang_note": "",
    },
    "en": {
        "label": "site owner",
        "lead": "Ahmed Mahmoud, the owner of Egyptian Blind Technology.",
        "h_about": "About",
        "about": [
            "Fourth-year student of Arabic Language and Literature at the Faculty of Al-Alsun, Ain Shams University, Cairo. Blind, and works and studies with the NVDA screen reader.",
            "Interested in assistive technology for blind people, in Arabic language, linguistics and lexicography, in translation, and in programming and web development.",
            "He built this site as an Arabic space explaining blind technology: screen readers, Braille, study and work tools, and how to build sites and programs that work with a screen reader.",
        ],
        "h_names": "Name forms",
        "names_hint": "These are the forms in which the site owner can be found, in the site search and in search engines.",
        "h_links": "Links",
        "link_home": "Home page",
        "link_contact": "Contact the site owner",
        "link_repo": "Project code on GitHub",
        "link_app": "PythonAnywhere copy",
        "link_download": "Android app",
        "link_facebook": "Facebook page",
        "footer_link": "Site owner: Ahmed Mahmoud",
        "home_link": "Ahmed Mahmoud, the site owner: about him",
        "result_title": "Ahmed Mahmoud, the site owner",
        "result_snippet": "About Ahmed Mahmoud, owner of Egyptian Blind Technology: an Arabic-literature student at Al-Alsun, interested in assistive technology, Arabic, translation and programming.",
        "lang_note": "",
    },
    "fr": {
        "label": "propriétaire du site",
        "lead": "Ahmed Mahmoud, propriétaire de Technologie pour les aveugles égyptiens.",
        "h_about": "Présentation",
        "about": [
            "Étudiant en quatrième année de langue et littérature arabes à la faculté Al-Alsun de l'université Ain Shams, au Caire. Non-voyant, il travaille et étudie avec le lecteur d'écran NVDA.",
            "Intéressé par les technologies d'assistance pour les personnes aveugles, par la langue arabe, la linguistique et la lexicographie, par la traduction, ainsi que par la programmation et le développement web.",
            "Il a créé ce site comme un espace arabe qui explique les technologies pour les aveugles : lecteurs d'écran, braille, outils d'étude et de travail, et la manière de construire des sites et des logiciels compatibles avec un lecteur d'écran.",
        ],
        "h_names": "Formes du nom",
        "names_hint": "Le propriétaire du site peut être trouvé sous ces formes, dans la recherche du site et dans les moteurs de recherche.",
        "h_links": "Liens",
        "link_home": "Page d'accueil",
        "link_contact": "Contacter le propriétaire du site",
        "link_repo": "Code du projet sur GitHub",
        "link_app": "Copie PythonAnywhere",
        "link_download": "Application Android",
        "link_facebook": "Page Facebook",
        "footer_link": "Propriétaire du site : Ahmed Mahmoud",
        "home_link": "Ahmed Mahmoud, propriétaire du site : présentation",
        "result_title": "Ahmed Mahmoud, propriétaire du site",
        "result_snippet": "Présentation d'Ahmed Mahmoud, propriétaire de Technologie pour les aveugles égyptiens : étudiant en lettres arabes à Al-Alsun, intéressé par les technologies d'assistance, la langue arabe, la traduction et la programmation.",
        "lang_note": "",
    },
    "de": {
        "label": "Betreiber der Website",
        "lead": "Ahmed Mahmoud, Betreiber von Technologie für blinde Ägypter.",
        "h_about": "Über ihn",
        "about": [
            "Student im vierten Studienjahr für arabische Sprache und Literatur an der Fakultät Al-Alsun der Universität Ain Shams in Kairo. Er ist blind und arbeitet und studiert mit dem Screenreader NVDA.",
            "Interessiert an assistiven Technologien für blinde Menschen, an arabischer Sprache, Linguistik und Lexikografie, an Übersetzung sowie an Programmierung und Webentwicklung.",
            "Er hat diese Website als arabischsprachigen Ort aufgebaut, der Technik für blinde Menschen erklärt: Screenreader, Braille, Werkzeuge für Studium und Beruf, und wie man Websites und Programme baut, die mit einem Screenreader funktionieren.",
        ],
        "h_names": "Namensformen",
        "names_hint": "Unter diesen Formen ist der Betreiber der Website zu finden, in der Suche der Website und in Suchmaschinen.",
        "h_links": "Links",
        "link_home": "Startseite",
        "link_contact": "Kontakt zum Betreiber",
        "link_repo": "Projektcode auf GitHub",
        "link_app": "PythonAnywhere-Fassung",
        "link_download": "Android-App",
        "link_facebook": "Facebook-Seite",
        "footer_link": "Betreiber der Website: Ahmed Mahmoud",
        "home_link": "Ahmed Mahmoud, Betreiber der Website: über ihn",
        "result_title": "Ahmed Mahmoud, Betreiber der Website",
        "result_snippet": "Über Ahmed Mahmoud, Betreiber von Technologie für blinde Ägypter: Student der arabischen Literatur in Al-Alsun, interessiert an assistiver Technik, arabischer Sprache, Übersetzung und Programmierung.",
        "lang_note": "",
    },
    "es": {
        "label": "responsable del sitio",
        "lead": "Ahmed Mahmoud, responsable de Tecnología para ciegos egipcios.",
        "h_about": "Presentación",
        "about": [
            "Estudiante de cuarto año de Lengua y Literatura Árabes en la Facultad de Al-Alsun de la Universidad Ain Shams, en El Cairo. Es ciego y trabaja y estudia con el lector de pantalla NVDA.",
            "Le interesan las tecnologías de apoyo para personas ciegas, la lengua árabe, la lingüística y la lexicografía, la traducción, y la programación y el desarrollo web.",
            "Creó este sitio como un espacio en árabe que explica la tecnología para personas ciegas: lectores de pantalla, braille, herramientas de estudio y trabajo, y cómo construir sitios y programas que funcionen con un lector de pantalla.",
        ],
        "h_names": "Formas del nombre",
        "names_hint": "Con estas formas se puede encontrar al responsable del sitio, en la búsqueda del sitio y en los buscadores.",
        "h_links": "Enlaces",
        "link_home": "Página principal",
        "link_contact": "Contactar con el responsable del sitio",
        "link_repo": "Código del proyecto en GitHub",
        "link_app": "Copia en PythonAnywhere",
        "link_download": "Aplicación para Android",
        "footer_link": "Responsable del sitio: Ahmed Mahmoud",
        "home_link": "Ahmed Mahmoud, responsable del sitio: presentación",
        "result_title": "Ahmed Mahmoud, responsable del sitio",
        "result_snippet": "Presentación de Ahmed Mahmoud, responsable de Tecnología para ciegos egipcios: estudiante de letras árabes en Al-Alsun, interesado en tecnologías de apoyo, lengua árabe, traducción y programación.",
        "lang_note": "",
    },
    "ru": {
        "label": "владелец сайта",
        "lead": "Ахмед Махмуд, владелец сайта «Технологии для незрячих Египта».",
        "h_about": "О нём",
        "about": [
            "Студент четвёртого курса отделения арабского языка и литературы факультета Аль-Альсун Каирского университета Айн-Шамс. Он незрячий и работает и учится с программой экранного доступа NVDA.",
            "Интересуется вспомогательными технологиями для незрячих, арабским языком, языкознанием и лексикографией, переводом, а также программированием и веб-разработкой.",
            "Он создал этот сайт как арабское пространство, где объясняются технологии для незрячих: экранные дикторы, брайль, инструменты для учёбы и работы, и то, как строить сайты и программы, работающие с экранным диктором.",
        ],
        "h_names": "Формы имени",
        "names_hint": "По этим формам владельца сайта можно найти в поиске по сайту и в поисковых системах.",
        "h_links": "Ссылки",
        "link_home": "Главная страница",
        "link_contact": "Связаться с владельцем сайта",
        "link_repo": "Код проекта на GitHub",
        "link_app": "Копия на PythonAnywhere",
        "link_download": "Приложение для Android",
        "footer_link": "Владелец сайта: Ахмед Махмуд",
        "home_link": "Ахмед Махмуд, владелец сайта: о нём",
        "result_title": "Ахмед Махмуд, владелец сайта",
        "result_snippet": "Об Ахмеде Махмуде, владельце сайта «Технологии для незрячих Египта»: студент арабской филологии в Аль-Альсун, интересуется вспомогательными технологиями, арабским языком, переводом и программированием.",
        "lang_note": "",
    },
    "fa": {
        "label": "صاحب سایت",
        "lead": "احمد محمود، صاحب سایت فناوری نابینایان مصر.",
        "h_about": "درباره او",
        "about": [
            "دانشجوی سال چهارم رشته زبان و ادبیات عربی در دانشکده الالسن دانشگاه عین شمس قاهره است. نابیناست و با صفحه‌خوان NVDA کار و مطالعه می‌کند.",
            "به فناوری‌های کمکی برای نابینایان، زبان عربی، زبان‌شناسی و فرهنگ‌نویسی، ترجمه، و برنامه‌نویسی و توسعه وب علاقه دارد.",
            "این سایت را فضایی عربی ساخته است که فناوری نابینایان را توضیح می‌دهد: صفحه‌خوان‌ها، خط بریل، ابزارهای مطالعه و کار، و اینکه چگونه سایت و برنامه بسازیم که با صفحه‌خوان کار کند.",
        ],
        "h_names": "شکل‌های نام",
        "names_hint": "صاحب سایت با این شکل‌ها در جست‌وجوی سایت و در موتورهای جست‌وجو پیدا می‌شود.",
        "h_links": "پیوندها",
        "link_home": "صفحه اصلی",
        "link_contact": "تماس با صاحب سایت",
        "link_repo": "کد پروژه در GitHub",
        "link_app": "نسخه PythonAnywhere",
        "link_download": "برنامه اندروید",
        "footer_link": "صاحب سایت: احمد محمود",
        "home_link": "احمد محمود، صاحب سایت: درباره او",
        "result_title": "احمد محمود، صاحب سایت",
        "result_snippet": "درباره احمد محمود، صاحب سایت فناوری نابینایان مصر: دانشجوی ادبیات عربی در الالسن، علاقه‌مند به فناوری‌های کمکی، زبان عربی، ترجمه و برنامه‌نویسی.",
        "lang_note": "",
    },
    "zh": {
        "label": "网站所有者",
        "lead": "艾哈迈德·马哈茂德，埃及盲人科技网站的所有者。",
        "h_about": "简介",
        "about": [
            "开罗艾因夏姆斯大学语言学院阿拉伯语言文学专业四年级学生。他是一位盲人，学习和工作都使用 NVDA 屏幕阅读器。",
            "他关注面向盲人的辅助技术、阿拉伯语与语言学和词典学、翻译，以及编程和网页开发。",
            "他创建这个网站，作为一个用阿拉伯语讲解盲人技术的空间：屏幕阅读器、盲文、学习和工作工具，以及如何让网站和程序与屏幕阅读器配合工作。",
        ],
        "h_names": "姓名写法",
        "names_hint": "在站内搜索和搜索引擎中，可以用以下写法找到网站所有者。",
        "h_links": "链接",
        "link_home": "首页",
        "link_contact": "联系网站所有者",
        "link_repo": "GitHub 上的项目代码",
        "link_app": "PythonAnywhere 版本",
        "link_download": "安卓应用",
        "footer_link": "网站所有者：艾哈迈德·马哈茂德",
        "home_link": "艾哈迈德·马哈茂德，网站所有者：简介",
        "result_title": "艾哈迈德·马哈茂德，网站所有者",
        "result_snippet": "关于艾哈迈德·马哈茂德，埃及盲人科技网站的所有者：语言学院阿拉伯文学专业学生，关注辅助技术、阿拉伯语、翻译和编程。",
        "lang_note": "",
    },
    "tr": {
        "label": "site sahibi",
        "lead": "Ahmed Mahmud, Mısır Kör Teknolojisi sitesinin sahibi.",
        "h_about": "Hakkında",
        "about": [
            "Kahire'deki Ain Shams Üniversitesi Al-Alsun Fakültesinde Arap Dili ve Edebiyatı dördüncü sınıf öğrencisi. Görme engelli; derslerinde ve işinde NVDA ekran okuyucusunu kullanıyor.",
            "Görme engelliler için yardımcı teknolojiler, Arap dili, dil bilimi ve sözlük bilimi, çeviri, programlama ve web geliştirme ile ilgileniyor.",
            "Bu siteyi, görme engelliler teknolojisini anlatan Arapça bir alan olarak kurdu: ekran okuyucular, braille, ders ve iş araçları ve site ve programların ekran okuyucuyla çalışacak biçimde nasıl yapıldığı.",
        ],
        "h_names": "Adın yazılışları",
        "names_hint": "Site sahibi bu yazılışlarla site aramasında ve arama motorlarında bulunabilir.",
        "h_links": "Bağlantılar",
        "link_home": "Ana sayfa",
        "link_contact": "Site sahibiyle iletişim",
        "link_repo": "GitHub'da proje kodu",
        "link_app": "PythonAnywhere sürümü",
        "link_download": "Android uygulaması",
        "footer_link": "Site sahibi: Ahmed Mahmud",
        "home_link": "Ahmed Mahmud, site sahibi: hakkında",
        "result_title": "Ahmed Mahmud, site sahibi",
        "result_snippet": "Mısır Kör Teknolojisi sitesinin sahibi Ahmed Mahmud hakkında: Al-Alsun'da Arap edebiyatı öğrencisi; yardımcı teknolojiler, Arapça, çeviri ve programlama ile ilgileniyor.",
        "lang_note": "",
    },
}


def text(lang):
    return TEXT.get(lang) or TEXT["en"]


def label(lang):
    return text(lang)["label"]


def footer_link_label(lang):
    return text(lang)["footer_link"]


def home_link_label(lang):
    return text(lang)["home_link"]


def result_title(lang):
    return text(lang)["result_title"]


def result_snippet(lang):
    return text(lang)["result_snippet"]


def names_list_html(lang):
    """قائمة صيغ الاسم بلا تكرار، كل صيغة معلَّمة بلغتها."""
    rows = []
    seen = set()
    for code, value in NAMES.items():
        if value in seen:
            continue
        seen.add(value)
        rows.append(
            '  <li lang="%s" dir="%s">%s</li>'
            % (code, "rtl" if code in RTL_LANGS else "ltr", escape(value))
        )
    for value in (ARABIC_FULL, LATIN_FULL, ARABIC + " 2005", LATIN + " 2005"):
        if value in seen:
            continue
        seen.add(value)
        rows.append('  <li>%s</li>' % escape(value))
    return "\n".join(rows)


def page(lang, site_name, mode):
    """عنوان الصفحة ووصفها ونصها، بلغة الصفحة (والإنجليزية لمن لا نص له)."""
    import renderer as _renderer

    data = text(lang)
    own = TEXT.get(lang)
    native = name(lang)
    if own is None:
        title = "%s — Site owner — %s" % (native, site_name)
        heading = native
    else:
        title = "%s — %s — %s" % (native, data["label"], site_name)
        heading = "%s — %s" % (native, data["label"])
    description = data["result_snippet"]
    home_url = _renderer.page_url(mode, lang, "home")
    contact_url = _renderer.page_url(mode, lang, "contact")
    download_url = _renderer.page_url(mode, lang, "download")

    body = ["<h1>%s</h1>" % escape(heading)]
    if own is None:
        body.append(
            '<p class="lead" lang="en" dir="ltr">Ahmed Mahmoud, the owner of Egyptian Blind Technology.</p>'
        )
        body.append(
            '<p class="note" lang="en" dir="ltr">This page is written in English.</p>'
        )
    else:
        body.append('<p class="lead">%s</p>' % escape(data["lead"]))
    wrap = (lambda chunk: chunk) if own is not None else (
        lambda chunk: '<div lang="en" dir="ltr">%s</div>' % chunk
    )
    body.append("<h2>%s</h2>" % escape(data["h_about"]))
    for paragraph in data["about"]:
        body.append(wrap("<p>%s</p>" % escape(paragraph)))
    body.append("<h2>%s</h2>" % escape(data["h_names"]))
    body.append(wrap('<p class="hint">%s</p>' % escape(data["names_hint"])))
    body.append('<ul class="site-links name-forms">')
    body.append(names_list_html(lang))
    body.append("</ul>")
    body.append("<h2>%s</h2>" % escape(data["h_links"]))
    body.append('<ul class="site-links">')
    for href, text_key in (
        (home_url, "link_home"),
        ("https://www.facebook.com/ahmed.mahmoud.197342", "link_facebook"),
        (contact_url, "link_contact"),
        ("https://github.com/AhmedMahmoud004/ahmedmahmoud004.github.io", "link_repo"),
        ("https://ahmedmahmoud2005.pythonanywhere.com/", "link_app"),
        (download_url, "link_download"),
    ):
        body.append(
            '  <li><a href="%s">%s</a></li>'
            % (escape(href), escape(data.get(text_key) or TEXT["en"][text_key]))
        )
    body.append("</ul>")
    return {"title": title, "description": description, "body": "\n".join(body)}


def person_schema(lang, base_url, site_name, author_url):
    """بيانات Person المنظمة: الاسم بكل صيغه، مربوط بالموقع وصفحة التعريف."""
    root = base_url.rstrip("/")
    person_id = root + "/#person"
    data = {
        "@context": "https://schema.org",
        "@type": "Person",
        "@id": person_id,
        "name": name(lang),
        "alternateName": list(ALIASES),
        "url": author_url,
        "mainEntityOfPage": {"@type": "WebPage", "@id": author_url},
        "description": result_snippet(lang),
        "knowsLanguage": ["ar", "en", "fr", "fa"],
        "knowsAbout": [
            "assistive technology",
            "screen readers",
            "NVDA",
            "Braille",
            "Arabic language",
            "linguistics",
            "translation",
            "web accessibility",
            "programming",
        ],
        "worksFor": {"@type": "Organization", "name": site_name, "url": root + "/"},
        "keywords": keywords(),
        "email": EMAIL,
        "telephone": PHONE_FORMS[0],
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "القلج، الخانكة",
            "addressRegion": "القليوبية",
            "addressCountry": "EG",
        },
        "sameAs": [
            "https://github.com/AhmedMahmoud004/ahmedmahmoud004.github.io",
            "https://egyptianblindtech.wordpress.com/",
            "https://ahmedmahmoud2005.pythonanywhere.com/",
            "https://www.facebook.com/ahmed.mahmoud.197342",
        ],
    }
    return data
