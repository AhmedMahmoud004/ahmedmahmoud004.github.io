
# ---------------- المقالات: صفحات عامة ----------------

@app.route("/<lang>/articles", methods=["GET"])
def articles_list_page(lang):
    if lang not in _langs():
        abort(404)
    ui = _ui(lang)
    rows = articles.list_articles(lang=lang, only_published=True)
    body = articles.public_list_body(ui, rows)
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
    return [(row["code"], "%s — %s" % (row["native_name"], row["english_name"])) for row in rows]


@app.before_request
def _load_secret():
    if not app.secret_key:
        app.secret_key = articles.session_secret() or "temporary-key-until-admin-setup"


@app.route("/admin/setup", methods=["GET", "POST"])
def admin_setup():
    """ضبط كلمة السر مرة واحدة فقط، بمفتاح مؤقت يُحذف بعد الاستخدام."""
    if articles.admin_exists():
        abort(404)
    nonce_file = os.path.join(INSTANCE_DIR, "setup_nonce2.txt")
    try:
        with open(nonce_file, encoding="utf-8") as fh:
            expected = fh.read().strip()
    except OSError:
        abort(404)
    if (request.args.get("k") or "").strip() != expected:
        abort(404)
    message = ""
    if request.method == "POST":
        password = request.form.get("password") or ""
        confirm = request.form.get("password2") or ""
        if len(password) < 12:
            message = "كلمة السر قصيرة: ١٢ حرفًا على الأقل."
        elif password != confirm:
            message = "الكلمتان غير متطابقتين."
        else:
            articles.set_admin_password(password)
            try:
                os.remove(nonce_file)
            except OSError:
                pass
            app.secret_key = articles.session_secret() or app.secret_key
            return redirect("/admin/login")
    body = """%(message)s
<form class="site-form" method="post">
  <p><label for="password">كلمة السر الجديدة</label>
  <input id="password" name="password" type="password" required minlength="12" autocomplete="new-password" aria-describedby="pw-help"></p>
  <p id="pw-help" class="hint">١٢ حرفًا على الأقل.</p>
  <p><label for="password2">تأكيد كلمة السر</label>
  <input id="password2" name="password2" type="password" required minlength="12" autocomplete="new-password"></p>
  <p><button type="submit">حفظ كلمة السر</button></p>
</form>""" % {
        "message": (
            '<p class="form-error" role="alert">%s</p>' % escape(message)
            if message
            else ""
        )
    }
    return _admin_html(articles.admin_layout("ضبط كلمة سر اللوحة", body))


@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if not articles.admin_exists():
        abort(404)
    ip = _client_ip()
    if request.method == "POST":
        if not _check_csrf():
            return _admin_html(
                articles.login_form(_csrf(), error="انتهت صلاحية النموذج، أعد المحاولة."), 400
            )
        if not articles.login_allowed(ip):
            return _admin_html(
                articles.login_form(
                    _csrf(), error="محاولات كثيرة. انتظر ربع ساعة ثم حاول مرة أخرى."
                ),
                429,
            )
        password = request.form.get("password") or ""
        if articles.verify_password(password):
            articles.clear_login_failures(ip)
            session.clear()
            session["admin"] = True
            session["csrf"] = secrets.token_urlsafe(32)
            session.permanent = True
            return redirect("/admin")
        articles.record_login_failure(ip)
        return _admin_html(
            articles.login_form(_csrf(), error="كلمة السر غير صحيحة."), 401
        )
    return _admin_html(articles.login_form(_csrf()))


@app.route("/admin/logout", methods=["POST"])
def admin_logout():
    if not _check_csrf():
        abort(400)
    session.clear()
    return redirect("/admin/login")


@app.route("/admin", methods=["GET"])
def admin_home():
    if not _is_admin():
        return redirect("/admin/login")
    rows = articles.list_articles()
    notice = ""
    if request.args.get("saved"):
        notice = "تم الحفظ."
    elif request.args.get("deleted"):
        notice = "تم الحذف."
    return _admin_html(articles.articles_list(rows, _csrf(), notice=notice))


@app.route("/admin/articles/new", methods=["GET", "POST"])
def admin_article_new():
    if not _is_admin():
        return redirect("/admin/login")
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
        return redirect("/admin/login")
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
        return redirect("/admin/login")
    article = articles.get_article(article_id)
    if not article:
        abort(404)
    if request.method == "POST":
        if not _check_csrf():
            abort(400)
        articles.delete_article(article_id)
        return redirect("/admin?deleted=1")
    return _admin_html(articles.delete_confirm(article, _csrf()))
