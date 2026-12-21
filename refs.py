# -*- coding: utf-8 -*-
"""استرجاع مراجع من فهرس FTS5 محلي: معاجم وكتب لغوية، القرآن الكريم، كتب الحديث."""

import gzip
import os
import re
import sqlite3

BASE = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE, "instance", "refs.db")

AR_DIACRITICS = re.compile(r"[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u0640]")
STOP = {
    "في", "من", "على", "إلى", "الى", "عن", "أن", "إن", "كان", "كانت", "هذا", "هذه",
    "التي", "الذي", "الذين", "ما", "لا", "لم", "لن", "قد", "ثم", "كل", "هو", "هي",
    "the", "and", "for", "with", "that", "this", "was", "were", "are", "not",
}


def normalize(word):
    word = AR_DIACRITICS.sub("", word)
    word = word.replace("\u0671", "\u0627").replace("\u0622", "\u0627").replace("\u0623", "\u0627").replace("\u0625", "\u0627")
    word = word.replace("\u0649", "\u064a").replace("\u0629", "\u0647")
    word = re.sub(r"[^\w\u0600-\u06ff]+", "", word)
    return word.strip()


def terms(text, limit=10):
    words = [normalize(w) for w in re.findall(r"[\w\u0600-\u06ff]+", text)]
    words = [w for w in words if len(w) > 2 and w not in STOP]
    seen, out = set(), []
    for word in words:
        if word not in seen:
            seen.add(word)
            out.append(word)
        if len(out) >= limit:
            break
    return out


def _build_query(words):
    """يبني استعلام FTS5: كل كلمة أو صورتها بلا (ال) مع مطابقة البداية."""
    parts = []
    for word in words:
        variants = {word}
        if word.startswith("ال") and len(word) > 4:
            variants.add(word[2:])
        for variant in variants:
            parts.append('"%s"*' % variant.replace('"', ""))
    return " OR ".join(parts)


PRIORITY = ("لسان العرب", "الصحاح", "أساس البلاغة", "الكتاب", "المفردات في غريب القرآن",
            "دلائل الإعجاز", "القاموس المحيط", "معجم مقاييس اللغة")


def _order(rows):
    """يقدّم المراجع اللغوية على كتب الحديث عند تساوي الصلة، لأن التدقيق اللغوي يحتاجها أولًا."""
    preferred = [row for row in rows if row[0] in PRIORITY]
    others = [row for row in rows if row[0] not in PRIORITY]
    return preferred + others


def available():
    return os.path.exists(DB_PATH)


def _snippet(text, words, width=260):
    lowered = normalize(text)
    for word in words:
        index = lowered.find(word)
        if index >= 0:
            start = max(0, index - width // 3)
            return text[start:start + width].strip()
    return text[:width].strip()


def retrieve(text, lang="ar", k=4):
    """يعيد قائمة dict(source, ref, url, text) من الفهرس، أو [] لو غير متاح."""
    if not available() or lang not in ("ar", "", None):
        return []
    words = terms(text)
    if not words:
        return []
    query = _build_query(words)
    try:
        conn = sqlite3.connect(DB_PATH, timeout=5)
        try:
            placeholders = ",".join("?" for _ in PRIORITY)
            preferred = [row[0] for row in conn.execute(
                "SELECT rowid FROM docs_fts WHERE docs_fts MATCH ? AND rowid IN "
                "(SELECT id FROM docs WHERE book IN (%s)) ORDER BY rank LIMIT ?" % placeholders,
                (query,) + PRIORITY + (k,)).fetchall()]
            general = [row[0] for row in conn.execute(
                "SELECT rowid FROM docs_fts WHERE docs_fts MATCH ? ORDER BY rank LIMIT ?",
                (query, k * 2)).fetchall()]
            ids = preferred + [row for row in general if row not in preferred]
            out = []
            rows = []
            for doc_id in ids:
                row = conn.execute("SELECT book, ref, url, body FROM docs WHERE id=?", (doc_id,)).fetchone()
                if row:
                    rows.append(row)
            for row in _order(rows):
                body = gzip.decompress(row[3]).decode("utf-8", "replace")
                out.append({"source": row[0], "ref": row[1], "url": row[2], "text": _snippet(body, words)})
                if len(out) >= k:
                    break
        finally:
            conn.close()
    except (sqlite3.Error, OSError):
        return []
    return out


def citations(text, lang="ar", k=3):
    """استشهادات من القرآن والحديث فقط (للتحذير قبل تغيير لفظ وارد)."""
    if not available() or lang not in ("ar", "", None):
        return []
    words = terms(text, limit=6)
    if not words:
        return []
    query = _build_query(words)
    out = []
    try:
        conn = sqlite3.connect(DB_PATH, timeout=5)
        try:
            for book in ("القرآن الكريم", "صحيح البخاري", "صحيح مسلم", "سنن أبي داود",
                         "سنن الترمذي", "سنن النسائي", "سنن ابن ماجه", "موطأ مالك"):
                row = conn.execute(
                    "SELECT d.book, d.ref, d.url, d.body FROM docs_fts f JOIN docs d ON d.id=f.rowid "
                    "WHERE docs_fts MATCH ? AND d.book = ? ORDER BY rank LIMIT 1",
                    (query, book)).fetchone()
                if not row:
                    continue
                body = gzip.decompress(row[3]).decode("utf-8", "replace")
                out.append({"source": row[0], "ref": row[1], "url": row[2], "text": _snippet(body, words)})
        finally:
            conn.close()
    except (sqlite3.Error, OSError):
        return []
    return out


def stats():
    if not available():
        return {"available": False}
    conn = sqlite3.connect(DB_PATH, timeout=5)
    try:
        count = conn.execute("SELECT count(*) FROM docs").fetchone()[0]
        sources = conn.execute("SELECT book, count(*) FROM docs GROUP BY book ORDER BY 2 DESC").fetchall()
    finally:
        conn.close()
    return {"available": True, "docs": count, "size_mb": round(os.path.getsize(DB_PATH) / 1e6, 1),
            "sources": sources}
