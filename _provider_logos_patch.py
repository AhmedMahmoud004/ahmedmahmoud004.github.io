# -*- coding: utf-8 -*-
"""ملاحظة المزوّد المتاح + أيقونة محايدة موحّدة بدل الشعارات غير الرسمية + تحذير README."""
import io

# 1) translations.py: دمج ملاحظة المزوّد
p = "translations.py"
s = io.open(p, encoding="utf-8").read()
if "ui_extra2" not in s:
    s = s.rstrip() + '''

from ui_extra2 import PROVIDER_NOTE as _PROVIDER_NOTE  # noqa: E402

for _code, _note in _PROVIDER_NOTE.items():
    if _code not in UI:
        UI[_code] = dict(UI["en"])
    UI[_code]["provider_note"] = _note
'''
    io.open(p, "w", encoding="utf-8").write(s)
    print("translations.py + provider note")

# 2) renderer.py: طباعة الملاحظة تحت إشعار الخصوصية
p = "renderer.py"
s = io.open(p, encoding="utf-8").read()
if "provider_note" not in s:
    old = '''    if page_key in ("chat", "tools"):
        _notice = ui.get("chat_privacy", "")
        if _notice:
            body_html = body_html.replace(
                '<p class="lead">',
                '<p class="privacy-notice">%s</p>\\n<p class="lead">' % _notice,
                1,
            )
'''
    new = '''    if page_key in ("chat", "tools"):
        _notice = ui.get("chat_privacy", "")
        if _notice:
            _extra_html = '<p class="privacy-notice">%s</p>' % _notice
            _provider = ui.get("provider_note", "")
            if page_key == "chat" and _provider:
                _extra_html += '\\n<p class="hint provider-note">%s</p>' % _provider
            body_html = body_html.replace(
                '<p class="lead">', _extra_html + '\\n<p class="lead">', 1
            )
'''
    assert old in s
    s = s.replace(old, new, 1)
    io.open(p, "w", encoding="utf-8").write(s)
    print("renderer.py + provider note")

# 3) أيقونة محايدة للخدمات اللي شعارها غير رسمي
GENERIC = {
    "copilot.svg", "deepseek.svg", "grok.svg", "huggingface.svg", "mistral.svg",
}
p = "renderer.py"
s = io.open(p, encoding="utf-8").read()
if "generic.svg" not in s:
    old = '''        rows.append(
            '  <li class="tool-card">\\n'
            '    <img src="/assets/logos/%s" alt="%s" width="48" height="48" loading="lazy" decoding="async">\\n'
            '    <h3><span lang="en" dir="ltr">%s</span></h3>\\n'
            '    %s\\n'
            '    <p>%s</p>\\n'
            '    <p><a class="contact-link" href="%s" rel="noopener">%s</a></p>\\n'
            '  </li>'
            % (icon, alt, name, vendor_html, desc, url, ui.get("tools_open", "Open"))
        )'''
    new = '''        if icon in GENERIC_LOGOS:
            # لا يوجد شعار رسمي: أيقونة محايدة، والاسم مكتوب نصًا بجانبها
            icon_html = (
                '    <img src="/assets/logos/generic.svg" alt="" width="48" height="48"'
                ' loading="lazy" decoding="async">\\n'
            )
        else:
            icon_html = (
                '    <img src="/assets/logos/%s" alt="%s" width="48" height="48"'
                ' loading="lazy" decoding="async">\\n' % (icon, alt)
            )
        rows.append(
            '  <li class="tool-card">\\n'
            '%s'
            '    <h3><span lang="en" dir="ltr">%s</span></h3>\\n'
            '    %s\\n'
            '    <p>%s</p>\\n'
            '    <p><a class="contact-link" href="%s" rel="noopener">%s</a></p>\\n'
            '  </li>'
            % (icon_html, name, vendor_html, desc, url, ui.get("tools_open", "Open"))
        )'''
    assert old in s
    s = s.replace(old, new, 1)
    s = s.replace(
        "def tools_list_html(ui, lang=\"ar\"):",
        'GENERIC_LOGOS = {\n    "copilot.svg",\n    "deepseek.svg",\n    "grok.svg",\n    "huggingface.svg",\n    "mistral.svg",\n}\n\n\ndef tools_list_html(ui, lang="ar"):',
        1,
    )
    io.open(p, "w", encoding="utf-8").write(s)
    print("renderer.py + generic icon")

# 4) README: تحذير المفاتيح
p = "README.md"
s = io.open(p, encoding="utf-8").read()
if "instance/" not in s.split("## البناء")[0] or "تحذير" not in s:
    warn = '''
## تحذير: المفاتيح والأسرار

**لا تضع أي مفتاح API أو كلمة سر أو توكن في هذا المستودع.** كود السيرفر هنا عام ومقصود أن يكون عامًا، لكن المفاتيح تُقرأ وقت التشغيل من متغيّرات البيئة أو من مجلد `instance/` على السيرفر فقط (`instance/ai_key.txt` لمفتاح Gemini)، ومجلد `instance/` مستثنى في `.gitignore` ولا يدخل المستودع. من ينسخ المشروع يضع مفتاحه بنفسه في `instance/` على سيرفره.
'''
    marker = "## البناء"
    s = s.replace(marker, warn.strip() + "\n\n" + marker, 1)
    io.open(p, "w", encoding="utf-8").write(s)
    print("README warning added")
