# -*- coding: utf-8 -*-
"""إرسال بريد لوحة التحكم (رابط الدخول) عبر Resend — HTTPS فقط، مجاني، بلا بطاقة."""
import json
import os
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
INSTANCE_DIR = os.path.join(HERE, "instance")
KEY_FILE = os.path.join(INSTANCE_DIR, "resend_key.txt")
API_URL = "https://api.resend.com/emails"
FROM = "تكنولوجيا الكفيف المصري <onboarding@resend.dev>"
TIMEOUT = 20


def _key():
    key = (os.environ.get("EBT_RESEND_KEY") or "").strip()
    if key:
        return key
    try:
        with open(KEY_FILE, encoding="utf-8") as fh:
            return fh.read().strip()
    except OSError:
        return ""


def configured():
    return bool(_key())


def send_magic_link(to_address, link, minutes=15):
    """يرسل رابط الدخول. يعيد (نجح؟, وصف قصير بدون أسرار)."""
    key = _key()
    if not key:
        return False, "no_key"
    subject = "رابط الدخول إلى لوحة التحكم"
    text = (
        "مرحبًا،\n\n"
        "هذه رسالة من موقع «تكنولوجيا الكفيف المصري» على العنوان:\n"
        "https://ahmedmahmoud2005.pythonanywhere.com\n\n"
        "وهذا رابط الدخول إلى لوحة التحكم.\n"
        "%s\n\n"
        "الرابط صالح %d دقيقة ويُستخدم مرة واحدة.\n"
        "إذا لم تطلب هذا الرابط، تجاهل الرسالة.\n" % (link, minutes)
    )
    html = (
        '<div dir="rtl" lang="ar" style="font-family:Tahoma,Arial,sans-serif;font-size:18px;line-height:1.8">'
        "<p>مرحبًا،</p>"
        "<p>هذه رسالة من موقع «تكنولوجيا الكفيف المصري» على العنوان:<br>"
        '<a href="https://ahmedmahmoud2005.pythonanywhere.com">ahmedmahmoud2005.pythonanywhere.com</a></p>'
        "<p>وهذا رابط الدخول إلى لوحة التحكم.</p>"
        '<p><a href="%s">افتح لوحة التحكم</a></p>'
        "<p>الرابط صالح %d دقيقة ويُستخدم مرة واحدة. إذا لم تطلب هذا الرابط، تجاهل الرسالة.</p>"
        "</div>" % (link, minutes)
    )
    payload = {
        "from": FROM,
        "to": [to_address],
        "subject": subject,
        "text": text,
        "html": html,
    }
    request = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "EgyptianBlindTechnology/1.0 (+https://ahmedmahmoud2005.pythonanywhere.com)",
            "Authorization": "Bearer %s" % key,
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            body = json.loads(response.read().decode("utf-8"))
        return True, body.get("id", "sent")
    except urllib.error.HTTPError as error:
        detail = error.read()[:200].decode("utf-8", "replace")
        return False, "http_%s:%s" % (error.code, detail)
    except (urllib.error.URLError, TimeoutError, OSError, ValueError) as error:
        return False, "%s:%s" % (type(error).__name__, str(error)[:120])
