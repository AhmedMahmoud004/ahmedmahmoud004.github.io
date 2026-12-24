# -*- coding: utf-8 -*-
"""عميل المساعد الذكي متعدد المزوّدين المجانيين، مع تحويل تلقائي عند الفشل.

المزوّدون (كلهم طبقات مجانية، بلا بطاقة):
  1. Google Gemini    — generativelanguage.googleapis.com
  2. Groq             — api.groq.com (OpenAI-compatible)
  3. OpenRouter       — openrouter.ai (نماذج :free فقط)
  4. Hugging Face     — router.huggingface.co (OpenAI-compatible)

المفاتيح تبقى على السيرفر: متغيرات بيئة أو ملفات في instance/ — ولا تظهر
في أي صفحة أو جافاسكربت. عند فشل مزوّد أو نفاد حصته ينتقل التالي تلقائيًا.
"""
import json
import os
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
INSTANCE_DIR = os.path.join(HERE, "instance")
TIMEOUT = 25

SYSTEM_PROMPT = (
    "أنت مساعد ذكي عام ومفيد. أجب عن أي سؤال في أي موضوع: الدين، اللغة، الدراسة، "
    "البرمجة، السياسة، الصحة، الفن، الرياضة، والحياة اليومية. "
    "أجب بإيجاز ووضوح، وبنفس لغة سؤال المستخدم. "
    "اذكر المصادر أو أرقامها عند الحاجة، ولا تخترع أرقامًا أو إحصاءات أو أسماء مؤسسات، "
    "وإن لم تكن متأكدًا قل ذلك بصراحة. "
    "لا تطلب من المستخدم أي بيانات شخصية أو سرية."
)

# كل مزوّد: اسم، متغير البيئة، ملف المفتاح، النماذج المجانية بالترتيب، ونوع الواجهة
PROVIDERS = [
    {
        "name": "Gemini",
        "env": "EBT_GEMINI_KEY",
        "file": "ai_key.txt",
        "models": [
            "gemini-3.1-flash-lite",
            "gemini-3.5-flash-lite",
            "gemini-flash-lite-latest",
            "gemini-3.5-flash",
        ],
        "api": "gemini",
        "url": "https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent?key=%s",
    },
    {
        "name": "Groq",
        "env": "EBT_GROQ_KEY",
        "file": "groq_key.txt",
        "models": ["llama-3.1-8b-instant", "llama-3.3-70b-versatile"],
        "api": "openai",
        "url": "https://api.groq.com/openai/v1/chat/completions",
    },
    {
        "name": "OpenRouter",
        "env": "EBT_OPENROUTER_KEY",
        "file": "openrouter_key.txt",
        "models": [
            "nvidia/nemotron-3.5-super-vl:free",
            "openrouter/free",
            "liquid/lfm-3-1.7b:free",
        ],
        "api": "openai",
        "url": "https://openrouter.ai/api/v1/chat/completions",
    },
    {
        "name": "Hugging Face",
        "env": "EBT_HF_KEY",
        "file": "hf_key.txt",
        "models": ["meta-llama/Llama-3.2-3B-Instruct"],
        "api": "openai",
        "url": "https://router.huggingface.co/v1/chat/completions",
    },
]


class QuotaError(Exception):
    """انتهت حصة المزوّد."""


class AIError(Exception):
    """فشل المزوّد لسبب آخر."""


def _key(provider):
    key = (os.environ.get(provider["env"]) or "").strip()
    if key:
        return key
    try:
        with open(os.path.join(INSTANCE_DIR, provider["file"]), encoding="utf-8") as fh:
            return fh.read().strip()
    except OSError:
        return ""


def available():
    """قائمة المزوّدين المُهيّأين (لهم مفاتيح) ونماذجهم — تُستخدم في قائمة الاختيار."""
    out = []
    for provider in PROVIDERS:
        if _key(provider):
            out.append({"provider": provider["name"], "models": list(provider["models"])})
    return out


def configured():
    return bool(available())


def _call_gemini(provider, key, model, question, max_tokens, system=None):
    payload = {
        "systemInstruction": {"parts": [{"text": system or SYSTEM_PROMPT}]},
        "contents": [{"role": "user", "parts": [{"text": question}]}],
        "generationConfig": {"maxOutputTokens": max_tokens, "temperature": 0.4, "topP": 0.9},
    }
    request = urllib.request.Request(
        provider["url"] % (model, key),
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
        data = json.loads(response.read().decode("utf-8"))
    candidates = data.get("candidates") or []
    if not candidates:
        raise ValueError("no candidates (blocked or empty response)")
    parts = (candidates[0].get("content") or {}).get("parts") or []
    text = "".join(part.get("text", "") for part in parts if isinstance(part, dict)).strip()
    if not text:
        raise ValueError("empty candidate text")
    return text


def _call_openai(provider, key, model, question, max_tokens, system=None):
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system or SYSTEM_PROMPT},
            {"role": "user", "content": question},
        ],
        "max_tokens": max_tokens,
        "temperature": 0.4,
    }
    headers = {"Content-Type": "application/json", "Authorization": "Bearer %s" % key}
    if provider["name"] == "OpenRouter":
        headers["HTTP-Referer"] = "https://ahmedmahmoud2005.pythonanywhere.com"
        headers["X-Title"] = "Egyptian Blind Technology"
    request = urllib.request.Request(
        provider["url"], data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST"
    )
    with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
        data = json.loads(response.read().decode("utf-8"))
    choice = (data.get("choices") or [{}])[0]
    message = choice.get("message") or {}
    text = (message.get("content") or "").strip()
    if not text:
        text = (message.get("reasoning") or message.get("reasoning_content") or "").strip()
    if not text:
        text = (choice.get("text") or "").strip()
    return text


def ask(question, preferred_model=None, max_tokens=400, system=None):
    """يجرّب المزوّدين بالترتيب. يعيد dict: text, provider, model, fallback.

    يرفع QuotaError إذا نفدت حصص كل المزوّدين، وAIError إذا فشل الجميع لسبب آخر.
    """
    tried = []
    saw_quota = False

    for provider in PROVIDERS:
        key = _key(provider)
        if not key:
            continue
        models = list(provider["models"])
        if preferred_model and preferred_model in models:
            models.remove(preferred_model)
            models.insert(0, preferred_model)
        for model in models:
            try:
                if provider["api"] == "gemini":
                    text = _call_gemini(provider, key, model, question, max_tokens, system)
                else:
                    text = _call_openai(provider, key, model, question, max_tokens, system)
            except urllib.error.HTTPError as error:
                tried.append("%s/%s:http_%s" % (provider["name"], model, error.code))
                if error.code == 402:
                    saw_quota = True
                    break  # يحتاج دفعًا: جرّب المزوّد التالي
                if error.code == 429:
                    saw_quota = True
                    continue  # حدود المعدل تختلف بين النماذج: جرّب النموذج التالي
                continue
            except (urllib.error.URLError, TimeoutError, OSError, ValueError, KeyError, IndexError, TypeError):
                tried.append("%s/%s:error" % (provider["name"], model))
                continue
            if text:
                return {
                    "text": text,
                    "provider": provider["name"],
                    "model": model,
                    "fallback": provider is not PROVIDERS[0],
                }
            tried.append("%s/%s:empty" % (provider["name"], model))

    if saw_quota and not tried:
        raise QuotaError("quota")
    if saw_quota:
        raise QuotaError(",".join(tried[-3:]))
    raise AIError(",".join(tried[-3:]) or "not_configured")


def model_options():
    """قائمة النماذج المتاحة فعليًا (المزوّد + معرّف النموذج) لقائمة الاختيار."""
    out = []
    for provider in PROVIDERS:
        if not _key(provider):
            continue
        for model in provider["models"]:
            out.append({"provider": provider["name"], "model": model})
    return out


def ask_audio(audio_bytes, mime_type, prompt, max_tokens=4000, system=None, timeout=120):
    """يحوّل صوتًا إلى نص عبر Gemini (الصوت مدعوم في generateContent كبيانات مضمّنة).

    يعيد dict: text, provider, model. يرفع QuotaError/AIError مثل ask().
    """
    import base64

    encoded = base64.b64encode(audio_bytes).decode("ascii")
    last_error = None
    for provider in PROVIDERS:
        if provider.get("api") != "gemini":
            continue
        key = _key(provider)
        if not key:
            continue
        for model in provider["models"]:
            payload = {
                "systemInstruction": {"parts": [{"text": system or "أنت محوّل صوت إلى نص دقيق."}]},
                "contents": [{"role": "user", "parts": [
                    {"text": prompt},
                    {"inline_data": {"mime_type": mime_type, "data": encoded}},
                ]}],
                "generationConfig": {"maxOutputTokens": max_tokens, "temperature": 0.2},
            }
            request = urllib.request.Request(
                provider["url"] % (model, key),
                data=json.dumps(payload).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            try:
                with urllib.request.urlopen(request, timeout=timeout) as response:
                    data = json.loads(response.read().decode("utf-8"))
                parts = data["candidates"][0]["content"]["parts"]
                text = "".join(part.get("text", "") for part in parts).strip()
                if text:
                    return {"text": text, "provider": provider["name"], "model": model}
            except Exception as exc:  # noqa: BLE001
                last_error = exc
                message = str(exc)
                if "429" in message or "quota" in message.lower():
                    continue
                continue
    raise AIError("audio transcription failed: %s" % (str(last_error)[:160] if last_error else "no provider"))
