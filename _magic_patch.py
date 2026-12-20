# -*- coding: utf-8 -*-
"""تحويل دخول اللوحة إلى رابط سحري بالبريد + 403 بدون جلسة."""
import io
import re

p = "flask_app.py"
s = io.open(p, encoding="utf-8").read()

s = s.replace("import ai_chat\nimport articles\nimport db\nimport renderer",
              "import ai_chat\nimport articles\nimport db\nimport mailer\nimport renderer", 1)

if 'ADMIN_EMAIL' not in s:
    s = s.replace('BASE_URL = "https://ahmedmahmoud2005.pythonanywhere.com"',
                  'BASE_URL = "https://ahmedmahmoud2005.pythonanywhere.com"\nADMIN_EMAIL = "almhtrflltqnyt96@gmail.com"', 1)

# احذف مسار الإعداد بكلمة السر ومسار الدخول القديم
start = s.find('@app.route("/admin/setup"')
end = s.find('@app.route("/admin/login"')
assert start != -1 and end != -1 and start < end
s = s[:start] + s[end:]

# استبدل مسار الدخول
start = s.find('@app.route("/admin/login"')
end = s.find('@app.route("/admin/logout"')
assert start != -1 and end != -1
new_login = '''@app.route("/admin/login", methods=["GET", "POST"])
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
    app.permanent_session_lifetime = timedelta(days=30)
    return redirect("/admin")


'''
s = s[:start] + new_login + s[end:]

# أي مسار إداري بدون جلسة = 403
s = s.replace('''    if not _is_admin():
        return redirect("/admin/login")''', '''    if not _is_admin():
        abort(403)''')

# مسار مؤقت لاستقبال مفتاح Resend (يُحذف بعد الاختبار)
if "_setkey" not in s:
    s = s.rstrip() + '''


@app.route("/_setkey/<nonce>", methods=["POST"])
def _setkey(nonce):
    nonce_file = os.path.join(INSTANCE_DIR, "setkey_nonce.txt")
    try:
        with open(nonce_file, encoding="utf-8") as fh:
            expected = fh.read().strip()
    except OSError:
        abort(404)
    if not expected or nonce != expected:
        abort(404)
    try:
        data = json.loads(request.get_data() or b"{}")
    except ValueError:
        abort(400)
    key = (data.get("resend") or "").strip()
    if not key.startswith("re_"):
        return {"ok": False}, 400
    with open(os.path.join(INSTANCE_DIR, "resend_key.txt"), "w", encoding="utf-8") as fh:
        fh.write(key)
    os.remove(nonce_file)
    return {"ok": True, "mailer_configured": mailer.configured()}
'''
io.open(p, "w", encoding="utf-8").write(s)
print("flask patched")
