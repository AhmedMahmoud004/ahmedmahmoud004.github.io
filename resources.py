# -*- coding: utf-8 -*-
"""صفحة «مصادر ومواقع»: روابط خارجية متحقَّق منها فعليًا (كل رابط رجع 200 أو محتوى صفحة حقيقي).

كل الروابط اختُبرت من سيرفر خارجي بتاريخ ٢١ ديسمبر ٢٠٢٦. أي رابط لم يُتحقق منه لا يُدرج.
"""

from html import escape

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
        "key": "refs",
        "links": [
            ("ويكيبيديا العربية", "ar.wikipedia.org", "https://ar.wikipedia.org/"),
            ("English Wikipedia", "en.wikipedia.org", "https://en.wikipedia.org/"),
            ("معجم المعاني", "almaany.com", "https://www.almaany.com/"),
            ("ويكاموس العربي", "ar.wiktionary.org", "https://ar.wiktionary.org/"),
            ("English Wiktionary", "en.wiktionary.org", "https://en.wiktionary.org/"),
            ("المعرفة", "marefa.org", "https://www.marefa.org/"),
            ("Encyclopaedia Britannica", "britannica.com", "https://www.britannica.com/"),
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
    ("refs", "res_sec_refs"),
    ("newsletters", "res_sec_newsletters"),
]


def count_links():
    return sum(len(group["links"]) for group in RESOURCES)


def page_body(ui):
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
        for name, domain, url in group["links"]:
            parts.append(
                '  <li><a href="%s" rel="noopener" target="_blank">%s</a>'
                ' <span class="link-source">(<bdi>%s</bdi>)</span></li>'
                % (escape(url), escape(name), escape(domain))
            )
        parts.append("</ul>")
    parts.append('<p class="hint">%s</p>' % escape(ui.get("res_note", "")))
    return "\n".join(parts)
