# -*- coding: utf-8 -*-
"""محرّك الترجمة: LibreTranslate (نسخ عامة) ثم MyMemory، ثم رابط جوجل ترجمة كخطة أخيرة.

لا مفاتيح ولا مزوّد مدفوع. كل نداء له مهلة قصيرة، وأي 402/429/خطأ ينتقل للمزوّد التالي.
"""

import json

import ai_chat
import urllib.error
import urllib.parse
import urllib.request

UA = "EgyptianBlindTech/1.0 (+https://ahmedmahmoud2005.pythonanywhere.com/)"

# نسخ LibreTranslate العامة (بدون مفتاح). تُجرَّب بالترتيب.
LIBRE_INSTANCES = [
    "https://libretranslate.com",
    "https://translate.terraprint.co",
    "https://translate.disroot.org",
    "https://lt.vern.cc",
]

MAX_CHARS = 5000


class TranslationError(Exception):
    pass


def _post_json(url, payload, timeout=6):
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json", "User-Agent": UA, "Accept": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        if resp.status != 200:
            raise TranslationError("status %s" % resp.status)
        return json.loads(resp.read().decode("utf-8", "replace"))


def _get_json(url, timeout=8):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        if resp.status != 200:
            raise TranslationError("status %s" % resp.status)
        return json.loads(resp.read().decode("utf-8", "replace"))


TRANSLATE_SYSTEM = (
    "أنت محرك ترجمة دقيق. ترجم النص المعطى إلى اللغة المطلوبة وأرجع الترجمة فقط، "
    "بدون شرح أو مقدمات أو علامات اقتباس أو تعليقات."
)


def _ai_translate(text, source, target):
    """يستخدم مزوّدي المساعد (Gemini ثم OpenRouter) كمحرك ترجمة."""
    src = NAMES.get(source, source) if source != "auto" else "the detected language"
    tgt = NAMES.get(target, target)
    prompt = (
        "ترجم النص التالي من %s إلى %s. أرجع الترجمة فقط بدون أي شرح أو مقدمات.\n\n%s"
        % (src, tgt, text)
    )
    try:
        result = ai_chat.ask(prompt, max_tokens=900, system=TRANSLATE_SYSTEM)
    except Exception as exc:  # noqa: BLE001
        raise TranslationError("ai: %s" % exc)
    out = (result.get("text") or "").strip()
    out = out.strip('"').strip("«»").strip()
    if not out:
        raise TranslationError("ai empty")
    return out, "ai:%s" % result.get("provider", "ai")


def _libretranslate(text, source, target):
    payload = {"q": text, "source": source, "target": target, "format": "text"}
    last = None
    for base in LIBRE_INSTANCES:
        try:
            result = _post_json(base.rstrip("/") + "/translate", payload)
            out = (result or {}).get("translatedText") or ""
            if out.strip():
                return out, "libretranslate"
        except Exception as exc:  # noqa: BLE001 - أي فشل يعني المزوّد التالي
            last = exc
            continue
    raise TranslationError("libretranslate: %s" % last)


def _mymemory(text, source, target):
    query = urllib.parse.urlencode(
        {"q": text, "langpair": "%s|%s" % (source, target)}
    )
    result = _get_json("https://api.mymemory.translated.net/get?" + query, timeout=10)
    if result.get("quotaFinished"):
        raise TranslationError("mymemory quota")
    status = result.get("responseStatus")
    data = result.get("responseData") or {}
    out = (data.get("translatedText") or "").strip()
    if str(status) != "200" or not out:
        raise TranslationError("mymemory status %s" % status)
    lowered = out.lower()
    if "quota" in lowered or "myMemory websites" in out:
        raise TranslationError("mymemory quota")
    return out, "mymemory"


def _google_unofficial(text, source, target):
    query = urllib.parse.urlencode(
        {"client": "gtx", "sl": source, "tl": target, "dt": "t", "q": text}
    )
    raw = _get_json("https://translate.googleapis.com/translate_a/single?" + query, timeout=8)
    try:
        pieces = [part[0] for part in raw[0] if part and part[0]]
    except Exception as exc:  # noqa: BLE001
        raise TranslationError("google parse: %s" % exc)
    out = "".join(pieces).strip()
    if not out:
        raise TranslationError("google empty")
    return out, "google"


def translate(text, source, target):
    """يعيد (النص المترجم، اسم المزوّد). يرفع TranslationError لو فشل الكل."""
    text = (text or "").strip()
    if not text:
        raise TranslationError("empty")
    if len(text) > MAX_CHARS:
        raise TranslationError("too_long")
    if source == target:
        return text, "same"
    errors = []
    for func in (_ai_translate, _libretranslate, _mymemory, _google_unofficial):
        try:
            return func(text, source, target)
        except Exception as exc:  # noqa: BLE001
            errors.append(str(exc))
    raise TranslationError("; ".join(errors))


def google_page_link(url, target):
    """رابط جوجل ترجمة لصفحة كاملة."""
    query = urllib.parse.urlencode(
        {"sl": "auto", "tl": target, "u": url}, quote_via=urllib.parse.quote
    )
    return "https://translate.google.com/translate?" + query


# قائمة اللغات: (رمز، الاسم الأصلي، الاسم بالإنجليزية)
LANGUAGES = [
    ("ar", "العربية", "Arabic"),
    ("en", "English", "English"),
    ("fr", "Français", "French"),
    ("es", "Español", "Spanish"),
    ("de", "Deutsch", "German"),
    ("it", "Italiano", "Italian"),
    ("pt", "Português", "Portuguese"),
    ("ru", "Русский", "Russian"),
    ("tr", "Türkçe", "Turkish"),
    ("fa", "فارسی", "Persian"),
    ("ur", "اردو", "Urdu"),
    ("hi", "हिन्दी", "Hindi"),
    ("bn", "বাংলা", "Bengali"),
    ("id", "Bahasa Indonesia", "Indonesian"),
    ("ms", "Bahasa Melayu", "Malay"),
    ("nl", "Nederlands", "Dutch"),
    ("pl", "Polski", "Polish"),
    ("cs", "Čeština", "Czech"),
    ("sk", "Slovenčina", "Slovak"),
    ("ro", "Română", "Romanian"),
    ("el", "Ελληνικά", "Greek"),
    ("sv", "Svenska", "Swedish"),
    ("da", "Dansk", "Danish"),
    ("no", "Norsk", "Norwegian"),
    ("fi", "Suomi", "Finnish"),
    ("hu", "Magyar", "Hungarian"),
    ("uk", "Українська", "Ukrainian"),
    ("bg", "Български", "Bulgarian"),
    ("sr", "Српски", "Serbian"),
    ("hr", "Hrvatski", "Croatian"),
    ("he", "עברית", "Hebrew"),
    ("zh", "中文 (简体)", "Chinese (Simplified)"),
    ("zh-TW", "中文 (繁體)", "Chinese (Traditional)"),
    ("ja", "日本語", "Japanese"),
    ("ko", "한국어", "Korean"),
    ("vi", "Tiếng Việt", "Vietnamese"),
    ("th", "ไทย", "Thai"),
    ("sw", "Kiswahili", "Swahili"),
    ("am", "አማርኛ", "Amharic"),
    ("ha", "Hausa", "Hausa"),
    ("yo", "Yorùbá", "Yoruba"),
    ("ig", "Igbo", "Igbo"),
    ("so", "Soomaali", "Somali"),
    ("af", "Afrikaans", "Afrikaans"),
    ("az", "Azərbaycan", "Azerbaijani"),
    ("kk", "Қазақ", "Kazakh"),
    ("uz", "Oʻzbek", "Uzbek"),
    ("ta", "தமிழ்", "Tamil"),
    ("te", "తెలుగు", "Telugu"),
    ("ml", "മലയാളം", "Malayalam"),
    ("mr", "मराठी", "Marathi"),
    ("gu", "ગુજરાતી", "Gujarati"),
    ("pa", "ਪੰਜਾਬੀ", "Punjabi"),
    ("ne", "नेपाली", "Nepali"),
    ("si", "සිංහල", "Sinhala"),
    ("my", "မြန်မာ", "Burmese"),
    ("km", "ខ្មែរ", "Khmer"),
    ("lo", "ລາວ", "Lao"),
    ("ka", "ქართული", "Georgian"),
    ("hy", "Հայերեն", "Armenian"),
    ("tl", "Filipino", "Filipino"),
    ("is", "Íslenska", "Icelandic"),
    ("ga", "Gaeilge", "Irish"),
    ("mt", "Malti", "Maltese"),
    ("lt", "Lietuvių", "Lithuanian"),
    ("lv", "Latviešu", "Latvian"),
    ("et", "Eesti", "Estonian"),
    ("sl", "Slovenščina", "Slovenian"),
    ("bs", "Bosanski", "Bosnian"),
    ("mk", "Македонски", "Macedonian"),
    ("sq", "Shqip", "Albanian"),
    ("be", "Беларуская", "Belarusian"),
    ("mn", "Монгол", "Mongolian"),
    ("la", "Latina", "Latin"),
    ("eo", "Esperanto", "Esperanto"),
]

LANGUAGE_CODES = {code for code, _native, _english in LANGUAGES}


def language_options(selected="en"):
    return [
        (code, "%s (%s)" % (native, english) if native != english else native)
        for code, native, english in LANGUAGES
    ]

NAMES = {code: english for code, _native, english in LANGUAGES}
