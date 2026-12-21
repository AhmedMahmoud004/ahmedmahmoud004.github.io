# -*- coding: utf-8 -*-
"""تشكيل وتدقيق النصوص: استخراج نص من ملفات، ثم تدقيق بمزوّدي المساعد المجانيين."""

import csv
import io
import re
import zipfile
from html import escape

import ai_chat

MAX_CHARS = 6000
ALLOWED = {"txt", "csv", "docx", "xlsx"}

AR_SYSTEM = (
    "أنت مدقق لغوي عربي محترف ومحرر نصوص، تعتمد على المراجع لا على التخمين.\n"
    "1) صحّح النص حسب الأوضاع المطلوبة فقط، ولا تغيّر المعنى.\n"
    "2) لكل خطأ اذكر: المقطع الخاطئ، نوعه (إملائي/نحوي/صرفي/دلالي/أسلوبي/تشكيل)، "
    "القاعدة، والتصحيح المقترح، ثم سطرًا أخيرًا: المرجع: (اسم الكتاب أو القرار + الرابط) "
    "أو «لا مرجع متاح» إن لم يكن في السياق المسترجع مرجع صريح.\n"
    "3) ممنوع نسبة قاعدة أو رأي إلى مجمع أو عالم أو معجم غير موجود نصًّا في السياق المسترجع. "
    "ولو لم تجد مرجعًا فاكتب «لا مرجع متاح» ولا تخمّن.\n"
    "4) عند الخلاف بين المدارس أو المجامع اذكر الرأي الأرجح وسببه بإيجاز، مع مرجعه.\n"
    "5) في التشكيل: شكّل الحروف مع ضبط أواخر الكلمات، ولا تزد عن المطلوب.\n"
    "6) النص عربي دائمًا هنا؛ لا ترفض التدقيق ولا تطلب ترجمة.\n"
    "7) أرجع النتيجة بصيغة ثابتة:\n"
    "=== النص ===\n(النص بعد التصحيح)\n=== الأخطاء ===\n"
    "1. المقطع: ... | النوع: ... | القاعدة: ... | التصحيح: ... | المرجع: ... | الثقة: مرجع صريح/استنتاج\n"
    "وإذا لم يوجد خطأ اكتب في قسم الأخطاء: لا يوجد.\n"
)

GENERIC_SYSTEM = (
    "You are a professional proofreader. Correct the text in its own language, and never refuse "
    "or ask for a translation.\n"
    "1) Fix only what the requested modes cover; never change the meaning.\n"
    "2) For every issue report: the fragment, the type (spelling/grammar/morphology/meaning/style), "
    "the rule, the correction, then a final field: Reference: (source name + URL) or \"no reference available\".\n"
    "3) Never attribute a rule to a dictionary, academy or author that is not quoted in the retrieved "
    "context. If no reference is present, write \"no reference available\" instead of guessing.\n"
    "4) Do not add Arabic diacritics (tashkeel) unless the text itself is Arabic.\n"
    "5) Return exactly this format:\n"
    "=== TEXT ===\n(corrected text)\n=== ISSUES ===\n"
    "1. Fragment: ... | Type: ... | Rule: ... | Correction: ... | Reference: ... | Confidence: explicit reference/inference\n"
    "If there is no issue, write \"none\" under ISSUES.\n"
)

SYSTEM = AR_SYSTEM


ARABIC_MODES = ("tashkeel_full", "tashkeel_partial")

_LATIN_HINTS = {
    "en": (" the ", " and ", " of ", " to ", " is ", " was ", " you ", " that "),
    "fr": (" les ", " des ", " est ", " et ", " une ", " dans ", " pour ", " que "),
    "es": (" los ", " las ", " una ", " para ", " que ", " con ", " muy ", " del "),
    "de": (" der ", " die ", " das ", " und ", " nicht ", " ist ", " mit ", " ein "),
    "tr": (" ve ", " bir ", " bu ", " için ", " ile ", " çok ", " olarak ", " değil "),
    "it": (" che ", " per ", " una ", " gli ", " sono ", " non ", " con ", " della "),
    "pt": (" que ", " para ", " uma ", " com ", " não ", " dos ", " das ", " muito "),
}


def detect_language(text):
    """يعيد رمز اللغة التقريبي: ar أو لغة لاتينية معروفة أو en افتراضيًا."""
    sample = text[:4000]
    letters = [ch for ch in sample if ch.isalpha()]
    if not letters:
        return "en"
    arabic = sum(1 for ch in letters if "\u0600" <= ch <= "\u06ff")
    if arabic / float(len(letters)) >= 0.3:
        return "ar"
    lowered = " " + " ".join(sample.lower().split()) + " "
    best, score = "en", 0
    for code, words in _LATIN_HINTS.items():
        hits = sum(lowered.count(w) for w in words)
        if hits > score:
            best, score = code, hits
    return best


def _languagetool(text, lang, timeout=8):
    """يستخدم واجهة LanguageTool العامة المجانية. يعيد قائمة أخطاء أو [] عند التعذر."""
    import json
    import urllib.parse
    import urllib.request

    data = urllib.parse.urlencode({
        "text": text[:20000],
        "language": "auto" if not lang else lang,
        "enabledOnly": "false",
    }).encode("utf-8")
    request = urllib.request.Request(
        "https://api.languagetool.org/v2/check",
        data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded", "User-Agent": "EgyptianBlindTech/1.0"},
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        payload = json.loads(response.read().decode("utf-8", "replace"))
    issues = []
    for match in payload.get("matches", [])[:40]:
        context = match.get("context", {})
        start = context.get("offset", 0) + match.get("offset", 0)
        length = match.get("length", 0)
        fragment = text[start:start + length]
        replacements = [r.get("value", "") for r in match.get("replacements", [])[:3] if r.get("value")]
        rule = match.get("rule", {})
        issues.append({
            "fragment": fragment,
            "type": (rule.get("category", {}) or {}).get("name", ""),
            "rule": rule.get("description", "") or rule.get("id", ""),
            "suggestion": replacements[0] if replacements else "",
            "reference": "LanguageTool — %s (%s)" % (rule.get("id", ""), "https://community.languagetool.org/rule/show?id=" + str(rule.get("id", ""))),
            "offset": start,
            "length": length,
            "all": replacements,
        })
    return issues


def apply_languagetool(text, issues):
    """يطبّق أول اقتراح لكل خطأ من النهاية للبداية، ويحفظ النص كما هو عند الغياب."""
    out = text
    for issue in sorted(issues, key=lambda item: item["offset"], reverse=True):
        if issue["suggestion"]:
            out = out[:issue["offset"]] + issue["suggestion"] + out[issue["offset"] + issue["length"]:]
    return out


def clean_answer(raw):
    """يزيل بقايا ترميز HTML التي قد يخرج بها النموذج."""
    for bad in ("&amp;quot;", "&quot;", "& quot ;", "&#34;"):
        raw = raw.replace(bad, '"')
    for bad in ("&amp;amp;", "&amp;"):
        raw = raw.replace(bad, "&")
    return raw


def reference_block(refs):
    """يبني سياق المراجع المسترجعة لتمريره للنموذج."""
    if not refs:
        return "لا مراجع مسترجعة لهذا النص؛ استخدم «لا مرجع متاح» عند الحاجة إلى سند."
    lines = ["مراجع مسترجعة من الفهرس (استخدمها فقط كسند، ولا تنسب إليها ما ليس فيها):"]
    for index, ref in enumerate(refs, 1):
        lines.append("[%d] %s — %s\n%s" % (index, ref.get("source", ""), ref.get("url", ""), ref.get("text", "")[:700]))
    return "\n".join(lines)

MODES = {
    "tashkeel_full": "تشكيل كامل للنص",
    "tashkeel_partial": "ضبط جزئي (الكلمات الملتبسة فقط)",
    "spelling": "تصحيح إملائي",
    "grammar": "تصحيح نحوي وصرفي",
    "meaning": "تصحيح دلالي (المعنى والاستخدام)",
    "style": "تحرير أسلوبي",
}


def extract_text(filename, data):
    """يستخرج نصًا من txt/csv/docx/xlsx. يرفع ValueError لو الصيغة غير مدعومة."""
    ext = (filename.rsplit(".", 1)[-1] or "").lower()
    if ext not in ALLOWED:
        raise ValueError("unsupported")
    if ext in ("txt", "csv"):
        for encoding in ("utf-8-sig", "utf-8", "cp1256", "latin-1"):
            try:
                text = data.decode(encoding)
                break
            except UnicodeDecodeError:
                continue
        else:
            raise ValueError("encoding")
        if ext == "csv":
            rows = list(csv.reader(io.StringIO(text)))
            text = "\n".join(" | ".join(cell for cell in row if cell.strip()) for row in rows)
        return text
    try:
        archive = zipfile.ZipFile(io.BytesIO(data))
    except Exception:  # noqa: BLE001
        raise ValueError("corrupt")
    if ext == "docx":
        xml = archive.read("word/document.xml").decode("utf-8", "replace")
        xml = re.sub(r"</w:p>", "\n", xml)
        text = re.sub(r"<[^>]+>", "", xml)
        return re.sub(r"\n{3,}", "\n\n", text).strip()
    shared = []
    if "xl/sharedStrings.xml" in archive.namelist():
        shared_xml = archive.read("xl/sharedStrings.xml").decode("utf-8", "replace")
        for item in re.findall(r"<si>(.*?)</si>", shared_xml, re.S):
            shared.append(re.sub(r"<[^>]+>", "", item))
    lines = []
    for name in archive.namelist():
        if name.startswith("xl/worksheets/sheet") and name.endswith(".xml"):
            sheet = archive.read(name).decode("utf-8", "replace")
            for row in re.findall(r"<row[^>]*>(.*?)</row>", sheet, re.S):
                cells = []
                for cell in re.findall(r"<c[^>]*?(?:t=\"(\w+)\")?[^>]*>(.*?)</c>", row, re.S):
                    kind, body = cell
                    value = re.sub(r"<[^>]+>", "", body)
                    if kind == "s" and value.isdigit() and int(value) < len(shared):
                        value = shared[int(value)]
                    if value.strip():
                        cells.append(value.strip())
                if cells:
                    lines.append(" | ".join(cells))
    return "\n".join(lines)


def build_prompt(text, modes, lang, refs):
    labels = [MODES[m] for m in modes if m in MODES]
    if not labels:
        labels = [MODES["spelling"]]
    if lang == "ar":
        modes_line = "أوضاع العمل المطلوبة: %s." % "، ".join(labels)
        head = "النص المطلوب تدقيقه (عربي، عدد الأحرف: %d):" % len(text)
    else:
        english = {"tashkeel_full": "full diacritics", "tashkeel_partial": "partial diacritics",
                   "spelling": "spelling", "grammar": "grammar and morphology",
                   "meaning": "meaning and usage", "style": "style editing"}
        modes_line = "Requested modes: %s." % ", ".join(english.get(m, m) for m in modes if m in MODES)
        head = "Text to proofread (language: %s, %d characters):" % (lang, len(text))
    return "%s\n%s\n\n%s\n\n%s" % (modes_line, reference_block(refs), head, text)


def split_chunks(text, size=MAX_CHARS):
    text = text.strip()
    if len(text) <= size:
        return [text]
    parts, current = [], ""
    for paragraph in text.split("\n"):
        if len(current) + len(paragraph) + 1 > size:
            if current:
                parts.append(current)
            current = paragraph
        else:
            current += ("\n" if current else "") + paragraph
    if current:
        parts.append(current)
    return parts


def _parse_ai(raw, lang):
    """يفصل النص المصحح عن قائمة الأخطاء من رد النموذج."""
    raw = clean_answer(raw)
    text_mark = "=== النص ===" if "=== النص ===" in raw else "=== TEXT ==="
    err_mark = "=== الأخطاء ===" if "=== الأخطاء ===" in raw else "=== ISSUES ==="
    body = raw.split(text_mark, 1)[1] if text_mark in raw else raw
    if err_mark in body:
        text_part, err_part = body.split(err_mark, 1)
    else:
        text_part, err_part = body, ""
    errors = []
    for line in err_part.strip().splitlines():
        line = line.strip()
        if line and line not in ("لا يوجد", "لا يوجد.", "none", "None", "لا يوجد خطأ."):
            errors.append(line)
    return text_part.strip(), errors


def run(text, modes, lang=None, retrieve=None, cite=None):
    """يعيد dict: corrected, errors, provider, chunks, lang, refs_used, lt_issues."""
    lang = lang or detect_language(text)
    ai_modes = [m for m in modes if m in MODES]
    chunks = split_chunks(text)
    corrected, errors = [], []
    providers, refs_used, lt_total = [], 0, 0
    refs_all, seen_refs = [], set()
    citations = []
    if cite:
        try:
            citations = cite(text, lang) or []
        except Exception:  # noqa: BLE001
            citations = []

    if lang != "ar":
        try:
            lt_issues = _languagetool(text, lang)
            if lt_issues:
                lt_total = len(lt_issues)
                providers.append("LanguageTool")
                for issue in lt_issues:
                    errors.append(
                        "%s: %s | %s | %s | %s | %s" % (
                            issue["fragment"] or "-", issue["type"] or "-", issue["rule"] or "-",
                            issue["suggestion"] or "-", issue["reference"], "مرجع صريح"))
        except Exception:  # noqa: BLE001
            pass

    lt_lines = []
    for issue in errors:
        lt_lines.append(issue)
    system = AR_SYSTEM if lang == "ar" else GENERIC_SYSTEM
    for chunk in chunks:
        refs = []
        if retrieve:
            try:
                refs = retrieve(chunk, lang) or []
            except Exception:  # noqa: BLE001
                refs = []
        for ref in refs:
            key = (ref.get("source", ""), ref.get("ref", ""))
            if key not in seen_refs:
                seen_refs.add(key)
                refs_all.append(ref)
        refs_used += len(refs)
        prompt = build_prompt(chunk, ai_modes, lang, refs)
        if lt_total:
            prompt = ("قواعد رصدها LanguageTool في هذا النص (طبّقها وأشر إلى رقم القاعدة):\n%s\n\n" % "\n".join(lt_lines[:20])) + prompt
        answer = ai_chat.ask(prompt, max_tokens=1600, system=system)
        providers.append(answer.get("provider", ""))
        text_part, err_lines = _parse_ai(answer.get("text", ""), lang)
        if text_part and not (lt_total and corrected):
            corrected.append(text_part)
        errors.extend(err_lines)

    return {
        "corrected": "\n\n".join(part for part in corrected if part).strip(),
        "errors": errors,
        "provider": " + ".join(dict.fromkeys(p for p in providers if p)),
        "chunks": len(chunks),
        "lang": lang,
        "refs_used": refs_used,
        "lt_issues": lt_total,
        "refs": refs_all,
        "citations": citations,
    }


def page_body(ui, lang, form=None, result=None, error=""):
    form = form or {}
    text = form.get("text", "")
    selected = form.get("modes") or ["tashkeel_full", "spelling", "grammar"]
    parts = [
        "<h1>%s</h1>" % escape(ui.get("pr_h1", "")),
        '<p class="lead">%s</p>' % escape(ui.get("pr_lead", "")),
        '<form class="site-form" method="post" action="/%s/proofread#pr-result" enctype="multipart/form-data">' % escape(lang),
    ]
    if error:
        parts.append('<p class="form-error" role="alert">%s</p>' % escape(error))
    parts += [
        "  <p>",
        '  <fieldset><legend>%s</legend>' % escape(ui.get("pr_input_legend", ui.get("pr_text_label", ""))),
        '    <label for="pr-text">%s</label>' % escape(ui.get("pr_text_label", "")),
        '    <textarea id="pr-text" name="text" rows="8" maxlength="%d" aria-describedby="pr-help">%s</textarea>'
        % (MAX_CHARS, escape(text)),
        "  </p>",
        "  <p>",
        '    <label for="pr-file">%s</label>' % escape(ui.get("pr_file_label", "")),
        '    <input id="pr-file" name="file" type="file" accept=".txt,.csv,.docx,.xlsx" aria-describedby="pr-help">',
        "  </fieldset>",
        "  </p>",
        '  <fieldset class="pr-modes">',
        '    <legend>%s</legend>' % escape(ui.get("pr_modes_label", "")),
    ]
    for key, _label in MODES.items():
        checked = " checked" if key in selected else ""
        parts.append(
            '    <label for="pr-mode-%s"><input id="pr-mode-%s" type="checkbox" name="modes" value="%s"%s> %s</label>'
            % (key, key, key, checked, escape(ui.get("pr_mode_" + key, "")))
        )
    parts += [
        "  </fieldset>",
        '  <fieldset><legend>%s</legend>' % escape(ui.get("pr_lib_legend", "")),
        '    <p class="hint">%s</p>' % escape(ui.get("pr_lib_hint", "")),
        '    <ul class="link-list" id="pr-lib">',
        '      <li><a id="pr-lib-shamela" href="https://shamela.ws/" rel="noopener">%s</a></li>' % escape(ui.get("pr_lib_shamela", "")),
        '      <li><a id="pr-lib-waqfeya" href="https://waqfeya.net/" rel="noopener">%s</a></li>' % escape(ui.get("pr_lib_waqfeya", "")),
        '      <li><a id="pr-lib-archive" href="https://archive.org/" rel="noopener">%s</a></li>' % escape(ui.get("pr_lib_archive", "")),
        '      <li><a id="pr-lib-gbooks" href="https://books.google.com/" rel="noopener">%s</a></li>' % escape(ui.get("pr_lib_gbooks", "")),
        "    </ul>",
        '    <script>(function(){var box=document.getElementById("pr-text");if(!box)return;'
        'var map={ "pr-lib-shamela":"https://www.google.com/search?q=site%3Ashamela.ws+",'
        '"pr-lib-waqfeya":"https://www.google.com/search?q=site%3Awaqfeya.net+",'
        '"pr-lib-archive":"https://archive.org/search?query=",'
        '"pr-lib-gbooks":"https://www.google.com/search?tbm=bks&q="};'
        'function sync(){var q=(box.value||"").trim().split(/\s+/).slice(0,6).join(" ");'
        'for(var id in map){var a=document.getElementById(id);if(a){a.href=q?map[id]+encodeURIComponent(q):map[id];'
        'a.setAttribute("aria-label",(a.textContent||"")+(q?(" : "+q):""));}}}'
        'box.addEventListener("input",sync);sync();})();</script>',
        '  <fieldset><legend>%s</legend>' % escape(ui.get("pr_fmt_legend", "")),
        '    <input id="pr-fmt-fix" type="checkbox" name="fmt_fix" value="1"><label for="pr-fmt-fix">%s</label>' % escape(ui.get("pr_fmt_fix", "")),
        '    <input id="pr-fmt-academic" type="checkbox" name="fmt_academic" value="1"><label for="pr-fmt-academic">%s</label>' % escape(ui.get("pr_fmt_academic", "")),
        '    <label for="pr-template">%s</label>' % escape(ui.get("pr_template", "")),
        '    <select id="pr-template" name="template"><option value="uni_ar">%s</option>'
        '<option value="apa">APA</option><option value="mla">MLA</option><option value="chicago">Chicago</option></select>'
        % escape(ui.get("pr_template_uni", "")),
        '    <p class="hint">%s</p>' % escape(ui.get("pr_fmt_hint", "")),
        "  </fieldset>",
        '  <p id="pr-help" class="hint">%s</p>' % escape(ui.get("pr_help", "")),
        '  <p><button type="submit">%s</button></p>' % escape(ui.get("pr_go", "")),
        "</form>",
        '<div id="pr-result" role="region" aria-live="polite" tabindex="-1">',
    ]
    if result and result.get("fmt"):
        fmt = result["fmt"]
        parts.append("<h2>%s</h2>" % escape(ui.get("pr_fmt_report", "")))
        parts.append(__import__("docfmt").report_html(fmt["items"], ui))
        parts.append('<p><a class="button" href="/%s/proofread/download/%s.%s" rel="noopener">%s</a></p>'
                     % (escape(lang), escape(fmt["token"]), escape(fmt["name"].rsplit(".", 1)[-1]),
                        escape(ui.get("pr_fmt_download", ""))))
    if result and result.get("corrected"):
        parts.append("<h2>%s</h2>" % escape(ui.get("pr_corrected", "")))
        parts.append('<p class="translation-output" dir="auto">%s</p>' % escape(result["corrected"]))
        parts.append("<h2>%s</h2>" % escape(ui.get("pr_errors", "")))
        if result["errors"]:
            parts.append('<ul class="link-list">')
            for item in result["errors"]:
                parts.append("  <li>%s</li>" % escape(item))
            parts.append("</ul>")
        else:
            parts.append('<p class="notice">%s</p>' % escape(ui.get("pr_no_errors", "")))
        if result.get("citations"):
            parts.append('<h2>%s</h2>' % escape(ui.get("pr_citations", "استشهادات من القرآن والحديث")))
            parts.append('<p class="notice">%s</p>' % escape(ui.get("pr_cite_warn", "")))
            parts.append('<ul class="ref-list">')
            for cite_item in result["citations"]:
                parts.append('<li><bdi>%s</bdi> — %s — <a href="%s" rel="noopener">%s</a><br><span dir="auto">%s</span></li>'
                             % (escape(cite_item.get("source", "")), escape(cite_item.get("ref", "")),
                                escape(cite_item.get("url", "")), escape(ui.get("pr_open_source", "المصدر")),
                                escape(cite_item.get("text", "")[:240])))
            parts.append("</ul>")
        if result.get("refs"):
            parts.append('<h2>%s</h2>' % escape(ui.get("pr_refs", "المراجع المسترجعة")))
            parts.append('<ul class="ref-list">')
            for ref in result["refs"]:
                parts.append('<li><bdi>%s</bdi> — %s — <a href="%s" rel="noopener">%s</a><br><span dir="auto">%s</span></li>'
                             % (escape(ref.get("source", "")), escape(ref.get("ref", "")),
                                escape(ref.get("url", "")), escape(ui.get("pr_open_source", "المصدر")),
                                escape(ref.get("text", "")[:240])))
            parts.append("</ul>")
    if result and result.get("token"):
        parts.append('<ul class="tool-actions" role="group" aria-label="%s">' % escape(ui.get("group_download", "")))
        parts.append(
            '  <li><a href="/%s/proofread/download/%s.txt">%s</a></li>'
            % (escape(lang), escape(result["token"]), escape(ui.get("pr_dl_txt", "")))
        )
        parts.append(
            '  <li><a href="/%s/proofread/download/%s.doc">%s</a></li>'
            % (escape(lang), escape(result["token"]), escape(ui.get("pr_dl_doc", "")))
        )
        parts.append(
            '  <li><a href="https://translate.google.com/?sl=auto&tl=en&op=translate&text=%s" rel="noopener" target="_blank">%s</a></li>'
            % (escape(__import__("urllib.parse", fromlist=["quote"]).quote(result["corrected"][:1500])), escape(ui.get("pr_translate", "")))
        )
        parts.append("</ul>")
        if result.get("provider"):
            parts.append('<p class="hint">%s: %s</p>' % (escape(ui.get("pr_provider", "")), escape(result["provider"])))
    parts.append("</div>")
    return "\n".join(parts)
