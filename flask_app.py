# -*- coding: utf-8 -*-
"""تطبيق Flask لموقع Egyptian Blind Technology على PythonAnywhere.

الصفحات: الرئيسية، عن الموقع، المساعد الذكي، أدوات الذكاء الاصطناعي، تواصل،
بالإضافة إلى sitemap.xml و robots.txt. المحتوى من SQLite بإحدى عشرة لغة،
والمفتاح السري للمساعد يبقى على السيرفر فقط.
"""
import gzip
import json
import hashlib
import mimetypes
import os
import sqlite3
import time
import urllib.parse

from flask import Flask, Response, abort, redirect, request
from markupsafe import escape

import ai_chat
import db
import renderer

BASE_URL = "https://ahmedmahmoud2005.pythonanywhere.com"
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
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 604800  # أسبوع لملفات assets
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024  # حد صغير لطلبات النماذج


@app.after_request
def _cache_headers(response):
    if response.mimetype in ("text/css", "image/svg+xml"):
        response.headers["Cache-Control"] = "public, max-age=604800"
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
  <p id="q-help" class="hint">%s</p>
  <p><button type="submit">%s</button></p>
</form>""" % (
        lang,
        error_html,
        escape(ui["chat_label"]),
        escape(question),
        escape(ui["chat_limit_note"]),
        escape(ui["chat_send"]),
    )


def _answer_block(ui, text, error=False):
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
            reply = ai_chat.ask(question)["text"]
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

@app.route("/<lang>/tools", methods=["GET"])
def tools(lang):
    if lang not in _langs():
        abort(404)
    ui = _ui(lang)
    ui["_lang"] = lang
    return _render(lang, "tools", extras={"chat_form": _chat_form(lang, ui)})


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
            answer = _answer_block(ui, ai_chat.ask(question)["text"])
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
    return _render(lang, "home")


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
        body = renderer.sitemap_xml(conn, BASE_URL, mode="app")
    finally:
        conn.close()
    resp = Response(body, mimetype="application/xml")
    resp.headers["Cache-Control"] = "public, max-age=3600"
    return resp


@app.route("/robots.txt", methods=["GET"])
def robots():
    resp = Response(renderer.robots_txt(BASE_URL), mimetype="text/plain")
    resp.headers["Cache-Control"] = "public, max-age=3600"
    return resp


@app.route("/healthz", methods=["GET"])
def healthz():
    return Response("ok", mimetype="text/plain")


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
