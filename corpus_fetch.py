# -*- coding: utf-8 -*-
"""تنزيل نصوص ملكية عامة من ويكي مصدر العربي وبناء corpus نصي للفهرسة."""
import json, os, re, sys, time, urllib.parse, urllib.request

API = "https://ar.wikisource.org/w/api.php"
UA = {"User-Agent": "EgyptianBlindTech-corpus/1.0 (educational)"}
OUT = "/tmp/corpus.jsonl"

BOOKS = [
    "تاج العروس", "الصحاح", "أساس البلاغة", "مقاييس اللغة", "المفردات في غريب القرآن",
    "الكتاب", "المقتضب", "شرح ابن عقيل", "أوضح المسالك", "مغني اللبيب", "همع الهوامع",
    "الممتع في التصريف", "شذا العرف", "سر صناعة الإعراب", "دلائل الإعجاز",
    "أسرار البلاغة", "الإيضاح في علوم البلاغة", "مفتاح العلوم", "فقه اللغة",
    "الخصائص", "الصاحبي", "مجمع الأمثال", "الكامل في اللغة والأدب",
    "البيان والتبيين", "الأمالي", "العقد الفريد",
]

def api(params):
    params = dict(params); params["format"] = "json"
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read().decode("utf-8", "replace"))

def find_base(name):
    # نجرب العنوان نفسه أولًا (أدق وأخف من البحث)
    try:
        d = api({"action": "query", "titles": name, "prop": "info"})
        for page in d.get("query", {}).get("pages", {}).values():
            if "missing" not in page:
                return page["title"]
    except Exception:
        time.sleep(5)
    try:
        d = api({"action": "query", "list": "search", "srsearch": name, "srlimit": 5, "srnamespace": 0})
        hits = [h["title"] for h in d.get("query", {}).get("search", [])]
    except Exception:
        return None
    for h in hits:
        if h.replace("_", " ").startswith(name[:8]):
            return h
    return hits[0] if hits else None

def subpages(base, cap=400):
    """يجمع الصفحات الفرعية على مستوى واحد أو مستويين."""
    first = _subpages_level(base, cap)
    if len(first) <= 3:
        deeper = []
        for page in first:
            deeper.extend(_subpages_level(page, 200))
        if deeper:
            return first + deeper
    return first


def _subpages_level(base, cap=400):
    pages, cont = [], None
    while len(pages) < cap:
        p = {"action": "query", "list": "allpages", "apprefix": base, "apnamespace": 0, "aplimit": 500}
        if cont: p["apcontinue"] = cont
        try:
            d = api(p)
        except Exception:
            break
        pages.extend(x["title"] for x in d.get("query", {}).get("allpages", []))
        cont = d.get("continue", {}).get("apcontinue")
        if not cont: break
    return pages[:cap]

def clean(wikitext):
    t = wikitext
    t = re.sub(r"<ref[^>]*>.*?</ref>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"\{\{[^{}]*\}\}", " ", t)
    t = re.sub(r"\{\{[^{}]*\}\}", " ", t)
    t = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]+)\]\]", r"\1", t)
    t = re.sub(r"''+", "", t)
    t = re.sub(r"^[=*#:;].*$", " ", t, flags=re.M)
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n{2,}", "\n", t)
    return t.strip()

def fetch_texts(titles):
    out = []
    for i in range(0, len(titles), 20):
        batch = titles[i:i + 20]
        try:
            d = api({"action": "query", "prop": "revisions", "rvprop": "content", "rvslots": "main",
                     "titles": "|".join(batch), "redirects": 1})
        except Exception:
            continue
        for page in d.get("query", {}).get("pages", {}).values():
            try:
                text = page["revisions"][0]["slots"]["main"]["*"]
            except Exception:
                continue
            yield page["title"], text
        time.sleep(1.2)

def pages_for(name):
    """يعيد (base, pages) باستخدام البادئة مباشرة؛ يكفي وجود صفحات فرعية."""
    pages = _subpages_level(name, 400)
    if len(pages) >= 2:
        return name, pages
    base = find_base(name)
    if base:
        pages = subpages(base)
        return base, (pages or [base])
    return None, pages


def main(limit_books=None):
    done = set()
    if os.path.exists(OUT):
        for line in open(OUT, encoding="utf-8"):
            try: done.add(json.loads(line)["book"])
            except Exception: pass
    books = BOOKS if not limit_books else BOOKS[:limit_books]
    with open(OUT, "a", encoding="utf-8") as fh:
        for book in books:
            if book in done:
                print("skip", book, flush=True); continue
            base, pages = pages_for(book)
            if not base:
                print("nobase", book, "prefix_pages=%d" % len(pages), flush=True)
                if not pages:
                    continue
                base = book
            n = 0
            for title, wt in fetch_texts(pages):
                body = clean(wt)
                if len(body) < 400: continue
                fh.write(json.dumps({"book": book, "title": title,
                                     "url": "https://ar.wikisource.org/wiki/" + urllib.parse.quote(title.replace(" ", "_")),
                                     "text": body}, ensure_ascii=False) + "\n")
                n += 1
            fh.flush()
            print("%s -> %s pages=%d docs=%d" % (book, base, len(pages), n), flush=True)
            time.sleep(6)

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else None)
