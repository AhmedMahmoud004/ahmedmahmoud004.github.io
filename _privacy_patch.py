# -*- coding: utf-8 -*-
"""إشعار الخصوصية أعلى صفحة المساعد + حد طول الرسالة + منع المرفقات."""
import io

# 1) translations.py: دمج ui_extra في UI
p = "translations.py"
s = io.open(p, encoding="utf-8").read()
if "ui_extra" not in s:
    s = s.rstrip() + '''

# ---- إشعار الخصوصية ورسالة رفض الطول/المرفقات ----
from ui_extra import EXTRA as _UI_EXTRA  # noqa: E402

for _code, _extra in _UI_EXTRA.items():
    if _code not in UI:
        UI[_code] = dict(UI["en"])
    UI[_code].update(_extra)
'''
    io.open(p, "w", encoding="utf-8").write(s)
    print("translations.py patched")

# 2) renderer.py: إدراج الإشعار أعلى صفحة المساعد والأدوات
p = "renderer.py"
s = io.open(p, encoding="utf-8").read()
if "privacy-notice" not in s:
    anchor = '    for key, value in (extras or {}).items():\n        body_html = body_html.replace("{%s}" % key, str(value))\n'
    assert anchor in s
    add = anchor + '''
    if page_key in ("chat", "tools"):
        _notice = ui.get("chat_privacy", "")
        if _notice:
            body_html = body_html.replace(
                '<p class="lead">',
                '<p class="privacy-notice">%s</p>\\n<p class="lead">' % _notice,
                1,
            )
'''
    s = s.replace(anchor, add, 1)
    io.open(p, "w", encoding="utf-8").write(s)
    print("renderer.py patched")

# 3) flask_app.py: حد الطول + منع الملفات + maxlength
p = "flask_app.py"
s = io.open(p, encoding="utf-8").read()
if "MAX_QUESTION" not in s:
    s = s.replace(
        "CHAT_LIMIT_PER_HOUR = 20",
        "MAX_QUESTION = 1000  # أقصى طول لرسالة واحدة\nCHAT_LIMIT_PER_HOUR = 20",
        1,
    )
    s = s.replace(
        '<textarea id="q" name="q" rows="3" required aria-describedby="q-help">%s</textarea>',
        '<textarea id="q" name="q" rows="3" required maxlength="1000" aria-describedby="q-help">%s</textarea>',
        1,
    )
    old_chat = '    question = (request.form.get("q") or "").strip()[:1000]\n'
    new_chat = '''    raw = (request.form.get("q") or "").strip()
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
'''
    assert s.count(old_chat) == 2, s.count(old_chat)
    first = s.find(old_chat)
    s = s[:first] + new_chat + s[first + len(old_chat):]
    second = s.find(old_chat)
    assert second > 0
    new_tools = new_chat.replace('"chat",', '"tools",').replace(
        'error=ui["chat_reject"]),\n                "limit": CHAT_LIMIT_PER_HOUR,\n            },',
        'error=ui["chat_reject"])},',
    )
    s = s[:second] + new_tools + s[second + len(old_chat):]
    io.open(p, "w", encoding="utf-8").write(s)
    print("flask_app.py patched")

# 4) CSS: تنسيق الإشعار
p = "assets/style.source.css"
s = io.open(p, encoding="utf-8").read()
if "privacy-notice" not in s:
    s = s.rstrip() + '''

/* إشعار الخصوصية أعلى صفحة المساعد */
.privacy-notice {
  border-inline-start: 6px solid var(--accent, #ffd166);
  padding: 0.75rem 1rem;
  margin: 0 0 1.25rem;
  font-weight: 700;
  line-height: 1.7;
}
'''
    io.open(p, "w", encoding="utf-8").write(s)
    print("css patched")
