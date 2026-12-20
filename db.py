# -*- coding: utf-8 -*-
"""قراءة المحتوى من قاعدة بيانات SQLite المشتركة بين النسختين."""
import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site.db")


def connect(path=None):
    conn = sqlite3.connect(path or DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def languages(conn):
    return [
        dict(row)
        for row in conn.execute(
            "SELECT code, dir, native_name AS native, english_name AS english"
            " FROM languages ORDER BY position"
        )
    ]


def language(conn, code):
    row = conn.execute(
        "SELECT code, dir, native_name AS native, english_name AS english"
        " FROM languages WHERE code = ?",
        (code,),
    ).fetchone()
    return dict(row) if row else None


def setting(conn, key):
    row = conn.execute("SELECT value FROM settings WHERE key = ?", (key,)).fetchone()
    return row["value"] if row else None


def default_language(conn):
    return setting(conn, "default_language") or "ar"


def ui(conn, lang):
    return {
        row["key"]: row["value"]
        for row in conn.execute("SELECT key, value FROM ui_strings WHERE lang = ?", (lang,))
    }


def page(conn, lang, page_key):
    row = conn.execute(
        "SELECT title, description, body FROM pages WHERE lang = ? AND page_key = ?",
        (lang, page_key),
    ).fetchone()
    if row is None:
        raise KeyError("%s/%s" % (lang, page_key))
    return dict(row)
