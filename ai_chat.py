# -*- coding: utf-8 -*-
"""عميل المساعد الذكي (Google Gemini) — المفتاح يبقى على السيرفر ولا يظهر للزوار.

يُقرأ المفتاح من متغيّر البيئة EBT_AI_KEY أو من ملف خارج مجلد الأصول:
instance/ai_key.txt (مستبعد من المستودع العام).
"""
import json
import os
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
KEY_FILE = os.path.join(HERE, "instance", "ai_key.txt")
MODELS = [
    "gemini-flash-lite-latest",
    "gemini-3.5-flash-lite",
    "gemini-2.5-flash-lite",
]
ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent?key=%s"
TIMEOUT = 25

SYSTEM_PROMPT = (
    "أنت مساعد موقع Egyptian Blind Technology، موقع تعريفي بتكنولوجيا المكفوفين في مصر. "
    "أجب بإيجاز ووضوح (٣ إلى ٦ جمل). أجب بالعربية إن كان السؤال بالعربية، وبالإنجليزية إن كان بالإنجليزية. "
    "تكلّم عن قارئات الشاشة مثل NVDA، وطريقة برايل، وإتاحة المحتوى الرقمي، وأدوات الدراسة والعمل. "
    "لا تخترع أرقامًا أو إحصاءات أو أسماء مؤسسات، وإن لم تكن متأكدًا قل ذلك بصراحة. "
    "لا تطلب من المستخدم أي بيانات شخصية."
)


class QuotaError(Exception):
    """انتهت حصة الاستخدام المجاني أو تجاوزنا حد الطلبات."""


class AIError(Exception):
    """خطأ آخر في الاتصال بمزوّد النموذج."""


def api_key():
    key = (os.environ.get("EBT_AI_KEY") or "").strip()
    if key:
        return key
    try:
        with open(KEY_FILE, encoding="utf-8") as fh:
            return fh.read().strip()
    except OSError:
        return ""


def configured():
    return bool(api_key())


def ask(question, max_tokens=400):
    """يرسل السؤال إلى Gemini ويعيد نص الرد. يرفع QuotaError أو AIError."""
    key = api_key()
    if not key:
        raise AIError("not_configured")

    payload = {
        "systemInstruction": {"parts": [{"text": SYSTEM_PROMPT}]},
        "contents": [{"role": "user", "parts": [{"text": question}]}],
        "generationConfig": {
            "maxOutputTokens": max_tokens,
            "temperature": 0.4,
            "topP": 0.9,
        },
    }
    body = json.dumps(payload).encode("utf-8")
    last_error = "unknown"

    for model in MODELS:
        request = urllib.request.Request(
            ENDPOINT % (model, key),
            data=body,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
                data = json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as error:
            detail = ""
            try:
                detail = error.read().decode("utf-8")[:400]
            except Exception:
                pass
            if error.code == 429 or "RESOURCE_EXHAUSTED" in detail:
                raise QuotaError("quota")
            last_error = "http_%s" % error.code
            continue
        except (urllib.error.URLError, TimeoutError, OSError) as error:
            last_error = "network"
            continue
        except ValueError:
            last_error = "bad_json"
            continue

        try:
            parts = data["candidates"][0]["content"]["parts"]
            text = "".join(part.get("text", "") for part in parts).strip()
        except (KeyError, IndexError, TypeError):
            last_error = "empty"
            continue
        if text:
            return text
        last_error = "empty"

    raise AIError(last_error)
