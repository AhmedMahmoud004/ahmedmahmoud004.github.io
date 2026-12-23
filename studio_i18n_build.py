# -*- coding: utf-8 -*-
"""توليد studio_i18n.json: ترجمة الأجناس والمناهج والمستويات إلى ٢٨ لغة.

المصدر: البنود الجديدة لها نص إنجليزي مؤلَّف، والبنود القديمة لها نص عربي، فتُترجَم
كل واحدة من لغتها. المحرّك: نقطة ترجمة جوجل العامة بلا مفتاح، والدفعات بفاصل @@@.
الترجمة تُحفَظ مرة واحدة؛ إعادة التشغيل تُكمل الناقص فقط.
"""

import concurrent.futures
import json
import os
import sys
import time
import urllib.parse
import urllib.request

import writing_studio
import studio_extra

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "studio_i18n.json")
SEP = "\n@@@\n"
UA = "Mozilla/5.0 (compatible; EgyptianBlindTech i18n builder)"
WORKERS = 8


def langs():
    import translations

    return [l["code"] for l in translations.LANGS if l["code"] not in ("ar", "en")]


def gtx(text, tl, sl):
    q = urllib.parse.urlencode({"client": "gtx", "sl": sl, "tl": tl, "dt": "t", "q": text})
    req = urllib.request.Request(
        "https://translate.googleapis.com/translate_a/single?" + q, headers={"User-Agent": UA}
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return "".join(part[0] for part in data[0] if part[0])


def translate_group(texts, tl, sl):
    """يترجم مجموعة سلاسل من لغة واحدة، ويعيد قائمة بنفس الطول أو None."""
    for attempt in range(3):
        try:
            out = gtx(SEP.join(texts), tl, sl)
            parts = [p.strip() for p in out.split("@@@")]
            if len(parts) == len(texts):
                return parts
        except Exception:  # noqa: BLE001
            pass
        time.sleep(1.5 + attempt * 2)
    return None


def source_items():
    """قائمة (key, srclang, label, desc, extra)."""
    eng = studio_extra.english_texts()
    out = []
    for key, ar, en, desc, extra in writing_studio.GENRES + writing_studio.THEORIES + writing_studio.LEVELS:
        item = eng.get(key)
        if item:
            out.append((key, "en", item["label"], item["desc"], item["extra"]))
        else:
            out.append((key, "ar", en, desc, extra))
    return out


def ui_strings():
    from writing_studio import T

    return dict(T["en"])


def do_language(lang, items, ui, data):
    store = data["items"].setdefault(lang, {})
    # امسح البنود الناقصة (وصف فاضي) عشان تتعاد
    for key in list(store):
        if not store[key].get("desc"):
            store.pop(key)
    todo = [it for it in items if it[0] not in store]
    by_lang = {}
    for item in todo:
        by_lang.setdefault(item[1], []).append(item)

    for sl, group_items in by_lang.items():
        for i in range(0, len(group_items), 5):
            group = group_items[i:i + 5]
            flat = []
            for key, _sl, label, desc, extra in group:
                flat.extend([label, desc, extra])
            parts = translate_group(flat, lang, sl)
            if not parts:
                continue
            for j, (key, _sl, label, desc, extra) in enumerate(group):
                chunk = parts[j * 3:(j + 1) * 3]
                if len(chunk) < 3:
                    continue
                store[key] = {"label": chunk[0], "desc": chunk[1], "extra": chunk[2]}
    if not data["ui"].get(lang):
        keys = list(ui.keys())
        parts = translate_group(list(ui.values()), lang, "en")
        if parts:
            data["ui"][lang] = dict(zip(keys, parts))
    return lang, len(store)


def main():
    data = {}
    if os.path.exists(OUT):
        try:
            data = json.load(open(OUT, encoding="utf-8"))
        except ValueError:
            data = {}
    data.setdefault("items", {})
    data.setdefault("ui", {})
    items = source_items()
    ui = ui_strings()
    targets = langs()
    print("targets", len(targets), "items", len(items), flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futures = [ex.submit(do_language, lang, items, ui, data) for lang in targets]
        for fut in concurrent.futures.as_completed(futures):
            try:
                lang, count = fut.result()
                print("%-3s %d/%d" % (lang, count, len(items)), flush=True)
            except Exception as exc:  # noqa: BLE001
                print("fail", type(exc).__name__, str(exc)[:60], flush=True)
            with open(OUT, "w", encoding="utf-8") as fh:
                json.dump(data, fh, ensure_ascii=False)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False)
    print("saved", OUT)


if __name__ == "__main__":
    sys.exit(main())
