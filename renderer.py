# -*- coding: utf-8 -*-
"""يبني صفحات HTML متاحة (WCAG 2.2 AA) بإحدى عشرة لغة من قاعدة بيانات SQLite.

يُستخدم في نسختين: تطبيق Flask على PythonAnywhere، والسكربت الذي يبني
الصفحات الثابتة لـ GitHub Pages. لا يعتمد على أي مكتبة خارجية.
"""
import datetime
import json
import re
from html import escape

import author
import db
import learn
import cms
import writing_studio
import contact_details
import courses as courses_mod
import resources as resources_page_mod
import search as search_mod
import translate_page as translate_page_mod
import site_names
import source
import tool_texts

def _verify_meta():
    """ميتا تحقق الملكية (جوجل وبينج) من verification.json، أو نص فارغ."""
    try:
        import verification

        return verification.meta_tags()
    except Exception:  # noqa: BLE001
        return ""


BASE_TEMPLATE = """<!DOCTYPE html>
<html lang="{{LANG}}" dir="{{DIR}}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{TITLE}}</title>
<meta name="description" content="{{DESC}}">
<meta name="author" content="{{AUTHOR}}">
{{KEYWORDSMETA}}
<meta name="ahrefs-site-verification" content="02968b394627d2b62df80c38cf43ef5a2fa88339fdf84cc07d5b90fcd66ec16e">
{{VERIFY}}
<meta name="robots" content="index, follow">
<link rel="canonical" href="{{CANONICAL}}">
{{ALTERNATES}}
<link rel="icon" href="{{FAVICON}}" type="image/svg+xml">
<link rel="manifest" href="/assets/manifest.webmanifest">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{{SITENAME}}">
<meta property="og:locale" content="{{OGLOCALE}}">
<meta property="og:title" content="{{TITLE}}">
<meta property="og:description" content="{{DESC}}">
<meta property="og:url" content="{{CANONICAL}}">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{{TITLE}}">
<meta name="twitter:description" content="{{DESC}}">
<meta name="theme-color" content="#0b2f5e">
<link rel="preload" as="style" href="{{CSS}}">
<link rel="stylesheet" href="{{CSS}}">
{{DNSHINTS}}
<script type="application/ld+json">
{{SCHEMA}}
</script>
{{PERSONBLOCK}}
</head>
<body>
<a class="skip-link" href="#main">{{SKIP}}</a>
<header class="site-header">
  <div class="wrap header-inner">
    <p class="brand">
      <a href="{{HOME}}">{{SITENAME}}</a>
    </p>
    {{LOGINLINK}}
    {{SEARCHFORM}}
    <div class="header-navs">
      <nav class="site-nav" aria-label="{{NAV}}">
        <ul>
{{NAVITEMS}}
        </ul>
      </nav>
      <details class="lang-switch">
        <summary>{{LANGNAV}}</summary>
        <ul>
{{LANGITEMS}}
        </ul>
      </details>
    </div>
  </div>
</header>
<main id="main" tabindex="-1">
  <div class="wrap">
{{CONTENT}}
  </div>
</main>
<footer class="site-footer">
  <div class="wrap">
    <p>{{SITENAME}} — {{TAGLINE}}</p>
    <p><a href="{{CONTACT}}">{{FOOTCONTACT}}</a></p>
    <ul class="site-links">
{{SITELINKS}}
    </ul>
    <p class="footer-translate">{{FOOTTRLABEL}}</p>
    <ul class="site-links translate-links">
{{TRANSFOLINKS}}
    </ul>
    <p class="share-label">{{SHARELABEL}}</p>
    <ul class="site-links share-links" role="group" aria-label="{{SHARELABEL}}">
{{SHARELINKS}}
    </ul>
    <p class="copy-row" role="group" aria-label="{{COPYLINK}}">
      <button type="button" id="copy-link" data-done="{{COPYDONE}}">{{COPYLINK}}</button>
      <span id="copy-status" role="status" aria-live="polite"></span>
    </p>
    <p class="copy-row" role="group" aria-label="{{PWAINSTALL}}">
      <button type="button" id="pwa-install" class="pwa-install" hidden data-done="{{PWADONE}}" data-cancel="{{PWACANCEL}}" data-manual="{{PWAMANUAL}}">{{PWAINSTALL}}</button>
      <span id="pwa-status" role="status" aria-live="polite"></span>
    </p>
    <div id="copy-fallback" hidden>
      <div role="group" aria-label="{{COPYLINK}}">
      <label for="copy-url">{{COPYLINK}}</label>
      <input id="copy-url" type="text" readonly value="">
      </div>
    </div>
  </div>
</footer>
</body>
</html>
"""

NAV_PAGES = ["home", "about", "learn", "chat", "tools", "resources", "courses", "translate", "proofread", "appearance", "audio", "search", "source", "open", "download", "contact", "references"]

SLUGS = {"learn": "learn-code", "source": "source", "resources": "resources", "translate": "translate", "courses": "free-courses", "search": "search", "proofread": "proofread", "open": "open", "download": "download", "references": "references"}

VOICE_INFO = {
    "ChatGPT": ("yes", "https://help.openai.com/en/articles/20001274-chatgpt-voice"),
    "Gemini": ("yes", "https://support.google.com/gemini/answer/15274899"),
    "Claude": ("yes", "https://support.anthropic.com/en/articles/11101966-using-voice-mode-on-claude-mobile-apps"),
    "Copilot": ("yes", "https://support.microsoft.com/en-us/microsoft-365-copilot/use-your-voice-to-chat-with-microsoft-365-copilot"),
    "Perplexity": ("yes", "https://www.perplexity.ai/help-center/en/articles/2026110501-how-to-use-voice-mode-on-the-web-and-mac-app"),
    "Grok": ("yes", "https://grok.com/product/voice"),
    "Le Chat": ("yes", "https://docs.mistral.ai/vibe/work/web/voice-mode"),
    "DeepSeek": ("unknown", None),
    "Poe": ("unknown", None),
    "HuggingChat": ("unknown", None),
}

TOOLS = [
    ("ChatGPT", "OpenAI", "https://chatgpt.com/", "chatgpt.svg", "Conversational assistant for writing, coding and questions."),
    ("Gemini", "Google", "https://gemini.google.com/", "gemini.webp", "Google assistant, linked to Google services."),
    ("Claude", "Anthropic", "https://claude.ai/", "claude.webp", "Assistant focused on long documents and careful writing."),
    ("Copilot", "Microsoft", "https://copilot.microsoft.com/", "copilot.svg", "Microsoft assistant across Windows and the web."),
    ("DeepSeek", "", "https://chat.deepseek.com/", "deepseek.svg", "Chat assistant strong at coding and reasoning."),
    ("Grok", "xAI", "https://grok.com/", "grok.svg", "Assistant from xAI, linked to X."),
    ("Perplexity", "", "https://www.perplexity.ai/", "perplexity.webp", "Answers built on web search with cited sources."),
    ("Le Chat", "Mistral AI", "https://chat.mistral.ai/", "mistral.svg", "Chat assistant from the European provider Mistral AI."),
    ("Poe", "", "https://poe.com/", "poe.webp", "One place to try several models."),
    ("HuggingChat", "Hugging Face", "https://huggingface.co/chat/", "huggingface.svg", "Chat with open models from Hugging Face."),
]


def site_links(lang, conn=None, mode="app"):
    """روابط المواقع الثلاثة في الفوتر، بنص واضح لكل رابط."""
    data = source.SOURCE.get(lang) or source.SOURCE["en"]
    rows = [
        ("%s" % source.WORDPRESS, data["f_wp"]),
        ("%s" % source.REPO, data["f_repo"]),
        ("%s" % source.APP, data["f_app"]),
    ]
    lines = [
        '      <li><a href="%s" rel="noopener">%s</a></li>'
        % (href, bdi_text(label) if lang in RTL_LANGS else label)
        for href, label in rows
    ]
    lines.append(
        '      <li><a href="%s">%s</a></li>'
        % (page_url(mode, lang, "updates"), "آخر تحديثات الموقع" if lang == "ar" else "Site updates")
    )
    lines.append(
        '      <li><a href="%s">%s</a></li>'
        % (page_url(mode, lang, "status"), "حالة الموقع" if lang == "ar" else "Site status")
    )
    lines.append(
        '      <li><a href="/%s/lite.html">%s</a></li>'
        % (lang, "وضع خفيف للشبكات الضعيفة" if lang == "ar" else "Lite mode for slow networks")
    )
    if conn is not None:
        for href, label in cms_nav_rows(conn, "footer"):
            shown = bdi_text(label) if lang in RTL_LANGS else label
            lines.append('      <li><a href="%s">%s</a></li>' % (href, shown))
    return "\n".join(lines)


def source_page(lang):
    """صفحة كود المشروع: مفتوح المصدر + المستودع + بنية المشروع."""
    data = source.SOURCE.get(lang) or source.SOURCE["en"]
    items = "\n".join(
        "  <h3>%s</h3>\n  <p>%s</p>" % (head, text) for head, text in data["items"]
    )
    body = (
        "<h1>%s</h1>\n"
        '<p class="lead">%s</p>\n'
        "<h2>%s</h2>\n"
        '<p><a class="contact-link" href="%s" rel="noopener"><span lang="en" dir="ltr">%s</span></a></p>\n'
        "<h2>%s</h2>\n%s"
        % (
            data["nav"],
            data["intro"],
            data["repo_line"].rstrip(":："),
            source.REPO,
            source.REPO,
            data["structure_title"],
            items,
        )
    )
    return {"title": data["title"], "description": data["desc"], "body": body}


def code_blocks_html(lang):
    """بلوكات كود نصية: pre + code مع aria-label باسم اللغة، بلا صور ولا جداول."""
    rows = []
    note = learn.LEARN.get(lang, learn.LEARN["en"])["note"]
    for name, code in learn.CODE:
        rows.append(
            '  <h2><span lang="en" dir="ltr">%s</span></h2>\n'
            '  <p>%s</p>\n'
            '  <pre class="code" dir="ltr" tabindex="0"><code aria-label="%s" lang="en">%s</code></pre>'
            % (name, note, name, code.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
        )
    return "\n".join(rows)


def learn_page(lang):
    """يبني قاموس صفحة تعلّم البرمجة بلغة الصفحة."""
    data = learn.LEARN.get(lang) or learn.LEARN["en"]
    body = (
        "<h1>%s</h1>\n<p class=\"lead\">%s</p>\n%s\n<h2>%s</h2>\n<p>%s</p>"
        % (
            data["nav"],
            data["intro"],
            code_blocks_html(lang),
            "المقارنة" if lang == "ar" else "Comparison",
            data["compare"],
        )
    )
    return {"title": data["title"], "description": data["desc"], "body": body}


GENERIC_LOGOS = {
    "copilot.svg",
    "deepseek.svg",
    "grok.svg",
    "huggingface.svg",
    "mistral.svg",
}


def _voice_line(ui, name):
    """سطر حالة المحادثة الصوتية لكل خدمة: متاحة بمصدر رسمي، أو غير مؤكد."""
    status, source = VOICE_INFO.get(name, ("unknown", None))
    if status == "yes" and source:
        return (
            '<p class="voice-line">%s — <a href="%s" rel="noopener" target="_blank">%s</a></p>'
            % (escape(ui.get("voice_yes", "")), escape(source), escape(ui.get("voice_source", "")))
        )
    return '<p class="voice-line">%s</p>' % escape(ui.get("voice_unknown", ""))


def tools_list_html(ui, lang="ar"):
    """بطاقات: شعار محلي + اسم (بوسم en/ltr) + وصف بلغة الصفحة + زر نصي واضح."""
    descs = tool_texts.TOOL_DESCS.get(lang) or tool_texts.TOOL_DESCS["en"]
    rows = []
    for index, (name, vendor, url, icon, _ignored) in enumerate(TOOLS):
        alt = "%s %s" % (ui.get("logo_alt", "Logo:"), name)
        desc = descs[index] if index < len(descs) else TOOLS[index][4]
        vendor_html = (
            '<p class="tool-vendor"><span lang="en" dir="ltr">%s</span></p>' % vendor
            if vendor else ""
        )
        if icon in GENERIC_LOGOS:
            # لا يوجد شعار رسمي: أيقونة محايدة، والاسم مكتوب نصًا بجانبها
            icon_html = (
                '    <img src="/assets/logos/generic.svg" alt="" aria-hidden="true" width="48" height="48"'
                ' loading="lazy" decoding="async">\n'
            )
        else:
            icon_html = (
                '    <img src="/assets/logos/%s" alt="%s" width="48" height="48"'
                ' loading="lazy" decoding="async">\n' % (icon, alt)
            )
        rows.append(
            '  <li class="tool-card">\n'
            '%s'
            '    <h3><span lang="en" dir="ltr">%s</span></h3>\n'
            '    %s\n'
            '    <p>%s</p>\n'
            '    %s\n'
            '    <p><a class="contact-link" href="%s" rel="noopener">%s</a></p>\n'
            '  </li>'
            % (
                icon_html,
                name,
                vendor_html,
                desc,
                _voice_line(ui, name),
                url,
                ui.get("tools_open", "Open"),
            )
        )
    return '<ul class="tool-cards">\n' + '\n'.join(rows) + '\n</ul>'


OG_LOCALES = {
    "ar": "ar_EG",
    "en": "en_GB",
    "fr": "fr_FR",
    "fa": "fa_IR",
    "es": "es_ES",
    "tr": "tr_TR",
    "he": "he_IL",
    "zh": "zh_CN",
    "ko": "ko_KR",
    "sw": "sw_KE",
    "cs": "cs_CZ",
    "it": "it_IT",
    "de": "de_DE",
    "pt": "pt_BR",
    "ru": "ru_RU",
    "ja": "ja_JP",
    "hi": "hi_IN",
    "ur": "ur_PK",
    "id": "id_ID",
    "nl": "nl_NL",
    "el": "el_GR",
    "pl": "pl_PL",
    "sv": "sv_SE",
    "uk": "uk_UA",
    "bn": "bn_BD",
    "vi": "vi_VN",
    "th": "th_TH",
    "ha": "ha_NG",
    "am": "am_ET",
    "ro": "ro_RO",
}



RTL_LANGS = ("ar", "fa", "he", "ur")
LATIN_RE = re.compile(
    r"[A-Za-z][A-Za-z0-9+.#_\-/:]*(?:[ \t]+[A-Za-z][A-Za-z0-9+.#_\-/:]*)*"
)
PROTECT_RE = re.compile(
    r"<(pre|code|textarea|script)\b[^>]*>.*?</\1>", re.S | re.I
)



CRITICAL_CSS = (
    ":root{--bg:#fff;--fg:#12213a;--muted:#38465c;--link:#0b4f9e;--surface:#eef2f7;"
    "--rule:#b9c6d8;--focus:#12213a;--header-bg:#0b2f5e;--header-fg:#fff;--radius:8px;"
    "--font-body:system-ui,'Segoe UI',Tahoma,sans-serif;--font-size-base:16px;--line-height:1.7;"
    "--content-width:880px}"
    "html{font-size:var(--font-size-base)}"
    "body{margin:0;background:var(--bg);color:var(--fg);font-family:var(--font-body);line-height:var(--line-height)}"
    "header,.site-header{background:var(--header-bg);color:var(--header-fg)}"
    "main,.wrap{max-width:var(--content-width);margin-inline:auto}"
    "a{color:var(--link)}"
    "a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible{"
    "outline:3px solid var(--focus);outline-offset:2px}"
    ".visually-hidden{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}"
    ".speak-bar{border:1px solid var(--rule);border-radius:var(--radius);padding:.75rem 1rem;margin:0 0 1.25rem;background:var(--surface)}"
    ".speak-bar p{margin:.35rem 0}"
    ".speak-buttons,.speak-opts{display:flex;flex-wrap:wrap;gap:.6rem;align-items:center}"
    ".speak-bar button{font:inherit;padding:.45rem .8rem;border:1px solid var(--rule);border-radius:var(--radius);background:var(--bg);color:var(--fg);cursor:pointer}"
    ".speak-bar button[disabled]{opacity:.55;cursor:default}"
    ".speak-bar select{font:inherit;padding:.3rem .4rem;border:1px solid var(--rule);border-radius:var(--radius);background:var(--bg);color:var(--fg)}"
    ".speak-status{min-height:1.4em;color:var(--muted)}"
)


def _asset_v(name):
    """بصمة قصيرة لاسم الملف حتى لا يخزّن المتصفح نسخة قديمة من السكربت."""
    import hashlib
    import os
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", name)
    try:
        with open(path, "rb") as fh:
            return hashlib.md5(fh.read()).hexdigest()[:8]
    except OSError:
        return "1"


ENTITY_RE = re.compile(r"&(?:[a-zA-Z]+|#\d+|#x[0-9a-fA-F]+);")


def bdi_text(text):
    """يلف كل كلمة لاتينية داخل نص عربي/عبري/فارسي بوسم <bdi>، ويترك كيانات HTML سليمة."""
    if "&" not in text:
        return LATIN_RE.sub(lambda m: "<bdi>%s</bdi>" % m.group(0), text)
    out, pos = [], 0
    for match in ENTITY_RE.finditer(text):
        out.append(LATIN_RE.sub(lambda m: "<bdi>%s</bdi>" % m.group(0), text[pos:match.start()]))
        out.append(match.group(0))
        pos = match.end()
    out.append(LATIN_RE.sub(lambda m: "<bdi>%s</bdi>" % m.group(0), text[pos:]))
    return "".join(out)


def bdi_html(html, lang):
    """يطبّق bdi_text على عقد النص فقط، ويحمي بلوكات الكود والحقول والسكربتات."""
    if lang not in RTL_LANGS:
        return html
    saved = []

    def stash(match):
        saved.append(match.group(0))
        return "\x00%d\x00" % (len(saved) - 1)

    protected = PROTECT_RE.sub(stash, html)
    parts = re.split(r"(<[^>]+>)", protected)
    out = []
    for part in parts:
        if part.startswith("<") and part.endswith(">"):
            out.append(part)
        else:
            out.append(bdi_text(part))
    result = "".join(out)
    for index, block in enumerate(saved):
        result = result.replace("\x00%d\x00" % index, block)
    return result


def trim_html(html):
    """يحذف المسافات وأسطر التنسيق بين الوسوم لتقليل حجم HTML."""
    saved = []

    def stash(match):
        saved.append(match.group(0))
        return "\x00%d\x00" % (len(saved) - 1)

    protected = PROTECT_RE.sub(stash, html)
    protected = re.sub(r">\s+<", "><", protected)
    protected = re.sub(r"\n\s*", "", protected)
    for index, block in enumerate(saved):
        protected = protected.replace("\x00%d\x00" % index, block)
    return protected


FOOTER_TRANSLATE_TARGETS = [("ar", "العربية"), ("en", "English"), ("fr", "Français"), ("es", "Español")]


def _translate_links(mode, lang, page_key, base_url):
    """روابط «ترجم هذه الصفحة» في الفوتر: جوجل ترجمة على الصفحة الحالية نفسها."""
    import urllib.parse

    target_url = absolute_url(base_url, mode, lang, page_key)
    items = []
    for code, label in FOOTER_TRANSLATE_TARGETS:
        query = urllib.parse.urlencode(
            {"sl": "auto", "tl": code, "u": target_url}, quote_via=urllib.parse.quote
        )
        link = "https://translate.google.com/translate?" + query
        items.append(
            '      <li><a href="%s" rel="noopener" target="_blank">%s</a></li>'
            % (escape(link), escape(label))
        )
    return "\n".join(items)


PWA_LABELS = {
    "ar": ("ثبّت التطبيق", "تم تثبيت التطبيق", "لم يتم التثبيت", "لتثبيت التطبيق: من قائمة المتصفح اختر «تثبيت التطبيق» أو «إضافة إلى الشاشة الرئيسية»."),
    "en": ("Install app", "App installed", "Installation cancelled", "To install: open the browser menu and choose Install app or Add to Home screen."),
}


def _pwa_text(lang):
    return PWA_LABELS.get(lang, PWA_LABELS["en"])


VOICE_LABELS = {
    "ar": "بحث صوتي",
    "en": "Voice search",
    "fr": "Recherche vocale",
    "fa": "جستجوی صوتی",
    "es": "Búsqueda por voz",
    "tr": "Sesli arama",
    "he": "חיפוש קולי",
    "zh": "语音搜索",
    "ko": "음성 검색",
    "sw": "Utafutaji wa sauti",
    "cs": "Hlasové vyhledávání",
    "it": "Ricerca vocale",
    "de": "Sprachsuche",
    "pt": "Pesquisa por voz",
    "ru": "Голосовой поиск",
    "ja": "音声検索",
    "hi": "वॉइस सर्च",
    "ur": "صوتی تلاش",
    "id": "Pencarian suara",
    "nl": "Spraakzoeken",
    "el": "Φωνητική αναζήτηση",
    "pl": "Wyszukiwanie głosowe",
    "sv": "Röstsökning",
    "uk": "Голосовий пошук",
    "bn": "ভয়েস সার্চ",
    "vi": "Tìm kiếm bằng giọng nói",
    "th": "ค้นหาด้วยเสียง",
    "ha": "Bincike da murya",
    "am": "የድምጽ ፈለጋ",
    "ro": "Căutare vocală",
}



DNS_HOSTS = [
    ("translate.google.com", True),
    ("github.com", False),
    ("wa.me", False),
    ("t.me", False),
    ("twitter.com", False),
    ("egyptianblindtech.wordpress.com", False),
    ("ahmedmahmoud2005.pythonanywhere.com", False),
    ("ar.wikisource.org", False),
    ("archive.org", False),
    ("ar.wikipedia.org", False),
]


def _dns_hints():
    """تسريع DNS للأصول الخارجية: dns-prefetch للكل، وpreconnect لأثقل واحد فقط."""
    parts = []
    for host, preconnect in DNS_HOSTS:
        if preconnect:
            parts.append('<link rel="preconnect" href="https://%s" crossorigin>' % host)
        parts.append('<link rel="dns-prefetch" href="https://%s">' % host)
    return "\n".join(parts)


def _search_form(ui, lang, prefix="h", extra_class=""):
    """نموذج البحث الظاهر دائمًا (هيدر وفوتر). prefix يضمن معرّفات فريدة."""
    label = escape(ui.get("search_go", ""))
    modes = [
        ("both", ui.get("search_mode_both", "")),
        ("site", ui.get("search_mode_site", "")),
        ("web", ui.get("search_mode_web", "")),
        ("ai", ui.get("search_mode_ai", "")),
    ]
    radios = "\n        ".join(
        '<label for="%s-mode-%s"><input id="%s-mode-%s" type="radio" name="mode" value="%s"%s> %s</label>'
        % (prefix, value, prefix, value, value, " checked" if index == 0 else "", escape(text))
        for index, (value, text) in enumerate(modes)
    )
    return (
        '<form class="header-search %s" method="get" action="/%s/search" role="search" aria-label="%s">\n'
        '      <label class="search-label" for="%ssearch-q">'
        '<svg class="search-icon" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false">'
        '<circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/>'
        '<line x1="15.5" y1="15.5" x2="21" y2="21" stroke="currentColor" stroke-width="2"/></svg>%s</label>\n'
        '      <input id="%ssearch-q" name="q" type="search">\n'
        '      <button type="submit">%s</button>\n'        '      <button type="button" class="voice-search-button" data-listening="%s" data-heard="%s" data-nothing="%s" data-unsupported="%s" data-search-site="%s" data-search-web="%s" data-search-both="%s" data-search-ai="%s" aria-label="%s" aria-pressed="false" title="%s"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false"><path d="M12 15a3 3 0 0 0 3-3V6a3 3 0 0 0-6 0v6a3 3 0 0 0 3 3z" fill="none" stroke="currentColor" stroke-width="2"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3" fill="none" stroke="currentColor" stroke-width="2"/></svg><span class="sr-only">%s</span></button>\n'
        '      <fieldset class="search-modes">\n'
        '        <legend>%s</legend>\n'
        '        %s\n'
        '      </fieldset>\n'
        '    </form>'
        % (
            extra_class,
            escape(lang),
            escape(ui.get("search_label", "")),
            prefix,
            label,
            prefix,
            label,
            escape(ui.get("vs_listening", "")),
            escape(ui.get("vs_heard", "")),
            escape(ui.get("vs_nothing", "")),
            escape(ui.get("vs_unsupported", "")),
            escape(ui.get("vs_search_site", "")),
            escape(ui.get("vs_search_web", "")),
            escape(ui.get("vs_search_both", "")),
            escape(ui.get("vs_search_ai", "")),
            escape(VOICE_LABELS.get(lang, ui.get("vs_label", ""))),
            escape(VOICE_LABELS.get(lang, ui.get("vs_label", ""))),
            escape(VOICE_LABELS.get(lang, ui.get("vs_label", ""))),
            escape(ui.get("search_modes", ui.get("search_label", ""))),
            radios,
        )
    )


def _share_links(mode, lang, page_key, base_url, title, ui):
    """روابط مشاركة الصفحة الحالية (واتساب، تليجرام، بريد، X)."""
    import urllib.parse

    page = absolute_url(base_url, mode, lang, page_key)
    quoted = urllib.parse.quote(page)
    text = urllib.parse.quote(title or "")
    items = [
        ("share_wa", "https://wa.me/?text=" + urllib.parse.quote("%s %s" % (title or "", page))),
        ("share_tg", "https://t.me/share/url?url=%s&text=%s" % (quoted, text)),
        ("share_mail", "mailto:?subject=%s&body=%s" % (text, quoted)),
        ("share_x", "https://twitter.com/intent/tweet?url=%s&text=%s" % (quoted, text)),
    ]
    return "\n".join(
        '      <li><a href="%s" rel="noopener" target="_blank">%s</a></li>' % (escape(href), escape(ui.get(key, "")))
        for key, href in items
    )


def page_url(mode, lang, page_key):
    """مسار الصفحة داخل الموقع: نسبي من جذر الموقع."""
    if page_key == "home":
        return "/%s/" % lang
    slug = SLUGS.get(page_key, page_key)
    if mode == "static":
        return "/%s/%s.html" % (lang, slug)
    return "/%s/%s" % (lang, slug)


def absolute_url(base_url, mode, lang, page_key):
    return base_url.rstrip("/") + page_url(mode, lang, page_key)


def _fill_links(body, mode, lang, email):
    out = body
    for key in ("home", "about", "contact"):
        out = out.replace("{%s}" % key, page_url(mode, lang, key))
    return out.replace("{email}", email)


def _alternates(languages, base_url, mode, lang, page_key, default_lang):
    rows = []
    for item in languages:
        rows.append(
            '<link rel="alternate" hreflang="%s" href="%s">'
            % (item["code"], absolute_url(base_url, mode, item["code"], page_key))
        )
    rows.append(
        '<link rel="alternate" hreflang="x-default" href="%s">'
        % absolute_url(base_url, mode, default_lang, page_key)
    )
    return "\n".join(rows)


def cms_nav_rows(conn, slot):
    """روابط القوائم التي يضيفها المستخدم من لوحة الإدارة."""
    try:
        rows = cms.nav_items(conn, slot)
    except Exception:
        return []
    return [(row["href"], row["label"]) for row in rows]


APP_ORIGIN = "https://ahmedmahmoud2005.pythonanywhere.com"


def access_link(mode, lang):
    """رابط الدخول يظهر دائمًا: في النسخة الثابتة يوجّه إلى الموقع الأساسي."""
    text = "دخول" if lang == "ar" else "Sign in"
    label = "دخول إلى لوحة التحكم" if lang == "ar" else "Sign in to the dashboard"
    if mode == "app":
        href = "/admin/login"
    else:
        href = APP_ORIGIN + "/admin/login"
    return (
        '<p class="admin-link-row"><a class="admin-link" href="%s" aria-label="%s">%s</a></p>'
        % (href, label, text)
    )


def _nav_items(conn, languages, ui, mode, lang, page_key, nav_pages):
    items = []
    for key in nav_pages:
        current = ' aria-current="page"' if key == page_key else ""
        label = ui.get("nav_" + key)
        if not label:
            if key == "learn":
                label = learn.LEARN.get(lang, {}).get("nav")
            elif key == "source":
                label = source.SOURCE.get(lang, {}).get("nav")
            label = label or key
        if lang in RTL_LANGS:
            label = bdi_text(label)
        items.append(
            '          <li><a href="%s"%s>%s</a></li>' % (page_url(mode, lang, key), current, label)
        )
    if mode == "app" and ui.get("nav_articles"):
        label = ui["nav_articles"]
        if lang in RTL_LANGS:
            label = bdi_text(label)
        current = ' aria-current="page"' if page_key == "articles" else ""
        items.append(
            '          <li><a href="/%s/articles"%s>%s</a></li>' % (lang, current, label)
        )
    for href, label in cms_nav_rows(conn, "header"):
        shown = bdi_text(label) if lang in RTL_LANGS else label
        items.append('          <li><a href="%s">%s</a></li>' % (href, shown))
    return "\n".join(items)


def _lang_items(languages, ui, mode, lang, page_key):
    items = []
    for item in languages:
        code = item["code"]
        if code == lang:
            current = ' aria-current="true"'
            extra = ' <span class="visually-hidden">(%s)</span>' % ui["lang_current"]
        else:
            current = ""
            extra = ""
        items.append(
            '          <li><a href="%s" hreflang="%s" lang="%s"%s>%s</a>%s</li>'
            % (page_url(mode, lang=code, page_key=page_key), code, code, current, item["native"], extra)
        )
    return "\n".join(items)


PRIMARY_BASE = "https://ahmedmahmoud004.github.io"

MIRROR_KEYS = (
    "home", "author", "about", "learn", "source", "chat", "tools", "resources",
    "courses", "translate", "proofread", "search", "appearance", "audio",
    "open", "download", "contact",
)


def _canonical_url(base_url, mode, lang, page_key, page):
    """رابط عام واحد لكل صفحة: النسخ على الاستضافات الأخرى تشير إليه."""
    if page.get("path"):
        return base_url.rstrip("/") + page["path"]
    if mode == "app" and page_key in MIRROR_KEYS:
        return absolute_url(PRIMARY_BASE, "static", lang, page_key)
    return absolute_url(base_url, mode, lang, page_key)


def _person_block(page_key, lang, base_url, mode, site_name):
    """بيانات Person في صفحتي التعريف والرئيسية فقط، بلا أي بيانات هوية."""
    if page_key not in ("home", "author"):
        return ""
    data = author.person_schema(
        lang, base_url, site_name, absolute_url(base_url, mode, lang, "author")
    )
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(
        data, ensure_ascii=False, indent=2
    ).replace("</", "<\\/")


PHONE_E164 = "+201119085934"
PHONE_READABLE = "0111 908 5934"
PHONE_TEL = "tel:+201119085934"


def _org_node(site_name, root, languages):
    """عقدة المنظمة: الاسم والهاتف ونقطة التواصل، مصدرها صفحة التواصل."""
    langs = [item["code"] for item in languages] if languages else ["ar", "en"]
    return {
        "@type": "Organization",
        "@id": root + "/#organization",
        "name": site_name,
        "url": root + "/",
        "telephone": PHONE_E164,
        "email": "almhtrflltqnyt96@gmail.com",
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "القلج، الخانكة",
            "addressRegion": "القليوبية",
            "addressCountry": "EG",
        },
        "sameAs": ["https://www.facebook.com/ahmed.mahmoud.197342"],
        "contactPoint": [
            {
                "@type": "ContactPoint",
                "telephone": PHONE_E164,
                "contactType": "Contact",
                "areaServed": "EG",
                "availableLanguage": langs,
            }
        ],
    }


def _contact_description(lang, site_name):
    """وصف صفحة التواصل: الرقم بصيغة مقروءة، لتظهر في نتائج البحث."""
    if lang == "ar":
        return "بيانات التواصل مع %s: الهاتف %s، واتساب وتليجرام على الرقم نفسه، وأربعة عناوين بريد إلكتروني." % (
            site_name,
            PHONE_READABLE,
        )
    return "Contact details for %s: phone %s, WhatsApp and Telegram on the same number, and four email addresses." % (
        site_name,
        PHONE_E164,
    )


def _contact_keywords(lang):
    """كلمات صفحة التواصل: الرقم بصيغتيه مع صيغ الاسم."""
    if lang == "ar":
        extra = "هاتف %s، رقم الهاتف %s، اتصل بـ %s، واتساب %s" % (
            PHONE_READABLE,
            PHONE_E164,
            PHONE_E164,
            PHONE_E164,
        )
    else:
        extra = "phone %s, call %s, WhatsApp %s" % (PHONE_E164, PHONE_E164, PHONE_E164)
    return author.keywords() + "، " + extra


def _site_alt_names(lang):
    """صيغ اسم الموقع: العربية والإنجليزية، بترتيب يبدأ باسم لغة الصفحة."""
    ar = site_names.SITE_NAMES.get("ar") or site_names.SITE_NAMES["ar"]
    latin = site_names.LATIN_NAME
    names = [ar, latin]
    if lang == "en":
        names.reverse()
    extra = [n for n in (site_names.SITE_NAMES.get(lang),) if n and n not in names]
    return names + extra


def _meta_description(page_key, lang, desc, site_name):
    """وصف البحث: اسم الموقع وصيغة الاسم مع السنة في الصفحة الرئيسية فقط."""
    if page_key != "home" or not desc:
        return desc
    if lang == "ar":
        extra = "%s — أحمد محمود (أحمد محمود 2005)" % site_name
    elif lang == "en":
        extra = "%s — Ahmed Mahmoud (Ahmed Mahmoud 2005)" % site_name
    else:
        extra = "%s (%s) — Ahmed Mahmoud 2005" % (site_names.LATIN_NAME, site_name)
    if extra.split(" — ")[0] in desc:
        return desc
    return "%s | %s" % (extra, desc)


def _schema(page, lang, base_url, mode, languages, page_key):
    root = base_url.rstrip("/")
    site_name = site_names.SITE_NAMES.get(lang, site_names.LATIN_NAME)
    person_ref = {"@id": root + "/#person"}
    site = {
        "@type": "WebSite",
        "name": site_names.SITE_NAMES.get(lang, site_names.LATIN_NAME),
        "alternateName": _site_alt_names(lang),
        "url": base_url.rstrip("/") + "/",
        "keywords": author.keywords(),
        "inLanguage": [item["code"] for item in languages],
        "potentialAction": {
            "@type": "SearchAction",
            "target": {
                "@type": "EntryPoint",
                "urlTemplate": "%s/%s/search?q={search_term_string}" % (base_url.rstrip("/"), lang),
            },
            "query-input": "required name=search_term_string",
        },
    }
    if page_key == "home":
        data = {"@context": "https://schema.org"}
        data.update(site)
        data["description"] = page["description"]
        data["author"] = person_ref
        data["publisher"] = _org_node(site_name, root, languages)
        data["publisher"]["founder"] = person_ref
    elif page_key in ("articles", "cms"):
        page_url_abs = (root + page["path"]) if page.get("path") else absolute_url(
            base_url, mode, lang, page_key
        )
        data = {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": page["title"],
            "url": page_url_abs,
            "mainEntityOfPage": {"@id": page_url_abs},
            "inLanguage": lang,
            "description": page["description"],
            "author": person_ref,
            "publisher": person_ref,
            "isPartOf": site,
        }
    else:
        page_url_abs = (root + page["path"]) if page.get("path") else absolute_url(
            base_url, mode, lang, page_key
        )
        data = {
            "@context": "https://schema.org",
            "@type": "WebPage",
            "name": page["title"],
            "url": page_url_abs,
            "inLanguage": lang,
            "description": page["description"],
            "author": person_ref,
            "isPartOf": site,
        }
        if page_key == "author":
            data["mainEntity"] = person_ref
            data["about"] = person_ref
        if page_key == "contact":
            org = _org_node(site_name, root, languages)
            data["@type"] = "ContactPage"
            data["mainEntity"] = org
            data["telephone"] = PHONE_E164
            data["contactPoint"] = org["contactPoint"]
    return json.dumps(data, ensure_ascii=False, indent=2).replace("</", "<\\/")


def render_page(
    conn,
    lang,
    page_key,
    base_url,
    mode="app",
    css_href="/assets/style.css",
    favicon_href="/assets/favicon.svg",
    today=None,
    extras=None,
    page_override=None,
):
    languages = db.languages(conn)
    default_lang = db.default_language(conn)
    lang_info = db.language(conn, lang)
    ui = db.ui(conn, lang)
    if page_key in ("resources", "translate", "courses", "search", "proofread", "appearance", "audio", "writing", "open", "download", "author", "studio", "writings", "updates", "status", "references") and page_override is None:
        page = {"title": "", "description": "", "body": ""}
    else:
        page = page_override if page_override is not None else db.page(conn, lang, page_key)
    site_name = site_names.SITE_NAMES.get(lang, site_names.LATIN_NAME)
    page = {
        "path": page.get("path") if isinstance(page, dict) else None,
        "title": page["title"]
        .replace(site_names.LATIN_NAME, site_name)
        .replace("تكنولوجيا المكفوفين في مصر", site_names.SITE_NAMES["ar"]),
        "description": page["description"].replace(site_names.LATIN_NAME, site_name),
        "body": page["body"],
    }
    if page_key == "home":
        page["title"] = site_name
    if " — " in page["title"]:
        left, right = page["title"].split(" — ", 1)
        if left.strip() == right.strip():
            page["title"] = left.strip()
    email = db.setting(conn, "email")
    nav_pages = NAV_PAGES

    if page_key == "updates" and page_override is None:
        import updates_log as _updates

        page = {
            "title": "%s — %s" % (_updates.title(lang), site_name),
            "description": _updates.description(lang),
            "body": _updates.page_body(lang),
        }
    if page_key == "status" and page_override is None:
        import status_page as _status

        page = {
            "title": "%s — %s" % (_status.title(lang), site_name),
            "description": _status.description(lang),
            "body": _status.page_body(lang),
        }
    if page_key == "resources" and page_override is None:
        page = {
            "title": "%s — %s" % (ui.get("res_h1", ""), site_name),
            "description": ui.get("res_lead", ""),
            "body": resources_page_mod.page_body(ui),
        }
    if page_key == "references" and page_override is None:
        import references_page

        _ref = references_page.page(lang)
        page = {
            "title": "%s — %s" % (_ref["title"], site_name),
            "description": _ref["description"],
            "body": _ref["body"],
        }

    if page_key == "courses" and page_override is None:
        page = {
            "title": "%s — %s" % (ui.get("courses_h1", ""), site_name),
            "description": ui.get("courses_lead", ""),
            "body": courses_mod.page_body(ui, lang),
        }
    if page_key == "audio" and page_override is None:
        page = {
            "title": "%s — %s" % (ui.get("au_h1", ""), site_name),
            "description": ui.get("au_lead", ""),
            "body": __import__("audio_text").page_body(ui, lang),
        }
    if page_key == "appearance" and page_override is None:
        page = {
            "title": "%s — %s" % (ui.get("ap_h1", ""), site_name),
            "description": ui.get("ap_lead", ""),
            "body": __import__("appearance").page_body(ui, lang),
        }
    if page_key == "proofread" and page_override is None:
        _ui_pr = dict(ui)
        page = {
            "title": "%s — %s" % (ui.get("pr_h1", ""), site_name),
            "description": ui.get("pr_lead", ""),
            "body": __import__("proofread").page_body(_ui_pr, lang, form={"modes": ["tashkeel_full", "spelling", "grammar"]}),
        }
    if page_key == "search" and page_override is None:
        _ui_search = dict(ui)
        _ui_search["_lang"] = lang
        _ui_search["_action_base"] = "" if mode == "app" else "https://ahmedmahmoud2005.pythonanywhere.com"
        page = {
            "title": "%s — %s" % (ui.get("search_h1", ""), site_name),
            "description": ui.get("search_lead", ""),
            "body": search_mod.page_body(_ui_search),
        }
    if page_key == "open" and page_override is None:
        import open_cli as _open_cli
        _t = _open_cli.T.get(lang) or _open_cli.T["en"]
        page = {
            "title": "%s — %s" % (_t["h1"], site_name),
            "description": _t["lead"],
            "body": _open_cli.page_body(ui, lang),
        }
    if page_key == "download" and page_override is None:
        import download_page as _dl
        _t = _dl.T.get(lang) or _dl.T["en"]
        page = {
            "title": "%s — %s" % (_t["h1"], site_name),
            "description": _t["lead"],
            "body": _dl.page_body(ui, lang),
        }
    if page_key == "author" and page_override is None:
        page = author.page(lang, site_name, mode)
    if page_key == "contact" and page_override is None:
        page = dict(page)
        page["body"] = contact_details.insert_into(page["body"], lang)
        page["description"] = _contact_description(lang, site_name)
    if page_key == "studio" and page_override is None:
        _st = writing_studio.T.get(lang) or writing_studio.T["en"]
        page = {
            "title": "%s — %s" % (_st["h1"], site_name),
            "description": _st["lead"],
            "body": writing_studio.form(lang),
        }
    if page_key == "translate" and page_override is None:
        _action_base = base_url.rstrip("/")
        page = {
            "title": "%s — %s" % (ui.get("tr_h1", ""), site_name),
            "description": ui.get("tr_lead", ""),
            "body": translate_page_mod.page_body(ui, form={"lang": lang, "_action_base": _action_base}),
        }
    body_html = _fill_links(page["body"], mode, lang, email).strip()
    body_html = body_html.replace("{tools_list}", tools_list_html(ui, lang))
    body_html = body_html.replace("{task_heading}", ui.get("task_heading", ""))
    for key, value in (extras or {}).items():
        body_html = body_html.replace("{%s}" % key, str(value))
    if extras and extras.get("latest_posts") and page_key == "home":
        if "</main>" in body_html:
            body_html = body_html.replace("</main>", extras["latest_posts"] + "\n</main>", 1)
        else:
            body_html = body_html + "\n" + extras["latest_posts"]

    if page_key == "chat":
        # سطر قصير جدًا بدل الجملة الطويلة (طلب صاحب الموقع)
        body_html = re.sub(
            r'<p class="lead">.*?</p>',
            '<p class="lead">%s</p>' % escape(ui.get("chat_short", "")),
            body_html,
            count=1,
            flags=re.S,
        )
    if page_key in ("chat", "tools"):
        _notice = ui.get("chat_privacy", "")
        if _notice:
            _extra_html = '<p class="privacy-notice">%s</p>' % _notice
            _provider = ui.get("provider_note", "")
            if page_key == "chat" and _provider:
                _extra_html += '\n<p class="hint provider-note">%s</p>' % _provider
            body_html = body_html.replace(
                '<p class="lead">', _extra_html + '\n<p class="lead">', 1
            )
    if page_key == "home":
        # h1 الرئيسي = اسم الموقع بلغة الصفحة
        body_html = re.sub(
            r"<h1>.*?</h1>",
            "<h1>%s</h1>" % (bdi_text(site_name) if lang in RTL_LANGS else site_name),
            body_html,
            count=1,
            flags=re.S,
        )
    body_html = bdi_html(body_html, lang)

    canonical_url = _canonical_url(base_url, mode, lang, page_key, page)
    if mode == "app" and page_key in MIRROR_KEYS and not page.get("path"):
        alt_base, alt_mode = PRIMARY_BASE, "static"
    else:
        alt_base, alt_mode = base_url, mode
    html = BASE_TEMPLATE
    replacements = {
        "{{LANG}}": lang,
        "{{DIR}}": lang_info["dir"],
        "{{TITLE}}": page["title"],
        "{{DESC}}": escape(_meta_description(page_key, lang, page["description"], site_name)),
        "{{VERIFY}}": _verify_meta(),
        "{{CANONICAL}}": canonical_url,
        "{{ALTERNATES}}": _alternates(languages, alt_base, alt_mode, lang, page_key, default_lang),
        "{{OGLOCALE}}": OG_LOCALES.get(lang, lang),
        "{{CSS}}": css_href,
        "{{FAVICON}}": favicon_href,
        "{{SCHEMA}}": _schema(page, lang, alt_base, alt_mode, languages, page_key),
        "{{PERSONBLOCK}}": _person_block(page_key, lang, alt_base, alt_mode, site_name),
        "{{AUTHOR}}": "%s (%s)" % (author.ARABIC, author.LATIN),
        "{{KEYWORDSMETA}}": '<meta name="keywords" content="%s">'
        % escape(_contact_keywords(lang) if page_key == "contact" else author.keywords()),
        "{{AUTHORURL}}": page_url(mode, lang, "author"),
        "{{AUTHORLABEL}}": author.footer_link_label(lang),
        "{{SKIP}}": ui["skip"],
        "{{NAV}}": ui["nav"],
        "{{LANGNAV}}": ui["lang_nav"],
        "{{NAVITEMS}}": _nav_items(conn, languages, ui, mode, lang, page_key, nav_pages),
        "{{LANGITEMS}}": _lang_items(languages, ui, mode, lang, page_key),
        "{{CONTENT}}": body_html,
        "{{HOME}}": page_url(mode, lang, "home"),
        "{{CONTACT}}": page_url(mode, lang, "contact"),
        "{{SITENAME}}": (
            bdi_text(site_name) if lang in RTL_LANGS else site_name
        ),
        "{{TAGLINE}}": ui["brand_tagline"],
        "{{FOOTNOTE}}": ui["footer_note"],
        "{{FOOTCONTACT}}": ui["footer_contact"],
        "{{SITELINKS}}": site_links(lang, conn, mode),
        "{{LANGCODE}}": lang,
        "{{SEARCHLABEL}}": ui.get("search_go", ""),
        "{{SEARCHVALUE}}": "",
        "{{SEARCHMODES}}": ui.get("search_label", ""),
        "{{MODESITE}}": ui.get("search_mode_site", ""),
        "{{MODEWEB}}": ui.get("search_mode_web", ""),
        "{{MODEAI}}": ui.get("search_mode_ai", ""),
        "{{SEARCHGO}}": ui.get("search_go", ""),
        "{{LOGINLINK}}": access_link(mode, lang),
        "{{SEARCHFORM}}": _search_form(ui, lang, "h"),
        "{{SHARELABEL}}": ui.get("share_label", ""),
        "{{SHARELINKS}}": _share_links(mode, lang, page_key, base_url, page.get("title", ""), ui),
        "{{COPYLINK}}": ui.get("copy_link", ""),
        "{{CRITICAL}}": CRITICAL_CSS,
        "{{DNSHINTS}}": _dns_hints(),
        "{{PWAINSTALL}}": _pwa_text(lang)[0],
        "{{PWADONE}}": _pwa_text(lang)[1],
        "{{PWACANCEL}}": _pwa_text(lang)[2],
        "{{PWAMANUAL}}": _pwa_text(lang)[3],
        "{{COPYDONE}}": ui.get("copy_done", ""),
        "{{FOOTTRLABEL}}": ui.get("foot_tr_label", ""),
        "{{TRANSFOLINKS}}": _translate_links(mode, lang, page_key, base_url),
    }
    html = html.replace(
        "</body>",
        '<script src="/assets/appearance.js?v=%s" defer></script>\n'
        '<script src="/assets/share.js?v=%s" defer></script>\n'
        '<script src="/assets/voicesearch.js?v=%s" defer></script>\n'
        '<script src="/assets/pwa.js?v=%s" defer></script>\n'
        '<script src="/assets/speak.js?v=%s" defer></script>\n</body>'
        % (
            _asset_v("appearance.js"),
            _asset_v("share.js"),
            _asset_v("voicesearch.js"),
            _asset_v("pwa.js"),
            _asset_v("speak.js"),
        ),
    )
    if page_key == "chat":
        html = html.replace("</body>", '<script src="/assets/voice.js?v=%s" defer></script>\n</body>'
                            % _asset_v("voice.js"))
    for token, value in replacements.items():
        html = html.replace(token, value)
    return trim_html(html)


def render_chooser(conn, base_url, css_href="/assets/style.css", favicon_href="/assets/favicon.svg"):
    """صفحة اختيار اللغة في جذر الموقع الثابت."""
    languages = db.languages(conn)
    default_lang = db.default_language(conn)
    items = []
    for item in languages:
        code = item["code"]
        items.append(
            '      <li><a href="%s" hreflang="%s" lang="%s">%s</a> '
            '<span class="chooser-en" lang="en" dir="ltr">%s</span></li>'
            % (page_url("static", code, "home"), code, code, item["native"], item["english"])
        )
    alternates = "\n".join(
        '<link rel="alternate" hreflang="%s" href="%s">'
        % (item["code"], absolute_url(base_url, "static", item["code"], "home"))
        for item in languages
    ) + '\n<link rel="alternate" hreflang="x-default" href="%s">' % absolute_url(
        base_url, "static", default_lang, "home"
    )
    return """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>اختر اللغة — تكنولوجيا الكفيف المصري</title>
<meta name="description" content="اختر لغة موقع Egyptian Blind Technology. Choose a language for the Egyptian Blind Technology site.">
<meta name="robots" content="index, follow">
<link rel="canonical" href="%s">
%s
<link rel="icon" href="%s" type="image/svg+xml">
<meta name="theme-color" content="#0b2f5e">
<link rel="stylesheet" href="%s">
</head>
<body>
<a class="skip-link" href="#main">تخطَّ إلى المحتوى الرئيسي</a>
<header class="site-header">
  <div class="wrap header-inner">
    <p class="brand">تكنولوجيا الكفيف المصري</p>
  </div>
</header>
<main id="main" tabindex="-1">
  <div class="wrap">
    <h1>اختر اللغة</h1>
    <p class="lead">هذا الموقع متاح باثنتي عشرة لغة. اختر اللغة التي تريد القراءة بها. <span lang="en" dir="ltr">This site is available in twelve languages. Choose the one you want to read in.</span></p>
    <h2>اللغات</h2>
    <ul class="chooser-list">
%s
    </ul>
  </div>
</main>
<footer class="site-footer">
  <div class="wrap">
    <p>تكنولوجيا الكفيف المصري</p>
  </div>
</footer>
</body>
</html>
""" % (
        absolute_url(base_url, "static", default_lang, "home"),
        alternates,
        favicon_href,
        css_href,
        "\n".join(items),
    )


def sitemap_xml(conn, base_url, mode="app", today=None):
    today = today or datetime.date.today().isoformat()
    languages = db.languages(conn)
    default_lang = db.default_language(conn)
    rows = []
    for page_key in ("home", "author", "about", "learn", "chat", "tools", "resources", "courses", "translate", "proofread", "search", "source", "contact", "writings", "updates", "status", "references"):
        for item in languages:
            code = item["code"]
            rows.append("  <url>")
            rows.append("    <loc>%s</loc>" % absolute_url(base_url, mode, code, page_key))
            rows.append("    <lastmod>%s</lastmod>" % today)
            rows.append(
                "    <changefreq>monthly</changefreq>\n    <priority>%s</priority>"
                % ("1.0" if page_key == "home" and code == default_lang else "0.8")
            )
            for alt in languages:
                rows.append(
                    '    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>'
                    % (alt["code"], absolute_url(base_url, mode, alt["code"], page_key))
                )
            rows.append(
                '    <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>'
                % absolute_url(base_url, mode, default_lang, page_key)
            )
            rows.append("  </url>")
    try:
        cms_rows = cms.published_pages(conn)
    except Exception:
        cms_rows = []
    for item in cms_rows:
        rows.append("  <url>")
        rows.append("    <loc>%s</loc>" % (base_url.rstrip("/") + "/%s/p/%s" % (item["lang"], item["slug"])))
        rows.append("    <lastmod>%s</lastmod>" % today)
        rows.append("    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>")
        rows.append("  </url>")
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(rows)
        + "\n</urlset>\n"
    )


def robots_txt(base_url):
    return (
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /admin\n"
        "Disallow: /__content/\n"
        "Disallow: /__diag/\n"
        "\nSitemap: %s/sitemap.xml\n" % base_url.rstrip("/")
    )
