# -*- coding: utf-8 -*-
"""صفحة «افتح الموقع من موجّه الأوامر»: أوامر جاهزة لكل بيئة وملفات تنزيل."""
from html import escape

SITE = "https://ahmedmahmoud2005.pythonanywhere.com/ar/"
DL = "/assets/dl/"

T = {
    "ar": {
        "h1": "افتح الموقع من موجّه الأوامر",
        "lead": "أوامر جاهزة تفتح الموقع من سطر الأوامر في كل بيئة، وملفات تنزيل تعمل بأمر واحد. كل أمر في سطر مستقل، تقدر تحدده وتنسخه.",
        "note": "العنوان المستخدم في كل الأمثلة هو نسخة الموقع الكاملة. تقدر تستبدله بأي نسخة تانية من نسخ الموقع الأربعة.",
        "h_cmd": "ويندوز — موجّه الأوامر CMD",
        "h_ps": "ويندوز — باور شيل PowerShell",
        "h_wt": "ويندوز — Windows Terminal",
        "h_run": "ويندوز — نافذة التشغيل (Win+R)",
        "h_linux": "لينكس — bash أو zsh",
        "h_mac": "macOS",
        "h_text": "متصفحات نصية: Lynx و w3m",
        "h_dl": "ملفات التنزيل",
        "run_bat": "الملف الأساسي على ويندوز: اضغط عليه مرتين، أو اكتب مساره الكامل من أي مجلد (من داخل مجلد التنزيلات مثلا: egblindtech.bat). بيفتح المتصفح الافتراضي ويقفل نفسه.",
        "bat_note": "لو الملف فتح متصفح غير اللي تحبه، غيّر المتصفح الافتراضي من إعدادات ويندوز، أو استخدم أمر PowerShell بالأسفل.",
        "run_cmd": "نفس الفكرة لكن بامتداد CMD، لو نظامك أو سياسة جهازك بتمنع ملفات bat.",
        "run_ps": "ويندوز بيمنع تشغيل السكربتات المنزّلة افتراضيًا، فشغّل السطر ده (بيسمح بالملف ده مرة واحدة بس).",
        "run_sh": "على لينكس وماك: شغّله بـ sh، أو اعمله قابل للتنفيذ الأول.",
        "open_cmd": "نزّل الملف",
        "text_note": "الموقع مقروء بالكامل في المتصفحات النصية: المحتوى كله HTML عادي، والجافاسكربت بيحسّن التجربة بس مش شرط لقراءة الصفحة.",
        "back": "رجوع إلى الرئيسية",
    },
    "en": {
        "h1": "Open the site from the command line",
        "lead": "Ready-made commands that open the site from a terminal in every environment, plus one-click download files. Each command sits on its own line, ready to select and copy.",
        "note": "The address used in every example is the full site. You can replace it with any of the site's four copies.",
        "h_cmd": "Windows — Command Prompt (CMD)",
        "h_ps": "Windows — PowerShell",
        "h_wt": "Windows — Windows Terminal",
        "h_run": "Windows — Run dialog (Win+R)",
        "h_linux": "Linux — bash or zsh",
        "h_mac": "macOS",
        "h_text": "Text browsers: Lynx and w3m",
        "h_dl": "Download files",
        "run_bat": "The primary Windows file: double-click it, or type its full path from any folder (for example, inside your Downloads folder: egblindtech.bat). It opens your default browser and closes itself.",
        "bat_note": "If it opened a browser you did not want, change the default browser in Windows settings, or use the PowerShell command below.",
        "run_cmd": "The same thing with a CMD extension, for machines or policies that block .bat files.",
        "run_ps": "Windows blocks downloaded scripts by default, so run this line once (it allows this one file).",
        "run_sh": "On Linux and macOS: run it with sh, or make it executable first.",
        "open_cmd": "Download",
        "text_note": "The whole site reads in text browsers: the content is plain HTML, and JavaScript only improves the experience, it is not required to read a page.",
        "back": "Back to home",
    },
}


def _code(cmd, lang="en"):
    return ('<pre class="code" dir="ltr" tabindex="0"><code lang="%s" aria-label="%s">%s</code></pre>'
            % (lang, escape("command"), escape(cmd)))


def _section(title, blocks):
    return "<section>\n<h2>%s</h2>\n%s\n</section>" % (escape(title), "\n".join(blocks))


def page_body(ui=None, lang="ar"):
    t = T.get(lang) or T["en"]
    parts = ['<h1>%s</h1>' % escape(t["h1"]),
             '<p class="lead">%s</p>' % escape(t["lead"]),
             '<p class="hint">%s</p>' % escape(t["note"])]

    parts.append(_section(t["h_cmd"], [_code('start "" "%s"' % SITE)]))
    parts.append('<p class="hint">%s</p>' % escape(t["bat_note"]))
    parts.append(_section(t["h_ps"], [_code('Start-Process "%s"' % SITE)]))
    parts.append(_section(t["h_wt"], [_code("wt pwsh -NoExit -Command \"Start-Process '%s'\"" % SITE)]))
    parts.append(_section(t["h_run"], [_code(SITE)]))
    parts.append(_section(t["h_linux"], [_code('xdg-open "%s"' % SITE),
                                         _code('python3 -m webbrowser "%s"' % SITE)]))
    parts.append(_section(t["h_mac"], [_code('open "%s"' % SITE)]))
    parts.append(_section(t["h_text"], [_code("lynx %s" % SITE), _code("w3m %s" % SITE)]))
    parts.append('<p class="hint">%s</p>' % escape(t["text_note"]))

    downloads = [
        ("egblindtech.bat", "Windows (.bat) - primary", t["run_bat"], _code("egblindtech.bat")),
        ("egblindtech.cmd", "CMD", t["run_cmd"], _code("egblindtech.cmd")),
        ("egblindtech.ps1", "PowerShell", t["run_ps"],
         _code("powershell -ExecutionPolicy Bypass -File egblindtech.ps1")),
        ("egblindtech.sh", "Linux / macOS", t["run_sh"], _code("sh egblindtech.sh")),
    ]
    items = []
    for filename, label, how, example in downloads:
        items.append(
            '<li><h3>%s</h3>\n<p>%s</p>\n%s\n'
            '<p><a class="contact-link" href="%s%s" download>%s: %s</a></p></li>'
            % (escape(filename), escape(how), example, DL, filename, escape(t["open_cmd"]), escape(filename)))
    parts.append('<section>\n<h2>%s</h2>\n<ul class="tools-list">\n%s\n</ul>\n</section>'
                 % (escape(t["h_dl"]), "\n".join(items)))
    parts.append('<p><a href="{%s}">%s</a></p>' % ("home", escape(t["back"])))
    return "\n".join(parts)
