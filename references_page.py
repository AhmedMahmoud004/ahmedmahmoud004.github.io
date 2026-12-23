# -*- coding: utf-8 -*-
"""صفحة «المراجع والمصادر»: مراجع كل منهج في الاستوديو، بمؤلفها وسنتها ولينك متحقَّق.

الصفحة بلا جداول، وكل مرجع في بند مستقل، والمنهج عنوان يقود إليه رابط من الاستوديو.
لا يُعرض لينك إلا لو رجع 200 في آخر فحص محفوظ في references_status.json.
"""

import json
import os
from html import escape

import references_data
import writing_studio

BASE = os.path.dirname(os.path.abspath(__file__))
STATUS_PATH = os.path.join(BASE, "references_status.json")

T = {
    "ar": {
        "title": "المراجع والمصادر",
        "lead": "مراجع كل منهج في استوديو الكتابة: المؤلف، والعنوان، والسنة، ولينك للوصول إلى المرجع أو إلى تعريفه.",
        "notice": "كل لينك في هذه الصفحة اتفحص ورجع 200. المراجع مذكورة بنصوصها التأسيسية، ولا يُعرض لينك غير متحقَّق.",
        "h_theory": "المراجع",
        "h_search": "لينك بحث عن المرجع",
        "h_open": "المرجع",
        "back": "ارجع إلى الكتابات المنشورة",
        "count": "مرجعًا",
        "checked": "آخر فحص لللينكات",
    },
    "en": {
        "title": "References and sources",
        "lead": "The sources of every approach in the writing studio: author, title, year, and a working link to the work or to its record.",
        "notice": "Every link on this page was checked and returned 200. Sources are cited from their founding texts; no unverified link is shown.",
        "h_theory": "References",
        "h_search": "Search for this source",
        "h_open": "Source",
        "back": "Back to published writings",
        "count": "references",
        "checked": "Links last checked",
    },
}


def _status():
    try:
        with open(STATUS_PATH, encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def _norm(url):
    """يطابق الشكل الذي حُفظ به اللينك في ملف الحالة (بدون ترميز إضافي)."""
    return url


def _verified(url, status):
    item = status.get(url) or status.get(_norm(url))
    if not item:
        return None
    try:
        code = int(item.get("status") or 0)
    except (TypeError, ValueError):
        return None
    return url if code == 200 else None


def link_for(entry, status):
    """اللينك الأساسي لو متحقَّق، وإلا لينك البحث المتحقَّق، وإلا None."""
    primary = _verified(entry["url"], status)
    if primary:
        return primary, False
    fallback = _verified(entry["fallback"], status)
    if fallback:
        return fallback, True
    return None, False


def grouped():
    """المراجع مجمَّعة بمفتاح المنهج."""
    out = {}
    for entry in references_data.items():
        out.setdefault(entry["theory"], []).append(entry)
    return out


def checked_date():
    status = _status()
    dates = sorted({str(v.get("checked") or "") for v in status.values() if v.get("checked")})
    return dates[-1] if dates else ""


def page_body(lang="ar", ui=None):
    text = T.get(lang) or T["en"]
    status = _status()
    groups = grouped()
    total = 0
    parts = [
        "<h1>%s</h1>" % escape(text["title"]),
        '<p class="lead">%s</p>' % escape(text["lead"]),
        '<div class="notice">%s</div>' % escape(text["notice"]),
    ]
    date = checked_date()
    if date:
        parts.append('<p class="note">%s: %s</p>' % (escape(text["checked"]), escape(date)))
    for key, ar_label, en_label, desc, extra in writing_studio.THEORIES:
        entries = groups.get(key)
        if not entries:
            continue
        label = ar_label if lang == "ar" else en_label
        parts.append('<h2 id="theory-%s">%s</h2>' % (escape(key), escape(label)))
        parts.append('<p class="note">%s</p>' % escape(desc if lang == "ar" else desc))
        parts.append('<ul class="ref-list">')
        for entry in entries:
            url, is_fallback = link_for(entry, status)
            citation = entry["ar"] if lang == "ar" else entry["en"]
            total += 1
            if url:
                parts.append(
                    '  <li>%s <a href="%s" rel="noopener" target="_blank">%s</a></li>'
                    % (
                        escape(citation),
                        escape(url),
                        escape(text["h_search"] if is_fallback else text["h_open"]),
                    )
                )
            else:
                parts.append("  <li>%s</li>" % escape(citation))
        parts.append("</ul>")
    parts.append(
        '<p><a href="/%s/writings">%s</a></p>' % (escape(lang), escape(text["back"]))
    )
    return "\n".join(parts)


def page(lang="ar"):
    text = T.get(lang) or T["en"]
    return {
        "title": text["title"],
        "description": text["lead"],
        "body": page_body(lang),
    }
