# -*- coding: utf-8 -*-
"""تطبيق Flask لموقع Egyptian Blind Technology على PythonAnywhere.

الرابط: https://ahmedmahmoud2005.pythonanywhere.com
المحتوى من قاعدة بيانات SQLite (site.db) بإحدى عشرة لغة.
"""
import gzip
import hashlib
import os

from flask import Flask, Response, abort, redirect, request

import db
import renderer

BASE_URL = "https://ahmedmahmoud2005.pythonanywhere.com"
ASSETS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")


def _asset_version(name):
    """بصمة قصيرة للملف حتى يُبطَل كاش المتصفح عند تغيّر التنسيق."""
    try:
        with open(os.path.join(ASSETS_DIR, name), "rb") as fh:
            return hashlib.md5(fh.read()).hexdigest()[:8]
    except OSError:
        return "1"


CSS = "/assets/style.css?v=%s" % _asset_version("style.css")
FAVICON = "/assets/favicon.svg"

app = Flask(__name__, static_folder="assets", static_url_path="/assets")
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 604800  # أسبوع كامل لملفات assets


@app.after_request
def _cache_headers(response):
    """كاش طويل للتنسيق والأيقونة، وكاش قصير للصفحات."""
    if response.mimetype in ("text/css", "image/svg+xml"):
        response.headers["Cache-Control"] = "public, max-age=604800"
    elif response.mimetype == "text/html":
        response.headers.setdefault("Cache-Control", "public, max-age=300")
    response.headers["X-Content-Type-Options"] = "nosniff"
    return response


COMPRESSIBLE = (
    "text/html",
    "text/css",
    "text/plain",
    "application/xml",
    "text/xml",
    "image/svg+xml",
    "application/javascript",
)


@app.after_request
def _gzip(response):
    """ضغط gzip للصفحات والتنسيق حتى تفتح أسرع على الشبكات البطيئة."""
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
    resp.headers["Cache-Control"] = "public, max-age=%d" % max_age
    return resp


def _render(lang, page_key, status=200):
    conn = _conn()
    try:
        html = renderer.render_page(
            conn, lang, page_key, BASE_URL, mode="app", css_href=CSS, favicon_href=FAVICON
        )
    finally:
        conn.close()
    return _html(html, status=status, lang=lang)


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


@app.route("/<lang>/contact", methods=["GET"])
@app.route("/<lang>/contact.html", methods=["GET"])
def contact(lang):
    if lang not in _langs():
        abort(404)
    return _render(lang, "contact")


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
        html = renderer.render_page(conn, lang, "notfound", BASE_URL, mode="app", css_href=CSS, favicon_href=FAVICON)
    finally:
        conn.close()
    return _html(html, status=404, max_age=0, lang=lang)


@app.errorhandler(500)
def server_error(_error):
    return not_found(_error)


if __name__ == "__main__":
    app.run(debug=True)
