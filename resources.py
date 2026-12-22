# -*- coding: utf-8 -*-
"""صفحة «مصادر ومواقع»: روابط خارجية متحقَّق منها فعليًا (كل رابط رجع 200 أو محتوى صفحة حقيقي).

كل الروابط اختُبرت من سيرفر خارجي بتاريخ ٢١ ديسمبر ٢٠٢٦. أي رابط لم يُتحقق منه لا يُدرج.
"""

from html import escape

import refs_access

# (الاسم الظاهر، النطاق المعروض، الرابط)
RESOURCES = [
    {
        "key": "news_ar",
        "links": [
            ("عرب هاردوير", "arabhardware.net", "https://arabhardware.net/"),
            ("البوابة التقنية — AITnews", "aitnews.com", "https://www.aitnews.com/"),
            ("عالم التقنية", "tech-wd.com", "https://www.tech-wd.com/wd/"),
            ("الجزيرة نت — تقنية", "aljazeera.net", "https://www.aljazeera.net/tech/"),
            ("سكاي نيوز عربية — تقنية", "skynewsarabia.com", "https://www.skynewsarabia.com/technology"),
            ("نافذة التقنية — TecWindow", "tecwindow.net", "https://tecwindow.net/ar/"),
            ("BBC عربي", "bbc.com", "https://www.bbc.com/arabic"),
            ("اليوم السابع", "youm7.com", "https://www.youm7.com/"),
            ("مدى مصر", "madamasr.com", "https://www.madamasr.com/"),
        ],
    },
    {
        "key": "news_en",
        "links": [
            ("The Verge", "theverge.com", "https://www.theverge.com/"),
            ("Ars Technica", "arstechnica.com", "https://arstechnica.com/"),
            ("TechCrunch", "techcrunch.com", "https://techcrunch.com/"),
            ("Wired", "wired.com", "https://www.wired.com/"),
            ("Engadget", "engadget.com", "https://www.engadget.com/"),
            ("TechRadar", "techradar.com", "https://www.techradar.com/"),
            ("ZDNET", "zdnet.com", "https://www.zdnet.com/"),
            ("CNET", "cnet.com", "https://www.cnet.com/"),
            ("MIT Technology Review", "technologyreview.com", "https://www.technologyreview.com/"),
            ("IEEE Spectrum", "spectrum.ieee.org", "https://spectrum.ieee.org/"),
            ("Hacker News", "news.ycombinator.com", "https://news.ycombinator.com/"),
            ("The Register", "theregister.com", "https://www.theregister.com/"),
        ],
    },
    {
        "key": "learn",
        "links": [
            ("freeCodeCamp", "freecodecamp.org", "https://www.freecodecamp.org/"),
            ("MDN Web Docs", "developer.mozilla.org", "https://developer.mozilla.org/"),
            ("W3Schools", "w3schools.com", "https://www.w3schools.com/"),
            ("Codecademy", "codecademy.com", "https://www.codecademy.com/"),
            ("Coursera", "coursera.org", "https://www.coursera.org/"),
            ("edX", "edx.org", "https://www.edx.org/"),
            ("Kaggle", "kaggle.com", "https://www.kaggle.com/"),
            ("LeetCode", "leetcode.com", "https://leetcode.com/"),
            ("CS50 من جامعة هارفارد", "cs50.harvard.edu", "https://cs50.harvard.edu/x/"),
            ("roadmap.sh", "roadmap.sh", "https://roadmap.sh/"),
            ("Exercism", "exercism.org", "https://exercism.org/"),
            ("The Odin Project", "theodinproject.com", "https://www.theodinproject.com/"),
            ("SoloLearn", "sololearn.com", "https://www.sololearn.com/"),
            ("GeeksforGeeks", "geeksforgeeks.org", "https://www.geeksforgeeks.org/"),
            ("Scrimba", "scrimba.com", "https://scrimba.com/"),
            ("Khan Academy", "khanacademy.org", "https://www.khanacademy.org/"),
            ("أكاديمية حسوب", "academy.hsoub.com", "https://academy.hsoub.com/"),
        ],
    },
    {
        "key": "linux",
        "links": [
            ("Linux Kernel", "kernel.org", "https://www.kernel.org/"),
            ("DistroWatch", "distrowatch.com", "https://distrowatch.com/"),
            ("Ubuntu", "ubuntu.com", "https://ubuntu.com/"),
            ("Fedora", "fedoraproject.org", "https://fedoraproject.org/"),
            ("Arch Wiki", "wiki.archlinux.org", "https://wiki.archlinux.org/"),
            ("Debian", "debian.org", "https://www.debian.org/"),
            ("Linux Journey", "linuxjourney.com", "https://linuxjourney.com/"),
            ("GNU", "gnu.org", "https://www.gnu.org/"),
            ("Linux.org", "linux.org", "https://www.linux.org/"),
            ("Linux Mint", "linuxmint.com", "https://linuxmint.com/"),
            ("Kali Linux", "kali.org", "https://www.kali.org/"),
            ("openSUSE", "opensuse.org", "https://www.opensuse.org/"),
            ("Red Hat", "redhat.com", "https://www.redhat.com/"),
            ("It's FOSS", "itsfoss.com", "https://itsfoss.com/"),
        ],
    },
    {
        "key": "ai",
        "links": [
            ("Hugging Face", "huggingface.co", "https://huggingface.co/"),
            ("OpenRouter", "openrouter.ai", "https://openrouter.ai/"),
            ("Google AI Studio", "aistudio.google.com", "https://aistudio.google.com/"),
            ("arXiv — cs.AI", "arxiv.org", "https://arxiv.org/list/cs.AI/recent"),
            ("Papers with Code", "paperswithcode.com", "https://paperswithcode.com/"),
            ("Ollama", "ollama.com", "https://ollama.com/"),
            ("Anthropic", "anthropic.com", "https://www.anthropic.com/"),
            ("OpenAI", "openai.com", "https://openai.com/"),
            ("Mistral AI", "mistral.ai", "https://mistral.ai/"),
            ("DeepLearning.AI", "deeplearning.ai", "https://www.deeplearning.ai/"),
        ],
    },
    {
        "key": "security",
        "links": [
            ("Krebs on Security", "krebsonsecurity.com", "https://krebsonsecurity.com/"),
            ("Have I Been Pwned", "haveibeenpwned.com", "https://haveibeenpwned.com/"),
            ("OWASP", "owasp.org", "https://owasp.org/"),
            ("CISA", "cisa.gov", "https://www.cisa.gov/"),
            ("Schneier on Security", "schneier.com", "https://www.schneier.com/"),
            ("PortSwigger", "portswigger.net", "https://portswigger.net/"),
            ("VirusTotal", "virustotal.com", "https://www.virustotal.com/"),
            ("SANS Institute", "sans.org", "https://www.sans.org/"),
            ("NCSC — المملكة المتحدة", "ncsc.gov.uk", "https://www.ncsc.gov.uk/"),
        ],
    },
    {
        "key": "oss",
        "links": [
            ("GitHub", "github.com", "https://github.com/"),
            ("GitLab", "gitlab.com", "https://gitlab.com/"),
            ("SourceForge", "sourceforge.net", "https://sourceforge.net/"),
            ("Open Source Initiative", "opensource.org", "https://opensource.org/"),
            ("Free Software Foundation", "fsf.org", "https://www.fsf.org/"),
            ("Codeberg", "codeberg.org", "https://codeberg.org/"),
        ],
    },
    {
        "key": "mobile",
        "links": [
            ("Android Developers", "developer.android.com", "https://developer.android.com/"),
            ("XDA Developers", "xda-developers.com", "https://www.xda-developers.com/"),
            ("9to5Google", "9to5google.com", "https://9to5google.com/"),
            ("MacRumors", "macrumors.com", "https://www.macrumors.com/"),
            ("9to5Mac", "9to5mac.com", "https://9to5mac.com/"),
            ("F-Droid", "f-droid.org", "https://f-droid.org/"),
            ("Apple Developer", "developer.apple.com", "https://developer.apple.com/"),
            ("Android Police", "androidpolice.com", "https://www.androidpolice.com/"),
        ],
    },
    {
        "key": "desktop",
        "links": [
            ("Microsoft Learn", "learn.microsoft.com", "https://learn.microsoft.com/"),
            ("Windows Central", "windowscentral.com", "https://www.windowscentral.com/"),
            ("Neowin", "neowin.net", "https://www.neowin.net/"),
            ("دعم Apple", "support.apple.com", "https://support.apple.com/"),
            ("How-To Geek", "howtogeek.com", "https://www.howtogeek.com/"),
            ("Macworld", "macworld.com", "https://www.macworld.com/"),
        ],
    },
    {
        "key": "a11y",
        "links": [
            ("WebAIM", "webaim.org", "https://webaim.org/"),
            ("NFB — الاتحاد الوطني للمكفوفين", "nfb.org", "https://nfb.org/"),
            ("RNIB — المملكة المتحدة", "rnib.org.uk", "https://www.rnib.org.uk/"),
            ("AFB — المؤسسة الأمريكية للمكفوفين", "afb.org", "https://afb.org/"),
            ("AppleVis", "applevis.com", "https://www.applevis.com/"),
            ("NV Access — NVDA", "nvaccess.org", "https://www.nvaccess.org/"),
            ("Deque", "deque.com", "https://www.deque.com/"),
            ("W3C WAI", "w3.org", "https://www.w3.org/WAI/"),
            ("The A11Y Project", "a11yproject.com", "https://www.a11yproject.com/"),
            ("WCAG 2.2 — المرجع السريع", "w3.org", "https://www.w3.org/WAI/WCAG22/quickref/"),
            ("WCAG 2.2 — النص الكامل", "w3.org", "https://www.w3.org/TR/WCAG22/"),
            ("TPGi", "tpgi.com", "https://www.tpgi.com/"),
            ("Section508.gov", "section508.gov", "https://www.section508.gov/"),
            ("Inclusive Components", "inclusive-components.design", "https://inclusive-components.design/"),
        ],
    },
    {
        "key": "at",
        "links": [
            ("Perkins School for the Blind", "perkins.org", "https://www.perkins.org/"),
            ("VisionAware", "visionaware.org", "https://visionaware.org/"),
            ("Paths to Literacy", "pathstoliteracy.org", "https://www.pathstoliteracy.org/"),
            ("American Printing House", "aph.org", "https://www.aph.org/"),
            ("American Council of the Blind", "acb.org", "https://www.acb.org/"),
            ("دليل مستخدم NVDA", "nvaccess.org", "https://www.nvaccess.org/files/nvda/documentation/userGuide.html"),
        ],
    },
    {
        "key": "a11y_test",
        "links": [
            ("WAVE — فحص الوصولية", "wave.webaim.org", "https://wave.webaim.org/"),
            ("Lighthouse", "developer.chrome.com", "https://developer.chrome.com/docs/lighthouse/overview"),
            ("WCAG 2.2 — النص الكامل", "w3.org", "https://www.w3.org/TR/WCAG22/"),
        ],
    },
    {
        "key": "code",
        "links": [
            ("Python — الوثائق", "docs.python.org", "https://docs.python.org/3/"),
            ("DevDocs", "devdocs.io", "https://devdocs.io/"),
            ("Pro Git — الكتاب", "git-scm.com", "https://git-scm.com/book/en/v2"),
            ("Can I use", "caniuse.com", "https://caniuse.com/"),
            ("Stack Overflow", "stackoverflow.com", "https://stackoverflow.com/"),
            ("Python.org", "python.org", "https://www.python.org/"),
            ("MDN — JavaScript", "developer.mozilla.org", "https://developer.mozilla.org/en-US/docs/Web/JavaScript"),
            ("PHP — الدليل", "php.net", "https://www.php.net/manual/en/"),
        ],
    },
    {
        "key": "design",
        "links": [
            ("The Futur", "thefutur.com", "https://www.thefutur.com/"),
            ("Nielsen Norman Group", "nngroup.com", "https://www.nngroup.com/"),
            ("Smashing Magazine", "smashingmagazine.com", "https://www.smashingmagazine.com/"),
            ("Canva — مدونة التعلّم", "canva.com", "https://www.canva.com/learn/"),
            ("Google Fonts", "fonts.google.com", "https://fonts.google.com/"),
            ("Figma Community", "figma.com", "https://www.figma.com/community"),
            ("Dribbble", "dribbble.com", "https://dribbble.com/"),
            ("Behance", "behance.net", "https://www.behance.net/"),
        ],
    },
    {
        "key": "translation",
        "links": [
            ("DeepL", "deepl.com", "https://www.deepl.com/translator"),
            ("Linguee", "linguee.com", "https://www.linguee.com/"),
            ("WordReference", "wordreference.com", "https://www.wordreference.com/"),
            ("Glosbe", "glosbe.com", "https://glosbe.com/"),
            ("UNTERM — الأمم المتحدة", "unterm.un.org", "https://unterm.un.org/"),
            ("American Translators Association", "atanet.org", "https://www.atanet.org/"),
            ("ProZ.com", "proz.com", "https://www.proz.com/"),
        ],
    },
    {
        "key": "books_ar",
        "links": [
            ("مكتبة نور", "noor-book.com", "https://www.noor-book.com/", "page"),
            ("المكتبة الوقفية", "waqfeya.net", "https://waqfeya.net/", "page"),
            ("المكتبة الشاملة", "shamela.ws", "https://shamela.ws/", "page"),
            ("مؤسسة هنداوي", "hindawi.org", "https://www.hindawi.org/", "page"),
            ("أرشيف الإنترنت — كتب", "archive.org", "https://archive.org/details/books", "page"),
            ("مكتبة الإسكندرية", "bibalex.org", "https://www.bibalex.org/", "page"),
            ("أبجد", "abjjad.com", "https://www.abjjad.com/", "page"),
            ("رفوف", "rofof.com", "https://www.rofof.com/", "page"),
            ("إي كتاب", "ektab.com", "https://www.ektab.com/", "page"),
            ("نيل وفرات", "neelwafurat.com", "https://www.neelwafurat.com/", "page"),
            ("Goodreads", "goodreads.com", "https://www.goodreads.com/", ""),
        ],
    },
    {
        "key": "ar_lang",
        "links": [
            ("معجم الدوحة التاريخي", "dohadictionary.org", "https://www.dohadictionary.org/", ""),
            ("المعجم العربي — almojam", "almojam.org", "https://almojam.org/", ""),
            ("مجمع اللغة العربية بالقاهرة", "arabicacademy.gov.eg", "https://www.arabicacademy.gov.eg/", ""),
            ("المجلس الدولي للغة العربية", "arabiclanguage.org", "https://www.arabiclanguage.org/", ""),
            ("لسان العرب — ويكيبيديا", "ar.wikipedia.org", "https://ar.wikipedia.org/wiki/%D9%84%D8%B3%D8%A7%D9%86_%D8%A7%D9%84%D8%B9%D8%B1%D8%A8", ""),
            ("المعجم الوسيط — ويكيبيديا", "ar.wikipedia.org", "https://ar.wikipedia.org/wiki/%D8%A7%D9%84%D9%85%D8%B9%D8%AC%D9%85_%D8%A7%D9%84%D9%88%D8%B3%D9%8A%D8%B7", ""),
        ],
    },
    {
        "key": "libs",
        "links": [
            ("Internet Archive", "archive.org", "https://archive.org/", "page"),
            ("Project Gutenberg", "gutenberg.org", "https://www.gutenberg.org/", "page"),
            ("Open Library", "openlibrary.org", "https://openlibrary.org/", "page"),
            ("HathiTrust", "hathitrust.org", "https://www.hathitrust.org/", "page"),
            ("Google Books", "books.google.com", "https://books.google.com/", "page"),
            ("DOAB — كتب مفتوحة الوصول", "doabooks.org", "https://doabooks.org/", "page"),
            ("Standard Ebooks", "standardebooks.org", "https://standardebooks.org/", "page"),
            ("ويكي مصدر العربي", "ar.wikisource.org", "https://ar.wikisource.org/", "page"),
            ("LibriVox — كتب صوتية", "librivox.org", "https://librivox.org/", "page"),
        ],
    },
    {
        "key": "books_direct",
        "links": [
            ("Pride and Prejudice — Jane Austen", "gutenberg.org", "https://www.gutenberg.org/cache/epub/1342/pg1342.epub", "epub"),
            ("Frankenstein — Mary Shelley", "gutenberg.org", "https://www.gutenberg.org/cache/epub/84/pg84.epub", "epub"),
            ("Alice in Wonderland — Lewis Carroll", "gutenberg.org", "https://www.gutenberg.org/cache/epub/11/pg11.epub", "epub"),
            ("Sherlock Holmes — Arthur Conan Doyle", "gutenberg.org", "https://www.gutenberg.org/cache/epub/1661/pg1661.epub", "epub"),
            ("Moby Dick — Herman Melville", "gutenberg.org", "https://www.gutenberg.org/cache/epub/2701/pg2701.epub", "epub"),
            ("A Tale of Two Cities — Dickens", "gutenberg.org", "https://www.gutenberg.org/cache/epub/98/pg98.epub", "epub"),
            ("Dracula — Bram Stoker", "gutenberg.org", "https://www.gutenberg.org/cache/epub/345/pg345.epub", "epub"),
            ("War and Peace — Tolstoy", "gutenberg.org", "https://www.gutenberg.org/cache/epub/2600/pg2600.epub", "epub"),
            ("The Picture of Dorian Gray — Wilde", "gutenberg.org", "https://www.gutenberg.org/cache/epub/174/pg174.epub", "epub"),
            ("The Time Machine — H. G. Wells", "gutenberg.org", "https://www.gutenberg.org/cache/epub/35/pg35.epub", "epub"),
            ("The Prophet — Kahlil Gibran", "gutenberg.org", "https://www.gutenberg.org/cache/epub/58585/pg58585.epub", "epub"),
            ("Rubáiyát of Omar Khayyám", "gutenberg.org", "https://www.gutenberg.org/cache/epub/246/pg246.epub", "epub"),
        ],
    },
    {
        "key": "news_intl",
        "links": [
            ("Reuters", "reuters.com", "https://www.reuters.com/", ""),
            ("Associated Press", "apnews.com", "https://apnews.com/", ""),
            ("France 24 — عربي", "france24.com", "https://www.france24.com/ar/", ""),
            ("DW — عربي", "dw.com", "https://www.dw.com/ar", ""),
            ("العربية", "alarabiya.net", "https://www.alarabiya.net/", ""),
            ("الشرق الأوسط", "aawsat.com", "https://aawsat.com/", ""),
            ("الأهرام", "ahram.org.eg", "https://www.ahram.org.eg/", ""),
        ],
    },
    {
        "key": "academic",
        "links": [
            ("JSTOR Open", "jstor.org", "https://www.jstor.org/open/", ""),
            ("DOAJ — دوريات مفتوحة", "doaj.org", "https://doaj.org/", ""),
            ("arXiv", "arxiv.org", "https://arxiv.org/", ""),
            ("Semantic Scholar", "semanticscholar.org", "https://www.semanticscholar.org/", ""),
            ("ResearchGate", "researchgate.net", "https://www.researchgate.net/", ""),
            ("CORE", "core.ac.uk", "https://core.ac.uk/", ""),
            ("Google Scholar", "scholar.google.com", "https://scholar.google.com/", ""),
        ],
    },
    {
        "key": "a11y_ext",
        "links": [
            ("JAWS — Freedom Scientific", "freedomscientific.com", "https://www.freedomscientific.com/", ""),
            ("وصولية Apple — الرؤية", "apple.com", "https://www.apple.com/accessibility/vision/", ""),
            ("AFB — المؤسسة الأمريكية للمكفوفين", "afb.org", "https://afb.org/", ""),
        ],
    },
    {
        "key": "refs",
        "links": [
            ("ويكيبيديا العربية", "ar.wikipedia.org", "https://ar.wikipedia.org/"),
            ("English Wikipedia", "en.wikipedia.org", "https://en.wikipedia.org/"),
            ("معجم المعاني", "almaany.com", "https://www.almaany.com/"),
            ("ويكاموس العربي", "ar.wiktionary.org", "https://ar.wiktionary.org/"),
            ("English Wiktionary", "en.wiktionary.org", "https://en.wiktionary.org/"),
            ("المعرفة", "marefa.org", "https://www.marefa.org/"),
            ("Encyclopaedia Britannica", "britannica.com", "https://www.britannica.com/"),
            ("مجمع اللغة العربية (ويكيبيديا)", "ar.wikipedia.org", "https://ar.wikipedia.org/wiki/%D9%85%D8%AC%D9%85%D8%B9_%D8%A7%D9%84%D9%84%D8%BA%D8%A9_%D8%A7%D9%84%D8%B9%D8%B1%D8%A8%D9%8A%D8%A9"),
        ],
    },
    {
        "key": "newsletters",
        "links": [
            ("نشرات The Verge", "theverge.com", "https://www.theverge.com/newsletters"),
            ("نشرات Ars Technica", "arstechnica.com", "https://arstechnica.com/newsletters/"),
            ("نشرات TechCrunch", "techcrunch.com", "https://techcrunch.com/newsletters/"),
            ("نشرات Wired", "wired.com", "https://www.wired.com/newsletter/"),
            ("TWiT.tv — بودكاست تقني", "twit.tv", "https://twit.tv/"),
            ("Darknet Diaries — بودكاست أمني", "darknetdiaries.com", "https://darknetdiaries.com/"),
            ("Syntax.fm — بودكاست برمجة", "syntax.fm", "https://syntax.fm/"),
            ("Changelog — بودكاست مطوّرين", "changelog.com", "https://changelog.com/"),
        ],
    },
]

SECTION_KEYS = [
    ("news_ar", "res_sec_news_ar"),
    ("news_en", "res_sec_news_en"),
    ("learn", "res_sec_learn"),
    ("linux", "res_sec_linux"),
    ("ai", "res_sec_ai"),
    ("security", "res_sec_security"),
    ("oss", "res_sec_oss"),
    ("mobile", "res_sec_mobile"),
    ("desktop", "res_sec_desktop"),
    ("a11y", "res_sec_a11y"),
    ("books_ar", "res_sec_books_ar"),
    ("ar_lang", "res_sec_ar_lang"),
    ("libs", "res_sec_libs"),
    ("books_direct", "res_sec_books_direct"),
    ("news_intl", "res_sec_news_intl"),
    ("academic", "res_sec_academic"),
    ("a11y_ext", "res_sec_a11y_ext"),
    ("at", "res_sec_at"),
    ("a11y_test", "res_sec_a11y_test"),
    ("code", "res_sec_code"),
    ("design", "res_sec_design"),
    ("translation", "res_sec_translation"),
    ("refs", "res_sec_refs"),
    ("newsletters", "res_sec_newsletters"),
]


def count_links():
    return sum(len(group["links"]) for group in RESOURCES)


def page_body(ui, lang="ar"):
    """يبني جسم صفحة المصادر بالعناوين المترجمة."""
    parts = ['<h1>%s</h1>' % escape(ui.get("res_h1", "")),
             '<p class="lead">%s</p>' % escape(ui.get("res_lead", ""))]
    heading_keys = dict(SECTION_KEYS)
    for group in RESOURCES:
        key = heading_keys.get(group["key"])
        if not key:
            continue
        parts.append('<h2>%s</h2>' % escape(ui.get(key, "")))
        parts.append('<ul class="link-list">')
        for item in group["links"]:
            name, domain, url = item[0], item[1], item[2]
            kind = item[3] if len(item) > 3 else ""
            extra = ""
            if kind == "epub":
                extra = (
                    ' <a class="dl" href="%s" rel="noopener" aria-label="%s">%s — EPUB</a>'
                    % (escape(url), escape("%s: %s" % (ui.get("dl_file", ""), name)), escape(ui.get("dl_file", "")))
                )
            elif kind == "page":
                extra = (
                    ' <a class="dl" href="%s" rel="noopener" target="_blank" aria-label="%s">%s</a>'
                    % (escape(url), escape("%s: %s" % (ui.get("dl_page", ""), name)), escape(ui.get("dl_page", "")))
                )
            parts.append(
                '  <li><a href="%s" rel="noopener" target="_blank">%s</a>'
                ' <span class="link-source">(<bdi>%s</bdi>)</span>%s</li>'
                % (escape(url), escape(name), escape(domain), extra)
            )
        parts.append("</ul>")
    parts.append(refs_access.render(lang))
    parts.append('<p class="notice">%s</p>' % escape(ui.get("books_note", "")))
    parts.append('<p class="hint">%s</p>' % escape(ui.get("res_note", "")))
    return "\n".join(parts)
