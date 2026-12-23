# -*- coding: utf-8 -*-
"""صفحة «حالة الموقع»: تعرض حالة كل استضافة من status.json، بدون جداول.

المصدر ملف status.json الذي يكتبه health_check.py، فلا تحتاج الصفحة أي شبكة.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SNAPSHOT = os.path.join(HERE, "status.json")

HOST_LABELS = {
    "pythonanywhere": "PythonAnywhere",
    "github_pages": "GitHub Pages",
    "netlify": "Netlify",
    "cloudflare_pages": "Cloudflare Pages",
    "render": "Render",
}

TEXT = {
    "ar": {
        "title": "حالة الموقع",
        "lead": "فحص آلي لكل نسخة من الموقع: كود الاستجابة وزمنها، لصفحة رئيسية وصفحة داخلية.",
        "checked": "آخر فحص",
        "up": "شغالة",
        "down": "متعطلة",
        "ms": "مللي ثانية",
        "empty": "مافيش فحص مسجّل لسه.",
        "note": "الفحص بيتشغّل تلقائيًا كل ست ساعات، والموقع بيفضل شغال من أي نسخة سليمة.",
        "paused": "متوقف مؤقتًا",
    },
    "en": {
        "title": "Site status",
        "lead": "Automated check of every copy of the site: response code and time, for a home page and an inner page.",
        "checked": "Last check",
        "up": "Up",
        "down": "Down",
        "ms": "ms",
        "empty": "No check recorded yet.",
        "note": "The check runs every six hours automatically, and the site stays up from any healthy copy.",
        "paused": "Temporarily paused",
    },
}


def load():
    try:
        with open(SNAPSHOT, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {"hosts": []}


def page_body(lang="ar"):
    from html import escape

    text = TEXT.get(lang) or TEXT["en"]
    data = load()
    hosts = data.get("hosts") or []
    parts = ["<h1>%s</h1>" % escape(text["title"]), '<p class="lead">%s</p>' % escape(text["lead"])]
    if data.get("checked_at"):
        parts.append("<p>%s: <bdi dir=\"ltr\">%s</bdi></p>" % (escape(text["checked"]), escape(data["checked_at"])))
    if not hosts:
        parts.append("<p>%s</p>" % escape(text["empty"]))
        return "\n".join(parts)
    for host in hosts:
        if host.get("paused"):
            state = "%s: %s" % (text["paused"], host["paused"])
        else:
            state = text["up"] if host.get("ok") else text["down"]
        parts.append("<h2>%s</h2>" % escape(HOST_LABELS.get(host.get("host"), host.get("host", ""))))
        parts.append("<p>%s</p>" % escape(state))
        parts.append("<ul>")
        for code in host.get("codes", []):
            parts.append(
                "<li><bdi dir=\"ltr\">%s</bdi> — %s %d %s</li>"
                % (escape(code.get("path", "")), escape(str(code.get("code"))), code.get("ms", 0), escape(text["ms"]))
            )
        parts.append("</ul>")
    parts.append('<p class="note">%s</p>' % escape(text["note"]))
    return "\n".join(parts)


def title(lang="ar"):
    return (TEXT.get(lang) or TEXT["en"])["title"]


def description(lang="ar"):
    return (TEXT.get(lang) or TEXT["en"])["lead"]
