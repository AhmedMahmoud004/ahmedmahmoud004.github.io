# -*- coding: utf-8 -*-
"""تحويل الصوت إلى نص عبر Gemini، مع مخرجات Word/Excel/PowerPoint/TXT."""

import io
import re
from html import escape

import ai_chat
import docbuild

ALLOWED = {
    "mp3": "audio/mpeg", "m4a": "audio/mp4", "wav": "audio/wav", "ogg": "audio/ogg",
    "opus": "audio/ogg", "aac": "audio/aac", "flac": "audio/flac", "amr": "audio/amr",
    "wma": "audio/x-ms-wma", "webm": "audio/webm", "mp4": "audio/mp4", "3gp": "audio/3gpp",
}
MAX_BYTES = 12 * 1024 * 1024

SYSTEM = (
    "أنت محوّل صوت إلى نص دقيق. تكتب ما تسمعه فقط، بلا إضافة أو تخمين. "
    "لو لم تفهم مقطعًا اكتب [غير مسموع] بدلًا منه."
)

PROMPT = (
    "حوّل هذا التسجيل إلى نص مكتوب.\n"
    "الشروط: لغة النص كما تُنطق (عربي أو غيره)؛ فقرات منطقية؛ سطر توقيت تقريبي [mm:ss] قبل كل تغيّر موضوع "
    "إن أمكن؛ عنوان قصير للجلسة في أول سطر بصيغة «العنوان: …»؛ بلا تعليق أو شرح من عندك."
)


def extension(filename):
    return (filename.rsplit(".", 1)[-1] or "").lower() if "." in (filename or "") else ""


def validate(filename, data):
    """يعيد (mime) أو يرفع ValueError برسالة رمزية."""
    ext = extension(filename)
    if ext not in ALLOWED:
        raise ValueError("unsupported")
    if not data:
        raise ValueError("empty")
    if len(data) > MAX_BYTES:
        raise ValueError("too_big")
    return ALLOWED[ext]


def transcribe(data, mime, lang="ar", tashkeel=False):
    """يعيد dict: text, title, paragraphs, provider, chars, tashkeel."""
    answer = ai_chat.ask_audio(data, mime, PROMPT, system=SYSTEM)
    text = (answer.get("text") or "").strip()
    text = re.sub(r"\n{3,}", "\n\n", text)
    title = ""
    match = re.match(r"^العنوان:\s*(.+)$", text.splitlines()[0]) if text else None
    if match:
        title = match.group(1).strip()
        text = "\n".join(text.splitlines()[1:]).strip()
    if tashkeel and lang == "ar" and text:
        try:
            import proofread
            result = proofread.run(text[:6000], ["tashkeel_full"])
            if result.get("corrected"):
                text = result["corrected"]
        except Exception:  # noqa: BLE001
            pass
    paragraphs = [block.strip() for block in re.split(r"\n\s*\n", text) if block.strip()]
    return {
        "text": text, "title": title or "تفريغ صوتي", "paragraphs": paragraphs,
        "provider": answer.get("provider", ""), "chars": len(text), "tashkeel": bool(tashkeel),
    }


def outputs(text, title):
    """يبني الملفات الأربعة ويعيد dict ext -> (bytes, mime, filename)."""
    files = {}
    txt, mime, name = docbuild.build_txt(text)
    files["txt"] = (txt, mime, name)
    for ext, builder in (("docx", docbuild.build_docx), ("xlsx", docbuild.build_xlsx), ("pptx", docbuild.build_pptx)):
        data, mime, name = builder(text, title)
        files[ext] = (data, mime, name)
    return files


def page_body(ui, lang, form=None, result=None, error=""):
    form = form or {}
    parts = [
        "<h1>%s</h1>" % escape(ui.get("au_h1", "")),
        '<p class="lead">%s</p>' % escape(ui.get("au_lead", "")),
        '<form class="site-form" method="post" action="/%s/audio#au-result" enctype="multipart/form-data">' % escape(lang),
        '  <fieldset><legend>%s</legend>' % escape(ui.get("au_file_legend", "")),
        '    <label for="au-file">%s</label>' % escape(ui.get("au_file_label", "")),
        '    <input id="au-file" name="file" type="file" accept="audio/*,.mp3,.m4a,.wav,.ogg,.opus,.aac,.flac,.amr,.wma,.webm,.3gp" aria-describedby="au-help">',
        '    <p id="au-help" class="hint">%s</p>' % escape(ui.get("au_help", "")),
        "  </fieldset>",
        '  <fieldset><legend>%s</legend>' % escape(ui.get("au_options", "")),
        '    <p><input id="au-tashkeel" type="checkbox" name="tashkeel" value="1"><label for="au-tashkeel">%s</label></p>' % escape(ui.get("au_tashkeel", "")),
        "  </fieldset>",
        '  <p><button type="submit">%s</button></p>' % escape(ui.get("au_go", "")),
        "</form>",
        '<p id="au-status" role="status" aria-live="polite" class="notice">%s</p>' % escape(error),
        '<div id="au-result" role="region" aria-live="polite" tabindex="-1">',
    ]
    if result:
        if result.get("title"):
            parts.append("<h2>%s</h2>" % escape(result["title"]))
        parts.append('<p class="hint">%s: %s — %s: %d</p>' % (
            escape(ui.get("au_provider", "")), escape(result.get("provider", "")),
            escape(ui.get("au_chars", "")), result.get("chars", 0)))
        for paragraph in result.get("paragraphs", []):
            parts.append('<p dir="auto">%s</p>' % escape(paragraph))
        if result.get("token"):
            parts.append('<ul class="tool-actions" role="group" aria-label="%s">' % escape(ui.get("au_downloads", "")))
            for ext, label in (("docx", ui.get("au_dl_docx", "")), ("xlsx", ui.get("au_dl_xlsx", "")),
                               ("pptx", ui.get("au_dl_pptx", "")), ("txt", ui.get("au_dl_txt", ""))):
                parts.append('  <li><a href="/%s/audio/download/%s.%s" rel="noopener">%s</a></li>'
                             % (escape(lang), escape(result["token"]), ext, escape(label)))
            parts.append("</ul>")
    parts.append("</div>")
    return "\n".join(parts)
