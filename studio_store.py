# -*- coding: utf-8 -*-
"""مخزن كتابات الاستوديو: مسودات خاصة افتراضيًا، ولا يُنشر إلا ما يختاره صاحب الحساب.

الجدول في site.db نفسه حتى تنتشر الكتابات العامة مع النشر التلقائي، أما المسودات
فلا تُعرض في أي صفحة عامة ولا في خريطة الموقع.
"""
import datetime
import os
import sqlite3
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(HERE, "site.db")

SCHEMA = """
CREATE TABLE IF NOT EXISTS studio_posts (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    lang       TEXT NOT NULL DEFAULT 'ar',
    genre      TEXT NOT NULL,
    theory     TEXT NOT NULL,
    level      TEXT NOT NULL,
    idea       TEXT NOT NULL DEFAULT '',
    plan_html  TEXT NOT NULL DEFAULT '',
    status     TEXT NOT NULL DEFAULT 'draft',
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);
"""


def _now():
    return datetime.datetime.utcnow().replace(microsecond=0).isoformat() + "Z"


def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def ensure(conn):
    conn.executescript(SCHEMA)
    conn.commit()


def save(conn, lang, genre, theory, level, idea, plan_html):
    now = _now()
    cur = conn.execute(
        "INSERT INTO studio_posts (lang, genre, theory, level, idea, plan_html, status, created_at, updated_at)"
        " VALUES (?, ?, ?, ?, ?, ?, 'draft', ?, ?)",
        (lang, genre, theory, level, idea, plan_html, now, now),
    )
    conn.commit()
    return cur.lastrowid


def posts(conn, status=None):
    if status:
        return conn.execute(
            "SELECT * FROM studio_posts WHERE status = ? ORDER BY id DESC", (status,)
        ).fetchall()
    return conn.execute("SELECT * FROM studio_posts ORDER BY id DESC").fetchall()


def get(conn, post_id):
    return conn.execute("SELECT * FROM studio_posts WHERE id = ?", (post_id,)).fetchone()


def set_status(conn, post_id, status):
    if status not in ("draft", "public"):
        return False
    conn.execute(
        "UPDATE studio_posts SET status = ?, updated_at = ? WHERE id = ?",
        (status, _now(), post_id),
    )
    conn.commit()
    return True


def delete(conn, post_id):
    conn.execute("DELETE FROM studio_posts WHERE id = ?", (post_id,))
    conn.commit()
    return True


def public_posts(conn, lang=None):
    if lang:
        return conn.execute(
            "SELECT * FROM studio_posts WHERE status = 'public' AND lang = ? ORDER BY id DESC",
            (lang,),
        ).fetchall()
    return conn.execute(
        "SELECT * FROM studio_posts WHERE status = 'public' ORDER BY id DESC"
    ).fetchall()


def public_list_html(conn, lang, labels):
    rows = public_posts(conn, lang)
    if not rows:
        return '<p class="note">%s</p>' % escape(labels["empty"])
    parts = ['<ul class="link-list">']
    for row in rows:
        parts.append(
            '  <li><a href="/%s/writings/%d">%s</a> <span class="link-checked">%s</span></li>'
            % (escape(row["lang"]), row["id"], escape(row["idea"][:90] or row["genre"]), escape(row["created_at"][:10]))
        )
    parts.append("</ul>")
    return "\n".join(parts)
