# -*- coding: utf-8 -*-
"""شاشات لوحة إدارة المحتوى: HTML عادي بلا اعتماد على جافاسكربت."""
from html import escape

import articles
import cms


def _e(value):
    return escape(str(value if value is not None else ""))


def _notice(text, error=False):
    if not text:
        return ""
    cls = "form-error" if error else "form-notice"
    return '<p class="%s" role="%s">%s</p>' % (cls, "alert" if error else "status", _e(text))


def _errors(errors):
    if not errors:
        return ""
    items = "".join("<li>%s</li>" % _e(e) for e in errors)
    return '<div class="form-error" role="alert"><p>لازم تصلّح الحاجات دي:</p><ul>%s</ul></div>' % items


def pages_list(rows, csrf, notice=""):
    parts = [
        "<p>هنا كل الصفحات اللي بتنشئها من اللوحة. الصفحات المنشورة بس هي اللي تظهر في الموقع وفي الخريطة.</p>",
        '<p><a class="contact-link primary" href="/admin/pages/new">صفحة جديدة</a></p>',
    ]
    if not rows:
        parts.append("<p>مافيش صفحات لسه. ابدأ بـ«صفحة جديدة».</p>")
    else:
        for row in rows:
            status = "منشورة" if row["status"] == "published" else "مسودة"
            parts.append(
                '<section class="admin-card" aria-labelledby="p%d">'
                '<h2 id="p%d">%s</h2>'
                "<p>اللغة: %s — المسار: <bdi dir=\"ltr\">/%s/p/%s</bdi> — الحالة: %s</p>"
                "<ul class=\"admin-actions\">"
                '<li><a href="/admin/pages/%d/edit">تعديل الصفحة ومكوّناتها</a></li>'
                '<li><a href="/%s/p/%s">معاينة</a></li>'
                '<li><a href="/admin/pages/%d/delete">حذف</a></li>'
                "</ul></section>"
                % (
                    row["id"], row["id"], _e(row["title"]),
                    _e(row["lang"]), _e(row["lang"]), _e(row["slug"]), status,
                    row["id"], _e(row["lang"]), _e(row["slug"]), row["id"],
                )
            )
    body = _notice(notice) + "\n".join(parts)
    return articles.admin_layout("الصفحات", body, nav=articles.admin_nav(csrf))


def page_form(row, langs, csrf, errors=None, notice=""):
    row = row or {}
    options = "".join(
        '<option value="%s"%s>%s</option>'
        % (_e(code), " selected" if (row.get("lang") or "ar") == code else "", _e(label))
        for code, label in langs
    )
    status = row.get("status") or "draft"
    body = """
%s
%s
<form method="post" action="%s" class="admin-form">
  <input type="hidden" name="csrf" value="%s">
  <p><label for="lang">اللغة</label><br>
     <select id="lang" name="lang" required aria-describedby="lang-hint">%s</select><br>
     <span id="lang-hint" class="note">كل صفحة بلغة واحدة. لو عايز نفس الصفحة بلغتين، اعملها مرتين.</span></p>
  <p><label for="title">العنوان</label><br>
     <input id="title" name="title" type="text" required value="%s" aria-describedby="title-hint"><br>
     <span id="title-hint" class="note">العنوان بيظهر كعنوان رئيسي في الصفحة وكاسم في قوائم الموقع.</span></p>
  <p><label for="slug">المسار في العنوان</label><br>
     <input id="slug" name="slug" type="text" value="%s" dir="ltr" aria-describedby="slug-hint"><br>
     <span id="slug-hint" class="note">حروف إنجليزية صغيرة وشرطات، مثال: accessibility-guide. لو سيبته فاضي هيتولد من العنوان.</span></p>
  <p><label for="description">وصف قصير</label><br>
     <input id="description" name="description" type="text" value="%s" aria-describedby="desc-hint"><br>
     <span id="desc-hint" class="note">سطر واحد يظهر تحت العنوان وفي نتائج البحث.</span></p>
  <fieldset>
    <legend>الحالة</legend>
    <p><label><input type="radio" name="status" value="draft"%s> مسودة (مش ظاهرة في الموقع)</label></p>
    <p><label><input type="radio" name="status" value="published"%s> منشورة (ظاهرة في الموقع وخريطة الموقع)</label></p>
  </fieldset>
  <p><button type="submit">حفظ الصفحة</button></p>
</form>
""" % (
        _notice(notice),
        _errors(errors or []),
        "/admin/pages/%d/edit" % row["id"] if row.get("id") else "/admin/pages/new",
        _e(csrf),
        options,
        _e(row.get("title", "")),
        _e(row.get("slug", "")),
        _e(row.get("description", "")),
        " checked" if status == "draft" else "",
        " checked" if status == "published" else "",
    )
    title = "تعديل صفحة" if row.get("id") else "صفحة جديدة"
    return articles.admin_layout(title, body, nav=articles.admin_nav(csrf))


def block_rows(blocks):
    if not blocks:
        return "<p>مافيش مكوّنات في الصفحة دي لسه. زوّد أول مكوّن من الفورم تحت.</p>"
    parts = []
    for block in blocks:
        label = cms.KINDS.get(block["kind"], block["kind"])
        preview = (block["text"] or block["url"] or "").strip().replace("\n", " ")
        if len(preview) > 90:
            preview = preview[:90] + "…"
        parts.append(
            '<li class="admin-block"><p><strong>%s</strong> — %s</p>'
            "<p class=\"admin-actions\">"
            '<a href="/admin/blocks/%d/move?dir=up">طلع</a> '
            '<a href="/admin/blocks/%d/move?dir=down">نزّل</a> '
            '<a href="/admin/blocks/%d/delete">حذف</a>'
            "</p></li>"
            % (_e(label), _e(preview), block["id"], block["id"], block["id"])
        )
    return '<ol class="admin-blocks">%s</ol>' % "".join(parts)


def blocks_editor(page_row, blocks, media_rows, csrf, notice="", errors=None):
    media_options = "".join(
        '<option value="/assets/media/%s">%s</option>' % (_e(m["filename"]), _e(m["name"]))
        for m in media_rows
    ) or '<option value="">— ارفع صورة من مكتبة الوسائط الأول —</option>'
    kind_options = "".join(
        '<option value="%s">%s</option>' % (_e(key), _e(label)) for key, label in cms.KINDS.items()
    )
    body = """
%s
%s
<p><a href="/admin/pages">رجوع إلى قائمة الصفحات</a> — <a href="/%s/p/%s">معاينة الصفحة</a></p>
<h2>مكوّنات الصفحة</h2>
%s
<h2>إضافة مكوّن</h2>
<form method="post" action="/admin/pages/%d/blocks" class="admin-form">
  <input type="hidden" name="csrf" value="%s">
  <p><label for="kind">نوع المكوّن</label><br>
     <select id="kind" name="kind" required>%s</select></p>
  <p><label for="text">النص</label><br>
     <textarea id="text" name="text" rows="3" aria-describedby="text-hint"></textarea><br>
     <span id="text-hint" class="note">للعناوين والفقرة والقائمة والرابط. في القائمة كل سطر عنصر.</span></p>
  <p><label for="url">الرابط أو مسار الصورة</label><br>
     <input id="url" name="url" type="text" dir="ltr" aria-describedby="url-hint"><br>
     <span id="url-hint" class="note">للصور والأيقونات والروابط والفيديو وملفات التنزيل.</span></p>
  <p><label for="media">اختيار صورة من المكتبة</label><br>
     <select id="media" name="media_choice" aria-describedby="media-hint">%s</select><br>
     <span id="media-hint" class="note">لو اخترت صورة هنا، هتتحط في خانة الرابط تلقائيًا لما تحفظ.</span></p>
  <p><label for="alt">الوصف البديل للصورة</label><br>
     <input id="alt" name="alt" type="text" aria-describedby="alt-hint"><br>
     <span id="alt-hint" class="note">إلزامي لأي صورة أو أيقونة: وصف قصير يقول إيه اللي في الصورة.</span></p>
  <p><label for="level">مستوى العنوان</label><br>
     <select id="level" name="level">
       <option value="2">عنوان قسم (h2)</option>
       <option value="3">عنوان فرعي (h3)</option>
       <option value="4">عنوان أصغر (h4)</option>
     </select></p>
  <p><button type="submit">إضافة المكوّن</button></p>
</form>
""" % (
        _notice(notice),
        _errors(errors or []),
        _e(page_row["lang"]),
        _e(page_row["slug"]),
        block_rows(blocks),
        page_row["id"],
        _e(csrf),
        kind_options,
        media_options,
    )
    return articles.admin_layout(
        "مكوّنات: %s" % page_row["title"], body, nav=articles.admin_nav(csrf)
    )


def delete_confirm(kind_label, name, action, csrf, page_id=None):
    body = """
<p>هتحذف %s: <strong>%s</strong>.</p>
<p>الحذف نهائي. لو متأكد، اكتب كلمة «حذف» في الخانة واضغط الزر.</p>
<form method="post" action="%s" class="admin-form">
  <input type="hidden" name="csrf" value="%s">
  <p><label for="confirm">اكتب «حذف» للتأكيد</label><br>
     <input id="confirm" name="confirm" type="text" required autocomplete="off"></p>
  <p><button type="submit">احذف نهائي</button></p>
</form>
<p><a href="%s">رجوع من غير حذف</a></p>
""" % (
        _e(kind_label),
        _e(name),
        _e(action),
        _e(csrf),
        "/admin/pages/%d/edit" % page_id if page_id else "/admin/pages",
    )
    return articles.admin_layout("تأكيد الحذف", body, nav=articles.admin_nav(csrf))


def media_screen(rows, csrf, notice="", errors=None):
    items = []
    for row in rows:
        items.append(
            '<li class="admin-block"><p>%s — <bdi dir="ltr">%s</bdi> — %d كيلوبايت</p>'
            '<p class="admin-actions">المسار: <bdi dir="ltr">/assets/media/%s</bdi> '
            '<a href="/admin/media/%d/delete">حذف</a></p></li>'
            % (
                _e(row["name"]),
                _e(row["filename"]),
                round((row["bytes"] or 0) / 1024),
                _e(row["filename"]),
                row["id"],
            )
        )
    body = """
%s
%s
<p>الصور والأيقونات اللي ترفعها هنا متاحة لكل الصفحات. الحد ٣ ميجابايت، والأنواع: png وjpg وwebp وsvg وgif.</p>
<form method="post" action="/admin/media" enctype="multipart/form-data" class="admin-form">
  <input type="hidden" name="csrf" value="%s">
  <p><label for="file">ملف الصورة</label><br>
     <input id="file" name="file" type="file" accept="image/*" required></p>
  <p><label for="alt">الوصف البديل</label><br>
     <input id="alt" name="alt" type="text" aria-describedby="alt-hint"><br>
     <span id="alt-hint" class="note">وصف قصير للصورة، هيتحفظ معها ويسهل استخدامها بعدين.</span></p>
  <p><button type="submit">ارفع الصورة</button></p>
</form>
<h2>الصور المرفوعة</h2>
%s
""" % (
        _notice(notice),
        _errors(errors or []),
        _e(csrf),
        '<ul class="admin-list">%s</ul>' % "".join(items) if items else "<p>مافيش صور لسه.</p>",
    )
    return articles.admin_layout("مكتبة الوسائط", body, nav=articles.admin_nav(csrf))


def nav_screen(items, csrf, notice="", errors=None):
    def section(slot, heading):
        rows = [i for i in items if i["slot"] == slot]
        if not rows:
            listing = "<p>مافيش روابط في القائمة دي.</p>"
        else:
            listing = '<ol class="admin-list">%s</ol>' % "".join(
                '<li class="admin-block"><p>%s — <bdi dir="ltr">%s</bdi></p>'
                '<p class="admin-actions">'
                '<a href="/admin/nav/%d/move?dir=up">طلع</a> '
                '<a href="/admin/nav/%d/move?dir=down">نزّل</a> '
                '<a href="/admin/nav/%d/delete">حذف</a></p></li>'
                % (_e(r["label"]), _e(r["href"]), r["id"], r["id"], r["id"])
                for r in rows
            )
        return (
            "<h2>%s</h2>%s"
            '<form method="post" action="/admin/nav" class="admin-form">'
            '<input type="hidden" name="csrf" value="%s">'
            '<input type="hidden" name="slot" value="%s">'
            '<p><label for="label-%s">اسم الرابط في %s</label><br>'
            '<input id="label-%s" name="label" type="text" required></p>'
            '<p><label for="href-%s">العنوان اللي يفتحه</label><br>'
            '<input id="href-%s" name="href" type="text" dir="ltr" required placeholder="/ar/p/my-page"></p>'
            "<p><button type=\"submit\">ضيف الرابط</button></p></form>"
            % (heading, listing, _e(csrf), _e(slot), slot, heading, slot, slot, slot)
        )

    body = _notice(notice) + _errors(errors or []) + section("header", "قائمة الهيدر") + section("footer", "قائمة الفوتر")
    return articles.admin_layout("ترتيب القوائم", body, nav=articles.admin_nav(csrf))


def log_screen(rows):
    if not rows:
        return articles.admin_layout("سجل التغييرات", "<p>مافيش تغييرات مسجّلة لسه.</p>")
    items = "".join(
        '<li class="admin-block"><p><bdi dir="ltr">%s</bdi> — %s</p><p>%s</p></li>'
        % (_e(r["ts"]), _e(r["summary"]), _e(r["target"]))
        for r in rows
    )
    body = "<p>آخر ١٠٠ عملية في اللوحة، الأحدث الأول.</p><ul class=\"admin-list\">%s</ul>" % items
    return articles.admin_layout("سجل التغييرات", body)


def danger_screen(csrf, counts, notice=""):
    body = """
%s
<p>هذه المنطقة للحذف الجماعي. كل عملية هنا نهائية ومفيش رجوع، ومحتاجة كتابة «حذف نهائي» بالنص.</p>
<h2>حذف كل كتابات الاستوديو</h2>
<p>عدد الكتابات المحفوظة: %d (منها المنشور والمسودات).</p>
<form method="post" action="/admin/danger/studio" class="admin-form">
  <input type="hidden" name="csrf" value="%s">
  <p><label for="confirm-studio">اكتب «حذف نهائي» للتأكيد</label><br>
     <input id="confirm-studio" name="confirm" type="text" required autocomplete="off"></p>
  <p><button type="submit">احذف كل الكتابات نهائي</button></p>
</form>
<h2>حذف كل صفحات اللوحة</h2>
<p>عدد الصفحات: %d. الصفحات اللي بتنشئها من لوحة الإدارة فقط، مش صفحات الموقع الأصلية.</p>
<form method="post" action="/admin/danger/pages" class="admin-form">
  <input type="hidden" name="csrf" value="%s">
  <p><label for="confirm-pages">اكتب «حذف نهائي» للتأكيد</label><br>
     <input id="confirm-pages" name="confirm" type="text" required autocomplete="off"></p>
  <p><button type="submit">احذف كل الصفحات نهائي</button></p>
</form>
""" % (_notice(notice), counts.get("posts", 0), _e(csrf), counts.get("pages", 0), _e(csrf))
    return articles.admin_layout("حذف جماعي", body, nav=articles.admin_nav(csrf))
