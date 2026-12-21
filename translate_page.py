# -*- coding: utf-8 -*-
"""صفحة «ترجمة»: نموذج ترجمة نص + ترجمة صفحة كاملة عبر رابط جوجل ترجمة."""

from html import escape

import translate_engine


def _lang_options(selected):
    out = []
    for code, label in translate_engine.language_options():
        mark = " selected" if code == selected else ""
        out.append('<option value="%s"%s>%s</option>' % (escape(code), mark, escape(label)))
    return "".join(out)


def page_body(ui, form=None, result=None, error="", google_link="", page_link="", provider="", target=None):
    form = form or {}
    text = form.get("text", "")
    source = form.get("source", "auto")
    target = target or form.get("target") or "en"
    url_value = form.get("url", "")

    source_options = '<option value="auto"%s>%s</option>' % (
        " selected" if source == "auto" else "",
        escape(ui.get("tr_auto", "Detect")),
    ) + _lang_options(source if source != "auto" else "")

    parts = [
        "<h1>%s</h1>" % escape(ui.get("tr_h1", "")),
        '<p class="lead">%s</p>' % escape(ui.get("tr_lead", "")),
        '<form class="site-form" method="post" action="%s/translate#result">' % escape(form.get("_action_base", "") + "/" + form.get("lang", "ar")),
    ]
    if error:
        parts.append('<p class="form-error" role="alert">%s</p>' % escape(error))
    parts += [
        '  <fieldset><legend>%s</legend>' % escape(ui.get("tr_text_label", "")),
        "  <p>",
        '    <label for="tr-text">%s</label>' % escape(ui.get("tr_text_label", "")),
        '    <textarea id="tr-text" name="text" rows="5" maxlength="5000" aria-describedby="tr-help">%s</textarea>'
        % escape(text),
        "  </p>",
        "  </fieldset>",
        '  <fieldset><legend>%s</legend>' % escape(ui.get("tr_languages", ui.get("tr_from", ""))),
        "  <p>",
        '    <label for="tr-from">%s</label>' % escape(ui.get("tr_from", "")),
        '    <select id="tr-from" name="source">%s</select>' % source_options,
        "  </p>",
        "  <p>",
        '    <label for="tr-to">%s</label>' % escape(ui.get("tr_to", "")),
        '    <select id="tr-to" name="target">%s</select>' % _lang_options(target),
        "  </p>",
        "  </fieldset>",
        '  <p id="tr-help" class="hint">%s</p>' % escape(ui.get("tr_note", "")),
        '  <p><button type="submit" name="action" value="text">%s</button></p>' % escape(ui.get("tr_go", "")),
        "</form>",
        '<h2>%s</h2>' % escape(ui.get("tr_page_heading", ui.get("tr_h1", ""))),
        '<form class="site-form" method="post" action="%s/translate#result">' % escape(form.get("_action_base", "") + "/" + form.get("lang", "ar")),
        "  <p>",
        '    <label for="tr-url">%s</label>' % escape(ui.get("tr_page_label", "")),
        '    <input id="tr-url" name="url" type="url" inputmode="url" placeholder="https://" value="%s">'
        % escape(url_value),
        "  </p>",
        '  <fieldset><legend>%s</legend>' % escape(ui.get("tr_to", "")),
        "  <p>",
        '    <label for="tr-url-to">%s</label>' % escape(ui.get("tr_to", "")),
        '    <select id="tr-url-to" name="target">%s</select>' % _lang_options(target),
        "  </p>",
        "  </fieldset>",
        '  <p><button type="submit" name="action" value="page">%s</button></p>' % escape(ui.get("tr_page_go", "")),
        "</form>",
    ]

    if page_link:
        parts.append(
            '<p><a href="%s" rel="noopener" target="_blank">%s</a></p>'
            % (escape(page_link), escape(ui.get("tr_page_go", "")))
        )

    parts.append('<div id="result" tabindex="-1">')
    if result:
        parts.append('<h2>%s</h2>' % escape(ui.get("tr_result", "")))
        parts.append('<p class="translation-output" lang="%s" dir="auto">%s</p>' % (escape(form.get("target", "")), escape(result)))
        if provider:
            parts.append('<p class="hint">%s</p>' % escape(ui.get("tr_provider_note", "")))
    if google_link:
        parts.append(
            '<p><a href="%s" rel="noopener" target="_blank">%s</a></p>'
            % (escape(google_link), escape(ui.get("tr_fallback", "")))
        )
    parts.append("</div>")
    return "\n".join(parts)


def page_override(ui, lang, **kwargs):
    title = "%s — %s" % (ui.get("tr_h1", ""), ui.get("site_name", ""))
    return {
        "title": title,
        "description": ui.get("tr_lead", ""),
        "body": page_body(ui, form=dict(kwargs.get("form") or {}, lang=lang), **{k: v for k, v in kwargs.items() if k != "form"}),
    }
