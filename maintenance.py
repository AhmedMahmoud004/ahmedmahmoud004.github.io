# -*- coding: utf-8 -*-
"""صيانة دورية: زحف على الصفحات، روابط مكسورة، سجلات الأخطاء، وحالة المكتبات.

يكتب maintenance.json ويطبع ملخصًا. لا يعدّل أي شيء في الموقع.
"""
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "maintenance.json")
BASE = "https://ahmedmahmoud004.github.io"
TIMEOUT = 20
SAMPLE_LIMIT = int(os.environ.get("CRAWL_LIMIT", "60"))
UA = {"User-Agent": "egblindtech-maintenance/1.0"}


def fetch(url, want_body=False):
    started = time.time()
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            body = resp.read(3000000) if want_body else resp.read(512)
            return {"url": url, "code": resp.getcode(), "ms": int((time.time() - started) * 1000),
                    "body": body if want_body else b""}
    except urllib.error.HTTPError as err:
        return {"url": url, "code": err.code, "ms": int((time.time() - started) * 1000), "body": b""}
    except Exception:
        return {"url": url, "code": 0, "ms": int((time.time() - started) * 1000), "body": b""}


def sitemap_urls():
    page = fetch(BASE + "/sitemap.xml", want_body=True)
    if page["code"] != 200:
        return []
    text = page["body"].decode("utf-8", "ignore")
    return re.findall(r"<loc>([^<]+)</loc>", text)


def crawl(urls, limit):
    broken, slow, ok = [], [], 0
    for url in urls[:limit]:
        item = fetch(url)
        if item["code"] >= 400 or item["code"] == 0:
            broken.append({"url": url, "code": item["code"]})
        else:
            ok += 1
            if item["ms"] > 2500:
                slow.append({"url": url, "ms": item["ms"]})
    return {"checked": min(len(urls), limit), "ok": ok, "broken": broken, "slow": slow}


def internal_links(urls, limit=20):
    """يفتح عينة من الصفحات ويجمع الروابط الداخلية للتحقق منها."""
    found = set()
    for url in urls[:limit]:
        page = fetch(url, want_body=True)
        if page["code"] != 200:
            continue
        text = page["body"].decode("utf-8", "ignore")
        for href in re.findall(r'href="([^"#]+)"', text):
            if href.startswith("/"):
                found.add(urllib.parse.urljoin(BASE + "/", href))
    return sorted(found)


def check_links(links, limit=40):
    broken = []
    for url in links[:limit]:
        item = fetch(url)
        if item["code"] >= 400 or item["code"] == 0:
            broken.append({"url": url, "code": item["code"]})
    return {"checked": min(len(links), limit), "broken": broken}


APP_PACKAGES = ("flask", "werkzeug")


def pypi_latest(name):
    try:
        with urllib.request.urlopen("https://pypi.org/pypi/%s/json" % name, timeout=TIMEOUT) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return data["info"]["version"]
    except Exception:
        return ""


def dependency_report():
    """إصدارات حزم التطبيق مقابل أحدث إصدار على PyPI. لا يثبّت أي شيء."""
    out = {"checked": True, "packages": [], "error": ""}
    try:
        import importlib.metadata as md

        for name in APP_PACKAGES:
            try:
                current = md.version(name)
            except Exception:
                current = ""
            latest = pypi_latest(name)
            out["packages"].append({
                "name": name, "current": current, "latest": latest,
                "outdated": bool(current and latest and current != latest),
            })
    except Exception as exc:
        out["checked"] = False
        out["error"] = "%s: %s" % (type(exc).__name__, exc)
    return out


def _old_dependency_report():
    """حالة المكتبات: هل فيه تحديثات متاحة؟ (بدون تثبيت أي شيء)"""
    out = {"checked": False, "outdated": [], "error": ""}
    try:
        res = subprocess.run([sys.executable, "-m", "pip", "list", "--outdated", "--format=json"],
                             capture_output=True, text=True, timeout=60)
        if res.returncode == 0:
            out["checked"] = True
            out["outdated"] = [
                {"name": item.get("name"), "current": item.get("version"), "latest": item.get("latest_version")}
                for item in json.loads(res.stdout or "[]")
            ]
        else:
            out["error"] = (res.stderr or "").strip()[:200]
    except Exception as exc:
        out["error"] = "%s: %s" % (type(exc).__name__, exc)
    return out


def error_log_scan():
    """يقرأ آخر سطور سجل الأخطاء المحلي إن وُجد، ويلتقط أخطاء 500."""
    paths = [
        os.path.join(HERE, "instance", "error.log"),
        os.path.join(HERE, "error.log"),
        "/var/log/ahmedmahmoud2005.pythonanywhere.com.error.log",
    ]
    for path in paths:
        if os.path.exists(path):
            try:
                with open(path, "rb") as fh:
                    fh.seek(0, os.SEEK_END)
                    size = fh.tell()
                    fh.seek(max(0, size - 20000))
                    text = fh.read().decode("utf-8", "ignore")
                errors = [line for line in text.splitlines() if re.search(r"Traceback|Error|500", line)]
                return {"log": path, "recent_error_lines": errors[-5:]}
            except OSError:
                continue
    return {"log": "", "recent_error_lines": []}


def main():
    started = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    urls = sitemap_urls()
    pages = crawl(urls, SAMPLE_LIMIT)
    links = internal_links(urls[::max(1, len(urls) // 20)] if urls else [])
    link_report = check_links(links)
    deps = dependency_report()
    logs = error_log_scan()
    report = {
        "checked_at": started,
        "sitemap_urls": len(urls),
        "pages": pages,
        "links": link_report,
        "dependencies": deps,
        "logs": logs,
        "ok": not pages["broken"] and not link_report["broken"],
    }
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(report, fh, ensure_ascii=False, indent=1)
    print("maintenance %s | sitemap %d | pages checked %d (broken %d) | links checked %d (broken %d)" % (
        started, len(urls), pages["checked"], len(pages["broken"]), link_report["checked"], len(link_report["broken"])))
    for item in pages["broken"][:5]:
        print("  broken page:", item["code"], item["url"])
    for item in link_report["broken"][:5]:
        print("  broken link:", item["code"], item["url"])
    if deps["checked"]:
        for item in deps["packages"]:
            print("  %s: %s -> %s%s" % (item["name"], item["current"], item["latest"],
                                        " (تحديث متاح)" if item["outdated"] else ""))
    if logs["recent_error_lines"]:
        print("  recent error lines:", len(logs["recent_error_lines"]))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
