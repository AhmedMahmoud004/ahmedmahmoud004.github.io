# -*- coding: utf-8 -*-
"""بيانات التواصل المباشر التي تظهر في صفحة «تواصل» بكل اللغات.

الرقم يُعرض مجموعات، ويُعلن لقارئ الشاشة رقمًا رقمًا عبر aria-label، حتى لا
يُقرأ كرقم واحد كبير. كل رابط له اسم واضح، ولا توجد جداول.
"""
import re

EMAILS = (
    "almhtrflltqnyt96@gmail.com",
    "ahmadzeriek@gmail.com",
    "ahmed.mahmoud.30505@gmail.com",
    "ahmed.534273@outlook.com",
)

PHONE_LOCAL = "0111 908 5934"
PHONE_E164 = "+201119085934"
PHONE_DIGITS = "0 1 1 1 9 0 8 5 9 3 4"
WHATSAPP = "https://wa.me/201119085934"
TELEGRAM = "https://t.me/+201119085934"
FACEBOOK = "https://www.facebook.com/ahmed.mahmoud.197342"

LABELS = {
    "ar": {
        "head": "بيانات التواصل المباشر",
        "emails": "البريد الإلكتروني",
        "emails_note": "أربعة عناوين، اختر أقربها لك. كل عنوان يفتح برنامج البريد عندك.",
        "phone": "الهاتف",
        "phone_note": "الاتصال المباشر من الهاتف.",
        "whatsapp": "واتساب",
        "whatsapp_note": "مراسلة على واتساب بنفس الرقم.",
        "telegram": "تليجرام",
        "telegram_note": "مراسلة على تليجرام بنفس الرقم.",
        "email_link": "أرسل بريدًا إلى {v}",
        "phone_link": "اتصل على {v}",
        "whatsapp_link": "مراسلة على واتساب على الرقم {v}",
        "telegram_link": "مراسلة على تليجرام على الرقم {v}",
        "read": "الرقم يُقرأ رقمًا رقمًا: {v}",
        "wa_text": "مراسلة على واتساب",
        "tg_text": "مراسلة على تليجرام",
        "facebook": "فيسبوك",
        "facebook_note": "الصفحة على فيسبوك.",
        "facebook_link": "فتح الصفحة على فيسبوك",
        "facebook_text": "صفحة فيسبوك",
    },
    "en": {
        "head": "Direct contact details",
        "emails": "Email",
        "emails_note": "Four addresses; use whichever suits you. Each opens your mail program.",
        "phone": "Phone",
        "phone_note": "Call directly from a phone.",
        "whatsapp": "WhatsApp",
        "whatsapp_note": "Message on WhatsApp using the same number.",
        "telegram": "Telegram",
        "telegram_note": "Message on Telegram using the same number.",
        "email_link": "Send email to {v}",
        "phone_link": "Call {v}",
        "whatsapp_link": "Message on WhatsApp at {v}",
        "telegram_link": "Message on Telegram at {v}",
        "read": "The number reads digit by digit: {v}",
        "wa_text": "Message on WhatsApp",
        "tg_text": "Message on Telegram",
        "facebook": "Facebook",
        "facebook_note": "The Facebook page.",
        "facebook_link": "Open the Facebook page",
        "facebook_text": "Facebook page",
    },
}


def details(lang):
    """قسم بيانات التواصل، بلغة الصفحة أو بالإنجليزية لو غير متوفرة."""
    data = LABELS.get(lang) or LABELS["en"]
    email_items = "\n".join(
        '    <li><a href="mailto:%s" aria-label="%s">%s</a></li>'
        % (address, data["email_link"].replace("{v}", address), address)
        for address in EMAILS
    )
    return (
        '<section class="contact-details" aria-labelledby="contact-details-head">\n'
        '  <h2 id="contact-details-head">%s</h2>\n'
        '  <h3>%s</h3>\n'
        '  <p>%s</p>\n'
        '  <ul class="contact-emails">\n%s\n  </ul>\n'
        '  <h3>%s</h3>\n'
        '  <p>%s <a href="tel:%s" aria-label="%s">%s</a></p>\n'
        '  <p>%s</p>\n'
        '  <h3>%s</h3>\n'
        '  <p>%s <a href="%s" rel="noopener" aria-label="%s">%s</a></p>\n'
        '  <h3>%s</h3>\n'
        '  <p>%s <a href="%s" rel="noopener" aria-label="%s">%s</a></p>\n'
        '  <h3>%s</h3>\n'
        '  <p>%s <a href="%s" rel="noopener" aria-label="%s">%s</a></p>\n'
        '</section>'
        % (
            data["head"],
            data["emails"],
            data["emails_note"],
            email_items,
            data["phone"],
            data["phone_note"],
            PHONE_E164,
            data["phone_link"].replace("{v}", PHONE_DIGITS),
            PHONE_LOCAL,
            data["read"].replace("{v}", PHONE_DIGITS),
            data["whatsapp"],
            data["whatsapp_note"],
            WHATSAPP,
            data["whatsapp_link"].replace("{v}", PHONE_DIGITS),
            data["wa_text"],
            data["telegram"],
            data["telegram_note"],
            TELEGRAM,
            data["telegram_link"].replace("{v}", PHONE_DIGITS),
            data["tg_text"],
            data.get("facebook") or LABELS["en"]["facebook"],
            data.get("facebook_note") or LABELS["en"]["facebook_note"],
            FACEBOOK,
            data.get("facebook_link") or LABELS["en"]["facebook_link"],
            data.get("facebook_text") or LABELS["en"]["facebook_text"],
        )
    )


def strip_old_sections(body):
    """يحذف أقسام واتساب وتليجرام والبريد القديمة حتى لا تتكرر البيانات."""
    parts = re.split(r"(?=<h2[ >])", body)
    keep = []
    for part in parts:
        if part.startswith("<h2") and re.search(r"wa\.me|t\.me|mailto:", part):
            continue
        keep.append(part)
    return "".join(keep)


def insert_into(body, lang):
    """ينظّف الأقسام القديمة ويضع القسم الجديد بعد الفقرة التمهيدية."""
    body = strip_old_sections(body)
    marker = '<p class="lead">'
    start = body.find(marker)
    if start == -1:
        return details(lang) + "\n" + body
    end = body.find("</p>", start)
    if end == -1:
        return details(lang) + "\n" + body
    end += len("</p>")
    return body[:end] + "\n" + details(lang) + body[end:]
