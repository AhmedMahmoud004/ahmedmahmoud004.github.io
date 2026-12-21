# -*- coding: utf-8 -*-
"""يبني فهرس FTS5 للمراجع: معاجم وكتب من ويكي مصدر + القرآن + كتب الحديث."""
import gzip, json, os, re, sqlite3, sys
import xml.etree.ElementTree as ET

DB = "/tmp/refs.db"
QURAN = "/tmp/quran.txt"
QDATA = "/tmp/quran-data.xml"
CORPUS = "/tmp/corpus.jsonl"
HAD = "/tmp/had"

HADITH_BOOKS = [
    ("bukhari", "صحيح البخاري", "bukhari"),
    ("muslim", "صحيح مسلم", "muslim"),
    ("abudawud", "سنن أبي داود", "abudawud"),
    ("tirmidhi", "سنن الترمذي", "tirmidhi"),
    ("nasai", "سنن النسائي", "nasai"),
    ("ibnmajah", "سنن ابن ماجه", "ibnmajah"),
    ("malik", "موطأ مالك", "malik"),
]


DIACRITICS = re.compile(r"[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u0640\u06df-\u06e8]")


def norm(text):
    """تطبيع عربي للبحث: إزالة التشكيل وتوحيد الهمزات والألف المقصورة والتاء المربوطة."""
    text = DIACRITICS.sub("", text)
    text = text.replace("\u0671", "\u0627").replace("\u0622", "\u0627").replace("\u0623", "\u0627").replace("\u0625", "\u0627")
    text = text.replace("\u0649", "\u064a").replace("\u0629", "\u0647")
    return re.sub(r"[ \t]+", " ", text)


def init(conn):
    conn.execute("CREATE TABLE docs(id INTEGER PRIMARY KEY, book TEXT, ref TEXT, url TEXT, body BLOB)")
    conn.execute("CREATE VIRTUAL TABLE docs_fts USING fts5(book, body, content='', tokenize=\"unicode61 remove_diacritics 2\")")


def add(conn, book, ref, url, text):
    body = gzip.compress(text.encode("utf-8"), 6)
    cur = conn.execute("INSERT INTO docs(book, ref, url, body) VALUES(?,?,?,?)", (book, ref, url, body))
    conn.execute("INSERT INTO docs_fts(rowid, book, body) VALUES(?,?,?)", (cur.lastrowid, book, norm(text)))


def quran(conn):
    names = {}
    for sura in ET.parse(QDATA).getroot().iter("sura"):
        names[int(sura.get("index"))] = sura.get("name")
    count = 0
    with open(QURAN, encoding="utf-8") as fh:
        for line in fh:
            parts = line.strip().split("|", 2)
            if len(parts) != 3:
                continue
            s, a, text = int(parts[0]), int(parts[1]), parts[2]
            add(conn, "القرآن الكريم", "سورة %s — الآية %d" % (names.get(s, s), a),
                "https://tanzil.net/#%d:%d" % (s, a), text)
            count += 1
    return count


def hadith(conn):
    total = 0
    for slug, title, urlslug in HADITH_BOOKS:
        path = os.path.join(HAD, slug + ".json")
        if not os.path.exists(path):
            continue
        data = json.load(open(path, encoding="utf-8"))
        chapters = {c["id"]: c["arabic"] for c in data.get("chapters", [])}
        for item in data.get("hadiths", []):
            text = (item.get("arabic") or "").strip()
            if len(text) < 60:
                continue
            number = item.get("idInBook") or item.get("id")
            chapter = chapters.get(item.get("chapterId"), "")
            add(conn, title, "%s — حديث %s" % (chapter, number),
                "https://sunnah.com/%s:%s" % (urlslug, number), text)
            total += 1
    return total


def books(conn, limit_mb=90):
    total, size = 0, 0
    cap = limit_mb * 1000 * 1000
    with open(CORPUS, encoding="utf-8") as fh:
        for line in fh:
            item = json.loads(line)
            text = item["text"]
            if size + len(text) > cap:
                break
            add(conn, item["book"], item["title"], item["url"], text)
            size += len(text)
            total += 1
    return total, size


def main():
    if os.path.exists(DB):
        os.remove(DB)
    conn = sqlite3.connect(DB)
    init(conn)
    q = quran(conn)
    h = hadith(conn)
    b, size = books(conn)
    conn.commit()
    conn.execute("INSERT INTO docs_fts(docs_fts) VALUES('optimize')")
    conn.commit()
    print("quran=%d hadith=%d books=%d text=%.1fMB db=%.1fMB" % (q, h, b, size / 1e6, os.path.getsize(DB) / 1e6))
    for row in conn.execute("SELECT book, count(*) FROM docs GROUP BY book ORDER BY 2 DESC LIMIT 12"):
        print("  ", row[0], row[1])
    conn.close()


if __name__ == "__main__":
    main()
