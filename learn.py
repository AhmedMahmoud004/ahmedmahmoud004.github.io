# -*- coding: utf-8 -*-
"""صفحة «تعلّم البرمجة»: أمثلة كود نصية بلغات مختلفة، بلا جداول وبلا صور كود.

كل لغة صفحة لها عنوان ووصف ومقدمة ومقارنة وسطر توضيحي تحت كل مثال.
أسماء لغات البرمجة تبقى كما هي (أسماء أعلام) وتُعرض في وسم lang="en" dir="ltr".
"""

CODE = [
    (
        "Python",
        'def greet(name):\n    return f"Hello, {name}!"\n\n\nprint(greet("world"))',
    ),
    (
        "HTML",
        '<!DOCTYPE html>\n<html lang="en">\n  <head>\n    <meta charset="utf-8">\n    <title>Hello</title>\n  </head>\n  <body>\n    <h1>Hello, world!</h1>\n  </body>\n</html>',
    ),
    (
        "CSS",
        "body {\n  font-family: system-ui, sans-serif;\n  color: #12213a;\n}\n\nh1 {\n  color: #0b4f9e;\n}",
    ),
    (
        "JavaScript",
        'function greet(name) {\n  return `Hello, ${name}!`;\n}\n\nconsole.log(greet("world"));',
    ),
    (
        "C++",
        '#include <iostream>\n\nint main() {\n    std::cout << "Hello, world!" << std::endl;\n    return 0;\n}',
    ),
    (
        "Rust",
        'fn main() {\n    println!("Hello, world!");\n}',
    ),
    (
        "Go",
        'package main\n\nimport "fmt"\n\nfunc main() {\n    fmt.Println("Hello, world!")\n}',
    ),
]

LEARN = {
    "ar": {
        "nav": "تعلّم البرمجة",
        "title": "تعلّم البرمجة — تكنولوجيا المكفوفين في مصر",
        "desc": "أمثلة قصيرة بلغات برمجة مختلفة مع شرح مختصر، في بلوكات كود نصية تعمل مع قارئ الشاشة.",
        "intro": "أمثلة قصيرة بلغات برمجة مختلفة، كلها تفعل الشيء نفسه: تطبع تحية. اقرأ المثال ثم جرّبه في محرر أو في سطر الأوامر.",
        "note": "أبسط برنامج كامل بهذه اللغة.",
        "compare": "كل الأمثلة تؤدي المهمة نفسها، والفرق في الشكل: Python وJavaScript لا تحتاجان تعريف نوع، وHTML وCSS لبناء الصفحة وتنسيقها لا لغرض الحساب، وC++ وRust وGo تُترجم إلى ملف تنفيذي قبل التشغيل.",
    },
    "en": {
        "nav": "Learn programming",
        "title": "Learn programming — Egyptian Blind Technology",
        "desc": "Short examples in different programming languages with a brief explanation, as text code blocks that work with a screen reader.",
        "intro": "Short examples in different programming languages, all doing the same thing: printing a greeting. Read the example, then try it in an editor or a terminal.",
        "note": "The simplest complete program in this language.",
        "compare": "Every example does the same job; the difference is the shape. Python and JavaScript need no type declarations, HTML and CSS build and style a page rather than computing, and C++, Rust and Go are compiled to an executable before they run.",
    },
    "fr": {
        "nav": "Apprendre à programmer",
        "title": "Apprendre à programmer — Egyptian Blind Technology",
        "desc": "De courts exemples dans différents langages, avec une brève explication, en blocs de code texte lisibles par un lecteur d'écran.",
        "intro": "De courts exemples dans différents langages, qui font tous la même chose : afficher un salut. Lisez l'exemple, puis essayez-le dans un éditeur ou un terminal.",
        "note": "Le programme complet le plus simple dans ce langage.",
        "compare": "Tous les exemples font le même travail ; la différence est la forme. Python et JavaScript ne demandent pas de déclarer les types, HTML et CSS construisent et mettent en forme une page plutôt que de calculer, et C++, Rust et Go sont compilés en exécutable avant de s'exécuter.",
    },
    "it": {
        "nav": "Imparare a programmare",
        "title": "Imparare a programmare — Egyptian Blind Technology",
        "desc": "Brevi esempi in linguaggi diversi con una spiegazione sintetica, in blocchi di codice testuale leggibili da un lettore di schermo.",
        "intro": "Brevi esempi in linguaggi diversi, che fanno tutti la stessa cosa: stampare un saluto. Leggi l'esempio e poi provalo in un editor o in un terminale.",
        "note": "Il programma completo più semplice in questo linguaggio.",
        "compare": "Tutti gli esempi fanno lo stesso lavoro; cambia la forma. Python e JavaScript non richiedono di dichiarare i tipi, HTML e CSS costruiscono e formattano una pagina più che calcolare, e C++, Rust e Go vengono compilati in un eseguibile prima di partire.",
    },
    "fa": {
        "nav": "یادگیری برنامه‌نویسی",
        "title": "یادگیری برنامه‌نویسی — Egyptian Blind Technology",
        "desc": "نمونه‌های کوتاه به زبان‌های برنامه‌نویسی مختلف با توضیح مختصر، در بلوک‌های کد متنی که با صفحه‌خوان خوانده می‌شوند.",
        "intro": "نمونه‌های کوتاه به زبان‌های مختلف که همه یک کار می‌کنند: چاپ یک سلام. نمونه را بخوانید و سپس در یک ویرایشگر یا خط فرمان امتحان کنید.",
        "note": "ساده‌ترین برنامهٔ کامل به این زبان.",
        "compare": "همهٔ نمونه‌ها یک کار را انجام می‌دهند و تفاوت در شکل است: Python و JavaScript نیازی به اعلام نوع ندارند، HTML و CSS صفحه را می‌سازند و آرایش می‌دهند نه محاسبه، و C++ و Rust و Go پیش از اجرا به فایل اجرایی ترجمه می‌شوند.",
    },
    "es": {
        "nav": "Aprender programación",
        "title": "Aprender programación — Egyptian Blind Technology",
        "desc": "Ejemplos cortos en distintos lenguajes con una explicación breve, en bloques de código de texto que funcionan con un lector de pantalla.",
        "intro": "Ejemplos cortos en distintos lenguajes, todos hacen lo mismo: mostrar un saludo. Lee el ejemplo y pruébalo en un editor o en una terminal.",
        "note": "El programa completo más sencillo en este lenguaje.",
        "compare": "Todos los ejemplos hacen el mismo trabajo; cambia la forma. Python y JavaScript no necesitan declarar tipos, HTML y CSS construyen y dan estilo a una página más que calcular, y C++, Rust y Go se compilan a un ejecutable antes de ejecutarse.",
    },
    "tr": {
        "nav": "Programlamayı öğren",
        "title": "Programlamayı öğren — Egyptian Blind Technology",
        "desc": "Farklı dillerde kısa örnekler ve kısa açıklamalar; ekran okuyucuyla okunabilen metin kod blokları.",
        "intro": "Farklı dillerde kısa örnekler; hepsi aynı şeyi yapar: bir selam yazdırır. Örneği okuyun, sonra bir düzenleyicide ya da terminalde deneyin.",
        "note": "Bu dildeki en basit tam program.",
        "compare": "Bütün örnekler aynı işi yapar; fark biçimdedir. Python ve JavaScript tür bildirimi istemez, HTML ve CSS hesaplama değil sayfa kurma ve biçimlendirme dilidir, C++, Rust ve Go ise çalışmadan önce yürütülebilir dosyaya derlenir.",
    },
    "he": {
        "nav": "ללמוד תכנות",
        "title": "ללמוד תכנות — Egyptian Blind Technology",
        "desc": "דוגמאות קצרות בשפות תכנות שונות עם הסבר קצר, בבלוקי קוד טקסטואליים שקורא מסך יכול לקרוא.",
        "intro": "דוגמאות קצרות בשפות שונות, וכולן עושות אותו דבר: מדפיסות ברכה. קראו את הדוגמה ואז נסו אותה בעורך או במסוף.",
        "note": "התוכנית השלמה הפשוטה ביותר בשפה הזו.",
        "compare": "כל הדוגמאות עושות אותה עבודה; ההבדל הוא בצורה. Python ו-JavaScript אינן דורשות הצהרת טיפוסים, HTML ו-CSS בונות ומעצבות עמוד ולא מחשבות, ו-C++ ו-Rust ו-Go מתורגמות לקובץ הרצה לפני שהן רצות.",
    },
    "zh": {
        "nav": "学习编程",
        "title": "学习编程 — Egyptian Blind Technology",
        "desc": "用不同编程语言写的简短示例和简短说明，代码为文本块，屏幕阅读器可以朗读。",
        "intro": "几种编程语言的简短示例，做的是同一件事：输出一句问候。先读示例，再到编辑器或终端里试一试。",
        "note": "这种语言里最简单的完整程序。",
        "compare": "所有示例做的是同一件事，区别在形式：Python 和 JavaScript 不需要声明类型，HTML 和 CSS 是用来搭建和排版页面的，而不是计算，C++、Rust 和 Go 在运行前要先编译成可执行文件。",
    },
    "ko": {
        "nav": "프로그래밍 배우기",
        "title": "프로그래밍 배우기 — Egyptian Blind Technology",
        "desc": "여러 프로그래밍 언어의 짧은 예제와 간단한 설명. 화면 낭독기로 읽을 수 있는 텍스트 코드 블록입니다.",
        "intro": "여러 언어의 짧은 예제이며 모두 같은 일을 합니다: 인사말을 출력합니다. 예제를 읽고 편집기나 터미널에서 직접 해 보세요.",
        "note": "이 언어에서 가장 단순한 완전한 프로그램입니다.",
        "compare": "모든 예제는 같은 일을 하고 형태만 다릅니다. Python과 JavaScript는 타입 선언이 필요 없고, HTML과 CSS는 계산이 아니라 페이지를 만들고 꾸미는 언어이며, C++과 Rust와 Go는 실행 전에 실행 파일로 컴파일됩니다.",
    },
    "sw": {
        "nav": "Jifunze upangaji",
        "title": "Jifunze upangaji — Egyptian Blind Technology",
        "desc": "Mifano mifupi katika lugha mbalimbali za upangaji pamoja na maelezo mafupi, katika vitalu vya msimbo vya maandishi vinavyosomwa na kisomaji cha skrini.",
        "intro": "Mifano mifupi katika lugha mbalimbali, yote hufanya kitu kimoja: kuchapisha salamu. Soma mfano kisha ujaribu katika kihariri au kwenye terminali.",
        "note": "Programu kamili rahisi zaidi katika lugha hii.",
        "compare": "Mifano yote hufanya kazi moja; tofauti ni umbo. Python na JavaScript hazihitaji kutangaza aina, HTML na CSS hujenga na kupamba ukurasa badala ya kuhesabu, na C++, Rust na Go hutafsiriwa kuwa faili inayotekelezeka kabla ya kuendeshwa.",
    },
    "cs": {
        "nav": "Naučit se programovat",
        "title": "Naučit se programovat — Egyptian Blind Technology",
        "desc": "Krátké příklady v různých programovacích jazycích s krátkým vysvětlením, v textových blocích kódu, které přečte čtečka obrazovky.",
        "intro": "Krátké příklady v různých jazycích, všechny dělají totéž: vypíší pozdrav. Příklad si přečtěte a pak ho zkuste v editoru nebo v terminálu.",
        "note": "Nejjednodušší úplný program v tomto jazyce.",
        "compare": "Všechny příklady dělají stejnou práci, liší se tvarem. Python a JavaScript nevyžadují deklaraci typů, HTML a CSS stránku spíš staví a upravují než počítají, a C++, Rust a Go se před spuštěním překládají do spustitelného souboru.",
    },
}

# ---- دفعة الترجمة الأولى ----
from langs_batch1 import DATA as _BA  # noqa: E402
from langs_batch1b import DATA as _BB  # noqa: E402

for _code, _data in list(_BA.items()) + list(_BB.items()):
    LEARN[_code] = _data["learn"]

from langs_batch2 import DATA as _L2A  # noqa: E402
from langs_batch2b import DATA as _L2B  # noqa: E402

for _code, _data in list(_L2A.items()) + list(_L2B.items()):
    LEARN[_code] = _data["learn"]

from langs_batch3 import DATA as _M_BATCH3  # noqa: E402
from langs_batch3b import DATA as _M_BATCH3B  # noqa: E402
from langs_batch3c import DATA as _M_BATCH3C  # noqa: E402
from langs_batch3d import DATA as _M_BATCH3D  # noqa: E402
from langs_batch3e import DATA as _M_BATCH3E  # noqa: E402
from langs_batch4 import DATA as _M_BATCH4  # noqa: E402
from langs_batch4b import DATA as _M_BATCH4B  # noqa: E402
from langs_batch4c import DATA as _M_BATCH4C  # noqa: E402

for _code, _data in list(_M_BATCH3.items()) + list(_M_BATCH3B.items()) + list(_M_BATCH3C.items()) + list(_M_BATCH3D.items()) + list(_M_BATCH3E.items()) + list(_M_BATCH4.items()) + list(_M_BATCH4B.items()) + list(_M_BATCH4C.items()):
    LEARN[_code] = _data["learn"]
