# -*- coding: utf-8 -*-
"""تطبيق Flask لموقع Egyptian Blind Technology على PythonAnywhere.

الرابط: https://ahmedmahmoud2005.pythonanywhere.com
المحتوى من قاعدة بيانات SQLite (site.db) بإحدى عشرة لغة.
"""
from flask import Flask, Response, abort, redirect

import db
import renderer

BASE_URL = "https://ahmedmahmoud2005.pythonanywhere.com"
CSS = "/assets/style.css"
FAVICON = "/assets/favicon.svg"

app = Flask(__name__, static_folder="assets", static_url_path="/assets")


def _conn():
    return db.connect()


def _langs():
    conn = _conn()
    try:
        return [item["code"] for item in db.languages(conn)]
    finally:
        conn.close()


def _html(html, status=200, max_age=300):
    resp = Response(html, status=status, mimetype="text/html; charset=utf-8")
    resp.headers["Content-Language"] = "ar"
    resp.headers["Cache-Control"] = "public, max-age=%d" % max_age
    return resp


def _render(lang, page_key, status=200):
    conn = _conn()
    try:
        html = renderer.render_page(conn, lang, page_key, BASE_URL, mode="app", css_href=CSS, favicon_href=FAVICON)
    finally:
        conn.close()
    return _html(html, status=status)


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
    return _html(html, status=404, max_age=0)


@app.errorhandler(500)
def server_error(_error):
    return not_found(_error)


if __name__ == "__main__":
    app.run(debug=True)
