# -*- coding: utf-8 -*-
"""صفحة «كود المشروع» وروابط المواقع في الفوتر، بكل اللغات.

المشروع مفتوح المصدر: تطبيق Flask + قوالب ومولّد HTML + ترجمات في SQLite
+ سكربت بناء للنسخة الثابتة.
"""

WORDPRESS = "https://egyptianblindtech.wordpress.com/"
REPO = "https://github.com/AhmedMahmoud004/ahmedmahmoud004.github.io"
APP = "https://ahmedmahmoud2005.pythonanywhere.com/ar/"

SOURCE = {
    "ar": {
        "nav": "كود المشروع",
        "title": "كود المشروع — تكنولوجيا المكفوفين في مصر",
        "desc": "كود الموقع مفتوح: مستودع GitHub، وبنية المشروع: تطبيق Flask وترجمات في SQLite وسكربت بناء.",
        "intro": "كود هذا الموقع مفتوح ومتاح للقراءة والاستخدام. المشروع مكتوب بلغة Python، ويعمل في نسختين من المصدر نفسه: تطبيق Flask على PythonAnywhere، وصفحات ثابتة على GitHub Pages.",
        "repo_line": "المستودع على GitHub:",
        "structure_title": "بنية المشروع",
        "items": [
            ("تطبيق Flask", "الملف flask_app.py يحتوي المسارات: الصفحات، والمساعد الذكي، ونموذج التواصل، وsitemap وrobots."),
            ("المحتوى والترجمات", "كل النصوص في قاعدة بيانات SQLite (site.db) تُبنى من ملف translations.py، وتُقرأ عبر db.py."),
            ("مولّد الصفحات", "الملف renderer.py يبني HTML لكل صفحة ولكل لغة: العنوان والوصف وhreflang والتنقّل والبيانات المنظمة."),
            ("سكربت البناء", "الملف build.py يبني النسخة الثابتة لـGitHub Pages من قاعدة البيانات نفسها، بلا أدوات خارجية."),
        ],
        "f_wp": "موقع WordPress",
        "f_repo": "المستودع على GitHub",
        "f_app": "نسخة PythonAnywhere",
    },
    "en": {
        "nav": "Source code",
        "title": "Source code — Egyptian Blind Technology",
        "desc": "The site's code is open: GitHub repository, and the project structure: a Flask app, translations in SQLite, and a build script.",
        "intro": "The code of this site is open and available to read and reuse. The project is written in Python and runs in two versions from the same source: a Flask app on PythonAnywhere and static pages on GitHub Pages.",
        "repo_line": "Repository on GitHub:",
        "structure_title": "Project structure",
        "items": [
            ("Flask app", "flask_app.py holds the routes: pages, the assistant, the contact form, sitemap and robots."),
            ("Content and translations", "All text lives in a SQLite database (site.db) built from translations.py and read through db.py."),
            ("Page renderer", "renderer.py builds the HTML for every page and language: title, description, hreflang, navigation and structured data."),
            ("Build script", "build.py builds the static GitHub Pages version from the same database, with no external tools."),
        ],
        "f_wp": "WordPress site",
        "f_repo": "GitHub repository",
        "f_app": "PythonAnywhere version",
    },
    "fr": {
        "nav": "Code du projet",
        "title": "Code du projet — Egyptian Blind Technology",
        "desc": "Le code du site est ouvert : dépôt GitHub, et structure du projet : application Flask, traductions en SQLite et script de construction.",
        "intro": "Le code de ce site est ouvert et librement consultable. Le projet est écrit en Python et fonctionne en deux versions issues de la même source : une application Flask sur PythonAnywhere et des pages statiques sur GitHub Pages.",
        "repo_line": "Dépôt sur GitHub :",
        "structure_title": "Structure du projet",
        "items": [
            ("Application Flask", "flask_app.py contient les routes : pages, assistant, formulaire de contact, sitemap et robots."),
            ("Contenu et traductions", "Tous les textes sont dans une base SQLite (site.db) construite depuis translations.py et lue via db.py."),
            ("Générateur de pages", "renderer.py produit le HTML de chaque page et de chaque langue : titre, description, hreflang, navigation et données structurées."),
            ("Script de construction", "build.py construit la version statique pour GitHub Pages depuis la même base, sans outil externe."),
        ],
        "f_wp": "Site WordPress",
        "f_repo": "Dépôt GitHub",
        "f_app": "Version PythonAnywhere",
    },
    "it": {
        "nav": "Codice del progetto",
        "title": "Codice del progetto — Egyptian Blind Technology",
        "desc": "Il codice del sito è aperto: repository GitHub e struttura del progetto: app Flask, traduzioni in SQLite e script di build.",
        "intro": "Il codice di questo sito è aperto e liberamente consultabile. Il progetto è scritto in Python e gira in due versioni dalla stessa fonte: un'app Flask su PythonAnywhere e pagine statiche su GitHub Pages.",
        "repo_line": "Repository su GitHub:",
        "structure_title": "Struttura del progetto",
        "items": [
            ("App Flask", "flask_app.py contiene le rotte: pagine, assistente, modulo di contatto, sitemap e robots."),
            ("Contenuti e traduzioni", "Tutti i testi sono in un database SQLite (site.db) creato da translations.py e letto tramite db.py."),
            ("Generatore di pagine", "renderer.py costruisce l'HTML di ogni pagina e lingua: titolo, descrizione, hreflang, navigazione e dati strutturati."),
            ("Script di build", "build.py costruisce la versione statica per GitHub Pages dallo stesso database, senza strumenti esterni."),
        ],
        "f_wp": "Sito WordPress",
        "f_repo": "Repository GitHub",
        "f_app": "Versione PythonAnywhere",
    },
    "fa": {
        "nav": "کد پروژه",
        "title": "کد پروژه — Egyptian Blind Technology",
        "desc": "کد این سایت باز است: مخزن GitHub و ساختار پروژه: برنامهٔ Flask، ترجمه‌ها در SQLite و اسکریپت ساخت.",
        "intro": "کد این سایت باز و برای خواندن و استفاده در دسترس است. پروژه با Python نوشته شده و دو نسخه از یک منبع دارد: برنامهٔ Flask روی PythonAnywhere و صفحه‌های ثابت روی GitHub Pages.",
        "repo_line": "مخزن در GitHub:",
        "structure_title": "ساختار پروژه",
        "items": [
            ("برنامهٔ Flask", "فایل flask_app.py مسیرها را دارد: صفحه‌ها، دستیار، فرم تماس، sitemap و robots."),
            ("محتوا و ترجمه‌ها", "همهٔ متن‌ها در پایگاه‌دادهٔ SQLite (site.db) است که از translations.py ساخته و با db.py خوانده می‌شود."),
            ("تولیدکنندهٔ صفحه", "فایل renderer.py برای هر صفحه و هر زبان HTML می‌سازد: عنوان، توضیح، hreflang، ناوبری و دادهٔ ساختاریافته."),
            ("اسکریپت ساخت", "فایل build.py نسخهٔ ثابت GitHub Pages را از همان پایگاه‌داده و بدون ابزار بیرونی می‌سازد."),
        ],
        "f_wp": "سایت وردپرس",
        "f_repo": "مخزن GitHub",
        "f_app": "نسخهٔ PythonAnywhere",
    },
    "es": {
        "nav": "Código del proyecto",
        "title": "Código del proyecto — Egyptian Blind Technology",
        "desc": "El código del sitio es abierto: repositorio en GitHub y estructura del proyecto: aplicación Flask, traducciones en SQLite y script de compilación.",
        "intro": "El código de este sitio es abierto y se puede leer y reutilizar. El proyecto está escrito en Python y funciona en dos versiones desde la misma fuente: una aplicación Flask en PythonAnywhere y páginas estáticas en GitHub Pages.",
        "repo_line": "Repositorio en GitHub:",
        "structure_title": "Estructura del proyecto",
        "items": [
            ("Aplicación Flask", "flask_app.py contiene las rutas: páginas, asistente, formulario de contacto, sitemap y robots."),
            ("Contenido y traducciones", "Todos los textos están en una base SQLite (site.db) creada desde translations.py y leída con db.py."),
            ("Generador de páginas", "renderer.py construye el HTML de cada página y cada idioma: título, descripción, hreflang, navegación y datos estructurados."),
            ("Script de compilación", "build.py construye la versión estática para GitHub Pages desde la misma base, sin herramientas externas."),
        ],
        "f_wp": "Sitio WordPress",
        "f_repo": "Repositorio en GitHub",
        "f_app": "Versión PythonAnywhere",
    },
    "tr": {
        "nav": "Proje kodu",
        "title": "Proje kodu — Egyptian Blind Technology",
        "desc": "Sitenin kodu açık: GitHub deposu ve proje yapısı: Flask uygulaması, SQLite içinde çeviriler ve derleme betiği.",
        "intro": "Bu sitenin kodu açıktır; okunabilir ve kullanılabilir. Proje Python ile yazıldı ve aynı kaynaktan iki sürüm olarak çalışıyor: PythonAnywhere üzerinde bir Flask uygulaması ve GitHub Pages üzerinde statik sayfalar.",
        "repo_line": "GitHub deposu:",
        "structure_title": "Proje yapısı",
        "items": [
            ("Flask uygulaması", "flask_app.py yolları içerir: sayfalar, asistan, iletişim formu, sitemap ve robots."),
            ("İçerik ve çeviriler", "Tüm metinler translations.py'den üretilen ve db.py ile okunan bir SQLite veritabanında (site.db) durur."),
            ("Sayfa üreticisi", "renderer.py her sayfa ve dil için HTML üretir: başlık, açıklama, hreflang, gezinme ve yapılandırılmış veri."),
            ("Derleme betiği", "build.py statik GitHub Pages sürümünü aynı veritabanından, dış araç olmadan üretir."),
        ],
        "f_wp": "WordPress sitesi",
        "f_repo": "GitHub deposu",
        "f_app": "PythonAnywhere sürümü",
    },
    "he": {
        "nav": "קוד הפרויקט",
        "title": "קוד הפרויקט — Egyptian Blind Technology",
        "desc": "הקוד של האתר פתוח: מאגר GitHub ומבנה הפרויקט: אפליקציית Flask, תרגומים ב-SQLite וסקריפט בנייה.",
        "intro": "הקוד של האתר הזה פתוח לקריאה ולשימוש. הפרויקט כתוב ב-Python ופועל בשתי גרסאות מאותו מקור: אפליקציית Flask ב-PythonAnywhere ועמודים סטטיים ב-GitHub Pages.",
        "repo_line": "מאגר ב-GitHub:",
        "structure_title": "מבנה הפרויקט",
        "items": [
            ("אפליקציית Flask", "הקובץ flask_app.py מכיל את הנתיבים: עמודים, העוזר, טופס יצירת קשר, sitemap ו-robots."),
            ("תוכן ותרגומים", "כל הטקסטים נמצאים במסד SQLite ‏(site.db) שנבנה מ-translations.py ונקרא דרך db.py."),
            ("מחולל העמודים", "הקובץ renderer.py בונה HTML לכל עמוד ולכל שפה: כותרת, תיאור, hreflang, ניווט ונתונים מובנים."),
            ("סקריפט הבנייה", "הקובץ build.py בונה את הגרסה הסטטית ל-GitHub Pages מאותו מסד, בלי כלים חיצוניים."),
        ],
        "f_wp": "אתר WordPress",
        "f_repo": "מאגר GitHub",
        "f_app": "גרסת PythonAnywhere",
    },
    "zh": {
        "nav": "项目代码",
        "title": "项目代码 — Egyptian Blind Technology",
        "desc": "本站代码开源：GitHub 仓库，以及项目结构：Flask 应用、SQLite 中的翻译和构建脚本。",
        "intro": "本站代码开放，可阅读和复用。项目用 Python 编写，同一份源码有两个版本：PythonAnywhere 上的 Flask 应用，以及 GitHub Pages 上的静态页面。",
        "repo_line": "GitHub 仓库：",
        "structure_title": "项目结构",
        "items": [
            ("Flask 应用", "flask_app.py 包含路由：页面、助手、联系表单、sitemap 和 robots。"),
            ("内容与翻译", "所有文本存放在 SQLite 数据库（site.db）中，由 translations.py 生成，通过 db.py 读取。"),
            ("页面生成器", "renderer.py 为每个页面和每种语言生成 HTML：标题、描述、hreflang、导航和结构化数据。"),
            ("构建脚本", "build.py 用同一个数据库生成 GitHub Pages 的静态版本，不需要外部工具。"),
        ],
        "f_wp": "WordPress 网站",
        "f_repo": "GitHub 仓库",
        "f_app": "PythonAnywhere 版本",
    },
    "ko": {
        "nav": "프로젝트 코드",
        "title": "프로젝트 코드 — Egyptian Blind Technology",
        "desc": "사이트 코드는 공개되어 있습니다: GitHub 저장소와 프로젝트 구조: Flask 앱, SQLite 번역, 빌드 스크립트.",
        "intro": "이 사이트의 코드는 공개되어 읽고 다시 쓸 수 있습니다. 프로젝트는 Python으로 작성되었고 같은 소스에서 두 가지 버전으로 실행됩니다: PythonAnywhere의 Flask 앱과 GitHub Pages의 정적 페이지.",
        "repo_line": "GitHub 저장소:",
        "structure_title": "프로젝트 구조",
        "items": [
            ("Flask 앱", "flask_app.py에는 경로가 있습니다: 페이지, 도우미, 문의 양식, sitemap, robots."),
            ("콘텐츠와 번역", "모든 텍스트는 translations.py에서 만들어지고 db.py로 읽는 SQLite 데이터베이스(site.db)에 있습니다."),
            ("페이지 생성기", "renderer.py는 모든 페이지와 언어의 HTML을 만듭니다: 제목, 설명, hreflang, 탐색, 구조화 데이터."),
            ("빌드 스크립트", "build.py는 같은 데이터베이스로 GitHub Pages용 정적 버전을 외부 도구 없이 만듭니다."),
        ],
        "f_wp": "WordPress 사이트",
        "f_repo": "GitHub 저장소",
        "f_app": "PythonAnywhere 버전",
    },
    "sw": {
        "nav": "Msimbo wa mradi",
        "title": "Msimbo wa mradi — Egyptian Blind Technology",
        "desc": "Msimbo wa tovuti uko wazi: hazina ya GitHub, na muundo wa mradi: programu ya Flask, tafsiri katika SQLite na script ya kujenga.",
        "intro": "Msimbo wa tovuti hii uko wazi kwa kusoma na kutumia. Mradi umeandikwa kwa Python na una matoleo mawili kutoka chanzo kimoja: programu ya Flask kwenye PythonAnywhere na kurasa tuli kwenye GitHub Pages.",
        "repo_line": "Hazina kwenye GitHub:",
        "structure_title": "Muundo wa mradi",
        "items": [
            ("Programu ya Flask", "flask_app.py ina njia: kurasa, msaidizi, fomu ya mawasiliano, sitemap na robots."),
            ("Maudhui na tafsiri", "Maandishi yote yako katika hifadhidata ya SQLite (site.db) inayojengwa kutoka translations.py na kusomwa kwa db.py."),
            ("Kitengeneza kurasa", "renderer.py hujenga HTML kwa kila ukurasa na lugha: kichwa, maelezo, hreflang, urambazaji na data iliyopangwa."),
            ("Script ya kujenga", "build.py hujenga toleo tuli la GitHub Pages kutoka hifadhidata hiyo hiyo, bila zana za nje."),
        ],
        "f_wp": "Tovuti ya WordPress",
        "f_repo": "Hazina ya GitHub",
        "f_app": "Toleo la PythonAnywhere",
    },
    "cs": {
        "nav": "Kód projektu",
        "title": "Kód projektu — Egyptian Blind Technology",
        "desc": "Kód webu je otevřený: repozitář na GitHubu a struktura projektu: aplikace Flask, překlady v SQLite a build skript.",
        "intro": "Kód tohoto webu je otevřený a lze ho číst i použít. Projekt je napsaný v Pythonu a běží ve dvou verzích z jednoho zdroje: aplikace Flask na PythonAnywhere a statické stránky na GitHub Pages.",
        "repo_line": "Repozitář na GitHubu:",
        "structure_title": "Struktura projektu",
        "items": [
            ("Aplikace Flask", "flask_app.py obsahuje cesty: stránky, asistent, kontaktní formulář, sitemap a robots."),
            ("Obsah a překlady", "Všechny texty jsou v databázi SQLite (site.db) vytvářené z translations.py a čtené přes db.py."),
            ("Generátor stránek", "renderer.py vytváří HTML pro každou stránku a jazyk: titulek, popis, hreflang, navigaci a strukturovaná data."),
            ("Build skript", "build.py vytváří statickou verzi pro GitHub Pages ze stejné databáze, bez externích nástrojů."),
        ],
        "f_wp": "Web na WordPressu",
        "f_repo": "Repozitář na GitHubu",
        "f_app": "Verze na PythonAnywhere",
    },
}

# ---- دفعة الترجمة الأولى ----
from langs_batch1 import DATA as _SA  # noqa: E402
from langs_batch1b import DATA as _SB  # noqa: E402

for _code, _data in list(_SA.items()) + list(_SB.items()):
    SOURCE[_code] = _data["source"]

from langs_batch2 import DATA as _S2A  # noqa: E402
from langs_batch2b import DATA as _S2B  # noqa: E402

for _code, _data in list(_S2A.items()) + list(_S2B.items()):
    SOURCE[_code] = _data["source"]

from langs_batch3 import DATA as _M_BATCH3  # noqa: E402
from langs_batch3b import DATA as _M_BATCH3B  # noqa: E402
from langs_batch3c import DATA as _M_BATCH3C  # noqa: E402
from langs_batch3d import DATA as _M_BATCH3D  # noqa: E402
from langs_batch3e import DATA as _M_BATCH3E  # noqa: E402
from langs_batch4 import DATA as _M_BATCH4  # noqa: E402
from langs_batch4b import DATA as _M_BATCH4B  # noqa: E402
from langs_batch4c import DATA as _M_BATCH4C  # noqa: E402

for _code, _data in list(_M_BATCH3.items()) + list(_M_BATCH3B.items()) + list(_M_BATCH3C.items()) + list(_M_BATCH3D.items()) + list(_M_BATCH3E.items()) + list(_M_BATCH4.items()) + list(_M_BATCH4B.items()) + list(_M_BATCH4C.items()):
    SOURCE[_code] = _data["source"]
