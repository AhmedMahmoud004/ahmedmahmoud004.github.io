# -*- coding: utf-8 -*-
"""يبني قاعدة البيانات site.db من ملف النصوص translations.py.

التشغيل: python3 build_db.py
الجداول: languages، settings، ui_strings، pages.
"""
import os
import sqlite3

import translations as T

HERE = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(HERE, "site.db")

SCHEMA = """
DROP TABLE IF EXISTS languages;
DROP TABLE IF EXISTS settings;
DROP TABLE IF EXISTS ui_strings;
DROP TABLE IF EXISTS pages;

CREATE TABLE languages (
    code         TEXT PRIMARY KEY,
    dir          TEXT NOT NULL,
    native_name  TEXT NOT NULL,
    english_name TEXT NOT NULL,
    position     INTEGER NOT NULL
);

CREATE TABLE settings (
    key   TEXT PRIMARY KEY,
    value TEXT NOT NULL
);

CREATE TABLE ui_strings (
    lang  TEXT NOT NULL,
    key   TEXT NOT NULL,
    value TEXT NOT NULL,
    PRIMARY KEY (lang, key)
);

CREATE TABLE pages (
    lang        TEXT NOT NULL,
    page_key    TEXT NOT NULL,
    title       TEXT NOT NULL,
    description TEXT NOT NULL,
    body        TEXT NOT NULL,
    PRIMARY KEY (lang, page_key)
);
"""

UI_KEYS = [
    "skip",
    "nav",
    "nav_home",
    "nav_about",
    "nav_contact",
    "lang_nav",
    "lang_current",
    "footer_note",
    "footer_contact",
    "brand_tagline",
]


def build(db_path=DB_PATH):
    if os.path.exists(db_path):
        os.remove(db_path)
    conn = sqlite3.connect(db_path)
    conn.executescript(SCHEMA)

    for position, lang in enumerate(T.LANGS):
        conn.execute(
            "INSERT INTO languages (code, dir, native_name, english_name, position)"
            " VALUES (?, ?, ?, ?, ?)",
            (lang["code"], lang["dir"], lang["native"], lang["english"], position),
        )
        ui = T.UI[lang["code"]]
        for key in UI_KEYS:
            conn.execute(
                "INSERT INTO ui_strings (lang, key, value) VALUES (?, ?, ?)",
                (lang["code"], key, ui[key]),
            )
        for page_key in T.PAGE_KEYS:
            page = T.PAGES[lang["code"]][page_key]
            conn.execute(
                "INSERT INTO pages (lang, page_key, title, description, body)"
                " VALUES (?, ?, ?, ?, ?)",
                (lang["code"], page_key, page["title"], page.get("description") or page["desc"], page["body"]),
            )

    conn.execute("INSERT INTO settings (key, value) VALUES ('default_language', ?)", (T.DEFAULT_LANG,))
    conn.execute("INSERT INTO settings (key, value) VALUES ('email', ?)", (T.EMAIL,))
    conn.execute("INSERT INTO settings (key, value) VALUES ('site_name', ?)", (T.SITE_NAME,))
    conn.commit()
    conn.close()
    return db_path


if __name__ == "__main__":
    path = build()
    print("بُنيت قاعدة البيانات:", path)
    print("اللغات:", ", ".join(l["code"] for l in T.LANGS))
