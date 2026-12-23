# -*- coding: utf-8 -*-
"""فحص تحديثات الحزم، وتشغيل فحص سريع، وتحديث requirements.txt عند الطلب.

الأوامر:
  python3 deps.py report   يكتب deps.json (المثبّت مقابل الأحدث على PyPI)
  python3 deps.py smoke    يشغّل فحصًا سريعًا: ترجمة كل ملفات بايثون + بناء الموقع
  python3 deps.py bump     يحدّث requirements.txt لأحدث الإصدارات المستقرة
"""
import datetime
import json
import os
import re
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
REQ = os.path.join(HERE, "requirements.txt")
OUT = os.path.join(HERE, "deps.json")
TIMEOUT = 25


def parse_requirements():
    items = []
    if not os.path.exists(REQ):
        return items
    for line in open(REQ, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        m = re.match(r"([A-Za-z0-9_.\-]+)\s*==\s*([0-9A-Za-z.\-]+)", line)
        if m:
            items.append((m.group(1), m.group(2)))
    return items


def pypi_latest(name):
    try:
        with urllib.request.urlopen("https://pypi.org/pypi/%s/json" % name, timeout=TIMEOUT) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return data["info"]["version"]
    except Exception:
        return ""


def report():
    entries = []
    for name, current in parse_requirements():
        latest = pypi_latest(name)
        entries.append({
            "name": name,
            "pinned": current,
            "latest": latest,
            "outdated": bool(latest and latest != current),
        })
    payload = {
        "checked_at": datetime.datetime.utcnow().replace(microsecond=0).isoformat() + "Z",
        "packages": entries,
        "outdated": sum(1 for e in entries if e["outdated"]),
    }
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=1)
    for item in entries:
        print("%s: %s -> %s%s" % (item["name"], item["pinned"], item["latest"],
                                  " (تحديث متاح)" if item["outdated"] else ""))
    return 0


def smoke():
    """فحص سريع: ترجمة كل ملفات بايثون، ثم بناء الموقع، ثم استيراد التطبيق."""
    checks = []
    res = subprocess.run([sys.executable, "-m", "compileall", "-q", HERE], capture_output=True, text=True)
    checks.append(("compileall", res.returncode == 0, (res.stderr or "")[-300:]))
    res = subprocess.run([sys.executable, "build.py"], cwd=HERE, capture_output=True, text=True)
    checks.append(("build", res.returncode == 0, (res.stderr or "")[-300:]))
    res = subprocess.run(
        [sys.executable, "-c", "import flask_app; print('app ok')"],
        cwd=HERE, capture_output=True, text=True,
        env=dict(os.environ, PYTHONPATH=HERE),
    )
    checks.append(("import_app", res.returncode == 0, (res.stderr or "")[-300:]))
    ok = all(item[1] for item in checks)
    for name, passed, detail in checks:
        print("%-12s %s%s" % (name, "OK" if passed else "FAIL", (" — " + detail.replace("\n", " ")[:120]) if not passed else ""))
    return 0 if ok else 1


def bump():
    """يحدّث كل حزمة لأحدث إصدار على PyPI ويحفظ الملف."""
    lines = []
    changed = []
    for line in open(REQ, encoding="utf-8"):
        m = re.match(r"([A-Za-z0-9_.\-]+)\s*==\s*([0-9A-Za-z.\-]+)\s*$", line.strip())
        if not m:
            lines.append(line.rstrip("\n"))
            continue
        name, current = m.group(1), m.group(2)
        latest = pypi_latest(name)
        if latest and latest != current:
            changed.append("%s %s -> %s" % (name, current, latest))
            lines.append("%s==%s" % (name, latest))
        else:
            lines.append(line.rstrip("\n"))
    with open(REQ, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("changed:", ", ".join(changed) if changed else "none")
    return 0 if changed else 1


if __name__ == "__main__":
    command = sys.argv[1] if len(sys.argv) > 1 else "report"
    sys.exit({"report": report, "smoke": smoke, "bump": bump}.get(command, report)())
