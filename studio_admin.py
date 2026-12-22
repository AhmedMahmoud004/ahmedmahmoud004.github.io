# -*- coding: utf-8 -*-
"""شاشات الاستوديو داخل لوحة التحكم: خاصة بصاحب الحساب فقط."""
from html import escape

import articles
import writing_studio


def _e(v):
    return escape(str(v if v is not None else ""))


def _label(items, key, lang="ar"):
    for item in items:
        if item[0] == key:
            return item[1] if lang == "ar" else item[2]
    return key


def studio_screen(lang, csrf, plan_html="", notice="", error=""):
    text = writing_studio.T.get(lang) or writing_studio.T["en"]
    body = []
    if notice:
        body.append('<p class="form-notice" role="status">%s</p>' % _e(notice))
    if error:
        body.append('<div class="form-error" role="alert"><p>%s</p></div>' % _e(error))
    body.append(
        '<p>الاستوديو خاص بحسابك: ما حدش يشوفه غيرك، وكل كتابة بتتخزن مسودة خاصة لحد ما تختار تنشرها.</p>'
    )
    body.append('<p><a href="/admin/studio/posts">كتاباتي المحفوظة</a></p>')
    if plan_html:
        body.append('<h2>خطة الكتابة المحفوظة</h2>')
        body.append(plan_html)
    body.append('<h2>اختيارات جديدة</h2>')
    body.append(writing_studio.form(lang).replace('action=""', 'action="/admin/studio"'))
    return articles.admin_layout("استوديو الكتابة", "\n".join(body), nav=articles.admin_nav(csrf))


def posts_screen(rows, csrf, notice=""):
    parts = []
    if notice:
        parts.append('<p class="form-notice" role="status">%s</p>' % _e(notice))
    parts.append('<p>المسودة خاصة ولا تظهر لأي حد. لما تختار «انشر» تظهر في صفحة الكتابات العامة بس.</p>')
    if not rows:
        parts.append("<p>مافيش كتابات محفوظة لسه. ابدأ من <a href=\"/admin/studio\">الاستوديو</a>.</p>")
    for row in rows:
        state = "عامة" if row["status"] == "public" else "خاصة (مسودة)"
        parts.append(
            '<section class="admin-card" aria-labelledby="sp%d">'
            '<h2 id="sp%d">%s</h2>'
            "<p>%s — %s — %s — الحالة: %s</p>"
            '<p class="admin-actions">'
            '<a href="/admin/studio/posts/%d">اعرض</a> '
            "%s"
            '<a href="/admin/studio/posts/%d/delete">احذف</a>'
            "</p></section>"
            % (
                row["id"], row["id"],
                _e((row["idea"] or "")[:70] or _label(writing_studio.GENRES, row["genre"])),
                _e(_label(writing_studio.GENRES, row["genre"])),
                _e(_label(writing_studio.THEORIES, row["theory"])),
                _e(_label(writing_studio.LEVELS, row["level"])),
                state,
                row["id"],
                ('<form method="post" action="/admin/studio/posts/%d/unpublish" class="inline-form">'
                 '<input type="hidden" name="csrf" value="%s"><button type="submit">اخفِها</button></form> '
                 % (row["id"], _e(csrf)))
                if row["status"] == "public"
                else ('<form method="post" action="/admin/studio/posts/%d/publish" class="inline-form">'
                      '<input type="hidden" name="csrf" value="%s"><button type="submit">انشر</button></form> '
                      % (row["id"], _e(csrf))),
                row["id"],
            )
        )
    return articles.admin_layout("كتاباتي", "\n".join(parts), nav=articles.admin_nav(csrf))


def post_screen(row, csrf):
    state = "عامة" if row["status"] == "public" else "خاصة (مسودة)"
    body = [
        "<p>الحالة: %s</p>" % _e(state),
        row["plan_html"],
        '<p><a href="/admin/studio/posts">رجوع إلى كتاباتي</a></p>',
    ]
    return articles.admin_layout("كتابة محفوظة", "\n".join(body), nav=articles.admin_nav(csrf))


def delete_confirm(row, csrf):
    body = (
        "<p>هتحذف الكتابة رقم %d نهائيًا.</p>"
        '<form method="post" action="/admin/studio/posts/%d/delete" class="admin-form">'
        '<input type="hidden" name="csrf" value="%s">'
        '<p><label for="confirm">اكتب «حذف» للتأكيد</label><br>'
        '<input id="confirm" name="confirm" type="text" required autocomplete="off"></p>'
        '<p><button type="submit">احذف نهائي</button></p></form>'
        '<p><a href="/admin/studio/posts">رجوع</a></p>'
        % (row["id"], row["id"], _e(csrf))
    )
    return articles.admin_layout("تأكيد الحذف", body, nav=articles.admin_nav(csrf))
