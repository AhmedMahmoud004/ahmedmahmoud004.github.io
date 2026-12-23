# -*- coding: utf-8 -*-
"""ترجمة نصوص الاستوديو إلى اللغات الثلاثين.

الملف studio_i18n.json يُولَّد بترجمة آلية من الإنجليزية (محرّك ترجمة مجاني، بلا مفاتيح)،
ويُخزَّن مرة واحدة فلا تُكرَّر الترجمة في كل طلب. أي لغة غائبة أو ناقصة تقع تلقائيًا
على النص الإنجليزي، فلا تظهر صفحة فارغة أبدًا.

هذا الملف يقرأ فقط؛ التوليد في studio_i18n_build.py.
"""

import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE, "studio_i18n.json")

_CACHE = {}


def _load():
    global _CACHE
    if _CACHE:
        return _CACHE
    try:
        with open(DATA_PATH, encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError):
        data = {}
    if not isinstance(data, dict):
        data = {}
    _CACHE = data
    return _CACHE


def text(lang, key):
    """نص بند (label/desc/extra) بلغة، أو None لو غير مترجم."""
    if lang in ("ar", "en"):
        return None
    data = _load()
    entry = (data.get("items") or {}).get(lang, {}).get(key)
    if not entry:
        return None
    if not entry.get("label"):
        return None
    return entry


def ui(lang):
    """نصوص الواجهة (العنوان، الأزرار، التلميحات) بلغة، أو None."""
    if lang in ("ar", "en"):
        return None
    data = _load()
    entry = (data.get("ui") or {}).get(lang)
    if not entry or not entry.get("h1"):
        return None
    return entry


def languages():
    """اللغات التي فيها ترجمة فعلية."""
    data = _load()
    return sorted((data.get("items") or {}).keys())


def coverage():
    """عدد البنود المترجمة لكل لغة، للتقارير."""
    data = _load()
    out = {}
    for lang, items in (data.get("items") or {}).items():
        out[lang] = len(items)
    return out
