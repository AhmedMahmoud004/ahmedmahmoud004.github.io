# -*- coding: utf-8 -*-
"""تحقق ملكية الموقع في Google Search Console و Bing Webmaster Tools.

الطريقة الأساسية: ميتا تاج في الهيد على كل الصفحات.
الطريقة الاحتياطية: ملف HTML باسم توكين جوجل، وملف BingSiteAuth.xml لبينج.

التوكنات تُوضع في verification.json في جذر المشروع:
    {"google": "التوكن من Search Console", "bing": "التوكن من Bing Webmaster"}

ما دامت فارغة، لا يُضاف أي ميتا تاج ولا يُكتب أي ملف، فلا شيء يظهر خطأ للزوار.
"""

import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(BASE, "verification.json")


def config():
    """يقرأ التوكنات، ويعيد قاموسًا فارغًا لو الملف غير موجود أو تالف."""
    try:
        with open(CONFIG_PATH, encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError):
        return {}
    if not isinstance(data, dict):
        return {}
    out = {}
    for key in ("google", "bing"):
        value = data.get(key) or ""
        if isinstance(value, str):
            value = value.strip()
            if value and all(ch.isalnum() or ch in "-_" for ch in value):
                out[key] = value
    return out


def meta_tags():
    """سطور الميتا جاهزة للإدراج في الهيد، أو نص فارغ."""
    tokens = config()
    lines = []
    if tokens.get("google"):
        lines.append(
            '<meta name="google-site-verification" content="%s">' % tokens["google"]
        )
    if tokens.get("bing"):
        lines.append('<meta name="msvalidate.01" content="%s">' % tokens["bing"])
    return "\n".join(lines)


def google_file_name():
    """اسم ملف تحقق جوجل، أو None لو مفيش توكن."""
    token = config().get("google")
    return ("google%s.html" % token) if token else None


def google_file_body():
    token = config().get("google")
    if not token:
        return None
    return "google-site-verification: google%s.html\n" % token


def bing_file_name():
    return "BingSiteAuth.xml" if config().get("bing") else None


def bing_file_body():
    token = config().get("bing")
    if not token:
        return None
    return (
        '<?xml version="1.0"?>\n'
        "<users>\n"
        "\t<user>%s</user>\n"
        "</users>\n" % token
    )


def write_static_files(out_dir):
    """يكتب ملفات التحقق في مجلد النشر، لتعمل على الاستضافات الثابتة كمان."""
    written = []
    name = google_file_name()
    if name:
        path = os.path.join(out_dir, name)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(google_file_body())
        written.append(name)
    name = bing_file_name()
    if name:
        path = os.path.join(out_dir, name)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(bing_file_body())
        written.append(name)
    return written


def state():
    """حالة التحقق لكل من جوجل وبينج، للتقارير وصفحة الحالة."""
    tokens = config()
    return {
        "google": bool(tokens.get("google")),
        "bing": bool(tokens.get("bing")),
    }
