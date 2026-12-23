# -*- coding: utf-8 -*-
"""صفحة «حالة الموقع»: تعرض حالة كل استضافة من status.json، بدون جداول.

المصدر ملف status.json الذي يكتبه health_check.py، فلا تحتاج الصفحة أي شبكة.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SNAPSHOT = os.path.join(HERE, "status.json")
MAINTENANCE = os.path.join(HERE, "maintenance.json")
DEPS = os.path.join(HERE, "deps.json")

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
        "maint": "الصيانة الدورية",
        "maint_last": "آخر فحص شامل",
        "maint_pages": "صفحات مفحوصة",
        "maint_broken": "روابط أو صفحات مكسورة",
        "maint_deps": "حزم فيها تحديث متاح",
        "maint_ok": "الموقع سليم",
        "maint_bad": "فيه مشاكل محتاجة مراجعة",
        "deps": "تحديثات المكتبات",
        "deps_last": "آخر فحص للمكتبات",
        "deps_out": "حزم فيها إصدار أحدث",
        "deps_pins": "الإصدارات المثبّتة",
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
        "maint": "Routine maintenance",
        "maint_last": "Last full check",
        "maint_pages": "Pages checked",
        "maint_broken": "Broken pages or links",
        "maint_deps": "Packages with updates",
        "maint_ok": "Site is healthy",
        "maint_bad": "Issues need review",
        "deps": "Library updates",
        "deps_last": "Last dependency check",
        "deps_out": "Packages with a newer release",
        "deps_pins": "Pinned versions",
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
    try:
        with open(MAINTENANCE, encoding="utf-8") as fh:
            maint = json.load(fh)
    except (OSError, ValueError):
        maint = None
    if maint:
        broken = len((maint.get("pages") or {}).get("broken") or []) + len((maint.get("links") or {}).get("broken") or [])
        outdated = sum(1 for p in (maint.get("dependencies") or {}).get("packages") or [] if p.get("outdated"))
        parts.append("<h2>%s</h2>" % escape(text["maint"]))
        parts.append("<p>%s</p>" % escape(text["maint_ok"] if maint.get("ok") else text["maint_bad"]))
        parts.append("<ul>")
        parts.append("<li>%s: <bdi dir=\"ltr\">%s</bdi></li>" % (escape(text["maint_last"]), escape(str(maint.get("checked_at", "")))))
        parts.append("<li>%s: %d</li>" % (escape(text["maint_pages"]), int((maint.get("pages") or {}).get("checked") or 0)))
        parts.append("<li>%s: %d</li>" % (escape(text["maint_broken"]), broken))
        parts.append("<li>%s: %d</li>" % (escape(text["maint_deps"]), outdated))
        parts.append("</ul>")
    try:
        with open(DEPS, encoding="utf-8") as fh:
            deps = json.load(fh)
    except (OSError, ValueError):
        deps = None
    if deps:
        parts.append("<h2>%s</h2>" % escape(text["deps"]))
        parts.append("<ul>")
        parts.append("<li>%s: <bdi dir=\"ltr\">%s</bdi></li>" % (escape(text["deps_last"]), escape(str(deps.get("checked_at", "")))))
        parts.append("<li>%s: %d</li>" % (escape(text["deps_out"]), int(deps.get("outdated") or 0)))
        pins = "، ".join("%s %s" % (p.get("name"), p.get("pinned")) for p in deps.get("packages") or [])
        parts.append("<li>%s: <bdi dir=\"ltr\">%s</bdi></li>" % (escape(text["deps_pins"]), escape(pins)))
        parts.append("</ul>")
    parts.append('<p class="note">%s</p>' % escape(text["note"]))
    return "\n".join(parts)


def title(lang="ar"):
    return (TEXT.get(lang) or TEXT["en"])["title"]


def description(lang="ar"):
    return (TEXT.get(lang) or TEXT["en"])["lead"]
