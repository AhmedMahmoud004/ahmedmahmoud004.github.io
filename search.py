# -*- coding: utf-8 -*-
"""البحث: داخل الموقع (صفحات site.db + المقالات المنشورة) وبحث ويب مجاني."""

import json
import re
import urllib.parse
import urllib.request
from html import escape, unescape

import articles
import author
import db

ENGINES = [
    ("google", "Google", "https://www.google.com/search?q="),
    ("bing", "Bing", "https://www.bing.com/search?q="),
    ("duckduckgo", "DuckDuckGo", "https://duckduckgo.com/?q="),
    ("yandex", "Yandex", "https://yandex.com/search/?text="),
    ("brave", "Brave", "https://search.brave.com/search?q="),
    ("startpage", "Startpage", "https://www.startpage.com/sp/search?query="),
    ("ecosia", "Ecosia", "https://www.ecosia.org/search?q="),
    ("qwant", "Qwant", "https://www.qwant.com/?q="),
    ("mojeek", "Mojeek", "https://www.mojeek.com/search?q="),
    ("searxng", "SearXNG", "https://searx.be/search?q="),
]

SITE_PAGES = (
    "home",
    "about",
    "learn",
    "chat",
    "tools",
    "resources",
    "courses",
    "translate",
    "source",
    "contact",
)

UA = "Mozilla/5.0 (compatible; EgyptianBlindTech/1.0)"


def _strip(html_text):
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html_text or "", flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    text = unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def _snippet(text, needle, width=140):
    lower = text.lower()
    index = lower.find(needle.lower())
    if index < 0:
        return text[:width] + ("…" if len(text) > width else "")
    start = max(0, index - width // 2)
    end = min(len(text), index + len(needle) + width // 2)
    piece = text[start:end].strip()
    return ("…" if start else "") + piece + ("…" if end < len(text) else "")


def search_site(conn, lang, query, page_url):
    """يبحث في صفحات اللغة والمقالات المنشورة. يعيد قائمة نتائج."""
    needle = (query or "").strip()
    if not needle:
        return []
    results = []
    if author.matches(needle):
        results.append(
            {
                "title": author.result_title(lang),
                "url": page_url(lang, "author"),
                "snippet": author.result_snippet(lang),
            }
        )
    for key in SITE_PAGES:
        try:
            page = db.page(conn, lang, key)
        except KeyError:
            continue
        title = page["title"]
        body = _strip(page["body"])
        if needle.lower() in title.lower() or needle.lower() in body.lower():
            results.append(
                {
                    "title": title,
                    "url": page_url(lang, key),
                    "snippet": _snippet(body, needle) or _strip(page["description"]),
                }
            )
    try:
        if not results:
            author_text = _strip(author.page(lang, "", "app")["body"])
            if needle.lower() in author_text.lower():
                results.append(
                    {
                        "title": author.result_title(lang),
                        "url": page_url(lang, "author"),
                        "snippet": author.result_snippet(lang),
                    }
                )
    except Exception:  # noqa: BLE001 - صفحة التعريف اختيارية
        pass
    try:
        for item in articles.list_articles(only_published=True):
            if item.get("lang") != lang:
                continue
            body = _strip(item.get("body_html", "")) + " " + (item.get("summary") or "")
            if needle.lower() in (item["title"] or "").lower() or needle.lower() in body.lower():
                results.append(
                    {
                        "title": item["title"],
                        "url": "/%s/articles/%s" % (lang, item["slug"]),
                        "snippet": _snippet(body, needle),
                    }
                )
    except Exception:  # noqa: BLE001 - البحث في المقالات اختياري
        pass
    return results


SEARX_INSTANCES = [
    "https://searx.be",
    "https://search.bus-hit.me",
    "https://priv.au",
    "https://searxng.site",
    "https://searx.tiekoetter.com",
    "https://opnxng.com",
    "https://search.inetol.net",
]


def _fetch(url, timeout=8, accept="text/html"):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept, "Accept-Language": "ar,en"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", "replace")


def _from_searx(base, query, limit):
    url = base.rstrip("/") + "/search?q=" + urllib.parse.quote(query) + "&format=json&language=ar"
    data = json.loads(_fetch(url, timeout=7, accept="application/json"))
    items = []
    for row in (data.get("results") or [])[:limit]:
        if row.get("url") and row.get("title"):
            items.append({"title": row["title"], "url": row["url"], "snippet": _strip(row.get("content", ""))})
    return items


def _from_mojeek(query, limit):
    html_text = _fetch("https://www.mojeek.com/search?q=" + urllib.parse.quote(query), timeout=7)
    items = []
    for match in re.finditer(r'<a[^>]+class="ob"[^>]+href="([^"]+)"[^>]*>(.*?)</a>.*?<p class="s">(.*?)</p>', html_text, re.S):
        items.append({"title": _strip(match.group(2)), "url": unescape(match.group(1)), "snippet": _strip(match.group(3))})
        if len(items) >= limit:
            break
    return items


def _from_marginalia(query, limit):
    html_text = _fetch("https://search.marginalia.nu/search?query=" + urllib.parse.quote(query), timeout=7)
    items = []
    for match in re.finditer(r'<a[^>]+href="(https?://[^"]+)"[^>]*>(.*?)</a>', html_text, re.S):
        title = _strip(match.group(2))
        if len(title) > 12:
            items.append({"title": title, "url": unescape(match.group(1)), "snippet": ""})
        if len(items) >= limit:
            break
    return items


def _from_wikipedia(query, limit):
    api = (
        "https://ar.wikipedia.org/w/api.php?action=query&list=search&format=json&srlimit=%d&srsearch=%s"
        % (limit, urllib.parse.quote(query))
    )
    data = json.loads(_fetch(api, timeout=7, accept="application/json"))
    items = []
    for row in (data.get("query", {}).get("search") or [])[:limit]:
        title = row.get("title", "")
        items.append(
            {
                "title": title,
                "url": "https://ar.wikipedia.org/wiki/" + urllib.parse.quote(title.replace(" ", "_")),
                "snippet": _strip(row.get("snippet", "")),
            }
        )
    return items


def search_web(query, limit=6):
    """يبحث في مصادر مجانية بالترتيب. يعيد (نتائج، اسم المصدر) أو ([], None)."""
    needle = (query or "").strip()
    if not needle:
        return [], None
    for base in SEARX_INSTANCES:
        try:
            items = _from_searx(base, needle, limit)
            if items:
                return items, "searxng"
        except Exception:  # noqa: BLE001
            continue
    for name, func in (("mojeek", _from_mojeek),):
        try:
            items = func(needle, limit)
            if items:
                return items, name
        except Exception:  # noqa: BLE001
            continue
    try:
        items = _from_wikipedia(needle, limit)
        if items:
            return items, "wikipedia"
    except Exception:  # noqa: BLE001
        pass
    return [], None


def page_url(lang, key):
    slugs = {
        "learn": "learn-code",
        "resources": "resources",
        "courses": "free-courses",
        "translate": "translate",
        "source": "source",
    }
    if key == "home":
        return "/%s/" % lang
    return "/%s/%s" % (lang, slugs.get(key, key))


def results_html(ui, query, site_results, web_results, web_source):
    parts = []
    if query:
        parts.append("<h2>%s</h2>" % escape(ui.get("search_site_heading", "")))
        if site_results:
            parts.append('<ul class="link-list">')
            for item in site_results:
                parts.append(
                    '  <li><a href="%s">%s</a><br><span class="search-snippet">%s</span></li>'
                    % (escape(item["url"]), escape(item["title"]), escape(item["snippet"]))
                )
            parts.append("</ul>")
        else:
            parts.append('<p class="notice">%s</p>' % escape(ui.get("search_no_results", "")))

        parts.append("<h2>%s</h2>" % escape(ui.get("search_web_heading", "")))
        if web_results:
            parts.append('<ul class="link-list">')
            for item in web_results:
                parts.append(
                    '  <li><a href="%s" rel="noopener" target="_blank">%s</a><br>'
                    '<span class="search-snippet">%s</span></li>'
                    % (escape(item["url"]), escape(item["title"]), escape(item["snippet"]))
                )
            parts.append("</ul>")
            parts.append(
                '<p class="hint">%s</p>'
                % escape("%s %s" % (ui.get("search_web_source_from", ""), (web_source or "").title()))
            )
        else:
            parts.append('<p class="notice">%s</p>' % escape(ui.get("search_web_unavailable", "")))
        engines = [
            ("DuckDuckGo", "https://duckduckgo.com/?q="),
            ("Google", "https://www.google.com/search?q="),
            ("Wikipedia", "https://ar.wikipedia.org/w/index.php?search="),
        ]
        parts.append('<ul class="tool-actions">')
        for name, base in engines:
            parts.append(
                '  <li><a href="%s%s" rel="noopener" target="_blank">%s: %s</a></li>'
                % (escape(base), escape(urllib.parse.quote(query)), escape(ui.get("search_web_open", "")), escape(name))
            )
        parts.append("</ul>")
    return "\n".join(parts)


def engine_options(selected="duckduckgo"):
    out = []
    for key, name, _base in ENGINES:
        mark = " selected" if key == selected else ""
        out.append('<option value="%s"%s>%s</option>' % (escape(key), mark, escape(name)))
    return "".join(out)


def engine_links(ui, query, selected="duckduckgo", all_engines=False):
    quoted = urllib.parse.quote(query or "")
    chosen = ENGINES if all_engines else ([item for item in ENGINES if item[0] == selected] or ENGINES[:1])
    parts = ['<ul class="tool-actions">']
    for _key, name, base in chosen:
        parts.append(
            '  <li><a href="%s%s" rel="noopener" target="_blank">%s: %s</a></li>'
            % (escape(base), escape(quoted), escape(ui.get("search_web_open", "")), escape(name))
        )
    parts.append("</ul>")
    return "\n".join(parts)


def _plain_md(text):
    """يشيل علامات الماركداون البسيطة من رد النموذج، ويحوّل الروابط لنص مقروء."""
    text = text or ""
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r"\1 (\2)", text)
    text = re.sub(r"\*\*|__|`{1,3}", "", text)
    text = re.sub(r"(?m)^\s*#{1,6}\s*", "", text)
    return text.strip()


def _answer_html(text):
    """يحوّل رد النموذج إلى HTML بسيط بفواصل أسطر حقيقية يقرأها قارئ الشاشة."""
    body = escape(_plain_md(text))
    return body.replace("\n\n", "</p><p>").replace("\n", "<br>")


def _site_section(ui, query, site_results):
    parts = ["<h2>%s</h2>" % escape(ui.get("search_site_heading", ""))]
    if site_results:
        parts.append('<ul class="link-list">')
        for item in site_results:
            parts.append(
                '  <li><a href="%s">%s</a><br><span class="search-snippet">%s</span></li>'
                % (escape(item["url"]), escape(item["title"]), escape(item["snippet"]))
            )
        parts.append("</ul>")
    else:
        parts.append('<p class="notice">%s</p>' % escape(ui.get("search_no_results", "")))
    return "\n".join(parts)


def _web_section(ui, query, web_results, web_source, engine="duckduckgo", all_engines=False):
    parts = ["<h2>%s</h2>" % escape(ui.get("search_web_heading", ""))]
    if web_results:
        parts.append('<ul class="link-list">')
        for item in web_results:
            parts.append(
                '  <li><a href="%s" rel="noopener" target="_blank">%s</a><br>'
                '<span class="search-snippet">%s</span></li>'
                % (escape(item["url"]), escape(item["title"]), escape(item["snippet"]))
            )
        parts.append("</ul>")
        parts.append(
            '<p class="hint">%s</p>'
            % escape("%s %s" % (ui.get("search_web_source_from", ""), (web_source or "").title()))
        )
    else:
        parts.append('<p class="notice">%s</p>' % escape(ui.get("search_web_no_results", "")))
    parts.append('<p class="hint">%s</p>' % escape(ui.get("search_engines_note", "")))
    parts.append(engine_links(ui, query, engine, all_engines))
    return "\n".join(parts)


def _results(ui, query, site_results, web_results, web_source, mode, ai_answer, ai_error, engine="duckduckgo", all_engines=False):
    if not query:
        return ""
    if mode == "both":
        blocks = []
        if ai_answer:
            blocks.append(
                '<section class="ai-answer" aria-labelledby="ai-answer-heading">\n'
                '<h2 id="ai-answer-heading">%s</h2>\n'
                '<div class="translation-output" dir="auto"><p>%s</p></div>\n'
                '<p><a href="https://duckduckgo.com/?q=%s" rel="noopener" target="_blank">%s</a></p>\n'
                "</section>"
                % (
                    escape(ui.get("chat_answer_heading", "")),
                    _answer_html(ai_answer),
                    escape(urllib.parse.quote(query)),
                    escape(ui.get("search_this", "")),
                )
            )
        blocks.append(_site_section(ui, query, site_results))
        blocks.append(_web_section(ui, query, web_results, web_source, engine, all_engines))
        return "\n".join(blocks)
    if mode == "ai":
        if ai_answer:
            return (
                '<h2>%s</h2>\n<p class="translation-output" dir="auto">%s</p>\n'
                '<p><a href="https://duckduckgo.com/?q=%s" rel="noopener" target="_blank">%s</a></p>'
                % (
                    escape(ui.get("chat_answer_heading", "")),
                    escape(_plain_md(ai_answer)),
                    escape(urllib.parse.quote(query)),
                    escape(ui.get("search_this", "")),
                )
            )
        return '<p class="notice">%s</p>' % escape(ai_error or ui.get("search_web_unavailable", ""))
    if mode == "web":
        return _web_section(ui, query, web_results, web_source, engine, all_engines)
    if mode == "site":
        return _site_section(ui, query, site_results)
    # both: القسمان معًا، ولو واحد فاضي تظهر رسالة تحته
    return _site_section(ui, query, site_results) + "\n" + _web_section(ui, query, web_results, web_source, engine, all_engines)


def page_body(ui, query="", site_results=None, web_results=None, web_source=None, mode="both", ai_answer="", ai_error="", engine="duckduckgo", all_engines=False):
    site_results = site_results or []
    web_results = web_results or []
    parts = [
        "<h1>%s</h1>" % escape(ui.get("search_h1", "")),
        '<p class="lead">%s</p>' % escape(ui.get("search_lead", "")),
        '<form class="site-form" method="get" action="%s/%s/search">'
        % (escape(ui.get("_action_base", "")), escape(ui.get("_lang", ""))),
        '  <fieldset><legend>%s</legend>' % escape(ui.get("search_label", "")),
        "  <p>",
        '    <label for="search-q">%s</label>' % escape(ui.get("search_label", "")),
        '    <input id="search-q" name="q" type="search" value="%s" required aria-describedby="search-help">'
        % escape(query),
        "  </p>",
        '  <p id="search-help" class="hint">%s</p>' % escape(ui.get("search_hint", "")),
        "  </fieldset>",
        '  <fieldset><legend>%s</legend>' % escape(ui.get("search_engine_label", "")),
        '  <p>',
        '    <label for="search-engine">%s</label>' % escape(ui.get("search_engine_label", "")),
        '    <select id="search-engine" name="engine">%s</select>' % engine_options(engine),
        "  </p>",
        "  </fieldset>",
        '  <p><button type="submit">%s</button>' % escape(ui.get("search_go", "")),
        '  <button type="submit" name="all" value="1">%s</button></p>' % escape(ui.get("search_all_engines", "")),
        "</form>",
        '<div id="search-results" role="region" aria-live="polite" tabindex="-1">',
        _results(ui, query, site_results, web_results, web_source, mode, ai_answer, ai_error, engine, all_engines),
        "</div>",
    ]
    if query:
        parts.append(
            "<script>"
            "(function(){var r=document.getElementById(\"search-results\");"
            "if(r&&r.focus){r.focus();}}());"
            "</script>"
        )
    return "\n".join(parts)


def diagnose(query):
    """تشخيص: أي مصدر بيرد من السيرفر وبأي رمز. تُستخدم مرة واحدة ثم تُشال."""
    out = []
    for base in SEARX_INSTANCES:
        try:
            items = _from_searx(base, query, 3)
            out.append([base, "ok:%d" % len(items)])
        except Exception as exc:  # noqa: BLE001
            code = getattr(exc, "code", None)
            out.append([base, "fail:%s" % (code or type(exc).__name__)])
    try:
        items = _from_mojeek(query, 3)
        out.append(["mojeek", "ok:%d" % len(items)])
    except Exception as exc:  # noqa: BLE001
        code = getattr(exc, "code", None)
        out.append(["mojeek", "fail:%s" % (code or type(exc).__name__)])
    try:
        items = _from_wikipedia(query, 3)
        out.append(["wikipedia", "ok:%d" % len(items)])
    except Exception as exc:  # noqa: BLE001
        code = getattr(exc, "code", None)
        out.append(["wikipedia", "fail:%s" % (code or type(exc).__name__)])
    return out
