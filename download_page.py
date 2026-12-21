# -*- coding: utf-8 -*-
"""صفحة تحميل تطبيق أندرويد: تفاصيل الحزمة وخطوات التثبيت والتحذيرات."""
from html import escape

APK = "EgyptianBlindTechnology-1.1.apk"
APK_URL = "/assets/dl/" + APK
SIZE_BYTES = 17217
SHA256 = "68b62810b9a1e692172bdb48567fbc4bdd85ccc48fe8d91d3c247b98a788170f"

T = {
    "ar": {
        "h1": "تحميل تطبيق أندرويد",
        "lead": "تطبيق صغير يفتح موقع تكنولوجيا الكفيف المصري على أندرويد في نافذة مستقلة، من غير شريط عنوان ولا متصفح.",
        "details_h": "تفاصيل الحزمة",
        "f_name": "اسم الملف",
        "f_size": "الحجم",
        "f_version": "الإصدار",
        "f_min": "أقل إصدار أندرويد مدعوم",
        "f_perm": "الصلاحية الوحيدة",
        "f_perm_v": "الإنترنت فقط — التطبيق مش بيقرأ ملفاتك ولا الكاميرا ولا الموقع",
        "f_sha": "بصمة الملف (SHA-256)",
        "download": "نزّل ملف التطبيق",
        "steps_h": "خطوات التثبيت",
        "steps": [
            "اضغط زر «نزّل ملف التطبيق» فوق، وانتظر لما التنزيل يخلص.",
            "افتح إشعار التنزيل، أو افتح تطبيق «الملفات» ثم مجلد Downloads، واضغط على الملف EgyptianBlindTechnology-1.1.apk.",
            "لو أندرويد قال إن التثبيت من المصدر ده غير مسموح: اضغط «الإعدادات» في نفس الرسالة، وفعّل «السماح من هذا المصدر»، وبعدين ارجع.",
            "اضغط «تثبيت» وانتظر ثانية واحدة.",
            "لو ظهر تحذير Play Protect، اضغط «تثبيت على أي حال» أو «مزيد من التفاصيل» ثم «تثبيت على أي حال».",
            "بعد ما يخلص، اضغط «فتح» أو دوّر على أيقونة Egyptian Blind Technology في قائمة التطبيقات.",
        ],
        "warn_h": "قبل ما تثبّت، اعرف الحاجات دي",
        "warnings": [
            "مهم: الإصدار 1.1 موقّع بمفتاح جديد. لو كنت ثبّت الإصدار 1.0، امسحه الأول من الإعدادات وبعدين ثبّت 1.1، لأن أندرويد بيرفض التحديث لما مفتاح التوقيع يتغيّر. التطبيق ملهوش بيانات محفوظة، فمش هتخسر حاجة.",
            "التطبيق مش من متجر Google Play، فلازم تسمح بالتثبيت من مصدر غير معروف للمتصفح أو مدير الملفات اللي هتفتح بيه الملف. بعد التثبيت تقدر تقفل السماح ده تاني.",
            "Play Protect ممكن يعرض تحذير إن التطبيق غير معروف. ده طبيعي لأي تطبيق خارج المتجر.",
            "التطبيق موقّع بمفتاح خاص بينا (توقيع ذاتي) مش بشهادة من جهة معتمدة.",
            "أي تحديث مستقبلي لازم يتوقّع بنفس المفتاح. لو المفتاح ضاع، مش هيبقى ممكن تحدّث التطبيق عند اللي مثبتينه — لازم يتشال ويتثبت من جديد.",
            "التطبيق بيفتح نسخة الموقع من الإنترنت، فمحتاج اتصال بالإنترنت، ومش بيشتغل أوفلاين.",
        ],
        "note": "التطبيق بيستخدم WebView بتاع أندرويد، يعني نفس محتوى الموقع بالظبط، وكل إصلاحات الوصول بتنزل له تلقائيًا من غير تحديث للتطبيق.",
        "back": "رجوع إلى الرئيسية",
    },
    "en": {
        "h1": "Download the Android app",
        "lead": "A small app that opens the Egyptian Blind Technology site on Android in its own window, without a browser bar.",
        "details_h": "Package details",
        "f_name": "File name",
        "f_size": "Size",
        "f_version": "Version",
        "f_min": "Minimum Android version",
        "f_perm": "Only permission",
        "f_perm_v": "Internet only. The app does not read your files, camera or location.",
        "f_sha": "File fingerprint (SHA-256)",
        "download": "Download the app file",
        "steps_h": "Install steps",
        "steps": [
            "Press the download button above and wait for the file to finish downloading.",
            "Open the download notification, or open the Files app, then the Downloads folder, and tap EgyptianBlindTechnology-1.1.apk.",
            "If Android says installing from this source is not allowed: press Settings in that message, turn on Allow from this source, then go back.",
            "Press Install and wait a second.",
            "If Play Protect shows a warning, press Install anyway, or More details then Install anyway.",
            "When it finishes, press Open, or find the Egyptian Blind Technology icon in your app list.",
        ],
        "warn_h": "Before you install, know this",
        "warnings": [
            "Important: version 1.1 is signed with a new key. If you already installed 1.0, uninstall it from Settings first, then install 1.1; Android refuses an update when the signing key changes. The app stores no data, so nothing is lost.",
            "The app is not from Google Play, so you must allow installing from an unknown source for the browser or file manager that opens it. You can turn that permission off again after installing.",
            "Play Protect may show a warning that the app is unknown. That is normal for any app outside the store.",
            "The app is signed with our own private key (self-signed), not with a certificate from a recognised authority.",
            "Any future update must be signed with the same key. If the key is lost, installed copies can no longer be updated and must be removed and installed again.",
            "The app opens the live site, so it needs an internet connection and does not work offline.",
        ],
        "note": "The app uses the Android WebView, so it shows exactly the same content as the site, and every accessibility fix reaches it automatically without an app update.",
        "back": "Back to home",
    },
}


def page_body(ui=None, lang="ar"):
    t = T.get(lang) or T["en"]
    size = "%s بايت (%d كيلوبايت)" % ("{:,.0f}".format(SIZE_BYTES).replace(",", "٬"), round(SIZE_BYTES / 1024)) if lang == "ar" else "%s bytes (%d KB)" % ("{:,}".format(SIZE_BYTES), round(SIZE_BYTES / 1024))
    rows = [
        (t["f_name"], APK),
        (t["f_size"], size),
        (t["f_version"], "1.1"),
        (t["f_min"], "Android 5.0 (API 21)" if lang != "ar" else "أندرويد 5.0 (API 21)"),
        (t["f_perm"], t["f_perm_v"]),
        (t["f_sha"], SHA256),
    ]
    def value_html(key, value):
        if key == t["f_sha"]:
            return '<code dir="ltr">%s</code>' % escape(value)
        return '<bdi dir="ltr">%s</bdi>' % escape(value)

    detail_items = "".join("<li><strong>%s:</strong> %s</li>" % (escape(k), value_html(k, v))
                           for k, v in rows)
    steps = "".join("<li>%s</li>" % escape(x) for x in t["steps"])
    warnings = "".join("<li>%s</li>" % escape(x) for x in t["warnings"])
    return "\n".join([
        "<h1>%s</h1>" % escape(t["h1"]),
        '<p class="lead">%s</p>' % escape(t["lead"]),
        '<p><a class="contact-link primary" href="%s" download>%s (%s)</a></p>' % (APK_URL, escape(t["download"]), APK),
        '<section><h2>%s</h2><ul class="tools-list">%s</ul></section>' % (escape(t["details_h"]), detail_items),
        '<section><h2>%s</h2><ol class="tools-list">%s</ol></section>' % (escape(t["steps_h"]), steps),
        '<section><h2>%s</h2><ul class="tools-list">%s</ul></section>' % (escape(t["warn_h"]), warnings),
        '<p class="hint">%s</p>' % escape(t["note"]),
        '<p><a href="{home}">%s</a></p>' % escape(t["back"]),
    ])
