# -*- coding: utf-8 -*-
"""فحص صحة الاستضافات: كود الاستجابة وزمنها لصفحة رئيسية وصفحة داخلية.

يكتب status.json في جذر المستودع، ويطبع ملخصًا. لا يحتاج أي حساب، ويشتغل من
GitHub Actions أو من أي جهاز. الخارج عن 200 يُعدّ فشلًا.
"""
import json
import os
import sys
import time
import urllib.error
import urllib.request

HOSTS = [
    ("pythonanywhere", "https://ahmedmahmoud2005.pythonanywhere.com"),
    ("github_pages", "https://ahmedmahmoud004.github.io"),
    ("netlify", "https://egyptian-blind-tech.netlify.app"),
    ("cloudflare_pages", "https://egyptian-blind-tech-site.pages.dev"),
    ("render", "https://egblindtech.onrender.com"),
]
PATHS = ("/ar/", "/ar/contact")
TIMEOUT = 20
# استضافات متوقفة مؤقتًا: تُفحص للمعلومة، لكن فشلها لا يُحسب ولا يُنبّه.
PAUSED = {
    "netlify": "متوقف مؤقتًا لحد ٤ يناير (نفد رصيد دورة الفوترة)",
}
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "status.json")


def probe(url):
    started = time.time()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "egblindtech-health/1.0"})
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            body = resp.read(2048)
            code = resp.getcode()
            ok = code == 200 and b"<html" in body.lower()
    except urllib.error.HTTPError as err:
        code, ok = err.code, False
    except Exception:
        code, ok = 0, False
    ms = int((time.time() - started) * 1000)
    return {"url": url, "code": code, "ms": ms, "ok": ok}


def previous():
    try:
        with open(OUT, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {}


def main():
    checked_at = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    before = {h.get("host"): h for h in (previous().get("hosts") or [])}
    results = []
    for name, base in HOSTS:
        for path in PATHS:
            item = probe(base + path)
            item.update({"host": name, "path": path})
            results.append(item)
    by_host = {}
    for item in results:
        entry = by_host.setdefault(item["host"], {"host": item["host"], "ok": True, "worst_ms": 0, "codes": []})
        entry["ok"] = entry["ok"] and item["ok"]
        entry["worst_ms"] = max(entry["worst_ms"], item["ms"])
        entry["codes"].append({"path": item["path"], "code": item["code"], "ms": item["ms"]})
    for name, entry in by_host.items():
        prev = before.get(name) or {}
        if name in PAUSED:
            entry["paused"] = PAUSED[name]
            entry["streak"] = 0
            entry["ok"] = True
            continue
        entry["streak"] = 0 if entry["ok"] else int(prev.get("streak") or 0) + 1
    payload = {"checked_at": checked_at, "hosts": [by_host[n] for n, _ in HOSTS], "details": results}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=1)
    failed = [h["host"] for h in payload["hosts"] if not h["ok"]]
    alert = [h["host"] for h in payload["hosts"] if not h["ok"] and h.get("streak", 0) >= 2]
    payload["alert"] = alert
    print("checked at %s | hosts ok: %d/%d" % (checked_at, len(HOSTS) - len(failed), len(HOSTS)))
    for host in payload["hosts"]:
        print("  %-18s %s %s" % (host["host"], "OK " if host["ok"] else "FAIL", " ".join("%s=%s(%dms)" % (c["path"], c["code"], c["ms"]) for c in host["codes"])))
    if alert:
        print("ALERT: repeated failure on: %s" % ", ".join(alert))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
