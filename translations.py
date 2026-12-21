# -*- coding: utf-8 -*-
"""نصوص الموقع بكل اللغات — مصدر البيانات الذي يُبنى منه ملف SQLite ثم الصفحات.

كل صفحة تُخزَّن كـ HTML مبسّط فيه رموز روابط: {home} و{about} و{contact} و{email}
تُستبدل بحسب النسخة (Flask أو صفحات ثابتة) وبحسب اللغة.
"""

SITE_NAME = "Egyptian Blind Technology"
EMAIL = "almhtrflltqnyt96@gmail.com"
DEFAULT_LANG = "ar"

LANGS = [
    {"code": "ar", "dir": "rtl", "native": "العربية", "english": "Arabic"},
    {"code": "en", "dir": "ltr", "native": "English", "english": "English"},
    {"code": "fr", "dir": "ltr", "native": "Français", "english": "French"},
    {"code": "fa", "dir": "rtl", "native": "فارسی", "english": "Persian"},
    {"code": "es", "dir": "ltr", "native": "Español", "english": "Spanish"},
    {"code": "tr", "dir": "ltr", "native": "Türkçe", "english": "Turkish"},
    {"code": "he", "dir": "rtl", "native": "עברית", "english": "Hebrew"},
    {"code": "zh", "dir": "ltr", "native": "中文", "english": "Chinese"},
    {"code": "ko", "dir": "ltr", "native": "한국어", "english": "Korean"},
    {"code": "sw", "dir": "ltr", "native": "Kiswahili", "english": "Swahili"},
    {"code": "cs", "dir": "ltr", "native": "Čeština", "english": "Czech"},
    {"code": "it", "dir": "ltr", "native": "Italiano", "english": "Italian"},
]

PAGE_KEYS = ["home", "about", "contact", "notfound"]

UI = {
    "ar": {
        "skip": "تخطَّ إلى المحتوى الرئيسي",
        "nav": "القائمة الرئيسية",
        "lang_nav": "اختر اللغة",
        "lang_current": "اللغة الحالية",
        "footer_note": "موقع تعريفي عن تكنولوجيا المكفوفين في مصر. لا نماذج ولا تتبّع للزوار.",
        "footer_contact": "تواصل معنا بالبريد الإلكتروني",
        "brand_tagline": "تكنولوجيا المكفوفين في مصر",
    },
    "en": {
        "skip": "Skip to main content",
        "nav": "Main menu",
        "lang_nav": "Choose a language",
        "lang_current": "Current language",
        "footer_note": "An introduction to blind technology in Egypt. No forms and no visitor tracking.",
        "footer_contact": "Contact us by email",
        "brand_tagline": "Blind technology in Egypt",
    },
    "fr": {
        "skip": "Aller au contenu principal",
        "nav": "Menu principal",
        "lang_nav": "Choisir la langue",
        "lang_current": "Langue actuelle",
        "footer_note": "Une présentation des technologies pour les aveugles en Égypte. Aucun formulaire, aucun suivi des visiteurs.",
        "footer_contact": "Nous écrire par e-mail",
        "brand_tagline": "Technologies pour les aveugles en Égypte",
    },
    "fa": {
        "skip": "رفتن به محتوای اصلی",
        "nav": "منوی اصلی",
        "lang_nav": "انتخاب زبان",
        "lang_current": "زبان کنونی",
        "footer_note": "معرفی فناوری نابینایان در مصر. بدون فرم و بدون ردیابی بازدیدکنندگان.",
        "footer_contact": "تماس با ما از طریق ایمیل",
        "brand_tagline": "فناوری نابینایان در مصر",
    },
    "es": {
        "skip": "Ir al contenido principal",
        "nav": "Menú principal",
        "lang_nav": "Elegir idioma",
        "lang_current": "Idioma actual",
        "footer_note": "Una presentación de la tecnología para personas ciegas en Egipto. Sin formularios y sin seguimiento de visitantes.",
        "footer_contact": "Escríbenos por correo electrónico",
        "brand_tagline": "Tecnología para personas ciegas en Egipto",
    },
    "tr": {
        "skip": "Ana içeriğe geç",
        "nav": "Ana menü",
        "lang_nav": "Dil seçin",
        "lang_current": "Geçerli dil",
        "footer_note": "Mısır'da görme engelliler için teknolojiye giriş. Form yok, ziyaretçi izleme yok.",
        "footer_contact": "Bize e-postayla yazın",
        "brand_tagline": "Mısır'da görme engelliler için teknoloji",
    },
    "he": {
        "skip": "דלג לתוכן הראשי",
        "nav": "תפריט ראשי",
        "lang_nav": "בחירת שפה",
        "lang_current": "השפה הנוכחית",
        "footer_note": "מבוא לטכנולוגיה לעיוורים במצרים. ללא טפסים וללא מעקב אחר מבקרים.",
        "footer_contact": "כתבו לנו בדואר אלקטרוני",
        "brand_tagline": "טכנולוגיה לעיוורים במצרים",
    },
    "zh": {
        "skip": "跳到主要内容",
        "nav": "主菜单",
        "lang_nav": "选择语言",
        "lang_current": "当前语言",
        "footer_note": "介绍埃及的盲人科技。没有表单，也不跟踪访客。",
        "footer_contact": "通过电子邮件联系我们",
        "brand_tagline": "埃及的盲人科技",
    },
    "ko": {
        "skip": "본문으로 건너뛰기",
        "nav": "주요 메뉴",
        "lang_nav": "언어 선택",
        "lang_current": "현재 언어",
        "footer_note": "이집트의 시각장애인 기술을 소개합니다. 양식도, 방문자 추적도 없습니다.",
        "footer_contact": "이메일로 문의하기",
        "brand_tagline": "이집트의 시각장애인 기술",
    },
    "sw": {
        "skip": "Ruka hadi maudhui makuu",
        "nav": "Menyu kuu",
        "lang_nav": "Chagua lugha",
        "lang_current": "Lugha ya sasa",
        "footer_note": "Utangulizi wa teknolojia kwa wasioona nchini Misri. Hakuna fomu na hakuna ufuatiliaji wa wageni.",
        "footer_contact": "Wasiliana nasi kwa barua pepe",
        "brand_tagline": "Teknolojia kwa wasioona nchini Misri",
    },
    "cs": {
        "skip": "Přejít na hlavní obsah",
        "nav": "Hlavní nabídka",
        "lang_nav": "Zvolte jazyk",
        "lang_current": "Současný jazyk",
        "footer_note": "Úvod do technologií pro nevidomé v Egyptě. Bez formulářů a bez sledování návštěvníků.",
        "footer_contact": "Napište nám e-mailem",
        "brand_tagline": "Technologie pro nevidomé v Egyptě",
    },
}

PAGES = {}

PAGES["ar"] = {
    "home": {
        "title": "تكنولوجيا المكفوفين في مصر — Egyptian Blind Technology",
        "desc": "موقع عربي تعريفي بتكنولوجيا المكفوفين في مصر: قارئات الشاشة، وطريقة برايل، وإتاحة المحتوى الرقمي، وأدوات الدراسة والعمل.",
        "body": """
<h1>تكنولوجيا المكفوفين في مصر</h1>
<p class="lead">هذا الموقع مساحة عربية للتعريف بتكنولوجيا المكفوفين في مصر: الأدوات والبرامج التي يعتمد عليها المكفوفون في القراءة والكتابة والتعليم والعمل، والطريقة التي يصبح بها المحتوى الرقمي متاحًا لهم.</p>
<h2>ما الذي يغطيه الموقع</h2>
<ul>
  <li>قارئات الشاشة على الحاسوب والهاتف، مثل NVDA، وكيف تُستخدم في القراءة والكتابة والتصفح.</li>
  <li>طريقة برايل: القراءة باللمس، وأسطر برايل الإلكترونية، والطباعة بطريقة برايل.</li>
  <li>إتاحة المحتوى الرقمي: المواقع، والمستندات، والكتب، والاختبارات.</li>
  <li>أدوات الدراسة والعمل اليومية للمكفوفين في مصر.</li>
</ul>
<h2>لمن هذا الموقع</h2>
<p>للمكفوفين وضعاف البصر، ولمن يعلّمهم أو يعمل معهم: المدرسين، وأولياء الأمور، والمطورين الذين يريدون أن تعمل مواقعهم وبرامجهم مع قارئ الشاشة.</p>
<h2>المحتوى</h2>
<p>الموقع في بدايته، وسيُضاف المحتوى تدريجيًا. الصفحات المتاحة الآن: <a href="{about}">عن الموقع</a>، و<a href="{contact}">تواصل</a>.</p>
""",
    },
    "about": {
        "title": "عن الموقع — تكنولوجيا المكفوفين في مصر",
        "desc": "ما يهدف إليه الموقع، ولمن كُتب، وكيف بُني ليكون متاحًا لقارئات الشاشة وفق إرشادات WCAG 2.2 مستوى AA.",
        "body": """
<h1>عن الموقع</h1>
<p class="lead">الهدف من هذا الموقع أن يكون مرجعًا مبسطًا عن تكنولوجيا المكفوفين في مصر: ما هي الأدوات الموجودة، وكيف يستخدمها المكفوفون في الدراسة والعمل والحياة اليومية، وكيف يُبنى محتوى رقمي يستطيع قارئ الشاشة قراءته.</p>
<h2>لمن كُتب</h2>
<ul>
  <li>للمكفوفين وضعاف البصر الذين يريدون معرفة الأدوات المتاحة وكيفية استخدامها.</li>
  <li>للمدرسين وأولياء الأمور الذين يرافقون طالبًا كفيفًا.</li>
  <li>للمطورين وصنّاع المحتوى الذين يريدون مواقع ومستندات تعمل مع قارئ الشاشة.</li>
</ul>
<h2>كيف بُني الموقع</h2>
<p>الموقع مكتوب بلغة HTML وبتنسيق CSS، ومحتواه متاح بثلاثين لغة، وكل صفحة تعلن لغتها واتجاهها، بما في ذلك الاتجاه من اليمين إلى اليسار للعربية والعبرية والفارسية. وقد روعيت فيه العناصر الآتية:</p>
<ul>
  <li>عناوين هيكلية متسلسلة، ونص بديل لكل صورة.</li>
  <li>لا توجد أي جداول في أي صفحة؛ تُعرض المعلومات في صورة عناوين وقوائم.</li>
  <li>تباين عالٍ بين النص والخلفية، وأحجام خط تكبر مع إعدادات المتصفح.</li>
  <li>استخدام كامل بالكيبورد، مع رابط للتخطي إلى المحتوى، وإطار واضح لمكان التركيز.</li>
  <li>احترام إعداد «تقليل الحركة» في نظام التشغيل.</li>
  <li>أسماء واضحة للروابط والأزرار، وربط كل نسخة لغوية بالأخرى.</li>
</ul>
<p>وهذه العناصر تتبع إرشادات إتاحة المحتوى على الويب WCAG 2.2 عند المستوى AA.</p>
<h2>مبادئ المحتوى</h2>
<ul>
  <li>لا توجد في الموقع نماذج لجمع البيانات، ولا أدوات تتبّع أو تحليل للزوار.</li>
  <li>لا تُعرض إعلانات.</li>
  <li>المحتوى مكتوب بلغة واضحة، ويُحدَّث تدريجيًا.</li>
</ul>
<p>لأي ملاحظة على الموقع أو على إتاحته، صفحة <a href="{contact}">تواصل</a> هي الطريق الأسرع.</p>
""",
    },
    "contact": {
        "title": "تواصل — تكنولوجيا المكفوفين في مصر",
        "desc": "وسيلة التواصل مع موقع Egyptian Blind Technology بالبريد الإلكتروني، دون نماذج أو جمع بيانات.",
        "body": """
<h1>تواصل</h1>
<p class="lead">لأي سؤال أو ملاحظة عن الموقع أو عن محتواه، يمكنك مراسلتنا بالبريد الإلكتروني.</p>
<h2>البريد الإلكتروني</h2>
<p><a class="mail" href="mailto:{email}" dir="ltr">{email}</a></p>
<h2>قبل أن ترسل</h2>
<ul>
  <li>لا توجد في هذه الصفحة أي نماذج، ولا نطلب منك اسمك أو رقم هاتفك أو أي بيانات أخرى؛ يكفي أن ترسل رسالة من بريدك.</li>
  <li>اذكر في رسالتك اسم الصفحة التي تتحدث عنها إن كانت الملاحظة عن جزء معيّن من الموقع.</li>
  <li>قد يستغرق الرد بعض الوقت.</li>
</ul>
<p>يمكنك أيضًا قراءة <a href="{about}">عن الموقع</a> لمعرفة كيف بُني، أو العودة إلى <a href="{home}">الصفحة الرئيسية</a>.</p>
""",
    },
    "notfound": {
        "title": "الصفحة غير موجودة — تكنولوجيا المكفوفين في مصر",
        "desc": "الصفحة المطلوبة غير موجودة على موقع Egyptian Blind Technology.",
        "body": """
<h1>الصفحة غير موجودة</h1>
<p class="lead">الرابط الذي فتحته لا يؤدي إلى صفحة موجودة على هذا الموقع.</p>
<p>يمكنك العودة إلى <a href="{home}">الصفحة الرئيسية</a>، أو قراءة <a href="{about}">عن الموقع</a>، أو استخدام صفحة <a href="{contact}">تواصل</a>.</p>
""",
    },
}

PAGES["en"] = {
    "home": {
        "title": "Blind technology in Egypt — Egyptian Blind Technology",
        "desc": "An introduction to blind technology in Egypt: screen readers, braille, accessible digital content, and everyday tools for study and work.",
        "body": """
<h1>Blind technology in Egypt</h1>
<p class="lead">This site is a space for introducing blind technology in Egypt: the tools and programs blind people rely on for reading, writing, study and work, and the way digital content can be made usable for them.</p>
<h2>What the site covers</h2>
<ul>
  <li>Screen readers on computers and phones, such as NVDA, and how they are used for reading, writing and browsing.</li>
  <li>Braille: reading by touch, electronic braille displays, and braille printing.</li>
  <li>Accessible digital content: websites, documents, books and exams.</li>
  <li>Everyday tools for study and work used by blind people in Egypt.</li>
</ul>
<h2>Who it is for</h2>
<p>Blind and low-vision people, and the people who teach them or work with them: teachers, parents, and developers who want their sites and programs to work with a screen reader.</p>
<h2>Content</h2>
<p>The site is at its beginning, and content will be added gradually. Pages available now: <a href="{about}">About the site</a> and <a href="{contact}">Contact</a>.</p>
""",
    },
    "about": {
        "title": "About the site — Egyptian Blind Technology",
        "desc": "What the site aims to do, who it is for, and how it was built to work with screen readers, following WCAG 2.2 level AA.",
        "body": """
<h1>About the site</h1>
<p class="lead">The aim of this site is to be a simple reference on blind technology in Egypt: what tools exist, how blind people use them in study, work and daily life, and how digital content can be built so that a screen reader can read it.</p>
<h2>Who it is for</h2>
<ul>
  <li>Blind and low-vision people who want to know what tools exist and how to use them.</li>
  <li>Teachers and parents who accompany a blind student.</li>
  <li>Developers and content creators who want sites and documents that work with a screen reader.</li>
</ul>
<h2>How the site was built</h2>
<p>The site is written in HTML and styled with CSS. Its content is available in thirty languages, and every page declares its own language and direction, including right-to-left for Arabic, Hebrew and Persian. It includes:</p>
<ul>
  <li>Sequential headings, and a text alternative for every image.</li>
  <li>No tables on any page; information is presented as headings and lists.</li>
  <li>High contrast between text and background, and text that grows with the browser settings.</li>
  <li>Full keyboard use, with a skip link to the content and a clear focus indicator.</li>
  <li>Respect for the operating system's reduce-motion setting.</li>
  <li>Clear link and button names, and each language version linked to the others.</li>
</ul>
<p>These follow the Web Content Accessibility Guidelines, WCAG 2.2, level AA.</p>
<h2>Content principles</h2>
<ul>
  <li>There are no forms collecting data on the site, and no visitor tracking or analytics tools.</li>
  <li>No advertising is shown.</li>
  <li>The content is written in plain language and updated gradually.</li>
</ul>
<p>For any comment on the site or on its accessibility, the <a href="{contact}">Contact</a> page is the fastest route.</p>
""",
    },
    "contact": {
        "title": "Contact — Egyptian Blind Technology",
        "desc": "How to contact the Egyptian Blind Technology site by email, with no forms and no data collection.",
        "body": """
<h1>Contact</h1>
<p class="lead">For any question or comment about the site or its content, you can write to us by email.</p>
<h2>Email</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>Before you write</h2>
<ul>
  <li>There are no forms on this page, and we do not ask for your name, your phone number or any other data; a message from your own email is enough.</li>
  <li>If your comment is about a specific part of the site, name the page in your message.</li>
  <li>A reply may take some time.</li>
</ul>
<p>You can also read <a href="{about}">About the site</a> to see how it was built, or go back to the <a href="{home}">home page</a>.</p>
""",
    },
    "notfound": {
        "title": "Page not found — Egyptian Blind Technology",
        "desc": "The page you asked for does not exist on the Egyptian Blind Technology site.",
        "body": """
<h1>Page not found</h1>
<p class="lead">The link you opened does not lead to a page on this site.</p>
<p>You can go back to the <a href="{home}">home page</a>, read <a href="{about}">About the site</a>, or use the <a href="{contact}">Contact</a> page.</p>
""",
    },
}

PAGES["fr"] = {
    "home": {
        "title": "Les technologies pour les aveugles en Égypte — Egyptian Blind Technology",
        "desc": "Une présentation des technologies pour les aveugles en Égypte : lecteurs d'écran, braille, contenus numériques accessibles et outils du quotidien pour étudier et travailler.",
        "body": """
<h1>Les technologies pour les aveugles en Égypte</h1>
<p class="lead">Ce site présente les technologies pour les aveugles en Égypte : les outils et les logiciels sur lesquels s'appuient les personnes aveugles pour lire, écrire, étudier et travailler, et la manière de rendre les contenus numériques utilisables pour elles.</p>
<h2>Ce que couvre le site</h2>
<ul>
  <li>Les lecteurs d'écran sur ordinateur et sur téléphone, comme NVDA, et leur usage pour lire, écrire et naviguer.</li>
  <li>Le braille : la lecture au toucher, les afficheurs braille électroniques et l'impression en braille.</li>
  <li>L'accessibilité des contenus numériques : sites web, documents, livres et examens.</li>
  <li>Les outils du quotidien pour étudier et travailler qu'utilisent les personnes aveugles en Égypte.</li>
</ul>
<h2>À qui s'adresse le site</h2>
<p>Aux personnes aveugles et malvoyantes, et à celles qui les enseignent ou travaillent avec elles : enseignants, parents et développeurs qui veulent que leurs sites et leurs logiciels fonctionnent avec un lecteur d'écran.</p>
<h2>Le contenu</h2>
<p>Le site débute, et le contenu sera ajouté progressivement. Pages disponibles : <a href="{about}">À propos du site</a> et <a href="{contact}">Contact</a>.</p>
""",
    },
    "about": {
        "title": "À propos du site — Egyptian Blind Technology",
        "desc": "Ce que le site veut faire, à qui il s'adresse, et comment il a été conçu pour fonctionner avec les lecteurs d'écran, selon les WCAG 2.2 niveau AA.",
        "body": """
<h1>À propos du site</h1>
<p class="lead">Ce site veut être une référence simple sur les technologies pour les aveugles en Égypte : quels outils existent, comment les personnes aveugles les utilisent pour étudier, travailler et vivre au quotidien, et comment construire un contenu numérique qu'un lecteur d'écran peut lire.</p>
<h2>À qui s'adresse le site</h2>
<ul>
  <li>Aux personnes aveugles et malvoyantes qui veulent savoir quels outils existent et comment les utiliser.</li>
  <li>Aux enseignants et aux parents qui accompagnent un élève aveugle.</li>
  <li>Aux développeurs et aux créateurs de contenu qui veulent des sites et des documents qui fonctionnent avec un lecteur d'écran.</li>
</ul>
<h2>Comment le site a été conçu</h2>
<p>Le site est écrit en HTML et mis en forme en CSS. Son contenu est disponible en trente langues, et chaque page déclare sa langue et son sens de lecture, y compris de droite à gauche pour l'arabe, l'hébreu et le persan. Il comprend :</p>
<ul>
  <li>Des titres hiérarchisés, et une alternative textuelle pour chaque image.</li>
  <li>Aucun tableau sur aucune page ; les informations sont présentées sous forme de titres et de listes.</li>
  <li>Un contraste élevé entre le texte et le fond, et une taille de texte qui suit les réglages du navigateur.</li>
  <li>Un usage complet au clavier, avec un lien d'évitement vers le contenu et un indicateur de focus visible.</li>
  <li>Le respect du réglage « réduire les animations » du système.</li>
  <li>Des noms de liens et de boutons explicites, et chaque version linguistique reliée aux autres.</li>
</ul>
<p>Ces éléments suivent les Règles pour l'accessibilité des contenus web, WCAG 2.2, niveau AA.</p>
<h2>Principes du contenu</h2>
<ul>
  <li>Le site ne contient aucun formulaire de collecte de données et aucun outil de suivi ou d'analyse des visiteurs.</li>
  <li>Aucune publicité n'est affichée.</li>
  <li>Le contenu est écrit dans une langue claire et mis à jour progressivement.</li>
</ul>
<p>Pour toute remarque sur le site ou sur son accessibilité, la page <a href="{contact}">Contact</a> est le chemin le plus rapide.</p>
""",
    },
    "contact": {
        "title": "Contact — Egyptian Blind Technology",
        "desc": "Comment contacter le site Egyptian Blind Technology par e-mail, sans formulaire et sans collecte de données.",
        "body": """
<h1>Contact</h1>
<p class="lead">Pour toute question ou remarque sur le site ou son contenu, vous pouvez nous écrire par e-mail.</p>
<h2>E-mail</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>Avant d'écrire</h2>
<ul>
  <li>Il n'y a aucun formulaire sur cette page, et nous ne demandons ni votre nom, ni votre numéro de téléphone, ni aucune autre donnée ; un message depuis votre propre adresse suffit.</li>
  <li>Si votre remarque porte sur une partie précise du site, indiquez le nom de la page dans votre message.</li>
  <li>La réponse peut prendre un certain temps.</li>
</ul>
<p>Vous pouvez aussi lire <a href="{about}">À propos du site</a> pour voir comment il a été conçu, ou revenir à la <a href="{home}">page d'accueil</a>.</p>
""",
    },
    "notfound": {
        "title": "Page introuvable — Egyptian Blind Technology",
        "desc": "La page demandée n'existe pas sur le site Egyptian Blind Technology.",
        "body": """
<h1>Page introuvable</h1>
<p class="lead">Le lien que vous avez ouvert ne mène pas à une page de ce site.</p>
<p>Vous pouvez revenir à la <a href="{home}">page d'accueil</a>, lire <a href="{about}">À propos du site</a>, ou utiliser la page <a href="{contact}">Contact</a>.</p>
""",
    },
}

PAGES["fa"] = {
    "home": {
        "title": "فناوری نابینایان در مصر — Egyptian Blind Technology",
        "desc": "معرفی فناوری نابینایان در مصر: صفحه‌خوان‌ها، خط بریل، محتوای دیجیتال دسترس‌پذیر و ابزارهای روزمرهٔ تحصیل و کار.",
        "body": """
<h1>فناوری نابینایان در مصر</h1>
<p class="lead">این سایت فضایی است برای معرفی فناوری نابینایان در مصر: ابزارها و نرم‌افزارهایی که نابینایان برای خواندن، نوشتن، تحصیل و کار به آن‌ها تکیه می‌کنند، و راهی که محتوای دیجیتال برای آنان قابل استفاده شود.</p>
<h2>این سایت چه چیزهایی را در بر می‌گیرد</h2>
<ul>
  <li>صفحه‌خوان‌ها روی رایانه و تلفن همراه، مانند NVDA، و شیوهٔ استفاده از آن‌ها برای خواندن، نوشتن و مرور وب.</li>
  <li>خط بریل: خواندن با لامسه، نمایشگرهای بریل الکترونیکی و چاپ بریل.</li>
  <li>دسترس‌پذیری محتوای دیجیتال: وب‌سایت‌ها، سندها، کتاب‌ها و آزمون‌ها.</li>
  <li>ابزارهای روزمرهٔ تحصیل و کار که نابینایان در مصر به کار می‌برند.</li>
</ul>
<h2>برای چه کسانی است</h2>
<p>برای نابینایان و کم‌بینایان، و کسانی که به آنان آموزش می‌دهند یا با آنان کار می‌کنند: آموزگاران، والدین و برنامه‌نویسانی که می‌خواهند وب‌سایت‌ها و نرم‌افزارهایشان با صفحه‌خوان کار کند.</p>
<h2>محتوا</h2>
<p>این سایت در آغاز راه است و محتوا به‌تدریج افزوده می‌شود. صفحه‌های موجود: <a href="{about}">دربارهٔ سایت</a> و <a href="{contact}">تماس</a>.</p>
""",
    },
    "about": {
        "title": "دربارهٔ سایت — Egyptian Blind Technology",
        "desc": "هدف سایت، مخاطبان آن، و شیوهٔ ساخت آن برای کار با صفحه‌خوان‌ها بر پایهٔ WCAG 2.2 سطح AA.",
        "body": """
<h1>دربارهٔ سایت</h1>
<p class="lead">هدف این سایت آن است که مرجعی ساده دربارهٔ فناوری نابینایان در مصر باشد: چه ابزارهایی وجود دارد، نابینایان چگونه از آن‌ها در تحصیل، کار و زندگی روزمره استفاده می‌کنند، و محتوای دیجیتال چگونه ساخته شود که صفحه‌خوان بتواند آن را بخواند.</p>
<h2>برای چه کسانی نوشته شده است</h2>
<ul>
  <li>برای نابینایان و کم‌بینایانی که می‌خواهند ابزارهای موجود و شیوهٔ استفاده از آن‌ها را بشناسند.</li>
  <li>برای آموزگاران و والدینی که همراه یک دانش‌آموز نابینا هستند.</li>
  <li>برای برنامه‌نویسان و تولیدکنندگان محتوا که می‌خواهند وب‌سایت‌ها و سندهایشان با صفحه‌خوان کار کند.</li>
</ul>
<h2>سایت چگونه ساخته شده است</h2>
<p>این سایت با HTML نوشته و با CSS آرایش شده است. محتوای آن به سی زبان در دسترس است و هر صفحه زبان و جهت نوشتار خود را اعلام می‌کند، از جمله راست‌به‌چپ برای عربی، عبری و فارسی. این موارد در آن رعایت شده است:</p>
<ul>
  <li>عنوان‌های ساختاری به ترتیب، و متن جانشین برای هر تصویر.</li>
  <li>هیچ جدولی در هیچ صفحه‌ای نیست؛ اطلاعات در قالب عنوان و فهرست نمایش داده می‌شود.</li>
  <li>تباین بالا میان متن و پس‌زمینه، و اندازهٔ خطی که با تنظیمات مرورگر بزرگ می‌شود.</li>
  <li>استفادهٔ کامل با صفحه‌کلید، همراه با پیوند پرش به محتوا و نشانگر واضح برای محل تمرکز.</li>
  <li>احترام به تنظیم «کاهش حرکت» در سیستم‌عامل.</li>
  <li>نام‌های روشن برای پیوندها و دکمه‌ها، و پیوند میان نسخه‌های زبانی.</li>
</ul>
<p>این موارد از دستورالعمل‌های دسترس‌پذیری محتوای وب، WCAG 2.2 در سطح AA، پیروی می‌کند.</p>
<h2>اصول محتوا</h2>
<ul>
  <li>در سایت هیچ فرمی برای گردآوری داده و هیچ ابزار ردیابی یا تحلیلی برای بازدیدکنندگان وجود ندارد.</li>
  <li>هیچ آگهی نمایش داده نمی‌شود.</li>
  <li>محتوا با زبانی روشن نوشته شده و به‌تدریج به‌روز می‌شود.</li>
</ul>
<p>برای هر نظر دربارهٔ سایت یا دسترس‌پذیری آن، صفحهٔ <a href="{contact}">تماس</a> کوتاه‌ترین راه است.</p>
""",
    },
    "contact": {
        "title": "تماس — Egyptian Blind Technology",
        "desc": "راه تماس با سایت Egyptian Blind Technology از طریق ایمیل، بدون فرم و بدون گردآوری داده.",
        "body": """
<h1>تماس</h1>
<p class="lead">برای هر پرسش یا نظر دربارهٔ سایت یا محتوای آن می‌توانید با ایمیل برای ما بنویسید.</p>
<h2>ایمیل</h2>
<p><a class="mail" href="mailto:{email}" dir="ltr">{email}</a></p>
<h2>پیش از نوشتن</h2>
<ul>
  <li>در این صفحه هیچ فرمی نیست و ما نام، شمارهٔ تلفن یا هیچ دادهٔ دیگری از شما نمی‌خواهیم؛ فرستادن یک پیام از ایمیل خودتان کافی است.</li>
  <li>اگر نظر شما دربارهٔ بخش مشخصی از سایت است، نام آن صفحه را در پیام بنویسید.</li>
  <li>پاسخ دادن ممکن است کمی زمان ببرد.</li>
</ul>
<p>می‌توانید <a href="{about}">دربارهٔ سایت</a> را هم بخوانید تا بدانید چگونه ساخته شده، یا به <a href="{home}">صفحهٔ اصلی</a> بازگردید.</p>
""",
    },
    "notfound": {
        "title": "صفحه یافت نشد — Egyptian Blind Technology",
        "desc": "صفحهٔ درخواستی در سایت Egyptian Blind Technology وجود ندارد.",
        "body": """
<h1>صفحه یافت نشد</h1>
<p class="lead">پیوندی که باز کردید به صفحه‌ای در این سایت نمی‌رسد.</p>
<p>می‌توانید به <a href="{home}">صفحهٔ اصلی</a> بازگردید، <a href="{about}">دربارهٔ سایت</a> را بخوانید، یا از صفحهٔ <a href="{contact}">تماس</a> استفاده کنید.</p>
""",
    },
}

PAGES["es"] = {
    "home": {
        "title": "Tecnología para personas ciegas en Egipto — Egyptian Blind Technology",
        "desc": "Una presentación de la tecnología para personas ciegas en Egipto: lectores de pantalla, braille, contenidos digitales accesibles y herramientas de estudio y trabajo.",
        "body": """
<h1>Tecnología para personas ciegas en Egipto</h1>
<p class="lead">Este sitio presenta la tecnología para personas ciegas en Egipto: las herramientas y los programas en los que se apoyan las personas ciegas para leer, escribir, estudiar y trabajar, y la manera de hacer que los contenidos digitales sean utilizables para ellas.</p>
<h2>Qué cubre el sitio</h2>
<ul>
  <li>Los lectores de pantalla en ordenador y en teléfono, como NVDA, y cómo se usan para leer, escribir y navegar.</li>
  <li>El braille: la lectura al tacto, las líneas braille electrónicas y la impresión en braille.</li>
  <li>La accesibilidad de los contenidos digitales: sitios web, documentos, libros y exámenes.</li>
  <li>Las herramientas de estudio y trabajo que usan a diario las personas ciegas en Egipto.</li>
</ul>
<h2>Para quién es</h2>
<p>Para las personas ciegas y con baja visión, y para quienes les enseñan o trabajan con ellas: docentes, familias y desarrolladores que quieren que sus sitios y programas funcionen con un lector de pantalla.</p>
<h2>El contenido</h2>
<p>El sitio está empezando y el contenido se irá añadiendo poco a poco. Páginas disponibles ahora: <a href="{about}">Sobre el sitio</a> y <a href="{contact}">Contacto</a>.</p>
""",
    },
    "about": {
        "title": "Sobre el sitio — Egyptian Blind Technology",
        "desc": "Qué pretende el sitio, para quién es y cómo se construyó para funcionar con lectores de pantalla, siguiendo las WCAG 2.2 nivel AA.",
        "body": """
<h1>Sobre el sitio</h1>
<p class="lead">El objetivo de este sitio es ser una referencia sencilla sobre la tecnología para personas ciegas en Egipto: qué herramientas existen, cómo las usan las personas ciegas para estudiar, trabajar y vivir a diario, y cómo construir contenidos digitales que un lector de pantalla pueda leer.</p>
<h2>Para quién está escrito</h2>
<ul>
  <li>Para personas ciegas y con baja visión que quieren saber qué herramientas existen y cómo usarlas.</li>
  <li>Para docentes y familias que acompañan a un estudiante ciego.</li>
  <li>Para desarrolladores y creadores de contenido que quieren sitios y documentos que funcionen con un lector de pantalla.</li>
</ul>
<h2>Cómo se construyó el sitio</h2>
<p>El sitio está escrito en HTML y con estilos CSS. Su contenido está disponible en treinta idiomas, y cada página declara su idioma y su dirección de lectura, incluida la dirección de derecha a izquierda para el árabe, el hebreo y el persa. Incluye:</p>
<ul>
  <li>Encabezados jerárquicos y una alternativa textual para cada imagen.</li>
  <li>Ninguna tabla en ninguna página; la información se presenta con encabezados y listas.</li>
  <li>Alto contraste entre el texto y el fondo, y un tamaño de letra que crece con los ajustes del navegador.</li>
  <li>Uso completo con el teclado, con un enlace para saltar al contenido y un indicador de foco visible.</li>
  <li>Respeto del ajuste del sistema para reducir el movimiento.</li>
  <li>Nombres claros en enlaces y botones, y cada versión de idioma enlazada con las demás.</li>
</ul>
<p>Estos elementos siguen las Pautas de Accesibilidad para el Contenido Web, WCAG 2.2, nivel AA.</p>
<h2>Principios del contenido</h2>
<ul>
  <li>El sitio no tiene formularios que recojan datos ni herramientas de seguimiento o analítica de visitantes.</li>
  <li>No se muestra publicidad.</li>
  <li>El contenido está escrito con un lenguaje claro y se actualiza poco a poco.</li>
</ul>
<p>Para cualquier comentario sobre el sitio o su accesibilidad, la página de <a href="{contact}">Contacto</a> es la vía más rápida.</p>
""",
    },
    "contact": {
        "title": "Contacto — Egyptian Blind Technology",
        "desc": "Cómo contactar con el sitio Egyptian Blind Technology por correo electrónico, sin formularios ni recogida de datos.",
        "body": """
<h1>Contacto</h1>
<p class="lead">Para cualquier pregunta o comentario sobre el sitio o su contenido, puedes escribirnos por correo electrónico.</p>
<h2>Correo electrónico</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>Antes de escribir</h2>
<ul>
  <li>En esta página no hay ningún formulario y no pedimos tu nombre, tu teléfono ni ningún otro dato; basta con enviar un mensaje desde tu propio correo.</li>
  <li>Si tu comentario se refiere a una parte concreta del sitio, indica el nombre de la página en el mensaje.</li>
  <li>La respuesta puede tardar algún tiempo.</li>
</ul>
<p>También puedes leer <a href="{about}">Sobre el sitio</a> para ver cómo se construyó, o volver a la <a href="{home}">página de inicio</a>.</p>
""",
    },
    "notfound": {
        "title": "Página no encontrada — Egyptian Blind Technology",
        "desc": "La página solicitada no existe en el sitio Egyptian Blind Technology.",
        "body": """
<h1>Página no encontrada</h1>
<p class="lead">El enlace que has abierto no lleva a una página de este sitio.</p>
<p>Puedes volver a la <a href="{home}">página de inicio</a>, leer <a href="{about}">Sobre el sitio</a> o usar la página de <a href="{contact}">Contacto</a>.</p>
""",
    },
}

PAGES["tr"] = {
    "home": {
        "title": "Mısır'da görme engelliler için teknoloji — Egyptian Blind Technology",
        "desc": "Mısır'da görme engelliler için teknolojiye giriş: ekran okuyucular, braille, erişilebilir dijital içerik ve günlük çalışma araçları.",
        "body": """
<h1>Mısır'da görme engelliler için teknoloji</h1>
<p class="lead">Bu site, Mısır'da görme engelliler için teknolojiyi tanıtmak üzere bir alan: görme engellilerin okumak, yazmak, öğrenmek ve çalışmak için dayandığı araçlar ve programlar, dijital içeriğin onlar için nasıl kullanılabilir hâle getirilebileceği.</p>
<h2>Site neleri kapsıyor</h2>
<ul>
  <li>Bilgisayarda ve telefonda ekran okuyucular, NVDA gibi, ve bunların okuma, yazma ve gezinmede kullanımı.</li>
  <li>Braille: dokunarak okuma, elektronik braille satırları ve braille baskı.</li>
  <li>Dijital içeriğin erişilebilirliği: web siteleri, belgeler, kitaplar ve sınavlar.</li>
  <li>Mısır'da görme engellilerin günlük olarak kullandığı öğrenme ve çalışma araçları.</li>
</ul>
<h2>Kimler için</h2>
<p>Görme engelliler ve az görenler ile onlara öğretmenlik yapan veya birlikte çalışan kişiler için: öğretmenler, aileler ve sitelerinin, programlarının bir ekran okuyucuyla çalışmasını isteyen geliştiriciler.</p>
<h2>İçerik</h2>
<p>Site henüz başlangıçta ve içerik zamanla eklenecek. Şu anda açık sayfalar: <a href="{about}">Site hakkında</a> ve <a href="{contact}">İletişim</a>.</p>
""",
    },
    "about": {
        "title": "Site hakkında — Egyptian Blind Technology",
        "desc": "Sitenin amacı, kime seslendiği ve ekran okuyucularla çalışacak biçimde, WCAG 2.2 AA düzeyine göre nasıl kurulduğu.",
        "body": """
<h1>Site hakkında</h1>
<p class="lead">Bu sitenin amacı, Mısır'da görme engelliler için teknoloji konusunda sade bir başvuru kaynağı olmak: hangi araçlar var, görme engelliler bunları öğrenmede, çalışmada ve günlük yaşamda nasıl kullanıyor, ve bir ekran okuyucunun okuyabileceği dijital içerik nasıl kurulur.</p>
<h2>Kimler için yazıldı</h2>
<ul>
  <li>Hangi araçların olduğunu ve nasıl kullanıldığını öğrenmek isteyen görme engelliler ve az görenler için.</li>
  <li>Görme engelli bir öğrenciye eşlik eden öğretmenler ve aileler için.</li>
  <li>Sitelerinin ve belgelerinin bir ekran okuyucuyla çalışmasını isteyen geliştiriciler ve içerik üreticileri için.</li>
</ul>
<h2>Site nasıl kuruldu</h2>
<p>Site HTML ile yazıldı ve CSS ile biçimlendirildi. İçeriği otuz dilde sunuluyor ve her sayfa kendi dilini ve yazı yönünü bildiriyor; Arapça, İbranice ve Farsça için sağdan sola yön dâhil. Şunlar gözetildi:</p>
<ul>
  <li>Sıralı başlıklar ve her görsel için metin alternatifi.</li>
  <li>Hiçbir sayfada tablo yok; bilgiler başlıklar ve listeler hâlinde sunuluyor.</li>
  <li>Metin ile arka plan arasında yüksek karşıtlık ve tarayıcı ayarlarıyla büyüyen yazı boyutu.</li>
  <li>Klavyeyle tam kullanım, içeriğe atlama bağlantısı ve belirgin odak göstergesi.</li>
  <li>İşletim sisteminin "hareketi azalt" ayarına saygı.</li>
  <li>Bağlantılar ve düğmeler için açık adlar ve her dil sürümünün diğerlerine bağlanması.</li>
</ul>
<p>Bu öğeler Web İçeriği Erişilebilirlik Yönergeleri WCAG 2.2, AA düzeyini izler.</p>
<h2>İçerik ilkeleri</h2>
<ul>
  <li>Sitede veri toplayan form yok, ziyaretçileri izleyen veya çözümleyen araç yok.</li>
  <li>Reklam gösterilmiyor.</li>
  <li>İçerik açık bir dille yazılıyor ve zamanla güncelleniyor.</li>
</ul>
<p>Site veya erişilebilirliği hakkında her türlü görüş için <a href="{contact}">İletişim</a> sayfası en kısa yoldur.</p>
""",
    },
    "contact": {
        "title": "İletişim — Egyptian Blind Technology",
        "desc": "Egyptian Blind Technology sitesiyle e-posta yoluyla iletişim; form yok, veri toplama yok.",
        "body": """
<h1>İletişim</h1>
<p class="lead">Site veya içeriği hakkında her soru ya da görüş için bize e-posta ile yazabilirsiniz.</p>
<h2>E-posta</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>Yazmadan önce</h2>
<ul>
  <li>Bu sayfada hiçbir form yok; adınızı, telefon numaranızı veya başka bir veriyi istemiyoruz. Kendi e-postanızdan bir ileti göndermeniz yeterli.</li>
  <li>Görüşünüz sitenin belirli bir bölümüyle ilgiliyse iletinizde sayfanın adını belirtin.</li>
  <li>Yanıt biraz zaman alabilir.</li>
</ul>
<p>Sitenin nasıl kurulduğunu görmek için <a href="{about}">Site hakkında</a> sayfasını okuyabilir ya da <a href="{home}">ana sayfaya</a> dönebilirsiniz.</p>
""",
    },
    "notfound": {
        "title": "Sayfa bulunamadı — Egyptian Blind Technology",
        "desc": "İstenen sayfa Egyptian Blind Technology sitesinde yok.",
        "body": """
<h1>Sayfa bulunamadı</h1>
<p class="lead">Açtığınız bağlantı bu sitede bir sayfaya çıkmıyor.</p>
<p><a href="{home}">Ana sayfaya</a> dönebilir, <a href="{about}">Site hakkında</a> sayfasını okuyabilir ya da <a href="{contact}">İletişim</a> sayfasını kullanabilirsiniz.</p>
""",
    },
}

PAGES["he"] = {
    "home": {
        "title": "טכנולוגיה לעיוורים במצרים — Egyptian Blind Technology",
        "desc": "מבוא לטכנולוגיה לעיוורים במצרים: קוראי מסך, כתב ברייל, תוכן דיגיטלי נגיש וכלים יומיומיים ללימודים ולעבודה.",
        "body": """
<h1>טכנולוגיה לעיוורים במצרים</h1>
<p class="lead">אתר זה הוא מרחב להצגת הטכנולוגיה לעיוורים במצרים: הכלים והתוכנות שעליהם נשענים עיוורים בקריאה, בכתיבה, בלימודים ובעבודה, והדרך שבה תוכן דיגיטלי יכול להיות שמיש עבורם.</p>
<h2>מה האתר מכסה</h2>
<ul>
  <li>קוראי מסך במחשב ובטלפון, כמו NVDA, והשימוש בהם לקריאה, כתיבה וגלישה.</li>
  <li>כתב ברייל: קריאה במישוש, צגי ברייל אלקטרוניים והדפסה בברייל.</li>
  <li>נגישות של תוכן דיגיטלי: אתרי אינטרנט, מסמכים, ספרים ומבחנים.</li>
  <li>כלי לימודים ועבודה יומיומיים שבהם משתמשים עיוורים במצרים.</li>
</ul>
<h2>למי האתר מיועד</h2>
<p>לעיוורים ולקויי ראייה, ולמי שמלמד אותם או עובד איתם: מורים, הורים ומפתחים שרוצים שהאתרים והתוכנות שלהם יעבדו עם קורא מסך.</p>
<h2>התוכן</h2>
<p>האתר בראשיתו, והתוכן יתווסף בהדרגה. העמודים הזמינים כעת: <a href="{about}">אודות האתר</a> ו<a href="{contact}">יצירת קשר</a>.</p>
""",
    },
    "about": {
        "title": "אודות האתר — Egyptian Blind Technology",
        "desc": "לשם מה מיועד האתר, למי הוא נכתב, וכיצד נבנה כדי לעבוד עם קוראי מסך לפי WCAG 2.2 ברמה AA.",
        "body": """
<h1>אודות האתר</h1>
<p class="lead">מטרת האתר היא לשמש מקור פשוט על הטכנולוגיה לעיוורים במצרים: אילו כלים קיימים, כיצד עיוורים משתמשים בהם בלימודים, בעבודה ובחיי היום יום, וכיצד בונים תוכן דיגיטלי שקורא מסך יכול לקרוא.</p>
<h2>למי נכתב</h2>
<ul>
  <li>לעיוורים ולקויי ראייה שרוצים לדעת אילו כלים קיימים וכיצד להשתמש בהם.</li>
  <li>למורים ולהורים שמלווים תלמיד עיוור.</li>
  <li>למפתחים וליוצרי תוכן שרוצים אתרים ומסמכים שעובדים עם קורא מסך.</li>
</ul>
<h2>כיצד נבנה האתר</h2>
<p>האתר כתוב ב-HTML ומעוצב ב-CSS. התוכן זמין בשלושים שפות, וכל עמוד מצהיר על השפה ועל כיוון הכתיבה שלו, כולל כיוון מימין לשמאל לערבית, לעברית ולפרסית. הושם לב לדברים האלה:</p>
<ul>
  <li>כותרות בסדר היררכי, וחלופת טקסט לכל תמונה.</li>
  <li>אין טבלאות באף עמוד; המידע מוצג בכותרות וברשימות.</li>
  <li>ניגודיות גבוהה בין הטקסט לרקע, וגודל טקסט שגדל עם הגדרות הדפדפן.</li>
  <li>שימוש מלא במקלדת, עם קישור לדילוג לתוכן וסימון ברור למיקום המיקוד.</li>
  <li>כיבוד הגדרת "צמצום תנועה" במערכת ההפעלה.</li>
  <li>שמות ברורים לקישורים ולכפתורים, וקישור בין כל גרסת שפה לשאר.</li>
</ul>
<p>אלה עומדים בהנחיות לנגישות תכנים באינטרנט, WCAG 2.2, ברמה AA.</p>
<h2>עקרונות התוכן</h2>
<ul>
  <li>אין באתר טפסים לאיסוף מידע ואין כלי מעקב או ניתוח של מבקרים.</li>
  <li>לא מוצגות פרסומות.</li>
  <li>התוכן כתוב בשפה פשוטה ומתעדכן בהדרגה.</li>
</ul>
<p>לכל הערה על האתר או על הנגישות שלו, עמוד <a href="{contact}">יצירת קשר</a> הוא הדרך המהירה.</p>
""",
    },
    "contact": {
        "title": "יצירת קשר — Egyptian Blind Technology",
        "desc": "דרך ליצירת קשר עם אתר Egyptian Blind Technology בדואר אלקטרוני, בלי טפסים ובלי איסוף מידע.",
        "body": """
<h1>יצירת קשר</h1>
<p class="lead">לכל שאלה או הערה על האתר או על התוכן שלו, אפשר לכתוב לנו בדואר אלקטרוני.</p>
<h2>דואר אלקטרוני</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>לפני שכותבים</h2>
<ul>
  <li>אין בעמוד הזה טפסים, ואיננו מבקשים את שמכם, את מספר הטלפון שלכם או מידע אחר; די בהודעה מהדואר האלקטרוני שלכם.</li>
  <li>אם ההערה שלכם נוגעת לחלק מסוים באתר, כתבו בהודעה את שם העמוד.</li>
  <li>התשובה עשויה לקחת זמן מה.</li>
</ul>
<p>אפשר גם לקרוא <a href="{about}">אודות האתר</a> כדי לראות כיצד נבנה, או לחזור ל<a href="{home}">עמוד הבית</a>.</p>
""",
    },
    "notfound": {
        "title": "העמוד לא נמצא — Egyptian Blind Technology",
        "desc": "העמוד המבוקש אינו קיים באתר Egyptian Blind Technology.",
        "body": """
<h1>העמוד לא נמצא</h1>
<p class="lead">הקישור שפתחתם אינו מוביל לעמוד באתר הזה.</p>
<p>אפשר לחזור ל<a href="{home}">עמוד הבית</a>, לקרוא <a href="{about}">אודות האתר</a>, או להשתמש בעמוד <a href="{contact}">יצירת קשר</a>.</p>
""",
    },
}

PAGES["zh"] = {
    "home": {
        "title": "埃及的盲人科技 — Egyptian Blind Technology",
        "desc": "介绍埃及的盲人科技：屏幕阅读器、盲文、无障碍的数字内容，以及日常学习和工作的工具。",
        "body": """
<h1>埃及的盲人科技</h1>
<p class="lead">本站是一个介绍埃及盲人科技的空间：盲人在阅读、写作、学习和工作中所依赖的工具与软件，以及如何让数字内容对他们可用。</p>
<h2>本站涵盖的内容</h2>
<ul>
  <li>电脑和手机上的屏幕阅读器，例如 NVDA，以及它们在阅读、写作和浏览中的使用。</li>
  <li>盲文：触摸阅读、电子盲文显示器和盲文打印。</li>
  <li>无障碍的数字内容：网站、文档、书籍和考试。</li>
  <li>埃及盲人日常使用的学习和工作工具。</li>
</ul>
<h2>适合谁</h2>
<p>适合盲人和低视力者，也适合教他们或与他们共事的人：老师、家长，以及希望自己的网站和程序能与屏幕阅读器配合工作的开发者。</p>
<h2>内容</h2>
<p>本站刚刚起步，内容会逐步增加。现有页面：<a href="{about}">关于本站</a>和<a href="{contact}">联系我们</a>。</p>
""",
    },
    "about": {
        "title": "关于本站 — Egyptian Blind Technology",
        "desc": "本站的目标、读者，以及如何按照 WCAG 2.2 AA 级标准构建，以便与屏幕阅读器配合使用。",
        "body": """
<h1>关于本站</h1>
<p class="lead">本站的目标是成为一份关于埃及盲人科技的简明参考：有哪些工具，盲人如何在学习和工作与日常生活中使用它们，以及如何构建屏幕阅读器能够读取的数字内容。</p>
<h2>写给谁</h2>
<ul>
  <li>写给想了解有哪些工具以及如何使用它们的盲人和低视力者。</li>
  <li>写给陪伴盲人学生的老师和家长。</li>
  <li>写给希望网站和文档能与屏幕阅读器配合工作的开发者和内容创作者。</li>
</ul>
<h2>本站是如何构建的</h2>
<p>本站用 HTML 编写，用 CSS 排版。内容提供三十种语言，每个页面都声明自己的语言和文字方向，包括阿拉伯语、希伯来语和波斯语的从右到左。本站注意了以下几点：</p>
<ul>
  <li>层次分明的标题，每个图像都有替代文本。</li>
  <li>任何页面都没有表格；信息以标题和列表的形式呈现。</li>
  <li>文字与背景对比度高，字号随浏览器设置放大。</li>
  <li>可完全用键盘操作，有跳转到内容的链接和清晰的焦点指示。</li>
  <li>尊重操作系统的“减少动态效果”设置。</li>
  <li>链接和按钮名称清楚，各语言版本相互链接。</li>
</ul>
<p>以上遵循《网页内容无障碍指南》WCAG 2.2 的 AA 级。</p>
<h2>内容原则</h2>
<ul>
  <li>本站没有收集数据的表单，也没有跟踪或分析访客的工具。</li>
  <li>不展示广告。</li>
  <li>内容用清楚的语言撰写，并逐步更新。</li>
</ul>
<p>对本站或其无障碍有任何意见，<a href="{contact}">联系我们</a>页面是最快的途径。</p>
""",
    },
    "contact": {
        "title": "联系我们 — Egyptian Blind Technology",
        "desc": "通过电子邮件联系 Egyptian Blind Technology 网站，无需表单，也不收集数据。",
        "body": """
<h1>联系我们</h1>
<p class="lead">对本站或本站内容有任何问题或意见，都可以通过电子邮件给我们写信。</p>
<h2>电子邮件</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>写信之前</h2>
<ul>
  <li>本页没有表单，我们不会索要您的姓名、电话号码或任何其他信息；用您自己的邮箱发一封信就够了。</li>
  <li>如果您的意见针对网站的某个部分，请在信中写明页面名称。</li>
  <li>回复可能需要一些时间。</li>
</ul>
<p>您也可以阅读<a href="{about}">关于本站</a>了解它是如何构建的，或返回<a href="{home}">首页</a>。</p>
""",
    },
    "notfound": {
        "title": "页面不存在 — Egyptian Blind Technology",
        "desc": "所请求的页面在 Egyptian Blind Technology 网站上不存在。",
        "body": """
<h1>页面不存在</h1>
<p class="lead">您打开的链接没有指向本网站的任何页面。</p>
<p>您可以返回<a href="{home}">首页</a>，阅读<a href="{about}">关于本站</a>，或使用<a href="{contact}">联系我们</a>页面。</p>
""",
    },
}

PAGES["ko"] = {
    "home": {
        "title": "이집트의 시각장애인 기술 — Egyptian Blind Technology",
        "desc": "이집트의 시각장애인 기술을 소개합니다: 화면 낭독기, 점자, 접근 가능한 디지털 콘텐츠, 그리고 일상적인 학습과 업무 도구.",
        "body": """
<h1>이집트의 시각장애인 기술</h1>
<p class="lead">이 사이트는 이집트의 시각장애인 기술을 소개하는 공간입니다. 시각장애인이 읽고 쓰고 공부하고 일할 때 의지하는 도구와 프로그램, 그리고 디지털 콘텐츠를 그들에게 쓸 수 있게 만드는 방법을 다룹니다.</p>
<h2>사이트가 다루는 내용</h2>
<ul>
  <li>컴퓨터와 휴대전화의 화면 낭독기(예: NVDA)와 이를 이용한 읽기, 쓰기, 탐색.</li>
  <li>점자: 손으로 읽기, 전자 점자 표시기, 점자 인쇄.</li>
  <li>디지털 콘텐츠의 접근성: 웹사이트, 문서, 책, 시험.</li>
  <li>이집트의 시각장애인이 매일 쓰는 학습 및 업무 도구.</li>
</ul>
<h2>누구를 위한 사이트인가</h2>
<p>시각장애인과 저시력인, 그리고 그들을 가르치거나 함께 일하는 사람들, 즉 교사와 학부모, 그리고 자신의 사이트와 프로그램이 화면 낭독기와 함께 작동하기를 바라는 개발자를 위한 곳입니다.</p>
<h2>콘텐츠</h2>
<p>사이트는 이제 시작이며 콘텐츠는 차차 더해집니다. 지금 볼 수 있는 페이지: <a href="{about}">사이트 소개</a>, <a href="{contact}">문의</a>.</p>
""",
    },
    "about": {
        "title": "사이트 소개 — Egyptian Blind Technology",
        "desc": "사이트의 목적과 대상, 그리고 WCAG 2.2 AA 수준에 맞추어 화면 낭독기와 함께 작동하도록 만든 방법.",
        "body": """
<h1>사이트 소개</h1>
<p class="lead">이 사이트의 목적은 이집트의 시각장애인 기술에 관한 간단한 참고 자료가 되는 것입니다. 어떤 도구가 있는지, 시각장애인이 그것을 공부와 일, 일상에서 어떻게 쓰는지, 그리고 화면 낭독기가 읽을 수 있는 디지털 콘텐츠를 어떻게 만드는지 다룹니다.</p>
<h2>누구를 위해 썼는가</h2>
<ul>
  <li>어떤 도구가 있고 어떻게 쓰는지 알고 싶은 시각장애인과 저시력인.</li>
  <li>시각장애 학생과 함께하는 교사와 학부모.</li>
  <li>자신의 사이트와 문서가 화면 낭독기와 함께 작동하기를 바라는 개발자와 콘텐츠 제작자.</li>
</ul>
<h2>사이트를 만든 방법</h2>
<p>사이트는 HTML로 쓰고 CSS로 꾸몄습니다. 콘텐츠는 서른 개 언어로 제공되며, 모든 페이지가 자신의 언어와 글자 방향을 밝힙니다. 아랍어, 히브리어, 페르시아어의 오른쪽에서 왼쪽 방향도 포함됩니다. 다음을 지켰습니다:</p>
<ul>
  <li>순서에 맞는 제목 구조와 모든 이미지의 대체 텍스트.</li>
  <li>어떤 페이지에도 표가 없고, 정보는 제목과 목록으로 제시합니다.</li>
  <li>글자와 배경의 높은 대비, 브라우저 설정에 따라 커지는 글자 크기.</li>
  <li>키보드만으로 모든 기능 사용, 콘텐츠로 건너뛰는 링크, 뚜렷한 포커스 표시.</li>
  <li>운영체제의 '동작 줄이기' 설정 존중.</li>
  <li>링크와 버튼의 분명한 이름, 각 언어판 사이의 상호 연결.</li>
</ul>
<p>이 요소들은 웹 콘텐츠 접근성 지침 WCAG 2.2의 AA 수준을 따릅니다.</p>
<h2>콘텐츠 원칙</h2>
<ul>
  <li>사이트에는 정보를 수집하는 양식이 없고, 방문자를 추적하거나 분석하는 도구도 없습니다.</li>
  <li>광고를 표시하지 않습니다.</li>
  <li>콘텐츠는 쉬운 말로 쓰고 차차 갱신합니다.</li>
</ul>
<p>사이트나 접근성에 대한 의견은 <a href="{contact}">문의</a> 페이지가 가장 빠른 길입니다.</p>
""",
    },
    "contact": {
        "title": "문의 — Egyptian Blind Technology",
        "desc": "양식이나 정보 수집 없이 이메일로 Egyptian Blind Technology 사이트에 문의하는 방법.",
        "body": """
<h1>문의</h1>
<p class="lead">사이트나 콘텐츠에 관한 질문이나 의견은 이메일로 보내 주세요.</p>
<h2>이메일</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>보내기 전에</h2>
<ul>
  <li>이 페이지에는 어떤 양식도 없고, 이름이나 전화번호 등 어떤 정보도 요구하지 않습니다. 본인의 이메일에서 보내는 것으로 충분합니다.</li>
  <li>의견이 사이트의 특정 부분에 관한 것이라면 메일에 그 페이지 이름을 적어 주세요.</li>
  <li>답장에는 시간이 걸릴 수 있습니다.</li>
</ul>
<p><a href="{about}">사이트 소개</a>에서 어떻게 만들어졌는지 읽어 보시거나 <a href="{home}">첫 페이지</a>로 돌아가실 수 있습니다.</p>
""",
    },
    "notfound": {
        "title": "페이지를 찾을 수 없습니다 — Egyptian Blind Technology",
        "desc": "요청한 페이지가 Egyptian Blind Technology 사이트에 없습니다.",
        "body": """
<h1>페이지를 찾을 수 없습니다</h1>
<p class="lead">여신 링크는 이 사이트의 페이지로 이어지지 않습니다.</p>
<p><a href="{home}">첫 페이지</a>로 돌아가거나 <a href="{about}">사이트 소개</a>를 읽으시거나 <a href="{contact}">문의</a> 페이지를 이용하세요.</p>
""",
    },
}

PAGES["sw"] = {
    "home": {
        "title": "Teknolojia kwa wasioona nchini Misri — Egyptian Blind Technology",
        "desc": "Utangulizi wa teknolojia kwa wasioona nchini Misri: visomaji vya skrini, braille, maudhui ya kidijitali yanayofikika, na zana za kila siku za kusoma na kufanya kazi.",
        "body": """
<h1>Teknolojia kwa wasioona nchini Misri</h1>
<p class="lead">Tovuti hii ni nafasi ya kueleza teknolojia kwa wasioona nchini Misri: zana na programu ambazo wasioona hutegemea kusoma, kuandika, kusoma masomo na kufanya kazi, na jinsi maudhui ya kidijitali yanavyoweza kufanywa yatumike kwao.</p>
<h2>Tovuti inashughulikia nini</h2>
<ul>
  <li>Visomaji vya skrini kwenye kompyuta na simu, kama NVDA, na jinsi vinavyotumika kusoma, kuandika na kuvinjari.</li>
  <li>Braille: kusoma kwa kugusa, vionyeshi vya braille vya kielektroniki, na uchapishaji wa braille.</li>
  <li>Ufikivu wa maudhui ya kidijitali: tovuti, hati, vitabu na mitihani.</li>
  <li>Zana za kila siku za kusoma na kufanya kazi zinazotumiwa na wasioona nchini Misri.</li>
</ul>
<h2>Ni kwa ajili ya nani</h2>
<p>Kwa wasioona na wenye uoni hafifu, na kwa wanaowafundisha au kufanya kazi nao: walimu, wazazi, na watengenezaji wanaotaka tovuti na programu zao zifanye kazi na kisomaji cha skrini.</p>
<h2>Maudhui</h2>
<p>Tovuti iko mwanzoni, na maudhui yataongezwa hatua kwa hatua. Kurasa zilizopo sasa: <a href="{about}">Kuhusu tovuti</a> na <a href="{contact}">Mawasiliano</a>.</p>
""",
    },
    "about": {
        "title": "Kuhusu tovuti — Egyptian Blind Technology",
        "desc": "Lengo la tovuti, walengwa wake, na jinsi ilivyojengwa kufanya kazi na visomaji vya skrini kwa mujibu wa WCAG 2.2 kiwango cha AA.",
        "body": """
<h1>Kuhusu tovuti</h1>
<p class="lead">Lengo la tovuti hii ni kuwa mwongozo rahisi kuhusu teknolojia kwa wasioona nchini Misri: ni zana gani zilizopo, wasioona wanazitumiaje katika masomo, kazi na maisha ya kila siku, na jinsi maudhui ya kidijitali yanavyoweza kujengwa ili kisomaji cha skrini kiweze kuyasoma.</p>
<h2>Iliandikwa kwa ajili ya nani</h2>
<ul>
  <li>Wasioona na wenye uoni hafifu wanaotaka kujua zana zilizopo na jinsi ya kuzitumia.</li>
  <li>Walimu na wazazi wanaosindikiza mwanafunzi asiyeona.</li>
  <li>Watengenezaji na waundaji wa maudhui wanaotaka tovuti na hati zifanye kazi na kisomaji cha skrini.</li>
</ul>
<h2>Tovuti ilijengwaje</h2>
<p>Tovuti imeandikwa kwa HTML na kupambwa kwa CSS. Maudhui yake yanapatikana kwa lugha thelathini, na kila ukurasa unatangaza lugha yake na mwelekeo wake, ikiwemo mwelekeo wa kulia kwenda kushoto kwa Kiarabu, Kiebrania na Kiajemi. Mambo yafuatayo yamezingatiwa:</p>
<ul>
  <li>Vichwa vya habari kwa mpangilio, na maandishi mbadala kwa kila picha.</li>
  <li>Hakuna jedwali kwenye ukurasa wowote; taarifa zinaonyeshwa kwa vichwa na orodha.</li>
  <li>Utofautishaji mkubwa kati ya maandishi na mandhari, na ukubwa wa herufi unaokua na mipangilio ya kivinjari.</li>
  <li>Matumizi kamili kwa kibodi, pamoja na kiungo cha kuruka hadi maudhui na alama wazi ya mahali pa kulenga.</li>
  <li>Kuheshimu mpangilio wa mfumo wa "punguza mwendo".</li>
  <li>Majina wazi kwa viungo na vitufe, na kila toleo la lugha limeunganishwa na mengine.</li>
</ul>
<p>Haya yanafuata Mwongozo wa Ufikivu wa Maudhui ya Wavuti, WCAG 2.2, kiwango cha AA.</p>
<h2>Kanuni za maudhui</h2>
<ul>
  <li>Hakuna fomu za kukusanya taarifa kwenye tovuti, na hakuna zana za kufuatilia au kuchambua wageni.</li>
  <li>Hakuna matangazo yanayoonyeshwa.</li>
  <li>Maudhui yameandikwa kwa lugha rahisi na yanasasishwa hatua kwa hatua.</li>
</ul>
<p>Kwa maoni yoyote kuhusu tovuti au ufikivu wake, ukurasa wa <a href="{contact}">Mawasiliano</a> ni njia ya haraka zaidi.</p>
""",
    },
    "contact": {
        "title": "Mawasiliano — Egyptian Blind Technology",
        "desc": "Jinsi ya kuwasiliana na tovuti ya Egyptian Blind Technology kwa barua pepe, bila fomu na bila kukusanya taarifa.",
        "body": """
<h1>Mawasiliano</h1>
<p class="lead">Kwa swali au maoni yoyote kuhusu tovuti au maudhui yake, unaweza kutuandikia kwa barua pepe.</p>
<h2>Barua pepe</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>Kabla ya kuandika</h2>
<ul>
  <li>Hakuna fomu kwenye ukurasa huu, na hatukuombi jina lako, namba yako ya simu au taarifa nyingine yoyote; kutuma ujumbe kutoka barua pepe yako mwenyewe kunatosha.</li>
  <li>Ikiwa maoni yako yanahusu sehemu fulani ya tovuti, taja jina la ukurasa katika ujumbe wako.</li>
  <li>Jibu linaweza kuchukua muda.</li>
</ul>
<p>Unaweza pia kusoma <a href="{about}">Kuhusu tovuti</a> ili kuona jinsi ilivyojengwa, au kurudi kwenye <a href="{home}">ukurasa wa mwanzo</a>.</p>
""",
    },
    "notfound": {
        "title": "Ukurasa haupatikani — Egyptian Blind Technology",
        "desc": "Ukurasa ulioombwa haupo kwenye tovuti ya Egyptian Blind Technology.",
        "body": """
<h1>Ukurasa haupatikani</h1>
<p class="lead">Kiungo ulichofungua hakiendi kwenye ukurasa wa tovuti hii.</p>
<p>Unaweza kurudi kwenye <a href="{home}">ukurasa wa mwanzo</a>, kusoma <a href="{about}">Kuhusu tovuti</a>, au kutumia ukurasa wa <a href="{contact}">Mawasiliano</a>.</p>
""",
    },
}

PAGES["cs"] = {
    "home": {
        "title": "Technologie pro nevidomé v Egyptě — Egyptian Blind Technology",
        "desc": "Úvod do technologií pro nevidomé v Egyptě: čtečky obrazovky, braille, přístupný digitální obsah a každodenní nástroje pro studium a práci.",
        "body": """
<h1>Technologie pro nevidomé v Egyptě</h1>
<p class="lead">Tento web je prostorem pro představení technologií pro nevidomé v Egyptě: nástrojů a programů, o které se nevidomí opírají při čtení, psaní, studiu a práci, a způsobů, jak udělat digitální obsah použitelným i pro ně.</p>
<h2>Co web pokrývá</h2>
<ul>
  <li>Čtečky obrazovky na počítači a v telefonu, například NVDA, a jejich použití při čtení, psaní a prohlížení.</li>
  <li>Braille: čtení hmatem, elektronické braille displeje a tisk v braille.</li>
  <li>Přístupnost digitálního obsahu: weby, dokumenty, knihy a zkoušky.</li>
  <li>Každodenní nástroje pro studium a práci, které nevidomí v Egyptě používají.</li>
</ul>
<h2>Pro koho je web určen</h2>
<p>Pro nevidomé a slabozraké a pro ty, kdo je učí nebo s nimi pracují: učitele, rodiče a vývojáře, kteří chtějí, aby jejich weby a programy fungovaly se čtečkou obrazovky.</p>
<h2>Obsah</h2>
<p>Web je na začátku a obsah bude postupně přibývat. Nyní dostupné stránky: <a href="{about}">O webu</a> a <a href="{contact}">Kontakt</a>.</p>
""",
    },
    "about": {
        "title": "O webu — Egyptian Blind Technology",
        "desc": "Cíl webu, pro koho je určen a jak byl postaven, aby fungoval se čtečkami obrazovky podle WCAG 2.2 na úrovni AA.",
        "body": """
<h1>O webu</h1>
<p class="lead">Cílem tohoto webu je být jednoduchým zdrojem o technologiích pro nevidomé v Egyptě: jaké nástroje existují, jak je nevidomí používají při studiu, práci a v každodenním životě a jak vytvořit digitální obsah, který čtečka obrazovky dokáže přečíst.</p>
<h2>Pro koho je napsán</h2>
<ul>
  <li>Pro nevidomé a slabozraké, kteří chtějí vědět, jaké nástroje existují a jak je používat.</li>
  <li>Pro učitele a rodiče, kteří doprovázejí nevidomého studenta.</li>
  <li>Pro vývojáře a tvůrce obsahu, kteří chtějí weby a dokumenty fungující se čtečkou obrazovky.</li>
</ul>
<h2>Jak byl web postaven</h2>
<p>Web je napsán v HTML a upraven pomocí CSS. Jeho obsah je k dispozici ve třiceti jazycích a každá stránka uvádí svůj jazyk a směr písma, včetně směru zprava doleva pro arabštinu, hebrejštinu a perštinu. Byly dodrženy tyto zásady:</p>
<ul>
  <li>Hierarchické nadpisy a textová alternativa pro každý obrázek.</li>
  <li>Na žádné stránce nejsou tabulky; informace se zobrazují jako nadpisy a seznamy.</li>
  <li>Vysoký kontrast mezi textem a pozadím a velikost písma, která roste s nastavením prohlížeče.</li>
  <li>Plné ovládání klávesnicí, s odkazem pro přeskočení na obsah a zřetelným označením místa fokusu.</li>
  <li>Respektování systémového nastavení „omezit pohyb“.</li>
  <li>Jasné názvy odkazů a tlačítek a vzájemné propojení jazykových verzí.</li>
</ul>
<p>Tyto zásady vycházejí z Pravidel přístupnosti webového obsahu, WCAG 2.2, úroveň AA.</p>
<h2>Zásady obsahu</h2>
<ul>
  <li>Na webu nejsou formuláře ke sběru dat ani nástroje pro sledování či analýzu návštěvníků.</li>
  <li>Nezobrazuje se žádná reklama.</li>
  <li>Obsah je psán srozumitelným jazykem a postupně se aktualizuje.</li>
</ul>
<p>S jakoukoli připomínkou k webu nebo k jeho přístupnosti je stránka <a href="{contact}">Kontakt</a> nejrychlejší cestou.</p>
""",
    },
    "contact": {
        "title": "Kontakt — Egyptian Blind Technology",
        "desc": "Jak kontaktovat web Egyptian Blind Technology e-mailem, bez formulářů a bez sběru dat.",
        "body": """
<h1>Kontakt</h1>
<p class="lead">S jakoukoli otázkou nebo připomínkou k webu či jeho obsahu nám můžete napsat e-mailem.</p>
<h2>E-mail</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>Než napíšete</h2>
<ul>
  <li>Na této stránce nejsou žádné formuláře a neptáme se na vaše jméno, telefonní číslo ani jiné údaje; stačí poslat zprávu ze svého e-mailu.</li>
  <li>Pokud se vaše připomínka týká určité části webu, uveďte v e-mailu název stránky.</li>
  <li>Odpověď může nějakou dobu trvat.</li>
</ul>
<p>Můžete si také přečíst <a href="{about}">O webu</a>, abyste viděli, jak byl postaven, nebo se vrátit na <a href="{home}">úvodní stránku</a>.</p>
""",
    },
    "notfound": {
        "title": "Stránka nenalezena — Egyptian Blind Technology",
        "desc": "Požadovaná stránka na webu Egyptian Blind Technology neexistuje.",
        "body": """
<h1>Stránka nenalezena</h1>
<p class="lead">Odkaz, který jste otevřeli, nevede na stránku tohoto webu.</p>
<p>Můžete se vrátit na <a href="{home}">úvodní stránku</a>, přečíst <a href="{about}">O webu</a> nebo použít stránku <a href="{contact}">Kontakt</a>.</p>
""",
    },
}

NAV_LABELS = {
    "ar": {"home": "الرئيسية", "about": "عن الموقع", "contact": "تواصل"},
    "en": {"home": "Home", "about": "About", "contact": "Contact"},
    "fr": {"home": "Accueil", "about": "À propos", "contact": "Contact"},
    "fa": {"home": "خانه", "about": "دربارهٔ سایت", "contact": "تماس"},
    "es": {"home": "Inicio", "about": "Sobre el sitio", "contact": "Contacto"},
    "tr": {"home": "Ana sayfa", "about": "Site hakkında", "contact": "İletişim"},
    "he": {"home": "עמוד הבית", "about": "אודות האתר", "contact": "יצירת קשר"},
    "zh": {"home": "首页", "about": "关于本站", "contact": "联系我们"},
    "ko": {"home": "첫 페이지", "about": "사이트 소개", "contact": "문의"},
    "sw": {"home": "Mwanzo", "about": "Kuhusu tovuti", "contact": "Mawasiliano"},
    "cs": {"home": "Úvod", "about": "O webu", "contact": "Kontakt"},
}

for _code, _labels in NAV_LABELS.items():
    UI[_code]["nav_home"] = _labels["home"]
    UI[_code]["nav_about"] = _labels["about"]
    UI[_code]["nav_contact"] = _labels["contact"]

PAGES["it"] = {
    "home": {
        "title": "Tecnologie per le persone cieche in Egitto — Egyptian Blind Technology",
        "desc": "Una presentazione delle tecnologie per le persone cieche in Egitto: lettori di schermo, braille, contenuti digitali accessibili e strumenti per lo studio e il lavoro.",
        "body": """
<h1>Tecnologie per le persone cieche in Egitto</h1>
<p class="lead">Questo sito presenta le tecnologie per le persone cieche in Egitto: gli strumenti e i programmi su cui si basano le persone cieche per leggere, scrivere, studiare e lavorare, e il modo in cui i contenuti digitali possono diventare utilizzabili per loro.</p>
<h2>Che cosa copre il sito</h2>
<ul>
  <li>I lettori di schermo su computer e telefono, come NVDA, e il loro uso per leggere, scrivere e navigare.</li>
  <li>Il braille: la lettura al tatto, i display braille elettronici e la stampa in braille.</li>
  <li>L'accessibilità dei contenuti digitali: siti web, documenti, libri ed esami.</li>
  <li>Gli strumenti quotidiani per lo studio e il lavoro usati dalle persone cieche in Egitto.</li>
</ul>
<h2>A chi è rivolto</h2>
<p>Alle persone cieche e ipovedenti, e a chi insegna loro o lavora con loro: insegnanti, genitori e sviluppatori che vogliono che i propri siti e programmi funzionino con un lettore di schermo.</p>
<h2>I contenuti</h2>
<p>Il sito è all'inizio e i contenuti saranno aggiunti poco alla volta. Pagine disponibili ora: <a href="{about}">Informazioni sul sito</a> e <a href="{contact}">Contatti</a>.</p>
""",
    },
    "about": {
        "title": "Informazioni sul sito — Egyptian Blind Technology",
        "desc": "Gli obiettivi del sito, a chi è rivolto e come è stato costruito per funzionare con i lettori di schermo, secondo le WCAG 2.2 livello AA.",
        "body": """
<h1>Informazioni sul sito</h1>
<p class="lead">L'obiettivo di questo sito è essere un riferimento semplice sulle tecnologie per le persone cieche in Egitto: quali strumenti esistono, come le persone cieche li usano nello studio, nel lavoro e nella vita quotidiana, e come costruire contenuti digitali che un lettore di schermo possa leggere.</p>
<h2>A chi è scritto</h2>
<ul>
  <li>Alle persone cieche e ipovedenti che vogliono sapere quali strumenti esistono e come usarli.</li>
  <li>Agli insegnanti e ai genitori che accompagnano uno studente cieco.</li>
  <li>Agli sviluppatori e ai creatori di contenuti che vogliono siti e documenti che funzionano con un lettore di schermo.</li>
</ul>
<h2>Come è stato costruito il sito</h2>
<p>Il sito è scritto in HTML e impaginato con CSS. I contenuti sono disponibili in trenta lingue e ogni pagina dichiara la propria lingua e il proprio verso di scrittura, compreso il verso da destra a sinistra per arabo, ebraico e persiano. Sono stati rispettati questi elementi:</p>
<ul>
  <li>Titoli in ordine gerarchico e un'alternativa testuale per ogni immagine.</li>
  <li>Nessuna tabella in nessuna pagina; le informazioni sono presentate come titoli ed elenchi.</li>
  <li>Contrasto elevato tra testo e sfondo, e testo che cresce con le impostazioni del browser.</li>
  <li>Uso completo da tastiera, con un link per saltare al contenuto e un indicatore di focus ben visibile.</li>
  <li>Rispetto dell'impostazione di sistema «riduci il movimento».</li>
  <li>Nomi chiari per link e pulsanti, e ogni versione linguistica collegata alle altre.</li>
</ul>
<p>Questi elementi seguono le Linee guida per l'accessibilità dei contenuti web, WCAG 2.2, livello AA.</p>
<h2>Principi dei contenuti</h2>
<ul>
  <li>Nel sito non ci sono moduli che raccolgono dati né strumenti di tracciamento o analisi dei visitatori.</li>
  <li>Non viene mostrata pubblicità.</li>
  <li>I contenuti sono scritti in lingua chiara e aggiornati poco alla volta.</li>
</ul>
<p>Per qualsiasi osservazione sul sito o sulla sua accessibilità, la pagina <a href="{contact}">Contatti</a> è la via più rapida.</p>
""",
    },
    "contact": {
        "title": "Contatti — Egyptian Blind Technology",
        "desc": "Come contattare il sito Egyptian Blind Technology via e-mail, senza moduli e senza raccolta di dati.",
        "body": """
<h1>Contatti</h1>
<p class="lead">Per qualsiasi domanda o osservazione sul sito o sui suoi contenuti, puoi scriverci via e-mail.</p>
<h2>E-mail</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>Prima di scrivere</h2>
<ul>
  <li>In questa pagina non ci sono moduli e non chiediamo il tuo nome, il tuo numero di telefono o altri dati; basta un messaggio dal tuo indirizzo e-mail.</li>
  <li>Se la tua osservazione riguarda una parte specifica del sito, indica il nome della pagina nel messaggio.</li>
  <li>La risposta può richiedere un po' di tempo.</li>
</ul>
<p>Puoi anche leggere <a href="{about}">Informazioni sul sito</a> per vedere come è stato costruito, oppure tornare alla <a href="{home}">pagina iniziale</a>.</p>
""",
    },
    "notfound": {
        "title": "Pagina non trovata — Egyptian Blind Technology",
        "desc": "La pagina richiesta non esiste sul sito Egyptian Blind Technology.",
        "body": """
<h1>Pagina non trovata</h1>
<p class="lead">Il link che hai aperto non porta a una pagina di questo sito.</p>
<p>Puoi tornare alla <a href="{home}">pagina iniziale</a>, leggere <a href="{about}">Informazioni sul sito</a> oppure usare la pagina <a href="{contact}">Contatti</a>.</p>
""",
    },
}

UI["it"] = {
    "skip": "Vai al contenuto principale",
    "nav": "Menu principale",
    "lang_nav": "Scegli la lingua",
    "lang_current": "Lingua attuale",
    "footer_note": "Una presentazione delle tecnologie per le persone cieche in Egitto. Nessun modulo e nessun tracciamento dei visitatori.",
    "footer_contact": "Scrivici via e-mail",
    "brand_tagline": "Tecnologie per le persone cieche in Egitto",
}

NAV_LABELS["it"] = {"home": "Pagina iniziale", "about": "Informazioni sul sito", "contact": "Contatti"}

for _k, _v in NAV_LABELS["it"].items():
    UI["it"]["nav_" + _k] = _v

# ---- إضافات: المساعد الذكي، أدوات الذكاء الاصطناعي، وصفحة تواصل الجديدة ----

UI["ar"].update({
    "chat_label": "سؤالك",
    "chat_send": "أرسل السؤال",
    "chat_answer_heading": "الرد",
    "chat_empty": "اكتب سؤالًا أولًا.",
    "chat_quota": "خدمة المساعد وصلت إلى حد الاستخدام المجاني الآن. جرّب بعد قليل، أو استخدم أدوات الذكاء الاصطناعي مباشرة من صفحة الأدوات.",
    "chat_error": "تعذّر الحصول على رد الآن. حاول مرة أخرى بعد قليل.",
    "contact_name": "اسمك (اختياري)",
    "contact_message": "رسالتك",
    "contact_send_mail": "إرسال بالبريد الإلكتروني",
    "contact_send_wa": "إرسال عبر واتساب",
    "contact_form_note": "لا تُخزَّن رسالتك على خادم الموقع: يجهّز النموذج رسالة جاهزة في بريدك أو في واتساب، وأنت من يرسلها.",
    "contact_empty": "اكتب نص الرسالة أولًا.",
})

PAGES["ar"]["chat"] = {
    "title": "المساعد الذكي — تكنولوجيا المكفوفين في مصر",
    "desc": "مساعد ذكي يجيب بالعربية والإنجليزية عن تكنولوجيا المكفوفين في مصر وأدواتها.",
    "body": """
<h1>المساعد الذكي</h1>
<p class="lead">اسأل عن تكنولوجيا المكفوفين في مصر: قارئات الشاشة، وطريقة برايل، وإتاحة المحتوى، وأدوات الدراسة والعمل. يجيب المساعد بالعربية والإنجليزية.</p>
{chat_form}
<p class="note">لا نحتفظ بنص سؤالك ولا بالرد على خادم الموقع؛ يُرسل السؤال إلى مزوّد النموذج لعرض الرد. الحد الأقصى <strong>{limit}</strong> رسالة في الساعة، وإن انتهت حصة الخدمة المجانية ستظهر رسالة واضحة مع روابط بديلة.</p>
""",
}

PAGES["ar"]["tools"] = {
    "title": "أدوات الذكاء الاصطناعي — تكنولوجيا المكفوفين في مصر",
    "desc": "روابط رسمية لنماذج ووكلاء الذكاء الاصطناعي التي يمكن استخدامها مباشرة من المتصفح.",
    "body": """
<h1>أدوات الذكاء الاصطناعي</h1>
<p class="lead">نماذج ووكلاء ذكاء اصطناعي يمكن استخدامها مباشرة من المتصفح، بروابطها الرسمية، لمن يريد التوسع بعد المساعد الذكي في هذا الموقع.</p>
<h2>النماذج والوكلاء</h2>
{tools_list}
<p>هذه روابط رسمية لمواقع النماذج نفسها. لكل موقع حساب وسياسة استخدام خاصة به، وبعضها يحتاج تسجيلًا أو دفعًا لاستخدام النماذج الأقوى.</p>
""",
}

PAGES["ar"]["contact"] = {
    "title": "تواصل — تكنولوجيا المكفوفين في مصر",
    "desc": "وسائل التواصل مع موقع Egyptian Blind Technology: واتساب، وتليجرام، والبريد الإلكتروني، ونموذج رسالة.",
    "body": """
<h1>تواصل</h1>
<p class="lead">لأي سؤال أو ملاحظة عن الموقع أو محتواه، اختر الطريقة الأنسب لك.</p>
<h2>واتساب</h2>
<p><a class="contact-link" href="https://wa.me/201119085934">مراسلة على واتساب: 01119085934</a></p>
<h2>تليجرام</h2>
<p><a class="contact-link" href="https://t.me/+201119085934">مراسلة على تليجرام</a></p>
<h2>البريد الإلكتروني</h2>
<p><a class="mail" href="mailto:{email}" dir="ltr">{email}</a></p>
<h2>نموذج رسالة</h2>
{contact_form}
""",
}

UI["en"].update({
    "chat_label": "Your question",
    "chat_send": "Send question",
    "chat_answer_heading": "Answer",
    "chat_empty": "Write a question first.",
    "chat_quota": "The assistant has reached its free usage limit for now. Try again a little later, or use the AI tools directly from the tools page.",
    "chat_error": "No answer right now. Please try again in a moment.",
    "contact_name": "Your name (optional)",
    "contact_message": "Your message",
    "contact_send_mail": "Send by email",
    "contact_send_wa": "Send on WhatsApp",
    "contact_form_note": "Your message is not stored on the site's server: the form prepares a ready message in your email or WhatsApp, and you send it yourself.",
    "contact_empty": "Write the message first.",
})

PAGES["en"]["chat"] = {
    "title": "Assistant — Egyptian Blind Technology",
    "desc": "An assistant that answers in Arabic and English about blind technology in Egypt and its tools.",
    "body": """
<h1>Assistant</h1>
<p class="lead">Ask about blind technology in Egypt: screen readers, braille, accessible content, and tools for study and work. The assistant answers in Arabic and English.</p>
{chat_form}
<p class="note">Neither your question nor the answer is stored on the site's server; the question goes to the model provider to show the answer. The limit is <strong>{limit}</strong> messages per hour, and when the free quota runs out a clear message appears with alternative links.</p>
""",
}

PAGES["en"]["tools"] = {
    "title": "AI tools — Egyptian Blind Technology",
    "desc": "Official links to AI models and agents that can be used directly in the browser.",
    "body": """
<h1>AI tools</h1>
<p class="lead">AI models and agents you can use directly in the browser, with their official links, for anyone who wants to go further than this site's assistant.</p>
<h2>Models and agents</h2>
{tools_list}
<p>These are official links to the model sites themselves. Each site has its own account and terms, and some need signing up or paying to use the strongest models.</p>
""",
}

PAGES["en"]["contact"] = {
    "title": "Contact — Egyptian Blind Technology",
    "desc": "Ways to contact the Egyptian Blind Technology site: WhatsApp, Telegram, email, and a message form.",
    "body": """
<h1>Contact</h1>
<p class="lead">For any question or comment about the site or its content, choose whatever suits you.</p>
<h2>WhatsApp</h2>
<p><a class="contact-link" href="https://wa.me/201119085934">Message on WhatsApp: 01119085934</a></p>
<h2>Telegram</h2>
<p><a class="contact-link" href="https://t.me/+201119085934">Message on Telegram</a></p>
<h2>Email</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>Message form</h2>
{contact_form}
""",
}

UI["fr"].update({
    "chat_label": "Votre question",
    "chat_send": "Envoyer la question",
    "chat_answer_heading": "Réponse",
    "chat_empty": "Écrivez d'abord une question.",
    "chat_quota": "L'assistant a atteint sa limite d'utilisation gratuite pour le moment. Réessayez plus tard ou utilisez directement les outils d'IA depuis la page des outils.",
    "chat_error": "Aucune réponse pour l'instant. Réessayez dans un moment.",
    "contact_name": "Votre nom (facultatif)",
    "contact_message": "Votre message",
    "contact_send_mail": "Envoyer par e-mail",
    "contact_send_wa": "Envoyer sur WhatsApp",
    "contact_form_note": "Votre message n'est pas stocké sur le serveur du site : le formulaire prépare un message prêt dans votre e-mail ou WhatsApp, et c'est vous qui l'envoyez.",
    "contact_empty": "Écrivez d'abord le message.",
})

PAGES["fr"]["chat"] = {
    "title": "Assistant — Egyptian Blind Technology",
    "desc": "Un assistant qui répond en arabe et en anglais sur les technologies pour les aveugles en Égypte.",
    "body": """
<h1>Assistant</h1>
<p class="lead">Posez une question sur les technologies pour les aveugles en Égypte : lecteurs d'écran, braille, accessibilité des contenus, outils d'étude et de travail. L'assistant répond en arabe et en anglais.</p>
{chat_form}
<p class="note">Ni votre question ni la réponse ne sont stockées sur le serveur du site ; la question est envoyée au fournisseur du modèle pour afficher la réponse. La limite est de <strong>{limit}</strong> messages par heure ; lorsque le quota gratuit est épuisé, un message clair apparaît avec des liens de remplacement.</p>
""",
}

PAGES["fr"]["tools"] = {
    "title": "Outils d'IA — Egyptian Blind Technology",
    "desc": "Liens officiels vers des modèles et agents d'IA utilisables directement dans le navigateur.",
    "body": """
<h1>Outils d'IA</h1>
<p class="lead">Des modèles et agents d'IA utilisables directement dans le navigateur, avec leurs liens officiels, pour celles et ceux qui veulent aller plus loin que l'assistant de ce site.</p>
<h2>Modèles et agents</h2>
{tools_list}
<p>Ce sont des liens officiels vers les sites des modèles eux-mêmes. Chaque site a son propre compte et ses conditions, et certains demandent une inscription ou un paiement pour les modèles les plus puissants.</p>
""",
}

PAGES["fr"]["contact"] = {
    "title": "Contact — Egyptian Blind Technology",
    "desc": "Comment contacter le site Egyptian Blind Technology : WhatsApp, Telegram, e-mail et formulaire de message.",
    "body": """
<h1>Contact</h1>
<p class="lead">Pour toute question ou remarque sur le site ou son contenu, choisissez ce qui vous convient.</p>
<h2>WhatsApp</h2>
<p><a class="contact-link" href="https://wa.me/201119085934">Écrire sur WhatsApp : 01119085934</a></p>
<h2>Telegram</h2>
<p><a class="contact-link" href="https://t.me/+201119085934">Écrire sur Telegram</a></p>
<h2>E-mail</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>Formulaire de message</h2>
{contact_form}
""",
}

UI["it"].update({
    "chat_label": "La tua domanda",
    "chat_send": "Invia la domanda",
    "chat_answer_heading": "Risposta",
    "chat_empty": "Scrivi prima una domanda.",
    "chat_quota": "L'assistente ha raggiunto il limite di utilizzo gratuito per ora. Riprova più tardi oppure usa direttamente gli strumenti di IA dalla pagina degli strumenti.",
    "chat_error": "Nessuna risposta al momento. Riprova tra poco.",
    "contact_name": "Il tuo nome (facoltativo)",
    "contact_message": "Il tuo messaggio",
    "contact_send_mail": "Invia via e-mail",
    "contact_send_wa": "Invia su WhatsApp",
    "contact_form_note": "Il messaggio non viene memorizzato sul server del sito: il modulo prepara un messaggio pronto nella tua e-mail o su WhatsApp e sei tu a inviarlo.",
    "contact_empty": "Scrivi prima il messaggio.",
})

PAGES["it"]["chat"] = {
    "title": "Assistente — Egyptian Blind Technology",
    "desc": "Un assistente che risponde in arabo e in inglese sulle tecnologie per le persone cieche in Egitto.",
    "body": """
<h1>Assistente</h1>
<p class="lead">Fai una domanda sulle tecnologie per le persone cieche in Egitto: lettori di schermo, braille, accessibilità dei contenuti, strumenti di studio e lavoro. L'assistente risponde in arabo e in inglese.</p>
{chat_form}
<p class="note">Né la domanda né la risposta vengono memorizzate sul server del sito; la domanda viene inviata al fornitore del modello per mostrare la risposta. Il limite è di <strong>{limit}</strong> messaggi all'ora; quando la quota gratuita è esaurita appare un messaggio chiaro con link alternativi.</p>
""",
}

PAGES["it"]["tools"] = {
    "title": "Strumenti di IA — Egyptian Blind Technology",
    "desc": "Link ufficiali a modelli e agenti di IA utilizzabili direttamente nel browser.",
    "body": """
<h1>Strumenti di IA</h1>
<p class="lead">Modelli e agenti di IA utilizzabili direttamente nel browser, con i loro link ufficiali, per chi vuole andare oltre l'assistente di questo sito.</p>
<h2>Modelli e agenti</h2>
{tools_list}
<p>Sono link ufficiali ai siti dei modelli stessi. Ogni sito ha un proprio account e proprie condizioni, e alcuni richiedono una registrazione o un pagamento per i modelli più potenti.</p>
""",
}

PAGES["it"]["contact"] = {
    "title": "Contatti — Egyptian Blind Technology",
    "desc": "Come contattare il sito Egyptian Blind Technology: WhatsApp, Telegram, e-mail e modulo per un messaggio.",
    "body": """
<h1>Contatti</h1>
<p class="lead">Per qualsiasi domanda o osservazione sul sito o sui suoi contenuti, scegli ciò che preferisci.</p>
<h2>WhatsApp</h2>
<p><a class="contact-link" href="https://wa.me/201119085934">Scrivi su WhatsApp: 01119085934</a></p>
<h2>Telegram</h2>
<p><a class="contact-link" href="https://t.me/+201119085934">Scrivi su Telegram</a></p>
<h2>E-mail</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>Modulo per un messaggio</h2>
{contact_form}
""",
}

UI["fa"].update({
    "chat_label": "پرسش شما",
    "chat_send": "ارسال پرسش",
    "chat_answer_heading": "پاسخ",
    "chat_empty": "نخست یک پرسش بنویسید.",
    "chat_quota": "دستیار به سقف استفادهٔ رایگان رسیده است. کمی بعد دوباره تلاش کنید یا ابزارهای هوش مصنوعی را مستقیم از صفحهٔ ابزارها به کار ببرید.",
    "chat_error": "اکنون پاسخی دریافت نشد. کمی بعد دوباره تلاش کنید.",
    "contact_name": "نام شما (اختیاری)",
    "contact_message": "پیام شما",
    "contact_send_mail": "ارسال با ایمیل",
    "contact_send_wa": "ارسال با واتساپ",
    "contact_form_note": "پیام شما روی سرور سایت ذخیره نمی‌شود: فرم پیامی آماده در ایمیل یا واتساپ شما می‌سازد و خودتان آن را می‌فرستید.",
    "contact_empty": "نخست متن پیام را بنویسید.",
})

PAGES["fa"]["chat"] = {
    "title": "دستیار — Egyptian Blind Technology",
    "desc": "دستیاری که به فارسی‌نویسان و انگلیسی‌زبانان دربارهٔ فناوری نابینایان در مصر پاسخ می‌دهد.",
    "body": """
<h1>دستیار</h1>
<p class="lead">دربارهٔ فناوری نابینایان در مصر بپرسید: صفحه‌خوان‌ها، خط بریل، دسترس‌پذیری محتوا، و ابزارهای تحصیل و کار. دستیار به عربی و انگلیسی پاسخ می‌دهد.</p>
{chat_form}
<p class="note">نه پرسش شما و نه پاسخ روی سرور سایت ذخیره نمی‌شود؛ پرسش برای نمایش پاسخ به ارائه‌دهندهٔ مدل فرستاده می‌شود. سقف <strong>{limit}</strong> پیام در ساعت است و با پایان سهمیهٔ رایگان، پیامی روشن همراه با پیوندهای جانشین نمایش داده می‌شود.</p>
""",
}

PAGES["fa"]["tools"] = {
    "title": "ابزارهای هوش مصنوعی — Egyptian Blind Technology",
    "desc": "پیوندهای رسمی مدل‌ها و عامل‌های هوش مصنوعی که مستقیم در مرورگر به کار می‌روند.",
    "body": """
<h1>ابزارهای هوش مصنوعی</h1>
<p class="lead">مدل‌ها و عامل‌های هوش مصنوعی که مستقیم در مرورگر به کار می‌روند، با پیوندهای رسمی، برای کسانی که فراتر از دستیار این سایت می‌خواهند.</p>
<h2>مدل‌ها و عامل‌ها</h2>
{tools_list}
<p>این‌ها پیوندهای رسمی خود سایت‌های مدل‌ها هستند. هر سایت حساب و شرایط خود را دارد و برخی برای مدل‌های قوی‌تر به ثبت‌نام یا پرداخت نیاز دارند.</p>
""",
}

PAGES["fa"]["contact"] = {
    "title": "تماس — Egyptian Blind Technology",
    "desc": "راه‌های تماس با سایت Egyptian Blind Technology: واتساپ، تلگرام، ایمیل و فرم پیام.",
    "body": """
<h1>تماس</h1>
<p class="lead">برای هر پرسش یا نظر دربارهٔ سایت یا محتوای آن، هر راهی را که مناسب‌تر است انتخاب کنید.</p>
<h2>واتساپ</h2>
<p><a class="contact-link" href="https://wa.me/201119085934" dir="ltr">واتساپ: 01119085934</a></p>
<h2>تلگرام</h2>
<p><a class="contact-link" href="https://t.me/+201119085934" dir="ltr">تلگرام</a></p>
<h2>ایمیل</h2>
<p><a class="mail" href="mailto:{email}" dir="ltr">{email}</a></p>
<h2>فرم پیام</h2>
{contact_form}
""",
}

UI["es"].update({
    "chat_label": "Tu pregunta",
    "chat_send": "Enviar la pregunta",
    "chat_answer_heading": "Respuesta",
    "chat_empty": "Escribe primero una pregunta.",
    "chat_quota": "El asistente ha alcanzado su límite de uso gratuito por ahora. Inténtalo más tarde o usa directamente las herramientas de IA desde la página de herramientas.",
    "chat_error": "Ahora mismo no hay respuesta. Inténtalo de nuevo en un momento.",
    "contact_name": "Tu nombre (opcional)",
    "contact_message": "Tu mensaje",
    "contact_send_mail": "Enviar por correo",
    "contact_send_wa": "Enviar por WhatsApp",
    "contact_form_note": "Tu mensaje no se guarda en el servidor del sitio: el formulario prepara un mensaje listo en tu correo o en WhatsApp y lo envías tú.",
    "contact_empty": "Escribe primero el mensaje.",
})

PAGES["es"]["chat"] = {
    "title": "Asistente — Egyptian Blind Technology",
    "desc": "Un asistente que responde en árabe y en inglés sobre la tecnología para personas ciegas en Egipto.",
    "body": """
<h1>Asistente</h1>
<p class="lead">Pregunta sobre la tecnología para personas ciegas en Egipto: lectores de pantalla, braille, accesibilidad de los contenidos y herramientas de estudio y trabajo. El asistente responde en árabe y en inglés.</p>
{chat_form}
<p class="note">Ni tu pregunta ni la respuesta se guardan en el servidor del sitio; la pregunta se envía al proveedor del modelo para mostrar la respuesta. El límite es de <strong>{limit}</strong> mensajes por hora, y cuando se agota la cuota gratuita aparece un mensaje claro con enlaces alternativos.</p>
""",
}

PAGES["es"]["tools"] = {
    "title": "Herramientas de IA — Egyptian Blind Technology",
    "desc": "Enlaces oficiales a modelos y agentes de IA que se pueden usar directamente en el navegador.",
    "body": """
<h1>Herramientas de IA</h1>
<p class="lead">Modelos y agentes de IA que se pueden usar directamente en el navegador, con sus enlaces oficiales, para quien quiera ir más allá del asistente de este sitio.</p>
<h2>Modelos y agentes</h2>
{tools_list}
<p>Son enlaces oficiales a los sitios de los propios modelos. Cada sitio tiene su cuenta y sus condiciones, y algunos piden registro o pago para los modelos más potentes.</p>
""",
}

PAGES["es"]["contact"] = {
    "title": "Contacto — Egyptian Blind Technology",
    "desc": "Formas de contactar con el sitio Egyptian Blind Technology: WhatsApp, Telegram, correo electrónico y formulario de mensaje.",
    "body": """
<h1>Contacto</h1>
<p class="lead">Para cualquier pregunta o comentario sobre el sitio o su contenido, elige lo que te resulte más cómodo.</p>
<h2>WhatsApp</h2>
<p><a class="contact-link" href="https://wa.me/201119085934">Escribir por WhatsApp: 01119085934</a></p>
<h2>Telegram</h2>
<p><a class="contact-link" href="https://t.me/+201119085934">Escribir por Telegram</a></p>
<h2>Correo electrónico</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>Formulario de mensaje</h2>
{contact_form}
""",
}

UI["tr"].update({
    "chat_label": "Sorunuz",
    "chat_send": "Soruyu gönder",
    "chat_answer_heading": "Yanıt",
    "chat_empty": "Önce bir soru yazın.",
    "chat_quota": "Asistan şu an ücretsiz kullanım sınırına ulaştı. Biraz sonra tekrar deneyin veya yapay zekâ araçlarını doğrudan araçlar sayfasından kullanın.",
    "chat_error": "Şu anda yanıt alınamadı. Biraz sonra tekrar deneyin.",
    "contact_name": "Adınız (isteğe bağlı)",
    "contact_message": "Mesajınız",
    "contact_send_mail": "E-posta ile gönder",
    "contact_send_wa": "WhatsApp ile gönder",
    "contact_form_note": "Mesajınız sitenin sunucusunda saklanmaz: form, e-postanızda veya WhatsApp'ta hazır bir mesaj oluşturur ve onu siz gönderirsiniz.",
    "contact_empty": "Önce mesajı yazın.",
})

PAGES["tr"]["chat"] = {
    "title": "Asistan — Egyptian Blind Technology",
    "desc": "Mısır'da görme engelliler için teknoloji hakkında Arapça ve İngilizce yanıt veren bir asistan.",
    "body": """
<h1>Asistan</h1>
<p class="lead">Mısır'da görme engelliler için teknolojiyi sorun: ekran okuyucular, braille, içerik erişilebilirliği, öğrenme ve çalışma araçları. Asistan Arapça ve İngilizce yanıt verir.</p>
{chat_form}
<p class="note">Ne sorunuz ne de yanıt sitenin sunucusunda saklanır; soru, yanıtı göstermek için model sağlayıcısına gönderilir. Sınır saatte <strong>{limit}</strong> mesajdır ve ücretsiz kota dolduğunda alternatif bağlantılarla birlikte açık bir mesaj görünür.</p>
""",
}

PAGES["tr"]["tools"] = {
    "title": "Yapay zekâ araçları — Egyptian Blind Technology",
    "desc": "Tarayıcıda doğrudan kullanılabilen yapay zekâ modellerine ve ajanlarına resmî bağlantılar.",
    "body": """
<h1>Yapay zekâ araçları</h1>
<p class="lead">Tarayıcıda doğrudan kullanılabilen yapay zekâ modelleri ve ajanları, resmî bağlantılarıyla; bu sitenin asistanının ötesine geçmek isteyenler için.</p>
<h2>Modeller ve ajanlar</h2>
{tools_list}
<p>Bunlar model sitelerinin kendi resmî bağlantılarıdır. Her sitenin kendi hesabı ve koşulları vardır; bazıları en güçlü modeller için kayıt veya ödeme ister.</p>
""",
}

PAGES["tr"]["contact"] = {
    "title": "İletişim — Egyptian Blind Technology",
    "desc": "Egyptian Blind Technology sitesiyle iletişim yolları: WhatsApp, Telegram, e-posta ve mesaj formu.",
    "body": """
<h1>İletişim</h1>
<p class="lead">Site veya içeriği hakkında her soru ya da görüş için size uygun olanı seçin.</p>
<h2>WhatsApp</h2>
<p><a class="contact-link" href="https://wa.me/201119085934">WhatsApp'tan yazın: 01119085934</a></p>
<h2>Telegram</h2>
<p><a class="contact-link" href="https://t.me/+201119085934">Telegram'dan yazın</a></p>
<h2>E-posta</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>Mesaj formu</h2>
{contact_form}
""",
}

UI["he"].update({
    "chat_label": "השאלה שלכם",
    "chat_send": "שליחת השאלה",
    "chat_answer_heading": "התשובה",
    "chat_empty": "כתבו תחילה שאלה.",
    "chat_quota": "העוזר הגיע למגבלת השימוש החינמי לעת עתה. נסו שוב מאוחר יותר, או השתמשו בכלי הבינה המלאכותית ישירות מעמוד הכלים.",
    "chat_error": "לא התקבלה תשובה כרגע. נסו שוב בעוד רגע.",
    "contact_name": "השם שלכם (רשות)",
    "contact_message": "ההודעה שלכם",
    "contact_send_mail": "שליחה בדואר אלקטרוני",
    "contact_send_wa": "שליחה בוואטסאפ",
    "contact_form_note": "ההודעה שלכם אינה נשמרת בשרת האתר: הטופס מכין הודעה מוכנה בדואר האלקטרוני או בוואטסאפ, ואתם שולחים אותה.",
    "contact_empty": "כתבו תחילה את ההודעה.",
})

PAGES["he"]["chat"] = {
    "title": "עוזר — Egyptian Blind Technology",
    "desc": "עוזר שעונה בערבית ובאנגלית על טכנולוגיה לעיוורים במצרים.",
    "body": """
<h1>עוזר</h1>
<p class="lead">שאלו על טכנולוגיה לעיוורים במצרים: קוראי מסך, כתב ברייל, נגישות תוכן וכלים ללימודים ולעבודה. העוזר עונה בערבית ובאנגלית.</p>
{chat_form}
<p class="note">השאלה והתשובה אינן נשמרות בשרת האתר; השאלה נשלחת לספק המודל כדי להציג את התשובה. המגבלה היא <strong>{limit}</strong> הודעות בשעה, וכשהמכסה החינמית נגמרת מופיעה הודעה ברורה עם קישורים חלופיים.</p>
""",
}

PAGES["he"]["tools"] = {
    "title": "כלי בינה מלאכותית — Egyptian Blind Technology",
    "desc": "קישורים רשמיים למודלים ולסוכני בינה מלאכותית שאפשר להשתמש בהם ישירות בדפדפן.",
    "body": """
<h1>כלי בינה מלאכותית</h1>
<p class="lead">מודלים וסוכני בינה מלאכותית שאפשר להשתמש בהם ישירות בדפדפן, עם הקישורים הרשמיים שלהם, למי שרוצה להרחיב מעבר לעוזר של האתר הזה.</p>
<h2>מודלים וסוכנים</h2>
{tools_list}
<p>אלה קישורים רשמיים לאתרי המודלים עצמם. לכל אתר חשבון ותנאים משלו, וחלקם דורשים הרשמה או תשלום עבור המודלים החזקים.</p>
""",
}

PAGES["he"]["contact"] = {
    "title": "יצירת קשר — Egyptian Blind Technology",
    "desc": "דרכים ליצירת קשר עם אתר Egyptian Blind Technology: וואטסאפ, טלגרם, דואר אלקטרוני וטופס הודעה.",
    "body": """
<h1>יצירת קשר</h1>
<p class="lead">לכל שאלה או הערה על האתר או על התוכן שלו, בחרו את הדרך הנוחה לכם.</p>
<h2>וואטסאפ</h2>
<p><a class="contact-link" href="https://wa.me/201119085934" dir="ltr">וואטסאפ: 01119085934</a></p>
<h2>טלגרם</h2>
<p><a class="contact-link" href="https://t.me/+201119085934" dir="ltr">טלגרם</a></p>
<h2>דואר אלקטרוני</h2>
<p><a class="mail" href="mailto:{email}" dir="ltr">{email}</a></p>
<h2>טופס הודעה</h2>
{contact_form}
""",
}

UI["zh"].update({
    "chat_label": "您的问题",
    "chat_send": "发送问题",
    "chat_answer_heading": "回答",
    "chat_empty": "请先写一个问题。",
    "chat_quota": "助手目前已达到免费使用上限。请稍后再试，或直接从工具页面使用人工智能工具。",
    "chat_error": "现在无法获取回答。请稍后再试。",
    "contact_name": "您的姓名（可选）",
    "contact_message": "您的消息",
    "contact_send_mail": "通过电子邮件发送",
    "contact_send_wa": "通过 WhatsApp 发送",
    "contact_form_note": "您的消息不会保存在网站服务器上：表单会在您的邮箱或 WhatsApp 中生成一条现成的消息，由您自己发送。",
    "contact_empty": "请先写消息内容。",
})

PAGES["zh"]["chat"] = {
    "title": "助手 — Egyptian Blind Technology",
    "desc": "一个用阿拉伯语和英语回答埃及盲人科技问题的助手。",
    "body": """
<h1>助手</h1>
<p class="lead">可以询问埃及的盲人科技：屏幕阅读器、盲文、内容无障碍，以及学习和工作工具。助手用阿拉伯语和英语回答。</p>
{chat_form}
<p class="note">您的问题和回答都不会保存在网站服务器上；问题会发送给模型提供方以显示回答。上限为每小时 <strong>{limit}</strong> 条消息；免费额度用尽时会显示清楚的提示和替代链接。</p>
""",
}

PAGES["zh"]["tools"] = {
    "title": "人工智能工具 — Egyptian Blind Technology",
    "desc": "可直接在浏览器中使用的人工智能模型和智能体的官方链接。",
    "body": """
<h1>人工智能工具</h1>
<p class="lead">可直接在浏览器中使用的人工智能模型和智能体，附官方链接，供想在本站助手之外继续使用的读者参考。</p>
<h2>模型和智能体</h2>
{tools_list}
<p>这些是模型网站本身的官方链接。每个网站都有自己的账户和条款，部分网站使用更强的模型需要注册或付费。</p>
""",
}

PAGES["zh"]["contact"] = {
    "title": "联系我们 — Egyptian Blind Technology",
    "desc": "联系 Egyptian Blind Technology 网站的方式：WhatsApp、Telegram、电子邮件和消息表单。",
    "body": """
<h1>联系我们</h1>
<p class="lead">对本站或本站内容有任何问题或意见，请选择您方便的方式。</p>
<h2>WhatsApp</h2>
<p><a class="contact-link" href="https://wa.me/201119085934" dir="ltr">WhatsApp：01119085934</a></p>
<h2>Telegram</h2>
<p><a class="contact-link" href="https://t.me/+201119085934" dir="ltr">Telegram</a></p>
<h2>电子邮件</h2>
<p><a class="mail" href="mailto:{email}" dir="ltr">{email}</a></p>
<h2>消息表单</h2>
{contact_form}
""",
}

UI["ko"].update({
    "chat_label": "질문",
    "chat_send": "질문 보내기",
    "chat_answer_heading": "답변",
    "chat_empty": "먼저 질문을 적어 주세요.",
    "chat_quota": "도우미가 지금은 무료 사용 한도에 도달했습니다. 잠시 후 다시 시도하거나 도구 페이지에서 인공지능 도구를 직접 사용하세요.",
    "chat_error": "지금은 답변을 받을 수 없습니다. 잠시 후 다시 시도해 주세요.",
    "contact_name": "이름 (선택)",
    "contact_message": "메시지",
    "contact_send_mail": "이메일로 보내기",
    "contact_send_wa": "WhatsApp으로 보내기",
    "contact_form_note": "메시지는 사이트 서버에 저장되지 않습니다. 양식이 이메일이나 WhatsApp에서 보낼 메시지를 준비하고, 보내는 것은 이용자입니다.",
    "contact_empty": "먼저 메시지를 적어 주세요.",
})

PAGES["ko"]["chat"] = {
    "title": "도우미 — Egyptian Blind Technology",
    "desc": "이집트의 시각장애인 기술에 대해 아랍어와 영어로 답하는 도우미입니다.",
    "body": """
<h1>도우미</h1>
<p class="lead">이집트의 시각장애인 기술에 대해 물어보세요: 화면 낭독기, 점자, 콘텐츠 접근성, 학습과 업무 도구. 도우미는 아랍어와 영어로 답합니다.</p>
{chat_form}
<p class="note">질문과 답변은 사이트 서버에 저장되지 않습니다. 질문은 답변을 표시하기 위해 모델 제공자에게 전송됩니다. 한도는 시간당 <strong>{limit}</strong>개 메시지이며, 무료 할당량이 끝나면 대체 링크와 함께 분명한 안내가 표시됩니다.</p>
""",
}

PAGES["ko"]["tools"] = {
    "title": "인공지능 도구 — Egyptian Blind Technology",
    "desc": "브라우저에서 바로 사용할 수 있는 인공지능 모델과 에이전트의 공식 링크입니다.",
    "body": """
<h1>인공지능 도구</h1>
<p class="lead">브라우저에서 바로 사용할 수 있는 인공지능 모델과 에이전트를 공식 링크와 함께 소개합니다. 이 사이트의 도우미보다 더 넓게 쓰고 싶은 분을 위한 것입니다.</p>
<h2>모델과 에이전트</h2>
{tools_list}
<p>각 모델 사이트의 공식 링크입니다. 사이트마다 계정과 약관이 따로 있고, 더 강한 모델을 쓰려면 가입이나 결제가 필요한 곳도 있습니다.</p>
""",
}

PAGES["ko"]["contact"] = {
    "title": "문의 — Egyptian Blind Technology",
    "desc": "Egyptian Blind Technology 사이트에 문의하는 방법: WhatsApp, Telegram, 이메일, 메시지 양식.",
    "body": """
<h1>문의</h1>
<p class="lead">사이트나 콘텐츠에 관한 질문이나 의견은 편한 방법으로 보내 주세요.</p>
<h2>WhatsApp</h2>
<p><a class="contact-link" href="https://wa.me/201119085934" dir="ltr">WhatsApp: 01119085934</a></p>
<h2>Telegram</h2>
<p><a class="contact-link" href="https://t.me/+201119085934" dir="ltr">Telegram</a></p>
<h2>이메일</h2>
<p><a class="mail" href="mailto:{email}" dir="ltr">{email}</a></p>
<h2>메시지 양식</h2>
{contact_form}
""",
}

UI["sw"].update({
    "chat_label": "Swali lako",
    "chat_send": "Tuma swali",
    "chat_answer_heading": "Jibu",
    "chat_empty": "Andika swali kwanza.",
    "chat_quota": "Msaidizi amefikia kikomo cha matumizi ya bure kwa sasa. Jaribu tena baadaye, au tumia zana za AI moja kwa moja kutoka ukurasa wa zana.",
    "chat_error": "Hakuna jibu kwa sasa. Tafadhali jaribu tena baada ya muda mfupi.",
    "contact_name": "Jina lako (si lazima)",
    "contact_message": "Ujumbe wako",
    "contact_send_mail": "Tuma kwa barua pepe",
    "contact_send_wa": "Tuma kwa WhatsApp",
    "contact_form_note": "Ujumbe wako hauhifadhiwi kwenye seva ya tovuti: fomu huandaa ujumbe tayari katika barua pepe au WhatsApp yako, na wewe ndiye unautuma.",
    "contact_empty": "Andika ujumbe kwanza.",
})

PAGES["sw"]["chat"] = {
    "title": "Msaidizi — Egyptian Blind Technology",
    "desc": "Msaidizi anayejibu kwa Kiarabu na Kiingereza kuhusu teknolojia kwa wasioona nchini Misri.",
    "body": """
<h1>Msaidizi</h1>
<p class="lead">Uliza kuhusu teknolojia kwa wasioona nchini Misri: visomaji vya skrini, braille, ufikivu wa maudhui, na zana za masomo na kazi. Msaidizi hujibu kwa Kiarabu na Kiingereza.</p>
{chat_form}
<p class="note">Swali lako wala jibu hakuhifadhiwi kwenye seva ya tovuti; swali hutumwa kwa mtoa huduma wa modeli ili jibu lionyeshwe. Kikomo ni <strong>{limit}</strong> ujumbe kwa saa, na kikomo cha bure kikimalizika huonekana ujumbe wazi pamoja na viungo mbadala.</p>
""",
}

PAGES["sw"]["tools"] = {
    "title": "Zana za AI — Egyptian Blind Technology",
    "desc": "Viungo rasmi vya modeli na mawakala wa AI vinavyoweza kutumika moja kwa moja kwenye kivinjari.",
    "body": """
<h1>Zana za AI</h1>
<p class="lead">Modeli na mawakala wa AI wanaoweza kutumika moja kwa moja kwenye kivinjari, pamoja na viungo vyao rasmi, kwa wanaotaka kwenda mbali zaidi ya msaidizi wa tovuti hii.</p>
<h2>Modeli na mawakala</h2>
{tools_list}
<p>Hivi ni viungo rasmi vya tovuti za modeli zenyewe. Kila tovuti ina akaunti na masharti yake, na baadhi huhitaji kujisajili au kulipa kwa modeli zenye nguvu zaidi.</p>
""",
}

PAGES["sw"]["contact"] = {
    "title": "Mawasiliano — Egyptian Blind Technology",
    "desc": "Njia za kuwasiliana na tovuti ya Egyptian Blind Technology: WhatsApp, Telegram, barua pepe na fomu ya ujumbe.",
    "body": """
<h1>Mawasiliano</h1>
<p class="lead">Kwa swali au maoni yoyote kuhusu tovuti au maudhui yake, chagua njia inayokufaa.</p>
<h2>WhatsApp</h2>
<p><a class="contact-link" href="https://wa.me/201119085934">Tuma ujumbe kwa WhatsApp: 01119085934</a></p>
<h2>Telegram</h2>
<p><a class="contact-link" href="https://t.me/+201119085934">Tuma ujumbe kwa Telegram</a></p>
<h2>Barua pepe</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>Fomu ya ujumbe</h2>
{contact_form}
""",
}

UI["cs"].update({
    "chat_label": "Váš dotaz",
    "chat_send": "Odeslat dotaz",
    "chat_answer_heading": "Odpověď",
    "chat_empty": "Nejprve napište dotaz.",
    "chat_quota": "Asistent nyní dosáhl limitu bezplatného používání. Zkuste to později nebo použijte nástroje umělé inteligence přímo ze stránky nástrojů.",
    "chat_error": "Teď se nepodařilo získat odpověď. Zkuste to za chvíli znovu.",
    "contact_name": "Vaše jméno (nepovinné)",
    "contact_message": "Vaše zpráva",
    "contact_send_mail": "Odeslat e-mailem",
    "contact_send_wa": "Odeslat přes WhatsApp",
    "contact_form_note": "Vaše zpráva se na serveru webu neukládá: formulář připraví hotovou zprávu ve vašem e-mailu nebo v WhatsApp a odešlete ji vy.",
    "contact_empty": "Nejprve napište zprávu.",
})

PAGES["cs"]["chat"] = {
    "title": "Asistent — Egyptian Blind Technology",
    "desc": "Asistent, který odpovídá arabsky a anglicky na otázky o technologiích pro nevidomé v Egyptě.",
    "body": """
<h1>Asistent</h1>
<p class="lead">Zeptejte se na technologie pro nevidomé v Egyptě: čtečky obrazovky, braille, přístupnost obsahu a nástroje pro studium a práci. Asistent odpovídá arabsky a anglicky.</p>
{chat_form}
<p class="note">Ani dotaz, ani odpověď se na serveru webu neukládají; dotaz se posílá poskytovateli modelu, aby se odpověď zobrazila. Limit je <strong>{limit}</strong> zpráv za hodinu a po vyčerpání bezplatné kvóty se zobrazí jasná zpráva s náhradními odkazy.</p>
""",
}

PAGES["cs"]["tools"] = {
    "title": "Nástroje umělé inteligence — Egyptian Blind Technology",
    "desc": "Oficiální odkazy na modely a agenty umělé inteligence, které lze použít přímo v prohlížeči.",
    "body": """
<h1>Nástroje umělé inteligence</h1>
<p class="lead">Modely a agenti umělé inteligence, které lze použít přímo v prohlížeči, s oficiálními odkazy, pro ty, kdo chtějí jít dál než asistent tohoto webu.</p>
<h2>Modely a agenti</h2>
{tools_list}
<p>Jsou to oficiální odkazy na weby samotných modelů. Každý web má vlastní účet a podmínky a některé vyžadují registraci nebo platbu za nejsilnější modely.</p>
""",
}

PAGES["cs"]["contact"] = {
    "title": "Kontakt — Egyptian Blind Technology",
    "desc": "Způsoby, jak kontaktovat web Egyptian Blind Technology: WhatsApp, Telegram, e-mail a formulář zprávy.",
    "body": """
<h1>Kontakt</h1>
<p class="lead">S jakoukoli otázkou nebo připomínkou k webu či jeho obsahu si vyberte, co vám vyhovuje.</p>
<h2>WhatsApp</h2>
<p><a class="contact-link" href="https://wa.me/201119085934">Napsat na WhatsApp: 01119085934</a></p>
<h2>Telegram</h2>
<p><a class="contact-link" href="https://t.me/+201119085934">Napsat na Telegram</a></p>
<h2>E-mail</h2>
<p><a class="mail" href="mailto:{email}">{email}</a></p>
<h2>Formulář zprávy</h2>
{contact_form}
""",
}

PAGE_KEYS = ["home", "about", "chat", "tools", "contact", "notfound"]

NAV_LABELS.update({
    "ar": {"home": "الرئيسية", "about": "عن الموقع", "chat": "المساعد الذكي", "tools": "أدوات الذكاء الاصطناعي", "contact": "تواصل"},
    "en": {"home": "Home", "about": "About", "chat": "Assistant", "tools": "AI tools", "contact": "Contact"},
    "fr": {"home": "Accueil", "about": "À propos", "chat": "Assistant", "tools": "Outils d'IA", "contact": "Contact"},
    "it": {"home": "Pagina iniziale", "about": "Informazioni sul sito", "chat": "Assistente", "tools": "Strumenti di IA", "contact": "Contatti"},
    "fa": {"home": "خانه", "about": "دربارهٔ سایت", "chat": "دستیار", "tools": "ابزارهای هوش مصنوعی", "contact": "تماس"},
    "es": {"home": "Inicio", "about": "Sobre el sitio", "chat": "Asistente", "tools": "Herramientas de IA", "contact": "Contacto"},
    "tr": {"home": "Ana sayfa", "about": "Site hakkında", "chat": "Asistan", "tools": "Yapay zekâ araçları", "contact": "İletişim"},
    "he": {"home": "עמוד הבית", "about": "אודות האתר", "chat": "עוזר", "tools": "כלי בינה מלאכותית", "contact": "יצירת קשר"},
    "zh": {"home": "首页", "about": "关于本站", "chat": "助手", "tools": "人工智能工具", "contact": "联系我们"},
    "ko": {"home": "첫 페이지", "about": "사이트 소개", "chat": "도우미", "tools": "인공지능 도구", "contact": "문의"},
    "sw": {"home": "Mwanzo", "about": "Kuhusu tovuti", "chat": "Msaidizi", "tools": "Zana za AI", "contact": "Mawasiliano"},
    "cs": {"home": "Úvod", "about": "O webu", "chat": "Asistent", "tools": "Nástroje AI", "contact": "Kontakt"},
})

for _code, _labels in NAV_LABELS.items():
    for _k, _v in _labels.items():
        UI[_code]["nav_" + _k] = _v

_EXTRA_UI = {
    "ar": ("حتى 20 رسالة في الساعة. لا نحتفظ بمحادثاتك.", "أدوات الذكاء الاصطناعي", "رسالتك جاهزة"),
    "en": ("Up to 20 messages an hour. Your conversations are not stored.", "AI tools", "Your message is ready"),
    "fr": ("Jusqu'à 20 messages par heure. Vos conversations ne sont pas conservées.", "Outils d'IA", "Votre message est prêt"),
    "it": ("Fino a 20 messaggi all'ora. Le conversazioni non vengono conservate.", "Strumenti di IA", "Il messaggio è pronto"),
    "fa": ("حداکثر ۲۰ پیام در ساعت. گفت‌وگوهای شما نگه داشته نمی‌شود.", "ابزارهای هوش مصنوعی", "پیام شما آماده است"),
    "es": ("Hasta 20 mensajes por hora. Tus conversaciones no se guardan.", "Herramientas de IA", "Tu mensaje está listo"),
    "tr": ("Saatte en fazla 20 mesaj. Görüşmeleriniz saklanmaz.", "Yapay zekâ araçları", "Mesajınız hazır"),
    "he": ("עד 20 הודעות בשעה. השיחות שלכם אינן נשמרות.", "כלי בינה מלאכותית", "ההודעה שלכם מוכנה"),
    "zh": ("每小时最多 20 条消息。您的对话不会被保存。", "人工智能工具", "您的消息已准备好"),
    "ko": ("시간당 최대 20개 메시지. 대화 내용은 저장되지 않습니다.", "인공지능 도구", "메시지가 준비되었습니다"),
    "sw": ("Hadi ujumbe 20 kwa saa. Mazungumzo yako hayahifadhiwi.", "Zana za AI", "Ujumbe wako uko tayari"),
    "cs": ("Až 20 zpráv za hodinu. Vaše konverzace se neukládají.", "Nástroje AI", "Vaše zpráva je připravena"),
}

for _code, (_note, _tools, _ready) in _EXTRA_UI.items():
    UI[_code]["chat_limit_note"] = _note
    UI[_code]["chat_tools_link"] = _tools
    UI[_code]["contact_ready"] = _ready

_TOOLS_UI = {
    "ar": ("شعار", "افتح", "اطلب مهمة"),
    "en": ("Logo:", "Open", "Ask for a task"),
    "fr": ("Logo :", "Ouvrir", "Demander une tâche"),
    "it": ("Logo:", "Apri", "Chiedi un compito"),
    "fa": ("نشان", "باز کردن", "درخواست یک کار"),
    "es": ("Logotipo de", "Abrir", "Pedir una tarea"),
    "tr": ("Logo:", "Aç", "Bir görev iste"),
    "he": ("סמל", "פתח", "בקש משימה"),
    "zh": ("标志：", "打开", "请求任务"),
    "ko": ("로고:", "열기", "작업 요청"),
    "sw": ("Nembo:", "Fungua", "Omba kazi"),
    "cs": ("Logo:", "Otevřít", "Požádat o úkol"),
}

for _code, (_logo, _open, _task) in _TOOLS_UI.items():
    UI[_code]["logo_alt"] = _logo
    UI[_code]["tools_open"] = _open
    UI[_code]["task_heading"] = _task
    PAGES[_code]["tools"]["body"] = PAGES[_code]["tools"]["body"].rstrip() + "\n<h2>{task_heading}</h2>\n{chat_form}\n"

# ---- اللغات الثماني عشرة الجديدة (تُستخدم نصوص الإنجليزية مؤقتًا) ----
from extra_langs import EXTRA_LANGS  # noqa: E402

for _extra in EXTRA_LANGS:
    _code = _extra["code"]
    if _code in PAGES:
        continue
    LANGS.append(_extra)
    PAGES[_code] = {key: dict(value) for key, value in PAGES["en"].items()}
    UI[_code] = dict(UI["en"])
    NAV_LABELS[_code] = dict(NAV_LABELS["en"])
    for _k, _v in NAV_LABELS[_code].items():
        UI[_code]["nav_" + _k] = _v

# ---- دفعة الترجمة الأولى: de, pt, ru, ja, hi ----
from langs_batch1 import DATA as _BATCH_A  # noqa: E402
from langs_batch1b import DATA as _BATCH_B  # noqa: E402

BATCH = {}
BATCH.update(_BATCH_A)
BATCH.update(_BATCH_B)

for _code, _data in BATCH.items():
    PAGES[_code] = _data["pages"]
    UI[_code] = dict(UI["en"])
    UI[_code].update(_data["ui"])
    NAV_LABELS[_code] = {
        _k[4:]: _v for _k, _v in _data["ui"].items() if _k.startswith("nav_")
    }
    for _k, _v in NAV_LABELS[_code].items():
        UI[_code]["nav_" + _k] = _v

# ---- دفعة الترجمة الثانية: ur, id, nl, el, pl ----
from langs_batch2 import DATA as _BATCH2_A  # noqa: E402
from langs_batch2b import DATA as _BATCH2_B  # noqa: E402

for _code, _data in list(_BATCH2_A.items()) + list(_BATCH2_B.items()):
    PAGES[_code] = _data["pages"]
    UI[_code] = dict(UI["en"])
    UI[_code].update(_data["ui"])
    NAV_LABELS[_code] = {
        _k[4:]: _v for _k, _v in _data["ui"].items() if _k.startswith("nav_")
    }
    for _k, _v in NAV_LABELS[_code].items():
        UI[_code]["nav_" + _k] = _v

# ---- الدفعتان الثالثة والرابعة: sv, uk, bn, vi, th, ha, am, ro ----
from langs_batch3 import DATA as _M_BATCH3  # noqa: E402
from langs_batch3b import DATA as _M_BATCH3B  # noqa: E402
from langs_batch3c import DATA as _M_BATCH3C  # noqa: E402
from langs_batch3d import DATA as _M_BATCH3D  # noqa: E402
from langs_batch3e import DATA as _M_BATCH3E  # noqa: E402
from langs_batch4 import DATA as _M_BATCH4  # noqa: E402
from langs_batch4b import DATA as _M_BATCH4B  # noqa: E402
from langs_batch4c import DATA as _M_BATCH4C  # noqa: E402

for _code, _data in list(_M_BATCH3.items()) + list(_M_BATCH3B.items()) + list(_M_BATCH3C.items()) + list(_M_BATCH3D.items()) + list(_M_BATCH3E.items()) + list(_M_BATCH4.items()) + list(_M_BATCH4B.items()) + list(_M_BATCH4C.items()):
    PAGES[_code] = _data["pages"]
    UI[_code] = dict(UI["en"])
    UI[_code].update(_data["ui"])
    NAV_LABELS[_code] = {
        _k[4:]: _v for _k, _v in _data["ui"].items() if _k.startswith("nav_")
    }
    for _k, _v in NAV_LABELS[_code].items():
        UI[_code]["nav_" + _k] = _v

# ---- إشعار الخصوصية ورسالة رفض الطول/المرفقات ----
from ui_extra import EXTRA as _UI_EXTRA  # noqa: E402

for _code, _extra in _UI_EXTRA.items():
    if _code not in UI:
        UI[_code] = dict(UI["en"])
    UI[_code].update(_extra)

from ui_extra2 import PROVIDER_NOTE as _PROVIDER_NOTE  # noqa: E402

for _code, _note in _PROVIDER_NOTE.items():
    if _code not in UI:
        UI[_code] = dict(UI["en"])
    UI[_code]["provider_note"] = _note

from ui_extra3 import ARTICLES_UI as _ARTICLES_UI  # noqa: E402

for _code, _extra in _ARTICLES_UI.items():
    if _code not in UI:
        UI[_code] = dict(UI["en"])
    UI[_code].update(_extra)

from ui_extra4 import ASSISTANT_UI as _ASSISTANT_UI  # noqa: E402

for _code, _extra in _ASSISTANT_UI.items():
    if _code not in UI:
        UI[_code] = dict(UI["en"])
    UI[_code].update(_extra)

from ui_extra5 import VOICE_UI as _VOICE_UI  # noqa: E402

for _code, _extra in _VOICE_UI.items():
    if _code not in UI:
        UI[_code] = dict(UI["en"])
    UI[_code].update(_extra)

from ui_extra6 import PAGES_UI as _PAGES_UI  # noqa: E402

for _code, _extra in _PAGES_UI.items():
    if _code not in UI:
        UI[_code] = dict(UI["en"])
    UI[_code].update(_extra)
    UI[_code]["nav_resources"] = _extra["res_nav"]
    UI[_code]["nav_translate"] = _extra["tr_nav"]

from ui_extra7 import COURSES_UI as _COURSES_UI  # noqa: E402

for _code, _extra in _COURSES_UI.items():
    if _code not in UI:
        UI[_code] = dict(UI["en"])
    UI[_code].update(_extra)
    UI[_code]["nav_courses"] = _extra["courses_nav"]

def _fill_courses():
    base = dict(_COURSES_UI["en"])
    base["nav_courses"] = base["courses_nav"]
    for _code, _vals in UI.items():
        for _key, _text in base.items():
            _vals.setdefault(_key, _text)


_fill_courses()

from ui_extra8 import CHAT_SHORT as _CHAT_SHORT  # noqa: E402

for _code, _vals in UI.items():
    _vals["chat_short"] = _CHAT_SHORT.get(_code, _CHAT_SHORT["en"])

from ui_extra9 import SEARCH_UI as _SEARCH_UI  # noqa: E402

for _code, _vals in UI.items():
    for _key, _text in _SEARCH_UI["en"].items():
        _vals.setdefault(_key, _text)
    _vals["nav_search"] = _vals.get("search_nav", "Search")
    if _code in _SEARCH_UI:
        _vals.update(_SEARCH_UI[_code])
        _vals["nav_search"] = _SEARCH_UI[_code]["search_nav"]

from ui_extra10 import EXTRA_UI as _EXTRA_UI  # noqa: E402

for _code, _vals in UI.items():
    for _key, _text in _EXTRA_UI["en"].items():
        _vals.setdefault(_key, _text)
for _code, _vals in _EXTRA_UI.items():
    if _code in UI:
        UI[_code].update(_vals)

from ui_extra11 import HOME_LEAD as _HOME_LEAD  # noqa: E402
import re as _re  # noqa: E402

for _code, _lead in _HOME_LEAD.items():
    _page = PAGES.get(_code)
    if not _page or "home" not in _page:
        continue
    _home = _page["home"]
    _m = _re.search(r'<p class="lead">(.*?)</p>', _home["body"], _re.S)
    _old = _m.group(1).strip() if _m else ""
    _home["body"] = _re.sub(
        r'<p class="lead">.*?</p>',
        '<p class="lead">%s</p>' % _lead,
        _home["body"],
        count=1,
        flags=_re.S,
    )
    _home["desc"] = _lead
    # لو نفس الجملة القديمة موجودة في أي صفحة تانية لنفس اللغة، تتشال كمان
    if _old:
        for _key, _other in _page.items():
            if _key == "home":
                continue
            if _old in _other.get("body", ""):
                _other["body"] = _other["body"].replace(
                    '<p class="lead">%s</p>' % _old, '<p class="lead">%s</p>' % _lead
                )
            if _old == _other.get("desc", ""):
                _other["desc"] = _lead

from ui_removed_items import REMOVED_ITEMS as _REMOVED_ITEMS  # noqa: E402

for _code, _item in _REMOVED_ITEMS.items():
    for _key, _page in PAGES.get(_code, {}).items():
        _body = _page.get("body", "")
        if _item and _item in _body:
            _page["body"] = _re.sub(r"<ul>\s*</ul>", "", _body.replace(_item, ""))

from ui_extra12 import PROOFREAD_UI as _PROOFREAD_UI  # noqa: E402

for _code, _vals in UI.items():
    for _key, _text in _PROOFREAD_UI["en"].items():
        _vals.setdefault(_key, _text)
for _code, _vals in _PROOFREAD_UI.items():
    if _code in UI:
        UI[_code].update(_vals)

for _code, _vals in UI.items():
    _vals["nav_proofread"] = _vals.get("pr_nav", "Proofread")
