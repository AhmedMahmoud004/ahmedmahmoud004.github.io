# -*- coding: utf-8 -*-
"""تطبيق Flask لموقع Egyptian Blind Technology على PythonAnywhere.

الصفحات: الرئيسية، عن الموقع، المساعد الذكي، أدوات الذكاء الاصطناعي، تواصل،
بالإضافة إلى sitemap.xml و robots.txt. المحتوى من SQLite بإحدى عشرة لغة،
والمفتاح السري للمساعد يبقى على السيرفر فقط.
"""
import gzip
import io
import json
import hashlib
import mimetypes
import os
import re
import secrets
import sqlite3
import time
import urllib.parse
import zipfile

from datetime import timedelta

from flask import send_file, jsonify, Flask, Response, abort, redirect, request, session
from markupsafe import escape

import ai_chat
import proofread as proofread_mod
import refs
import docfmt
import appearance
import audio_text
import writing_page
import writing_studio
import studio_admin
import studio_store
import docbuild
import uploads
import gdrive
import resources as resources_mod
import search as search_mod
import translate_engine
import translate_page
import articles
import cms
import cms_admin
import db
import mailer
import renderer
import site_names

BASE_URL = "https://ahmedmahmoud2005.pythonanywhere.com"
ADMIN_EMAIL = "almhtrflltqnyt96@gmail.com"
ASSETS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
INSTANCE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "instance")
LIMITS_DB = os.path.join(INSTANCE_DIR, "limits.db")
WHATSAPP = "https://wa.me/201119085934"


def _asset_version(name):
    """بصمة قصيرة للملف حتى يُبطَل كاش المتصفح عند تغيّر التنسيق."""
    try:
        with open(os.path.join(ASSETS_DIR, name), "rb") as fh:
            return hashlib.md5(fh.read()).hexdigest()[:8]
    except OSError:
        return "1"


CSS = "/assets/style.css?v=%s" % _asset_version("style.css")
FAVICON = "/assets/favicon.svg"

mimetypes.add_type("image/webp", ".webp")

app = Flask(__name__, static_folder="assets", static_url_path="/assets")
# أصول ذات بصمة في الرابط (?v=hash): تخزين سنة كاملة في المتصفح.
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 31536000
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 31536000  # سنة: أسماء الأصول فيها بصمة
app.config["MAX_CONTENT_LENGTH"] = 13 * 1024 * 1024  # ١٣ ميجا: ملف صوتي ١٢ ميجا أو مستند Word/Excel
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=True,
    PERMANENT_SESSION_LIFETIME=timedelta(days=365),
)


DASHBOARD_BUTTON = (
    '<p class="admin-link-row"><a class="admin-link" href="/admin">'
    '<span aria-hidden="true">&#9881;</span> لوحة التحكم</a></p>'
)
SIGNIN_BUTTON = (
    '<p class="admin-link-row"><a class="admin-link" href="/admin/login" '
    'aria-label="دخول إلى لوحة التحكم">دخول</a></p>'
)


@app.after_request
def _admin_button(response):
    """زرار لوحة التحكم يتولد في الصفحة للجلسة المسجلة فقط، ولا وجود له لغيره."""
    if not session.get("admin"):
        return response
    if response.mimetype != "text/html" or response.direct_passthrough:
        return response
    try:
        body = response.get_data(as_text=True)
    except (RuntimeError, UnicodeDecodeError):
        return response
    if "admin-link-row" in body:
        body = body.replace(SIGNIN_BUTTON, DASHBOARD_BUTTON, 1)
        response.set_data(body)
    return response


@app.after_request
def _cache_headers(response):
    if response.mimetype in ("text/css", "image/svg+xml"):
        response.headers["Cache-Control"] = "public, max-age=31536000, immutable"
    response.headers["X-Content-Type-Options"] = "nosniff"
    return response


COMPRESSIBLE = (
    "text/html",
    "text/css",
    "text/plain",
    "application/xml",
    "text/xml",
    "image/svg+xml",
)


@app.after_request
def _gzip(response):
    if (
        response.status_code == 200
        and not response.direct_passthrough
        and response.mimetype in COMPRESSIBLE
        and "Content-Encoding" not in response.headers
        and "gzip" in request.headers.get("Accept-Encoding", "")
    ):
        data = response.get_data()
        if len(data) > 500:
            packed = gzip.compress(data, 6)
            if len(packed) < len(data):
                response.set_data(packed)
                response.headers["Content-Encoding"] = "gzip"
                response.headers["Content-Length"] = str(len(packed))
    response.headers.setdefault("Vary", "Accept-Encoding")
    return response


def _conn():
    return db.connect()


def _langs():
    conn = _conn()
    try:
        return [item["code"] for item in db.languages(conn)]
    finally:
        conn.close()


def _html(html, status=200, max_age=300, lang="ar"):
    resp = Response(html, status=status, mimetype="text/html; charset=utf-8")
    resp.headers["Content-Language"] = lang
    # الصفحات لا تُخزَّن: المحتوى يتغيّر، والكاش القديم يعرض نسخة قديمة للزائر
    if max_age:
        resp.headers["Cache-Control"] = "no-cache, max-age=0, must-revalidate"
    else:
        resp.headers["Cache-Control"] = "no-store"
    return resp


def _render(lang, page_key, status=200, extras=None, max_age=300):
    conn = _conn()
    try:
        html = renderer.render_page(
            conn,
            lang,
            page_key,
            BASE_URL,
            mode="app",
            css_href=CSS,
            favicon_href=FAVICON,
            extras=extras,
        )
    finally:
        conn.close()
    return _html(html, status=status, max_age=max_age, lang=lang)


# ---------------- المساعد الذكي ----------------

MAX_QUESTION = 1000  # أقصى طول لرسالة واحدة
CHAT_LIMIT_PER_HOUR = 20
CHAT_DAILY_CAP = 400


def _limits_conn():
    os.makedirs(INSTANCE_DIR, exist_ok=True)
    conn = sqlite3.connect(LIMITS_DB)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS chat_hits (ip TEXT NOT NULL, ts REAL NOT NULL)"
    )
    return conn


def _check_and_record(ip):
    """يعيد ok أو limit أو quota. يخزّن العدّادات فقط، ولا يخزّن أي نص من المحادثة."""
    now = time.time()
    conn = _limits_conn()
    try:
        in_hour = conn.execute(
            "SELECT COUNT(*) FROM chat_hits WHERE ip = ? AND ts > ?", (ip, now - 3600)
        ).fetchone()[0]
        in_day = conn.execute(
            "SELECT COUNT(*) FROM chat_hits WHERE ts > ?", (now - 86400,)
        ).fetchone()[0]
        if in_day >= CHAT_DAILY_CAP:
            return "quota"
        if in_hour >= CHAT_LIMIT_PER_HOUR:
            return "limit"
        conn.execute("INSERT INTO chat_hits (ip, ts) VALUES (?, ?)", (ip, now))
        conn.execute("DELETE FROM chat_hits WHERE ts < ?", (now - 86400,))
        conn.commit()
        return "ok"
    finally:
        conn.close()


def _client_ip():
    forwarded = request.headers.get("X-Forwarded-For", "")
    if forwarded:
        return forwarded.split(",")[0].strip()
    return request.remote_addr or "unknown"


def _ui(lang):
    conn = _conn()
    try:
        return db.ui(conn, lang)
    finally:
        conn.close()


def _model_select_html(ui):
    options = ['<option value="auto">%s</option>' % escape(ui.get("model_auto", "Automatic"))]
    for item in ai_chat.model_options():
        label = "%s — %s" % (item["provider"], item["model"])
        options.append('<option value="%s">%s</option>' % (escape(item["model"]), escape(label)))
    return "".join(options)


def _chat_form(lang, ui, question="", error=""):
    error_html = (
        '<p class="form-error" role="alert">%s</p>' % escape(error) if error else ""
    )
    return """<form class="site-form" method="post" action="/%s/chat#answer">
  %s
  <p>
    <label for="q">%s</label>
    <textarea id="q" name="q" rows="3" required maxlength="1000" aria-describedby="q-help">%s</textarea>
  </p>
  <p>
    <label for="model">%s</label>
    <select id="model" name="model">%s</select>
  </p>
  <p id="q-help" class="hint">%s</p>
  <p><button type="submit">%s</button></p>
</form>
<p class="voice-tools" role="group" aria-label="%s">
  <button type="button" id="voice-listen" aria-pressed="false" aria-disabled="true" disabled
          data-unsupported="%s" data-listening="%s" data-heard="%s">%s</button>
  <button type="button" id="voice-speak" aria-pressed="false" aria-disabled="true" disabled
          data-unsupported="%s" data-empty="%s">%s</button>
</p>
<p id="voice-status" class="hint" role="status" aria-live="polite"></p>""" % (
        lang,
        error_html,
        escape(ui["chat_label"]),
        escape(question),
        escape(ui.get("model_label", "Model")),
        _model_select_html(ui),
        escape(ui["chat_limit_note"]),
        escape(ui["chat_send"]),
        escape(ui.get("group_assistant", "")),
        escape(ui.get("voice_unsupported", "")),
        escape(ui.get("voice_listen", "")),
        escape(ui.get("voice_listen", "")),
        escape(ui.get("voice_listen", "Speak")),
        escape(ui.get("voice_unsupported", "")),
        escape(ui.get("chat_empty", "")),
        escape(ui.get("voice_speak", "Listen")),
    )


def _answer_block(ui, text, error=False, lang="ar", question=""):
    body = escape(text).replace("\n\n", "</p><p>").replace("\n", "<br>")
    cls = "answer answer-error" if error else "answer"
    return """<section class="%s" id="answer" tabindex="-1" autofocus aria-live="polite" aria-atomic="true">
  <h2>%s</h2>
  <p>%s</p>
  <p class="note"><a href="/%s/tools">%s</a></p>
</section>""" % (
        cls,
        escape(ui["chat_answer_heading"]),
        body,
        ui["_lang"],
        escape(ui["chat_tools_link"]),
    )


@app.route("/<lang>/chat", methods=["GET"])
def chat(lang):
    if lang not in _langs():
        abort(404)
    ui = _ui(lang)
    ui["_lang"] = lang
    return _render(
        lang,
        "chat",
        extras={"chat_form": _chat_form(lang, ui), "limit": CHAT_LIMIT_PER_HOUR},
    )


@app.route("/<lang>/chat", methods=["POST"])
def chat_post(lang):
    if lang not in _langs():
        abort(404)
    ui = _ui(lang)
    ui["_lang"] = lang
    raw = (request.form.get("q") or "").strip()
    if request.files or len(raw) > MAX_QUESTION:
        return _render(
            lang,
            "chat",
            extras={
                "chat_form": _chat_form(lang, ui, error=ui["chat_reject"]),
                "limit": CHAT_LIMIT_PER_HOUR,
            },
            max_age=0,
        )
    question = raw

    if not question:
        block = _chat_form(lang, ui, error=ui["chat_empty"])
        return _render(
            lang,
            "chat",
            extras={"chat_form": block, "limit": CHAT_LIMIT_PER_HOUR},
            max_age=0,
        )

    state = _check_and_record(_client_ip())
    if state in ("limit", "quota"):
        answer = _answer_block(ui, ui["chat_quota"], error=True)
    else:
        try:
            chosen = (request.form.get("model") or "").strip()
            reply = ai_chat.ask(question, preferred_model=None if chosen in ("", "auto") else chosen)["text"]
            answer = _answer_block(ui, reply)
        except ai_chat.QuotaError:
            answer = _answer_block(ui, ui["chat_quota"], error=True)
        except ai_chat.AIError:
            answer = _answer_block(ui, ui["chat_error"], error=True)

    form = _chat_form(lang, ui, question="")
    return _render(
        lang,
        "chat",
        extras={"chat_form": answer + "\n" + form, "limit": CHAT_LIMIT_PER_HOUR},
        max_age=0,
    )


# ---------------- تعلّم البرمجة ----------------

@app.route("/<lang>/learn-code", methods=["GET"])
def learn_code(lang):
    if lang not in _langs():
        abort(404)
    conn = _conn()
    try:
        html = renderer.render_page(
            conn,
            lang,
            "learn",
            BASE_URL,
            mode="app",
            css_href=CSS,
            favicon_href=FAVICON,
            page_override=renderer.learn_page(lang),
        )
    finally:
        conn.close()
    return _html(html, lang=lang)


# ---------------- كود المشروع ----------------

@app.route("/<lang>/source", methods=["GET"])
def source_code(lang):
    if lang not in _langs():
        abort(404)
    conn = _conn()
    try:
        html = renderer.render_page(
            conn,
            lang,
            "source",
            BASE_URL,
            mode="app",
            css_href=CSS,
            favicon_href=FAVICON,
            page_override=renderer.source_page(lang),
        )
    finally:
        conn.close()
    return _html(html, lang=lang)


# ---------------- صفحة الأدوات ----------------

# ---------------- صفحة المصادر ----------------

@app.route("/<lang>/free-courses", methods=["GET"])
@app.route("/<lang>/courses", methods=["GET"])
def courses_page(lang):
    if lang not in _langs():
        abort(404)
    return _render(lang, "courses")


@app.route("/<lang>/references", methods=["GET"])
@app.route("/<lang>/references.html", methods=["GET"])
def references_page_route(lang):
    """صفحة المراجع: مراجع كل منهج بلينكات متحقَّقة."""
    if lang not in _langs():
        abort(404)
    return _render(lang, "references")


@app.route("/<lang>/resources", methods=["GET"])
def resources_page(lang):
    if lang not in _langs():
        abort(404)
    return _render(lang, "resources")


@app.route("/ahrefs_02968b394627d2b62df80c38cf43ef5a2fa88339fdf84cc07d5b90fcd66ec16e", methods=["GET"])
def ahrefs_verify():
    """ملف تحقق ملكية الموقع في Ahrefs (بديل احتياطي للميتا تاج)."""
    return Response("02968b394627d2b62df80c38cf43ef5a2fa88339fdf84cc07d5b90fcd66ec16e", mimetype="text/plain")


@app.route("/google<string:token>.html", methods=["GET"])
def google_verify_file(token):
    """ملف تحقق Google Search Console (الطريقة الاحتياطية لو الميتا تاج ما اشتغلتش)."""
    import verification

    if verification.google_file_name() != "google%s.html" % token:
        abort(404)
    return Response(verification.google_file_body(), mimetype="text/html")


@app.route("/BingSiteAuth.xml", methods=["GET"])
def bing_verify_file():
    """ملف تحقق Bing Webmaster Tools."""
    import verification

    body = verification.bing_file_body()
    if not body:
        abort(404)
    return Response(body, mimetype="application/xml")


@app.route("/<lang>/lite", methods=["GET"])
@app.route("/<lang>/lite.html", methods=["GET"])
def lite_page_route(lang):
    if lang not in _langs():
        abort(404)
    import lite_page

    return _html(lite_page.page(lang), max_age=300, lang=lang)


@app.route("/<lang>/status", methods=["GET"])
@app.route("/<lang>/status.html", methods=["GET"])
def status_page_route(lang):
    if lang not in _langs():
        abort(404)
    return _render(lang, "status")


@app.route("/<lang>/writing", methods=["GET"])
@app.route("/<lang>/writing.html", methods=["GET"])
def writing_legacy(lang):
    """الرابط القديم لقسم الكتابة: يحوّل إلى صفحة الكتابات المنشورة."""
    if lang not in _langs():
        abort(404)
    return redirect("/%s/writings" % lang, code=301)


@app.route("/<lang>/updates", methods=["GET"])
@app.route("/<lang>/updates.html", methods=["GET"])
def updates_page(lang):
    if lang not in _langs():
        abort(404)
    return _render(lang, "updates")


# ---------------- صفحة الترجمة ----------------

TR_LIMIT_PER_HOUR = 30
TR_DAILY_CAP = 300


def _tr_conn():
    os.makedirs(INSTANCE_DIR, exist_ok=True)
    conn = sqlite3.connect(LIMITS_DB)
    conn.execute("CREATE TABLE IF NOT EXISTS translate_hits (ip TEXT NOT NULL, ts REAL NOT NULL)")
    return conn


def _tr_check(ip):
    now = time.time()
    conn = _tr_conn()
    try:
        in_hour = conn.execute(
            "SELECT COUNT(*) FROM translate_hits WHERE ip = ? AND ts > ?", (ip, now - 3600)
        ).fetchone()[0]
        in_day = conn.execute(
            "SELECT COUNT(*) FROM translate_hits WHERE ts > ?", (now - 86400,)
        ).fetchone()[0]
        if in_day >= TR_DAILY_CAP or in_hour >= TR_LIMIT_PER_HOUR:
            return False
        conn.execute("INSERT INTO translate_hits (ip, ts) VALUES (?, ?)", (ip, now))
        conn.execute("DELETE FROM translate_hits WHERE ts < ?", (now - 86400,))
        conn.commit()
        return True
    finally:
        conn.close()


def _tr_render(lang, ui, **kwargs):
    kwargs.setdefault("form", {})
    kwargs["form"] = dict(kwargs["form"], lang=lang)
    override = translate_page.page_override(ui, lang, **kwargs)
    return _render_override(lang, override)


def _render_override(lang, override, status=200):
    conn = _conn()
    try:
        html = renderer.render_page(
            conn,
            lang,
            "translate",
            BASE_URL,
            mode="app",
            css_href=CSS,
            favicon_href=FAVICON,
            page_override=override,
        )
    finally:
        conn.close()
    return _html(html, status=status, max_age=0, lang=lang)


@app.route("/<lang>/translate", methods=["GET"])
def translate_get(lang):
    if lang not in _langs():
        abort(404)
    ui = _ui(lang)
    return _tr_render(lang, ui, target="en" if lang == "ar" else "ar")


@app.route("/<lang>/translate", methods=["POST"])
def translate_post(lang):
    if lang not in _langs():
        abort(404)
    ui = _ui(lang)
    action = (request.form.get("action") or "text").strip()
    target = (request.form.get("target") or "en").strip()
    if target not in translate_engine.LANGUAGE_CODES:
        target = "en"
    source = (request.form.get("source") or "auto").strip()
    if source != "auto" and source not in translate_engine.LANGUAGE_CODES:
        source = "auto"
    form = {"text": (request.form.get("text") or "").strip(),
            "url": (request.form.get("url") or "").strip(),
            "source": source, "target": target}

    if action == "page":
        url = form["url"]
        if not (url.startswith("http://") or url.startswith("https://")):
            return _tr_render(lang, ui, form=form, error=ui.get("tr_bad_url", ""), target=target)
        link = translate_engine.google_page_link(url, target)
        return _tr_render(lang, ui, form=form, page_link=link, target=target)

    text = form["text"]
    if not text:
        return _tr_render(lang, ui, form=form, error=ui.get("tr_empty", ""), target=target)
    if len(text) > translate_engine.MAX_CHARS:
        return _tr_render(lang, ui, form=form, error=ui.get("tr_too_long", ""), target=target)
    if not _tr_check(_client_ip()):
        return _tr_render(lang, ui, form=form, error=ui.get("chat_quota", ""), target=target)
    try:
        result, provider = translate_engine.translate(text, source, target)
        return _tr_render(lang, ui, form=form, result=result, provider=provider, target=target)
    except Exception:
        fallback = "https://translate.google.com/?sl=%s&tl=%s&text=%s&op=translate" % (
            "auto" if source == "auto" else source,
            target,
            urllib.parse.quote(text[:2000]),
        )
        return _tr_render(lang, ui, form=form, error=ui.get("tr_fallback", ""), google_link=fallback, target=target)


@app.route("/<lang>/tools", methods=["GET"])
def tools(lang):
    if lang not in _langs():
        abort(404)
    ui = _ui(lang)
    ui["_lang"] = lang
    note = '<p class="hint">%s</p>' % escape(ui.get("tools_voice_note", ""))
    return _render(lang, "tools", extras={"chat_form": note + "\n" + _chat_form(lang, ui)})


@app.route("/<lang>/tools", methods=["POST"])
def tools_post(lang):
    if lang not in _langs():
        abort(404)
    ui = _ui(lang)
    ui["_lang"] = lang
    raw = (request.form.get("q") or "").strip()
    if request.files or len(raw) > MAX_QUESTION:
        return _render(
            lang,
            "tools",
            extras={
                "chat_form": _chat_form(lang, ui, error=ui["chat_reject"])},
            max_age=0,
        )
    question = raw
    if not question:
        return _render(
            lang,
            "tools",
            extras={"chat_form": _chat_form(lang, ui, error=ui["chat_empty"])},
            max_age=0,
        )
    state = _check_and_record(_client_ip())
    if state in ("limit", "quota"):
        answer = _answer_block(ui, ui["chat_quota"], error=True)
    else:
        try:
            chosen = (request.form.get("model") or "").strip()
            answer = _answer_block(ui, ai_chat.ask(question, preferred_model=None if chosen in ("", "auto") else chosen)["text"])
        except ai_chat.QuotaError:
            answer = _answer_block(ui, ui["chat_quota"], error=True)
        except ai_chat.AIError:
            answer = _answer_block(ui, ui["chat_error"], error=True)
    return _render(
        lang,
        "tools",
        extras={"chat_form": answer + chr(10) + _chat_form(lang, ui)},
        max_age=0,
    )


# ---------------- صفحة تواصل + نموذج رسالة ----------------

def _contact_form(lang, ui, name="", message="", error=""):
    error_html = (
        '<p class="form-error" role="alert">%s</p>' % escape(error) if error else ""
    )
    return """<form class="site-form" method="post" action="/%s/contact#answer">
  %s
  <p>
    <label for="name">%s</label>
    <input id="name" name="name" type="text" autocomplete="name" value="%s">
  </p>
  <p>
    <label for="message">%s</label>
    <textarea id="message" name="message" rows="5" required>%s</textarea>
  </p>
  <p class="form-buttons">
    <button type="submit" name="via" value="mail">%s</button>
    <button type="submit" name="via" value="wa">%s</button>
  </p>
  <p class="note">%s</p>
</form>""" % (
        lang,
        error_html,
        escape(ui["contact_name"]),
        escape(name),
        escape(ui["contact_message"]),
        escape(message),
        escape(ui["contact_send_mail"]),
        escape(ui["contact_send_wa"]),
        escape(ui["contact_form_note"]),
    )


def _composed_links(ui, name, message, email, via):
    body = message if not name else "%s\n\n%s" % (message, name)
    subject = "%s — Egyptian Blind Technology" % name if name else "Egyptian Blind Technology"
    mail_href = "mailto:%s?subject=%s&body=%s" % (
        email,
        urllib.parse.quote(subject),
        urllib.parse.quote(body),
    )
    wa_href = "%s?text=%s" % (WHATSAPP, urllib.parse.quote(body))
    mail_primary = ' class="contact-link primary"' if via == "mail" else ' class="contact-link"'
    wa_primary = ' class="contact-link primary"' if via == "wa" else ' class="contact-link"'
    return """<section class="answer" id="answer" tabindex="-1" autofocus aria-live="polite" aria-atomic="true">
  <h2>%s</h2>
  <p><a%s href="%s">%s</a></p>
  <p><a%s href="%s">%s</a></p>
  <p class="note">%s</p>
</section>""" % (
        escape(ui["contact_ready"]),
        mail_primary,
        escape(mail_href),
        escape(ui["contact_send_mail"]),
        wa_primary,
        escape(wa_href),
        escape(ui["contact_send_wa"]),
        escape(ui["contact_form_note"]),
    )


@app.route("/<lang>/contact", methods=["GET"])
@app.route("/<lang>/contact.html", methods=["GET"])
def contact(lang):
    if lang not in _langs():
        abort(404)
    ui = _ui(lang)
    return _render(lang, "contact", extras={"contact_form": _contact_form(lang, ui)})


@app.route("/<lang>/contact", methods=["POST"])
def contact_post(lang):
    if lang not in _langs():
        abort(404)
    ui = _ui(lang)
    name = (request.form.get("name") or "").strip()[:80]
    message = (request.form.get("message") or "").strip()[:2000]
    via = request.form.get("via") or "mail"

    if not message:
        form = _contact_form(lang, ui, name=name, error=ui["contact_empty"])
        return _render(lang, "contact", extras={"contact_form": form}, max_age=0)

    conn = _conn()
    try:
        email = db.setting(conn, "email")
    finally:
        conn.close()

    block = _composed_links(ui, name, message, email, via)
    form = _contact_form(lang, ui)
    return _render(
        lang, "contact", extras={"contact_form": block + "\n" + form}, max_age=0
    )


# ---------------- الصفحات الأساسية ----------------

@app.route("/", methods=["GET"])
def index():
    conn = _conn()
    try:
        default_lang = db.default_language(conn)
    finally:
        conn.close()
    return redirect("/%s/" % default_lang, code=302)


@app.route("/<lang>/", methods=["GET"])
def home(lang):
    if lang not in _langs():
        abort(404)
    return _render(lang, "home", extras={"latest_posts": latest_posts(lang)})


@app.route("/<lang>/author", methods=["GET"])
@app.route("/<lang>/author.html", methods=["GET"])
def author_route(lang):
    if lang not in _langs():
        abort(404)
    return _render(lang, "author")


@app.route("/<lang>/about", methods=["GET"])
@app.route("/<lang>/about.html", methods=["GET"])
def about(lang):
    if lang not in _langs():
        abort(404)
    return _render(lang, "about")


@app.route("/sitemap.xml", methods=["GET"])
def sitemap():
    conn = _conn()
    try:
        body = renderer.sitemap_xml(conn, renderer.PRIMARY_BASE, mode="static")
    finally:
        conn.close()
    extra = []
    for item in articles.list_articles(only_published=True):
        url = "%s/%s/articles/%s" % (BASE_URL, item["lang"], item["slug"])
        stamp = (item["updated_at"] or "")[:10]
        extra.append(
            "  <url><loc>%s</loc><lastmod>%s</lastmod>"
            "<changefreq>monthly</changefreq><priority>0.6</priority></url>"
            % (url, stamp)
        )
    if extra:
        body = body.replace("</urlset>", "\n".join(extra) + "\n</urlset>")
    resp = Response(body, mimetype="application/xml")
    resp.headers["Cache-Control"] = "public, max-age=3600"
    return resp


@app.route("/robots.txt", methods=["GET"])
def robots():
    resp = Response(renderer.robots_txt(BASE_URL), mimetype="text/plain")
    resp.headers["Cache-Control"] = "public, max-age=3600"
    return resp


INDEXNOW_KEY = "b7f3c9a2e5d6481f9a0c3b7d2e6f4a81"


@app.route("/%s.txt" % INDEXNOW_KEY, methods=["GET"])
def indexnow_key():
    resp = Response(INDEXNOW_KEY, mimetype="text/plain")
    resp.headers["Cache-Control"] = "public, max-age=86400"
    return resp


@app.route("/healthz", methods=["GET"])
def healthz():
    return Response("ok", mimetype="text/plain")


SNAPSHOT_TOKEN_FILE = os.path.join(INSTANCE_DIR, "snapshot_token.txt")


def _snapshot_token():
    try:
        with open(SNAPSHOT_TOKEN_FILE, encoding="utf-8") as fh:
            return fh.read().strip()
    except OSError:
        return ""


@app.route("/__content/<token>.zip", methods=["GET"])
def content_snapshot(token):
    """نسخة المحتوى التي يبني منها النشر التلقائي الملفات الثابتة."""
    expected = _snapshot_token()
    if not expected or not secrets.compare_digest(str(token), expected):
        abort(404)
    root = os.path.dirname(os.path.abspath(__file__))
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        for name in ("site.db",):
            path = os.path.join(root, name)
            if os.path.exists(path):
                zf.write(path, name)
        for name in ("articles.db",):
            path = os.path.join(INSTANCE_DIR, name)
            if os.path.exists(path):
                zf.write(path, "instance/" + name)
        media_dir = os.path.join(ASSETS_DIR, "media")
        if os.path.isdir(media_dir):
            for name in sorted(os.listdir(media_dir)):
                path = os.path.join(media_dir, name)
                if os.path.isfile(path):
                    zf.write(path, "assets/media/" + name)
    resp = Response(buf.getvalue(), mimetype="application/zip")
    resp.headers["Content-Disposition"] = 'attachment; filename="content.zip"'
    resp.headers["Cache-Control"] = "no-store, max-age=0"
    resp.headers["X-Robots-Tag"] = "noindex, nofollow"
    return resp


@app.errorhandler(404)
def not_found(_error):
    conn = _conn()
    try:
        lang = db.default_language(conn)
    finally:
        conn.close()
    return _render(lang, "notfound", status=404, max_age=0)


@app.errorhandler(500)
def server_error(_error):
    conn = _conn()
    try:
        lang = db.default_language(conn)
    finally:
        conn.close()
    return _render(lang, "notfound", status=500, max_age=0)


if __name__ == "__main__":
    app.run(debug=True)


# ---------------- المقالات: صفحات عامة ----------------

def latest_posts(lang, limit=5):
    """أحدث المنشورات المنشورة كروابط في الرئيسية."""
    try:
        rows = [row for row in articles.list_articles(lang, only_published=True)][:limit]
    except Exception:  # noqa: BLE001
        return ""
    if not rows:
        return ""
    parts = ['<section class="latest-posts"><h2>آخر المنشورات</h2><ul class="link-list">']
    for row in rows:
        parts.append('<li><a href="/%s/articles/%s">%s</a></li>'
                     % (escape(lang), escape(row["slug"]), escape(row["title"])))
    parts.append('</ul><p><a href="/%s/articles">كل المنشورات</a></p></section>' % escape(lang))
    return "\n".join(parts)


@app.route("/<lang>/articles", methods=["GET"])
def articles_list_page(lang):
    if lang not in _langs():
        abort(404)
    ui = _ui(lang)
    rows = articles.list_articles(lang=lang, only_published=True)
    body = articles.public_list_body(ui, rows)
    if _is_admin():
        body = _owner_tools() + "\n" + body
    conn = _conn()
    try:
        html_out = renderer.render_page(
            conn,
            lang,
            "articles",
            BASE_URL,
            mode="app",
            css_href=CSS,
            favicon_href=FAVICON,
            page_override={
                "title": ui.get("articles_title", "Articles"),
                "description": ui.get("articles_desc", ""),
                "body": body,
            },
        )
    finally:
        conn.close()
    return _html(html_out, lang=lang)


@app.route("/<lang>/articles/<slug>", methods=["GET"])
def article_page(lang, slug):
    if lang not in _langs():
        abort(404)
    article = articles.get_by_slug(lang, slug)
    if not article:
        abort(404)
    ui = _ui(lang)
    body = articles.public_article_body(ui, article)
    if article.get("status") == "published":
        body = body + "\n" + _article_tools(article, lang, ui)
    if _is_admin():
        body = body + "\n" + _owner_tools(article)
    conn = _conn()
    try:
        html_out = renderer.render_page(
            conn,
            lang,
            "articles",
            BASE_URL,
            mode="app",
            css_href=CSS,
            favicon_href=FAVICON,
            page_override={
                "title": article["title"],
                "description": article.get("summary") or ui.get("articles_desc", ""),
                "body": body,
            },
        )
    finally:
        conn.close()
    list_url = "%s/%s/articles" % (BASE_URL, lang)
    article_url = "%s/%s/articles/%s" % (BASE_URL, lang, slug)
    html_out = html_out.replace('href="%s"' % list_url, 'href="%s"' % article_url, 1)
    html_out = re.sub(r'\n?\s*<link rel="alternate"[^>]*>', "", html_out)
    return _html(html_out, lang=lang)


# ---------------- أدوات المقال: تحميل وطباعة وترجمة ----------------

def _plain_text(html_body):
    import html as _html
    import re as _re

    text = _re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html_body, flags=_re.S | _re.I)
    text = _re.sub(r"</(p|h1|h2|h3|h4|li|blockquote|div)>", "\n", text, flags=_re.I)
    text = _re.sub(r"<li[^>]*>", "- ", text, flags=_re.I)
    text = _re.sub(r"<br\s*/?>", "\n", text, flags=_re.I)
    text = _re.sub(r"<[^>]+>", "", text)
    text = _html.unescape(text)
    text = _re.sub(r"[ \t]+", " ", text)
    text = _re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


ARTICLE_TRANSLATE_TARGETS = [("ar", "العربية"), ("en", "English"), ("fr", "Français"), ("es", "Español")]


def _article_tools(article, lang, ui):
    base = "/%s/articles/%s" % (lang, article["slug"])
    article_url = "%s/%s/articles/%s" % (BASE_URL, lang, article["slug"])
    parts = ['<section class="article-tools" aria-label="%s">' % escape(ui.get("art_tools_label", ""))]
    parts.append("<h2>%s</h2>" % escape(ui.get("art_tools_label", "")))
    parts.append('<ul class="tool-actions" role="group" aria-label="%s">' % escape(ui.get("group_download", "")))
    parts.append('  <li><a href="%s/download.txt">%s</a></li>' % (escape(base), escape(ui.get("art_dl_txt", ""))))
    parts.append('  <li><a href="%s/download.doc">%s</a></li>' % (escape(base), escape(ui.get("art_dl_doc", ""))))
    parts.append('  <li><a href="%s/download.csv">%s</a></li>' % (escape(base), escape(ui.get("art_dl_csv", ""))))
    parts.append('  <li><button type="button" onclick="window.print()">%s</button></li>' % escape(ui.get("art_print", "")))
    parts.append("</ul>")
    share = [
        ("share-wa", "واتساب", "https://wa.me/?text=" + urllib.parse.quote(article_url + " " + article["title"])),
        ("share-tg", "تلجرام", "https://t.me/share/url?url=" + urllib.parse.quote(article_url) + "&text=" + urllib.parse.quote(article["title"])),
        ("share-fb", "فيسبوك", "https://www.facebook.com/sharer/sharer.php?u=" + urllib.parse.quote(article_url)),
        ("share-x", "X", "https://twitter.com/intent/tweet?url=" + urllib.parse.quote(article_url) + "&text=" + urllib.parse.quote(article["title"])),
        ("share-mail", "بريد", "mailto:?subject=" + urllib.parse.quote(article["title"]) + "&body=" + urllib.parse.quote(article_url)),
    ]
    parts.append('<ul class="tool-actions share-links" role="group" aria-label="%s">' % escape(ui.get("art_share", "مشاركة المقال")))
    for dom_id, label, href in share:
        parts.append('  <li><a id="%s" href="%s" rel="noopener">%s</a></li>' % (dom_id, escape(href), escape(label)))
    parts.append('  <li><button type="button" class="share-copy" data-url="%s" data-done="%s">%s</button></li>'
                 % (escape(article_url), escape(ui.get("copy_done", "تم النسخ")), escape(ui.get("copy_link", "نسخ الرابط"))))
    parts.append("</ul>")
    parts.append('<p class="hint">%s</p>' % escape(ui.get("art_translate", "")))
    parts.append('<ul class="tool-actions" role="group" aria-label="%s">' % escape(ui.get("art_translate", "")))
    for code, label in ARTICLE_TRANSLATE_TARGETS:
        link = translate_engine.google_page_link(article_url, code)
        parts.append(
            '  <li><a href="%s" rel="noopener" target="_blank">%s: %s</a></li>'
            % (escape(link), escape(ui.get("art_translate", "")), escape(label))
        )
    parts.append("</ul>")
    parts.append("</section>")
    return "\n".join(parts)


@app.route("/<lang>/articles/<slug>/download.txt", methods=["GET"])
def article_txt(lang, slug):
    if lang not in _langs():
        abort(404)
    article = articles.get_by_slug(lang, slug)
    if not article:
        abort(404)
    body = "%s\n\n%s\n\n%s\n" % (article["title"], article.get("summary", ""), _plain_text(article["body_html"]))
    resp = Response(body, mimetype="text/plain")
    resp.headers["Content-Disposition"] = 'attachment; filename="%s.txt"' % article["slug"]
    resp.headers["Cache-Control"] = "public, max-age=300"
    return resp


@app.route("/<lang>/articles/<slug>/download.doc", methods=["GET"])
def article_doc(lang, slug):
    if lang not in _langs():
        abort(404)
    article = articles.get_by_slug(lang, slug)
    if not article:
        abort(404)
    direction = "rtl" if lang in renderer.RTL_LANGS else "ltr"
    doc = (
        "<!DOCTYPE html><html lang=\"%s\" dir=\"%s\"><head><meta charset=\"utf-8\">"
        "<title>%s</title></head><body><h1>%s</h1><p>%s</p>%s</body></html>"
        % (
            escape(lang),
            direction,
            escape(article["title"]),
            escape(article["title"]),
            escape(article.get("summary", "")),
            article["body_html"],
        )
    )
    resp = Response(doc, mimetype="application/msword")
    resp.headers["Content-Disposition"] = 'attachment; filename="%s.doc"' % article["slug"]
    resp.headers["Cache-Control"] = "public, max-age=300"
    return resp


@app.route("/<lang>/articles/<slug>/download.csv", methods=["GET"])
def article_csv(lang, slug):
    if lang not in _langs():
        abort(404)
    article = articles.get_by_slug(lang, slug)
    if not article:
        abort(404)
    import csv as _csv
    import io as _io

    buf = _io.StringIO()
    writer = _csv.writer(buf)
    writer.writerow(["العنوان", "التاريخ", "الملخص", "الرابط"])
    writer.writerow([
        article["title"],
        (article.get("updated_at") or article.get("created_at") or "")[:10],
        article.get("summary", ""),
        "%s/%s/articles/%s" % (BASE_URL, lang, slug),
    ])
    resp = Response(b"\xef\xbb\xbf" + buf.getvalue().encode("utf-8"), mimetype="text/csv")
    resp.headers["Content-Disposition"] = 'attachment; filename="%s.csv"' % article["slug"]
    resp.headers["Cache-Control"] = "public, max-age=300"
    return resp


# ---------------- البحث ----------------

@app.route("/<lang>/search", methods=["GET"])
def search_page(lang):
    if lang not in _langs():
        abort(404)
    ui = _ui(lang)
    ui["_lang"] = lang
    ui["_action_base"] = ""
    query = (request.args.get("q") or "").strip()[:120]
    mode = (request.args.get("mode") or "both").strip()
    engine = (request.args.get("engine") or "duckduckgo").strip()
    if engine not in {key for key, _n, _b in search_mod.ENGINES}:
        engine = "duckduckgo"
    all_engines = request.args.get("all") == "1"
    if mode not in ("both", "site", "web", "ai"):
        mode = "both"
    site_results = []
    web_results = []
    source = None
    ai_answer = ""
    ai_error = ""
    if query:
        if mode in ("both", "site", "ai"):
            conn = _conn()
            try:
                site_results = search_mod.search_site(conn, lang, query, search_mod.page_url)
            finally:
                conn.close()
        if mode in ("both", "web"):
            web_results, source = search_mod.search_web(query)
        if mode == "ai":
            if _check_and_record(_client_ip()) in ("limit", "quota"):
                ai_error = ui.get("chat_quota", "")
            else:
                try:
                    ai_answer = ai_chat.ask(query)["text"]
                except ai_chat.QuotaError:
                    ai_error = ui.get("chat_quota", "")
                except ai_chat.AIError:
                    ai_error = ui.get("chat_error", "")
    override = {
        "title": "%s — %s" % (ui.get("search_h1", ""), ui.get("site_name", "")),
        "description": ui.get("search_lead", ""),
        "body": search_mod.page_body(
            ui,
            query,
            site_results,
            web_results,
            source,
            mode=mode,
            ai_answer=ai_answer,
            ai_error=ai_error,
            engine=engine,
            all_engines=all_engines,
        ),
    }
    conn = _conn()
    try:
        html = renderer.render_page(
            conn,
            lang,
            "search",
            BASE_URL,
            mode="app",
            css_href=CSS,
            favicon_href=FAVICON,
            page_override=override,
        )
    finally:
        conn.close()
    return _html(html, max_age=0, lang=lang)


# ---------------- تشكيل وتدقيق النصوص ----------------

PR_STORE = {}
PR_TTL = 3600


def _pr_save(text):
    token = secrets.token_urlsafe(12)
    PR_STORE[token] = (text, time.time())
    for key, (_, stamp) in list(PR_STORE.items()):
        if time.time() - stamp > PR_TTL:
            PR_STORE.pop(key, None)
    return token


def _pr_get(token):
    item = PR_STORE.get(token)
    if not item:
        return None
    text, stamp = item
    if time.time() - stamp > PR_TTL:
        PR_STORE.pop(token, None)
        return None
    return text


FMT_STORE = {}


def _fmt_save(blob, filename, mimetype):
    token = secrets.token_urlsafe(12)
    FMT_STORE[token] = (blob, filename, mimetype, time.time())
    for key, item in list(FMT_STORE.items()):
        if time.time() - item[3] > PR_TTL:
            FMT_STORE.pop(key, None)
    return token


def _fmt_get(token):
    item = FMT_STORE.get(token)
    if not item:
        return None
    if time.time() - item[3] > PR_TTL:
        FMT_STORE.pop(token, None)
        return None
    return item


def _pr_render(lang, ui, form=None, result=None, error=""):
    override = {
        "title": "%s — %s" % (ui.get("pr_h1", ""), ui.get("site_name", "")),
        "description": ui.get("pr_lead", ""),
        "body": proofread_mod.page_body(ui, lang, form=form, result=result, error=error),
    }
    conn = _conn()
    try:
        html = renderer.render_page(
            conn, lang, "proofread", BASE_URL, mode="app",
            css_href=CSS, favicon_href=FAVICON, page_override=override,
        )
    finally:
        conn.close()
    return _html(html, max_age=0, lang=lang)


AUDIO_STORE = {}


def _audio_save(files):
    token = secrets.token_urlsafe(12)
    AUDIO_STORE[token] = (files, time.time())
    for key, item in list(AUDIO_STORE.items()):
        if time.time() - item[1] > PR_TTL:
            AUDIO_STORE.pop(key, None)
    return token


def _audio_render(lang, ui, form=None, result=None, error=""):
    override = {
        "title": "%s — %s" % (ui.get("au_h1", ""), ui.get("site_name", "")),
        "description": ui.get("au_lead", ""),
        "body": audio_text.page_body(ui, lang, form=form, result=result, error=error),
    }
    conn = _conn()
    try:
        html = renderer.render_page(conn, lang, "audio", BASE_URL, mode="app",
                                    css_href=CSS, favicon_href=FAVICON, page_override=override)
    finally:
        conn.close()
    return _html(html, max_age=0, lang=lang)


@app.errorhandler(413)
def too_large(error):
    lang = (request.view_args or {}).get("lang") or "ar"
    if lang not in _langs():
        lang = "ar"
    ui = _ui(lang)
    if "/audio" in (request.path or ""):
        return _audio_render(lang, ui, error=ui.get("au_too_big", "")), 413
    return _pr_render(lang, ui, form={}, error=ui.get("pr_bad_file", "")), 413


@app.route("/<lang>/audio", methods=["GET"])
def audio_page(lang):
    if lang not in _langs():
        abort(404)
    return _audio_render(lang, _ui(lang))


@app.route("/<lang>/audio", methods=["POST"])
def audio_post(lang):
    if lang not in _langs():
        abort(404)
    ui = _ui(lang)
    upload = request.files.get("file")
    if not upload or not upload.filename:
        return _audio_render(lang, ui, error=ui.get("au_no_file", ""))
    try:
        data = upload.read()
        mime = audio_text.validate(upload.filename, data)
    except ValueError as exc:
        code = str(exc)
        message = ui.get("au_too_big", "") if code == "too_big" else ui.get("au_bad_file", "")
        return _audio_render(lang, ui, error=message)
    if not _check_and_record(_client_ip()):
        return _audio_render(lang, ui, error=ui.get("chat_quota", ""))
    try:
        result = audio_text.transcribe(data, mime, lang=lang, tashkeel=bool(request.form.get("tashkeel")))
    except ai_chat.QuotaError:
        return _audio_render(lang, ui, error=ui.get("chat_quota", ""))
    except ai_chat.AIError:
        return _audio_render(lang, ui, error=ui.get("chat_error", ""))
    except Exception:  # noqa: BLE001
        return _audio_render(lang, ui, error=ui.get("chat_error", ""))
    if not result.get("text"):
        return _audio_render(lang, ui, error=ui.get("au_empty", ""))
    files = audio_text.outputs(result["text"], result["title"])
    result["token"] = _audio_save(files)
    return _audio_render(lang, ui, result=result)


@app.route("/<lang>/audio/download/<token>.<ext>", methods=["GET"])
def audio_download(lang, token, ext):
    if lang not in _langs():
        abort(404)
    item = AUDIO_STORE.get(token)
    if not item:
        abort(404)
    files, stamp = item
    if time.time() - stamp > PR_TTL or ext not in files:
        abort(404)
    blob, mime, filename = files[ext]
    resp = Response(blob, mimetype=mime)
    resp.headers["Content-Disposition"] = 'attachment; filename="%s"' % filename
    return resp


WRITE_STORE = {}


def _write_save(files):
    token = secrets.token_urlsafe(12)
    WRITE_STORE[token] = (files, time.time())
    for key, item in list(WRITE_STORE.items()):
        if time.time() - item[1] > PR_TTL:
            WRITE_STORE.pop(key, None)
    return token


def _wr_render(lang, ui, form=None, result=None, error=""):
    override = {
        "title": "%s — %s" % (ui.get("wr_h1", ""), ui.get("site_name", "")),
        "description": ui.get("wr_lead", ""),
        "body": writing_page.page_body(ui, lang, form=form, result=result, error=error),
    }
    conn = _conn()
    try:
        html = renderer.render_page(conn, lang, "writing", BASE_URL, mode="app",
                                    css_href=CSS, favicon_href=FAVICON, page_override=override)
    finally:
        conn.close()
    return _html(html, max_age=0, lang=lang)


@app.route("/<lang>/writing", methods=["GET"])
def writing(lang):
    if lang not in _langs():
        abort(404)
    return _wr_render(lang, _ui(lang))


@app.route("/<lang>/writing", methods=["POST"])
def writing_post(lang):
    if lang not in _langs():
        abort(404)
    ui = _ui(lang)
    kind = request.form.get("kind") or "article"
    idea = (request.form.get("idea") or "").strip()
    length = request.form.get("length") or "medium"
    style = request.form.get("style") or "plain"
    form = {"idea": idea, "kind": kind, "length": length, "style": style}
    if not idea:
        return _wr_render(lang, ui, form=form, error=ui.get("wr_no_idea", ""))
    if not _check_and_record(_client_ip()):
        return _wr_render(lang, ui, form=form, error=ui.get("chat_quota", ""))
    try:
        result = writing_page.generate(kind, idea, length, style)
    except ai_chat.QuotaError:
        return _wr_render(lang, ui, form=form, error=ui.get("chat_quota", ""))
    except ai_chat.AIError:
        return _wr_render(lang, ui, form=form, error=ui.get("chat_error", ""))
    except Exception:  # noqa: BLE001
        return _wr_render(lang, ui, form=form, error=ui.get("chat_error", ""))
    if not result.get("text"):
        return _wr_render(lang, ui, form=form, error=ui.get("wr_empty", ""))
    files = {}
    txt, mime, name = docbuild.build_txt(result["text"])
    files["txt"] = (txt, mime, name)
    docx_bytes, mime, name = docbuild.build_docx(result["text"], title=result["kind"])
    files["docx"] = (docx_bytes, mime, name)
    result["token"] = _write_save(files)
    return _wr_render(lang, ui, form=form, result=result)


@app.route("/<lang>/writing/download/<token>.<ext>", methods=["GET"])
def writing_download(lang, token, ext):
    if lang not in _langs():
        abort(404)
    item = WRITE_STORE.get(token)
    if not item or ext not in item[0]:
        abort(404)
    blob, mime, filename = item[0][ext]
    resp = Response(blob, mimetype=mime)
    resp.headers["Content-Disposition"] = 'attachment; filename="%s"' % filename
    return resp


@app.route("/<lang>/appearance", methods=["GET"])
def appearance_page(lang):
    if lang not in _langs():
        abort(404)
    ui = _ui(lang)
    override = {
        "title": "%s — %s" % (ui.get("ap_h1", "Appearance"), ui.get("site_name", "")),
        "description": ui.get("ap_lead", ""),
        "body": appearance.page_body(ui, lang),
    }
    conn = _conn()
    try:
        html = renderer.render_page(conn, lang, "appearance", BASE_URL, mode="app",
                                    css_href=CSS, favicon_href=FAVICON, page_override=override)
    finally:
        conn.close()
    return _html(html, max_age=0, lang=lang)


@app.route("/<lang>/open", methods=["GET"])
@app.route("/<lang>/open.html", methods=["GET"])
def open_page(lang):
    if lang not in _langs():
        abort(404)
    ui = _ui(lang)
    import open_cli
    t = open_cli.T.get(lang) or open_cli.T["en"]
    override = {
        "title": "%s — %s" % (t["h1"], ui.get("site_name", "")),
        "description": t["lead"],
        "body": open_cli.page_body(ui, lang),
    }
    conn = _conn()
    try:
        html = renderer.render_page(conn, lang, "open", BASE_URL, mode="app",
                                    css_href=CSS, favicon_href=FAVICON, page_override=override)
    finally:
        conn.close()
    return _html(html, max_age=0, lang=lang)


@app.route("/<lang>/download", methods=["GET"])
@app.route("/<lang>/download.html", methods=["GET"])
def download_page_route(lang):
    if lang not in _langs():
        abort(404)
    ui = _ui(lang)
    import download_page
    t = download_page.T.get(lang) or download_page.T["en"]
    override = {
        "title": "%s — %s" % (t["h1"], ui.get("site_name", "")),
        "description": t["lead"],
        "body": download_page.page_body(ui, lang),
    }
    conn = _conn()
    try:
        html = renderer.render_page(conn, lang, "download", BASE_URL, mode="app",
                                    css_href=CSS, favicon_href=FAVICON, page_override=override)
    finally:
        conn.close()
    return _html(html, max_age=0, lang=lang)


@app.route("/sw.js", methods=["GET"])
def service_worker():
    """عامل الخدمة لازم يُقدَّم من جذر الموقع حتى يشمل كل الصفحات."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sw.js")
    try:
        with open(path, encoding="utf-8") as fh:
            body = fh.read()
    except OSError:
        abort(404)
    resp = app.response_class(body, mimetype="application/javascript")
    resp.headers["Cache-Control"] = "no-cache"
    resp.headers["Service-Worker-Allowed"] = "/"
    return resp


@app.route("/__diag/<token>", methods=["GET"])
def __diag(token):
    import json as _json
    if token != ("diag" + INDEXNOW_KEY[:8]):
        abort(404)
    info = {"refs": refs.stats()}
    try:
        import docx as _docx
        info["python_docx"] = getattr(_docx, "__version__", "ok")
    except Exception as exc:  # noqa: BLE001
        info["python_docx"] = "missing: %s" % exc
    try:
        import openpyxl as _openpyxl
        info["openpyxl"] = getattr(_openpyxl, "__version__", "ok")
    except Exception as exc:  # noqa: BLE001
        info["openpyxl"] = "missing: %s" % exc
    for name, url in (("languagetool", "https://api.languagetool.org/v2/languages"),
                      ("wikisource", "https://ar.wikisource.org/w/api.php?action=query&meta=siteinfo&format=json"),
                      ("archive", "https://archive.org/advancedsearch.php?q=test&rows=1&output=json")):
        try:
            import urllib.request
            req = urllib.request.Request(url, headers={"User-Agent": "EgyptianBlindTech/1.0"})
            with urllib.request.urlopen(req, timeout=8) as resp:
                info[name] = resp.status
        except Exception as exc:  # noqa: BLE001
            info[name] = "fail: %s" % str(exc)[:120]
    return Response(_json.dumps(info, ensure_ascii=False), mimetype="application/json")


@app.route("/<lang>/studio", methods=["GET", "POST"])
@app.route("/<lang>/studio.html", methods=["GET", "POST"])
def studio_public_gone(lang):
    """الاستوديو خاص: أي فتح من غير جلسة إدارة يرجع 404."""
    abort(404)


@app.route("/admin/studio", methods=["GET", "POST"])
def admin_studio():
    if not _is_admin():
        abort(403)
    lang = request.values.get("lang") or "ar"
    if lang not in ("ar", "en"):
        lang = "ar"
    conn = _conn()
    try:
        studio_store.ensure(conn)
        text = writing_studio.T.get(lang) or writing_studio.T["en"]
        if request.method == "POST":
            if not _check_csrf():
                abort(403)
            genre = request.form.get("genre", "")
            theory = request.form.get("theory", "")
            level = request.form.get("level", "")
            idea = (request.form.get("idea") or "").strip()
            plan_html = writing_studio.plan(lang, genre, theory, level, idea)
            if plan_html is None:
                return _admin_html(
                    studio_admin.studio_screen(lang, _csrf(), error=text["required"]), 400
                )
            post_id = studio_store.save(conn, lang, genre, theory, level, idea, plan_html)
            row = studio_store.get(conn, post_id)
            return _admin_html(
                studio_admin.post_screen(row, _csrf())
            )
        return _admin_html(studio_admin.studio_screen(lang, _csrf()))
    finally:
        conn.close()


@app.route("/admin/studio/posts", methods=["GET"])
def admin_studio_posts():
    if not _is_admin():
        abort(403)
    conn = _conn()
    try:
        studio_store.ensure(conn)
        notice = "تم الحفظ." if request.args.get("saved") else ("تم الحذف." if request.args.get("deleted") else "")
        return _admin_html(studio_admin.posts_screen(studio_store.posts(conn), _csrf(), notice=notice))
    finally:
        conn.close()


@app.route("/admin/studio/posts/<int:post_id>", methods=["GET"])
def admin_studio_post(post_id):
    if not _is_admin():
        abort(403)
    conn = _conn()
    try:
        studio_store.ensure(conn)
        row = studio_store.get(conn, post_id)
        if not row:
            abort(404)
        return _admin_html(studio_admin.post_screen(row, _csrf()))
    finally:
        conn.close()


@app.route("/admin/studio/posts/<int:post_id>/publish", methods=["POST"])
def admin_studio_publish(post_id):
    if not _is_admin():
        abort(403)
    if not _check_csrf():
        abort(403)
    conn = _conn()
    try:
        studio_store.ensure(conn)
        if studio_store.get(conn, post_id):
            studio_store.set_status(conn, post_id, "public")
        return redirect("/admin/studio/posts?saved=1")
    finally:
        conn.close()


@app.route("/admin/studio/posts/<int:post_id>/unpublish", methods=["POST"])
def admin_studio_unpublish(post_id):
    if not _is_admin():
        abort(403)
    if not _check_csrf():
        abort(403)
    conn = _conn()
    try:
        studio_store.ensure(conn)
        if studio_store.get(conn, post_id):
            studio_store.set_status(conn, post_id, "draft")
        return redirect("/admin/studio/posts?saved=1")
    finally:
        conn.close()


@app.route("/admin/studio/posts/<int:post_id>/delete", methods=["GET", "POST"])
def admin_studio_delete(post_id):
    if not _is_admin():
        abort(403)
    conn = _conn()
    try:
        studio_store.ensure(conn)
        row = studio_store.get(conn, post_id)
        if not row:
            abort(404)
        if request.method == "POST":
            if not _check_csrf():
                abort(403)
            if (request.form.get("confirm") or "").strip() == "حذف":
                studio_store.delete(conn, post_id)
                return redirect("/admin/studio/posts?deleted=1")
            return _admin_html(studio_admin.delete_confirm(row, _csrf()), 400)
        return _admin_html(studio_admin.delete_confirm(row, _csrf()))
    finally:
        conn.close()


@app.route("/<lang>/writings", methods=["GET"])
def writings_public(lang):
    conn = _conn()
    try:
        studio_store.ensure(conn)
        labels = {"empty": "مافيش كتابات منشورة لسه." if lang == "ar" else "Nothing published yet."}
        page = {
            "title": ("كتابات منشورة — %s" if lang == "ar" else "Published writings — %s")
            % site_names.SITE_NAMES.get(lang, site_names.LATIN_NAME),
            "description": "كتابات منشورة بإذن صاحبها." if lang == "ar" else "Writings published by their author.",
            "body": "<h1>%s</h1>\n%s"
            % (
                "كتابات منشورة" if lang == "ar" else "Published writings",
                studio_store.public_list_html(conn, lang, labels),
            ),
        }
        return Response(
            renderer.render_page(conn, lang, "writings", BASE_URL, mode="app", page_override=page),
            mimetype="text/html; charset=utf-8",
        )
    finally:
        conn.close()


@app.route("/<lang>/writings/<int:post_id>", methods=["GET"])
def writing_public_one(lang, post_id):
    conn = _conn()
    try:
        studio_store.ensure(conn)
        row = studio_store.get(conn, post_id)
        if not row or row["status"] != "public":
            abort(404)
        page = {
            "title": "%s — %s" % ((row["idea"] or "كتابة")[:60], site_names.SITE_NAMES.get(lang, site_names.LATIN_NAME)),
            "description": "كتابة منشورة.",
            "body": row["plan_html"],
        }
        return Response(
            renderer.render_page(conn, lang, "writings", BASE_URL, mode="app", page_override=page),
            mimetype="text/html; charset=utf-8",
        )
    finally:
        conn.close()


@app.route("/<lang>/proofread", methods=["GET"])
def proofread_get(lang):
    if lang not in _langs():
        abort(404)
    ui = _ui(lang)
    return _pr_render(lang, ui, form={"modes": ["tashkeel_full", "spelling", "grammar"]})


@app.route("/<lang>/proofread", methods=["POST"])
def proofread_post(lang):
    if lang not in _langs():
        abort(404)
    ui = _ui(lang)
    text = (request.form.get("text") or "").strip()
    modes = [m for m in request.form.getlist("modes") if m in proofread_mod.MODES]
    form = {"text": text, "modes": modes}
    upload = request.files.get("file")
    if upload and upload.filename and upload.filename.lower().endswith((".docx", ".xlsx")) and (
            request.form.get("fmt_fix") or request.form.get("fmt_academic")):
        try:
            blob = upload.read()
            if len(blob) > 8 * 1024 * 1024:
                return _pr_render(lang, ui, form=form, error=ui.get("pr_bad_file", ""))
            if upload.filename.lower().endswith(".docx"):
                out, report = docfmt.normalize_docx(
                    blob, template=request.form.get("template") or "uni_ar",
                    page_numbers=bool(request.form.get("fmt_academic")),
                    toc=bool(request.form.get("fmt_academic")),
                    arabic_font=(request.form.get("font") or None))
                name, mime = "formatted.docx", "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            else:
                out, report = docfmt.normalize_xlsx(blob)
                name, mime = "formatted.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            token = _fmt_save(out, name, mime)
            return _pr_render(lang, ui, form=form, result={"fmt": {"items": report, "token": token, "name": name},
                                                          "provider": "", "errors": [], "corrected": "",
                                                          "refs": [], "citations": [], "chunks": 0})
        except ValueError:
            return _pr_render(lang, ui, form=form, error=ui.get("pr_bad_file", ""))
        except Exception:  # noqa: BLE001
            return _pr_render(lang, ui, form=form, error=ui.get("pr_bad_file", ""))
    if upload and upload.filename:
        try:
            data = upload.read()
            if len(data) > 8 * 1024 * 1024:
                return _pr_render(lang, ui, form=form, error=ui.get("pr_bad_file", ""))
            text = proofread_mod.extract_text(upload.filename, data).strip()
            form["text"] = text
        except ValueError:
            return _pr_render(lang, ui, form=form, error=ui.get("pr_bad_file", ""))
        except Exception:
            return _pr_render(lang, ui, form=form, error=ui.get("pr_bad_file", ""))
    if not text:
        return _pr_render(lang, ui, form=form, error=ui.get("pr_no_text", ""))
    if len(text) > proofread_mod.MAX_CHARS:
        return _pr_render(lang, ui, form=form, error=ui.get("pr_too_long", ""))
    if not _check_and_record(_client_ip()):
        return _pr_render(lang, ui, form=form, error=ui.get("chat_quota", ""))
    try:
        result = proofread_mod.run(text, modes, retrieve=refs.retrieve, cite=refs.citations)
    except ai_chat.QuotaError:
        return _pr_render(lang, ui, form=form, error=ui.get("chat_quota", ""))
    except ai_chat.AIError:
        return _pr_render(lang, ui, form=form, error=ui.get("chat_error", ""))
    result["token"] = _pr_save(result["corrected"])
    return _pr_render(lang, ui, form=form, result=result)


@app.route("/<lang>/proofread/download/<token>.<ext>", methods=["GET"])
def proofread_download(lang, token, ext):
    if lang not in _langs():
        abort(404)
    if ext in ("docx", "xlsx"):
        item = _fmt_get(token)
        if not item:
            abort(404)
        blob, filename, mimetype, _stamp = item
        resp = Response(blob, mimetype=mimetype)
        resp.headers["Content-Disposition"] = 'attachment; filename="%s"' % filename
        return resp
    text = _pr_get(token)
    if not text:
        abort(404)
    if ext == "txt":
        resp = Response(text, mimetype="text/plain")
        resp.headers["Content-Disposition"] = 'attachment; filename="proofread.txt"'
        return resp
    if ext == "doc":
        direction = "rtl" if lang in renderer.RTL_LANGS else "ltr"
        doc = (
            "<!DOCTYPE html><html lang=\"%s\" dir=\"%s\"><head><meta charset=\"utf-8\">"
            "<title>proofread</title></head><body><pre style=\"white-space:pre-wrap\">%s</pre></body></html>"
            % (escape(lang), direction, escape(text))
        )
        resp = Response(doc, mimetype="application/msword")
        resp.headers["Content-Disposition"] = 'attachment; filename="proofread.doc"'
        return resp
    abort(404)


# ---------------- لوحة التحكم ----------------

def _csrf():
    token = session.get("csrf")
    if not token:
        token = secrets.token_urlsafe(32)
        session["csrf"] = token
    return token


def _check_csrf():
    sent = (request.form.get("csrf") or "").strip()
    expected = session.get("csrf") or ""
    return bool(sent) and bool(expected) and secrets.compare_digest(sent, expected)


ADMIN_IDLE_MINUTES = 30


def _admin_touch():
    """خروج تلقائي بعد خمول: الجلسة تسقط لو عدّت مدة الخمول."""
    import datetime as _dt

    if not session.get("admin"):
        return
    now = _dt.datetime.utcnow()
    last = session.get("admin_last_seen")
    if last:
        try:
            seen = _dt.datetime.fromisoformat(last)
        except ValueError:
            seen = None
        if seen and (now - seen) > _dt.timedelta(minutes=ADMIN_IDLE_MINUTES):
            session.pop("admin", None)
            session.pop("admin_last_seen", None)
            session["admin_idle_out"] = 1
            return
    session["admin_last_seen"] = now.replace(microsecond=0).isoformat()


@app.before_request
def _start_job_worker():
    """يشغّل عامل الطابور مرة واحدة عند أول طلب، وبيسكت لو الطابور مش مستخدم."""
    import job_queue

    job_queue.start_worker()


@app.before_request
def _admin_idle_check():
    if request.path.startswith("/admin") and request.method == "GET":
        _admin_touch()


def _is_admin():
    return bool(session.get("admin"))


def _admin_html(body, status=200):
    return Response(body, status=status, mimetype="text/html; charset=utf-8")


def _language_options():
    conn = _conn()
    try:
        rows = db.languages(conn)
    finally:
        conn.close()
    return [(row["code"], "%s — %s" % (row.get("native") or row["code"], row.get("english") or row["code"])) for row in rows]


@app.before_request
def _load_secret():
    if not app.secret_key:
        app.secret_key = articles.session_secret() or "temporary-key-until-admin-setup"


def _owner_tools(article=None):
    """أدوات المالك: تظهر فقط لصاحب الجلسة، ولا أثر لها للزوار."""
    parts = ['<div class="owner-tools">', '<h2>أدوات التحرير</h2>', '<ul class="nav-list">']
    if article:
        parts.append('<li><a href="/admin/articles/%d/edit">تعديل هذا المقال</a></li>' % article["id"])
        parts.append('<li><a href="/admin/articles/%d/delete">حذف هذا المقال</a></li>' % article["id"])
    parts.append('<li><a href="/admin/articles/new">مقال جديد</a></li>')
    parts.append('<li><a href="/admin">لوحة التحكم</a></li>')
    parts.append("</ul></div>")
    return "\n".join(parts)


@app.route("/admin/enter/<token>", methods=["GET"])
def admin_enter(token):
    if not articles.consume_enter_token(token):
        abort(403)
    session.clear()
    session["admin"] = True
    session["csrf"] = secrets.token_urlsafe(32)
    session.permanent = True
    return redirect("/ar/")


@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    ip = _client_ip()
    if request.method == "POST":
        if not _check_csrf():
            return _admin_html(
                articles.login_form_email(_csrf(), message="انتهت صلاحية النموذج، أعد المحاولة.", error=True),
                400,
            )
        if not articles.link_requests_allowed(ip):
            return _admin_html(
                articles.login_form_email(
                    _csrf(),
                    message="محاولات كثيرة. انتظر ساعة ثم حاول مرة أخرى.",
                    error=True,
                ),
                429,
            )
        articles.record_link_request(ip)
        email = (request.form.get("email") or "").strip().lower()
        sent_note = "لو البريد مسجَّل، وصلك رابط دخول صالح ١٥ دقيقة. راجع صندوق الوارد."
        if email == ADMIN_EMAIL.lower():
            token = articles.create_magic_token()
            link = "%s/admin/verify?t=%s" % (BASE_URL, token)
            ok, detail = mailer.send_magic_link(ADMIN_EMAIL, link)
            if not ok:
                app.logger.warning("magic link send failed: %s", detail)
                return _admin_html(
                    articles.login_form_email(
                        _csrf(),
                        message="تعذّر إرسال الرابط الآن. حاول بعد قليل.",
                        error=True,
                    ),
                    503,
                )
        return _admin_html(articles.login_form_email(_csrf(), message=sent_note))
    return _admin_html(articles.login_form_email(_csrf()))


@app.route("/admin/verify", methods=["GET"])
def admin_verify():
    token = (request.args.get("t") or "").strip()
    if not articles.consume_magic_token(token):
        return _admin_html(
            articles.login_form_email(
                _csrf(),
                message="الرابط غير صالح أو منتهي أو استُخدم من قبل. اطلب رابطًا جديدًا.",
                error=True,
            ),
            403,
        )
    session.clear()
    session["admin"] = True
    session["csrf"] = secrets.token_urlsafe(32)
    session.permanent = True
    return redirect("/admin")


@app.route("/admin/logout", methods=["POST"])
def admin_logout():
    if not _check_csrf():
        abort(400)
    session.clear()
    return redirect("/admin/login")


@app.route("/admin", methods=["GET"])
def admin_home():
    if not _is_admin():
        abort(403)
    rows = articles.list_articles()
    notice = ""
    if request.args.get("saved"):
        notice = "تم الحفظ."
    elif request.args.get("deleted"):
        notice = "تم الحذف."
    return _admin_html(articles.articles_list(rows, _csrf(), notice=notice))


@app.route("/admin/pages", methods=["GET"])
def admin_pages():
    if not _is_admin():
        abort(403)
    conn = cms.connect()
    try:
        cms.ensure(conn)
        rows = cms.pages(conn)
        notice = "تم الحفظ." if request.args.get("saved") else ("تم الحذف." if request.args.get("deleted") else "")
        return _admin_html(cms_admin.pages_list(rows, _csrf(), notice=notice))
    finally:
        conn.close()


@app.route("/admin/pages/new", methods=["GET", "POST"])
def admin_page_new():
    if not _is_admin():
        abort(403)
    errors = []
    conn = cms.connect()
    try:
        cms.ensure(conn)
        if request.method == "POST":
            if not _check_csrf():
                abort(403)
            new_id, errors = cms.save_page(conn, request.form)
            if new_id:
                return redirect("/admin/pages/%d/edit?saved=1" % new_id)
        return _admin_html(cms_admin.page_form(None, _language_options(), _csrf(), errors=errors), 200 if not errors else 400)
    finally:
        conn.close()


@app.route("/admin/pages/<int:page_id>/edit", methods=["GET", "POST"])
def admin_page_edit(page_id):
    if not _is_admin():
        abort(403)
    conn = cms.connect()
    try:
        cms.ensure(conn)
        row = cms.page(conn, page_id)
        if not row:
            abort(404)
        errors = []
        if request.method == "POST":
            if not _check_csrf():
                abort(403)
            _, errors = cms.save_page(conn, request.form, page_id=page_id)
            row = cms.page(conn, page_id)
            if not errors:
                return redirect("/admin/pages/%d/edit?saved=1" % page_id)
        notice = "تم الحفظ." if request.args.get("saved") else ""
        return _admin_html(cms_admin.blocks_editor(row, cms.blocks(conn, page_id), cms.media(conn), _csrf(), notice=notice, errors=errors))
    finally:
        conn.close()


@app.route("/admin/pages/<int:page_id>/delete", methods=["GET", "POST"])
def admin_page_delete(page_id):
    if not _is_admin():
        abort(403)
    conn = cms.connect()
    try:
        cms.ensure(conn)
        row = cms.page(conn, page_id)
        if not row:
            abort(404)
        action = "/admin/pages/%d/delete" % page_id
        if request.method == "POST":
            if not _check_csrf():
                abort(403)
            if (request.form.get("confirm") or "").strip() == "حذف":
                cms.delete_page(conn, page_id)
                return redirect("/admin/pages?deleted=1")
            return _admin_html(cms_admin.delete_confirm("الصفحة", row["title"], action, _csrf()), 400)
        return _admin_html(cms_admin.delete_confirm("الصفحة", row["title"], action, _csrf()))
    finally:
        conn.close()


@app.route("/admin/pages/<int:page_id>/blocks", methods=["POST"])
def admin_block_add(page_id):
    if not _is_admin():
        abort(403)
    if not _check_csrf():
        abort(403)
    conn = cms.connect()
    try:
        cms.ensure(conn)
        row = cms.page(conn, page_id)
        if not row:
            abort(404)
        data = dict(request.form)
        if not (data.get("url") or "").strip() and (data.get("media_choice") or "").strip():
            data["url"] = data["media_choice"].strip()
        _, errors = cms.add_block(conn, page_id, data)
        if errors:
            return _admin_html(
                cms_admin.blocks_editor(row, cms.blocks(conn, page_id), cms.media(conn), _csrf(), errors=errors),
                400,
            )
        return redirect("/admin/pages/%d/edit?saved=1" % page_id)
    finally:
        conn.close()


@app.route("/admin/blocks/<int:block_id>/move", methods=["GET"])
def admin_block_move(block_id):
    if not _is_admin():
        abort(403)
    conn = cms.connect()
    try:
        cms.ensure(conn)
        row = conn.execute("SELECT page_id FROM cms_blocks WHERE id = ?", (block_id,)).fetchone()
        if not row:
            abort(404)
        cms.move_block(conn, block_id, request.args.get("dir", "up"))
        return redirect("/admin/pages/%d/edit" % row["page_id"])
    finally:
        conn.close()


@app.route("/admin/blocks/<int:block_id>/delete", methods=["GET", "POST"])
def admin_block_delete(block_id):
    if not _is_admin():
        abort(403)
    conn = cms.connect()
    try:
        cms.ensure(conn)
        row = conn.execute("SELECT * FROM cms_blocks WHERE id = ?", (block_id,)).fetchone()
        if not row:
            abort(404)
        action = "/admin/blocks/%d/delete" % block_id
        label = cms.KINDS.get(row["kind"], row["kind"])
        if request.method == "POST":
            if not _check_csrf():
                abort(403)
            if (request.form.get("confirm") or "").strip() == "حذف":
                cms.delete_block(conn, block_id)
                return redirect("/admin/pages/%d/edit?deleted=1" % row["page_id"])
            return _admin_html(cms_admin.delete_confirm("المكوّن", label, action, _csrf(), page_id=row["page_id"]), 400)
        return _admin_html(cms_admin.delete_confirm("المكوّن", label, action, _csrf(), page_id=row["page_id"]))
    finally:
        conn.close()


@app.route("/admin/jobs", methods=["GET", "POST"])
def admin_jobs():
    if not _is_admin():
        abort(403)
    import job_queue

    conn = cms.connect()
    try:
        cms.ensure(conn)
        job_queue.ensure(conn)
        notice = ""
        errors = []
        if request.method == "POST":
            if not _check_csrf():
                abort(403)
            kind = request.form.get("kind") or ""
            job_id, message = job_queue.enqueue(conn, kind)
            if message:
                errors = [message]
            else:
                notice = "تمت إضافة المهمة رقم %d للطابور." % job_id
        return _admin_html(
            cms_admin.jobs_screen(job_queue.jobs(conn), job_queue.stats(conn), _csrf(), notice=notice, errors=errors),
            200 if not errors else 400,
        )
    finally:
        conn.close()


@app.route("/admin/jobs/<int:job_id>/retry", methods=["POST"])
def admin_job_retry(job_id):
    if not _is_admin():
        abort(403)
    if not _check_csrf():
        abort(403)
    import job_queue

    conn = cms.connect()
    try:
        cms.ensure(conn)
        job_queue.ensure(conn)
        job_queue.retry(conn, job_id)
        return redirect("/admin/jobs")
    finally:
        conn.close()


@app.route("/admin/media", methods=["GET", "POST"])
def admin_media():
    if not _is_admin():
        abort(403)
    conn = cms.connect()
    try:
        cms.ensure(conn)
        errors = []
        notice = ""
        if request.method == "POST":
            if not _check_csrf():
                abort(403)
            uploads = [f for f in request.files.getlist("file") if f and f.filename]
            if not uploads:
                errors = ["اختار ملف الأول."]
            title = request.form.get("title") or ""
            alt = request.form.get("alt") or ""
            visibility = request.form.get("visibility") or "private"
            done = 0
            for upload in uploads:
                _, item_errors = cms.save_media(
                    conn, upload.filename, upload.read(), title=title, alt=alt, visibility=visibility
                )
                if item_errors:
                    errors.extend("%s: %s" % (upload.filename, msg) for msg in item_errors)
                else:
                    done += 1
            if done:
                notice = "تم رفع %d ملف." % done
        return _admin_html(cms_admin.media_screen(cms.media(conn), _csrf(), notice=notice, errors=errors), 200 if not errors else 400)
    finally:
        conn.close()


@app.route("/admin/media/<int:media_id>/file")
def admin_media_file(media_id):
    """يقدّم ملف المكتبة. الخاص لا يخرج من السيرفر إلا بجلسة المالك."""
    if not _is_admin():
        abort(403)
    conn = cms.connect()
    try:
        cms.ensure(conn)
        row = conn.execute("SELECT * FROM cms_media WHERE id = ?", (media_id,)).fetchone()
        if not row:
            abort(404)
        path = cms.media_path(row)
        if not os.path.exists(path):
            abort(404)
        resp = send_file(path, mimetype=row["mime"], conditional=True)
        resp.headers["X-Content-Type-Options"] = "nosniff"
        resp.headers["Content-Security-Policy"] = "default-src 'none'; img-src 'self'; media-src 'self'; style-src 'unsafe-inline'"
        if row["mime"] not in ("image/png", "image/jpeg", "image/webp", "image/gif", "audio/mpeg", "audio/mp4",
                               "audio/ogg", "audio/wav", "video/mp4", "video/webm", "application/pdf", "text/plain"):
            resp.headers["Content-Disposition"] = "attachment; filename=%s" % row["filename"]
        return resp
    finally:
        conn.close()


@app.route("/admin/media/<int:media_id>/visibility", methods=["POST"])
def admin_media_visibility(media_id):
    if not _is_admin():
        abort(403)
    if not _check_csrf():
        abort(403)
    conn = cms.connect()
    try:
        cms.ensure(conn)
        target = request.form.get("visibility") or ""
        ok, message = cms.set_media_visibility(conn, media_id, target)
        if not ok:
            return _admin_html(cms_admin.media_screen(cms.media(conn), _csrf(), errors=[message]), 400)
        return redirect("/admin/media?visibility=1")
    finally:
        conn.close()


@app.route("/admin/media/<int:media_id>/delete", methods=["GET", "POST"])
def admin_media_delete(media_id):
    if not _is_admin():
        abort(403)
    conn = cms.connect()
    try:
        cms.ensure(conn)
        row = conn.execute("SELECT * FROM cms_media WHERE id = ?", (media_id,)).fetchone()
        if not row:
            abort(404)
        action = "/admin/media/%d/delete" % media_id
        if request.method == "POST":
            if not _check_csrf():
                abort(403)
            if (request.form.get("confirm") or "").strip() == "حذف":
                cms.delete_media(conn, media_id)
                return redirect("/admin/media?deleted=1")
            return _admin_html(cms_admin.delete_confirm("الصورة", row["name"], action, _csrf()), 400)
        return _admin_html(cms_admin.delete_confirm("الصورة", row["name"], action, _csrf()))
    finally:
        conn.close()


@app.route("/admin/nav", methods=["GET", "POST"])
def admin_nav():
    if not _is_admin():
        abort(403)
    conn = cms.connect()
    try:
        cms.ensure(conn)
        errors = []
        if request.method == "POST":
            if not _check_csrf():
                abort(403)
            _, errors = cms.add_nav(conn, request.form.get("slot"), request.form.get("label"), request.form.get("href"))
            if not errors:
                return redirect("/admin/nav?saved=1")
        notice = "تم الحفظ." if request.args.get("saved") else ""
        return _admin_html(cms_admin.nav_screen(cms.nav_items(conn), _csrf(), notice=notice, errors=errors), 200 if not errors else 400)
    finally:
        conn.close()


@app.route("/admin/nav/<int:item_id>/move", methods=["GET"])
def admin_nav_move(item_id):
    if not _is_admin():
        abort(403)
    conn = cms.connect()
    try:
        cms.ensure(conn)
        cms.move_nav(conn, item_id, request.args.get("dir", "up"))
        return redirect("/admin/nav")
    finally:
        conn.close()


@app.route("/admin/nav/<int:item_id>/delete", methods=["GET", "POST"])
def admin_nav_delete(item_id):
    if not _is_admin():
        abort(403)
    conn = cms.connect()
    try:
        cms.ensure(conn)
        row = conn.execute("SELECT * FROM cms_nav WHERE id = ?", (item_id,)).fetchone()
        if not row:
            abort(404)
        action = "/admin/nav/%d/delete" % item_id
        if request.method == "POST":
            if not _check_csrf():
                abort(403)
            if (request.form.get("confirm") or "").strip() == "حذف":
                cms.delete_nav(conn, item_id)
                return redirect("/admin/nav?deleted=1")
            return _admin_html(cms_admin.delete_confirm("الرابط", row["label"], action, _csrf()), 400)
        return _admin_html(cms_admin.delete_confirm("الرابط", row["label"], action, _csrf()))
    finally:
        conn.close()


@app.route("/admin/danger", methods=["GET"])
def admin_danger():
    if not _is_admin():
        abort(403)
    conn = _conn()
    try:
        cms.ensure(conn)
        studio_store.ensure(conn)
        counts = {
            "posts": conn.execute("SELECT COUNT(*) FROM studio_posts").fetchone()[0],
            "pages": conn.execute("SELECT COUNT(*) FROM cms_pages").fetchone()[0],
        }
        notice = "تم الحذف." if request.args.get("done") else ""
        return _admin_html(cms_admin.danger_screen(_csrf(), counts, notice=notice))
    finally:
        conn.close()


@app.route("/admin/danger/studio", methods=["POST"])
def admin_danger_studio():
    if not _is_admin():
        abort(403)
    if not _check_csrf():
        abort(403)
    if (request.form.get("confirm") or "").strip() != "حذف نهائي":
        return _admin_html("<p>التأكيد غير مطابق. لم يُحذف شيء.</p>", 400)
    conn = _conn()
    try:
        studio_store.ensure(conn)
        conn.execute("DELETE FROM studio_posts")
        conn.commit()
        return redirect("/admin/danger?done=1")
    finally:
        conn.close()


@app.route("/admin/danger/pages", methods=["POST"])
def admin_danger_pages():
    if not _is_admin():
        abort(403)
    if not _check_csrf():
        abort(403)
    if (request.form.get("confirm") or "").strip() != "حذف نهائي":
        return _admin_html("<p>التأكيد غير مطابق. لم يُحذف شيء.</p>", 400)
    conn = _conn()
    try:
        cms.ensure(conn)
        conn.execute("DELETE FROM cms_blocks")
        conn.execute("DELETE FROM cms_pages")
        conn.commit()
        return redirect("/admin/danger?done=1")
    finally:
        conn.close()


@app.route("/admin/log", methods=["GET"])
def admin_log():
    if not _is_admin():
        abort(403)
    conn = cms.connect()
    try:
        cms.ensure(conn)
        return _admin_html(cms_admin.log_screen(cms.log_rows(conn)))
    finally:
        conn.close()


@app.route("/<lang>/p/<slug>", methods=["GET"])
def cms_public_page(lang, slug):
    conn = _conn()
    try:
        row = cms.public_page(conn, lang, slug)
        if not row:
            target = cms.redirect_target(conn, lang, slug)
            if target:
                return redirect("/%s/p/%s" % (lang, target), code=301)
            abort(404)
        page = {
            "title": "%s — %s" % (row["title"], site_names.SITE_NAMES.get(lang, site_names.LATIN_NAME)),
            "description": row["description"],
            "body": cms.page_body(conn, row),
        }
        return Response(
            renderer.render_page(conn, lang, "cms", BASE_URL, mode="app", page_override=page),
            mimetype="text/html; charset=utf-8",
        )
    finally:
        conn.close()


@app.route("/admin/files", methods=["GET"])
def admin_files():
    if not _is_admin():
        abort(403)
    notice = "تم الرفع." if request.args.get("uploaded") else ("تم الحذف." if request.args.get("deleted") else "")
    if request.args.get("shared"):
        notice = "تم تحديث حالة المشاركة."
    error = ""
    code = request.args.get("error")
    if code == "too_big":
        error = "الملف أكبر من ١٠ ميجا. ارفعه على درايف وضع الرابط بدلًا من رفعه هنا."
    elif code == "total_full":
        error = "مساحة الملفات وصلت الحد (١٠٠ ميجا). احذف ملفًا أو ارفعه على درايف وضع الرابط."
    elif code == "bad_ext":
        error = "نوع الملف غير مسموح."
    elif code == "drive_not_connected":
        error = "جوجل درايف غير مربوط. اضغط «اربط جوجل درايف» أولًا."
    elif code == "drive_failed":
        error = "تعذّر الرفع إلى درايف. حاول مرة أخرى."
    elif code == "denied":
        error = "تم إلغاء الموافقة على درايف."
    elif code == "state":
        error = "انتهت صلاحية طلب الربط. ابدأ من جديد."
    elif code == "exchange":
        error = "تعذّر إتمام الربط مع درايف."
    elif code == "no_oauth":
        error = "إعدادات درايف غير موجودة على السيرفر."
    return _admin_html(uploads.admin_body(_ui("ar"), notice=notice, error=error, connected=gdrive.connected()))


@app.route("/admin/oauth/google/start", methods=["GET"])
def google_start():
    if not _is_admin():
        abort(403)
    if not gdrive.configured():
        return redirect("/admin/files?error=no_oauth")
    state = secrets.token_urlsafe(24)
    session["oauth_state"] = state
    return redirect(gdrive.auth_url(state))


@app.route("/admin/oauth/google/callback", methods=["GET"])
def google_callback():
    if not _is_admin():
        abort(403)
    if request.args.get("error"):
        return redirect("/admin/files?error=denied")
    state = request.args.get("state") or ""
    if not state or state != session.pop("oauth_state", None):
        return redirect("/admin/files?error=state")
    code = request.args.get("code") or ""
    try:
        gdrive.exchange(code)
    except Exception:  # noqa: BLE001
        try:
            import traceback
            gdrive._note_error(traceback.format_exc()[:1500])
        except Exception:  # noqa: BLE001
            pass
        return redirect("/admin/files?error=exchange")
    return redirect("/admin/files?connected=1")


@app.route("/admin/files/upload", methods=["POST"])
def admin_files_upload():
    if not _is_admin():
        abort(403)
    upload = request.files.get("file")
    if not upload or not upload.filename:
        return redirect("/admin/files?error=bad_ext")
    data = upload.read()
    dest = request.form.get("dest") or "local"
    if dest == "drive":
        if not gdrive.connected():
            return redirect("/admin/files?error=drive_not_connected")
        if len(data) > uploads.MAX_FILE:
            return redirect("/admin/files?error=too_big")
        try:
            payload = gdrive.upload(upload.filename, data)
        except Exception:  # noqa: BLE001
            return redirect("/admin/files?error=drive_failed")
        uploads.add_link(payload.get("name") or upload.filename, payload.get("webViewLink", ""),
                         int(len(data) / 1024), "gdrive", file_id=payload.get("id", ""))
        return redirect("/admin/files?uploaded=1")
    stored, error = uploads.save(upload.filename, data)
    if error:
        return redirect("/admin/files?error=%s" % error)
    return redirect("/admin/files?uploaded=1")


@app.route("/admin/files/link", methods=["POST"])
def admin_files_link():
    if not _is_admin():
        abort(403)
    name = (request.form.get("name") or "").strip()
    url = (request.form.get("url") or "").strip()
    size = request.form.get("size") or "0"
    if not name or not url.startswith("http"):
        return redirect("/admin/files?error=bad_ext")
    try:
        size_value = int(size)
    except ValueError:
        size_value = 0
    provider = "gdrive" if "drive.google" in url else ("dropbox" if "dropbox" in url else "cloud")
    uploads.add_link(name, url, size_value, provider)
    return redirect("/admin/files?uploaded=1")


@app.route("/s/<token>", methods=["GET"])
def file_shared(token):
    path = uploads.path_for(token)
    if not path:
        abort(404)
    stored = os.path.basename(path)
    if not uploads.is_shared(stored):
        abort(404)
    name = stored.split("-", 1)[1] if "-" in stored else "file"
    return send_file(path, as_attachment=True, download_name=name)


@app.route("/admin/files/share", methods=["POST"])
def admin_files_share():
    if not _is_admin():
        abort(403)
    stored = request.form.get("stored") or ""
    action = request.form.get("action") or "share"
    uploads.set_shared(stored, action == "share")
    return redirect("/admin/files?shared=1")


@app.route("/admin/files/delete", methods=["POST"])
def admin_files_delete():
    if not _is_admin():
        abort(403)
    stored = request.form.get("stored") or ""
    uploads.delete(stored)
    return redirect("/admin/files?deleted=1")


@app.route("/files/<token>", methods=["GET"])
def file_download(token):
    if not _is_admin():
        abort(404)
    path = uploads.path_for(token)
    if not path:
        abort(404)
    name = os.path.basename(path).split("-", 1)[1] if "-" in os.path.basename(path) else "file"
    return send_file(path, as_attachment=True, download_name=name)


@app.route("/admin/articles/new", methods=["GET", "POST"])
def admin_article_new():
    if not _is_admin():
        abort(403)
    if request.method == "POST":
        if not _check_csrf():
            abort(400)
        data = {
            "title": request.form.get("title"),
            "summary": request.form.get("summary"),
            "body": request.form.get("body"),
            "lang": request.form.get("lang"),
            "status": request.form.get("status"),
        }
        _, errors = articles.save_article(data)
        if errors:
            return _admin_html(
                articles.article_form(
                    data, _csrf(), _language_options(), error_list=errors
                ),
                400,
            )
        return redirect("/admin?saved=1")
    return _admin_html(articles.article_form(None, _csrf(), _language_options()))


@app.route("/admin/articles/<int:article_id>/edit", methods=["GET", "POST"])
def admin_article_edit(article_id):
    if not _is_admin():
        abort(403)
    article = articles.get_article(article_id)
    if not article:
        abort(404)
    if request.method == "POST":
        if not _check_csrf():
            abort(400)
        data = {
            "title": request.form.get("title"),
            "summary": request.form.get("summary"),
            "body": request.form.get("body"),
            "lang": request.form.get("lang"),
            "status": request.form.get("status"),
            "id": article_id,
        }
        _, errors = articles.save_article(data, article_id=article_id)
        if errors:
            return _admin_html(
                articles.article_form(
                    data, _csrf(), _language_options(), error_list=errors
                ),
                400,
            )
        return redirect("/admin?saved=1")
    return _admin_html(articles.article_form(article, _csrf(), _language_options()))


@app.route("/admin/articles/<int:article_id>/delete", methods=["GET", "POST"])
def admin_article_delete(article_id):
    if not _is_admin():
        abort(403)
    article = articles.get_article(article_id)
    if not article:
        abort(404)
    if request.method == "POST":
        if not _check_csrf():
            abort(400)
        articles.delete_article(article_id)
        return redirect("/admin?deleted=1")
    return _admin_html(articles.delete_confirm(article, _csrf()))

