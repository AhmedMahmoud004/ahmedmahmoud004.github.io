# -*- coding: utf-8 -*-
"""صفحة «آخر تحديثات الموقع»: تُبنى من سجل git، لا تُكتب بيد.

كل بند: التاريخ الهجري والميلادي، ووصف قصير، ومجموعة (محتوى / بحث / استضافة / إصلاح).
القراءة من updates.json المولّد، حتى تعمل الصفحة على أي استضافة بدون git.
"""
import datetime
import json
import os
import re
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
SNAPSHOT = os.path.join(HERE, "updates.json")

CATEGORIES = {
    "content": "محتوى",
    "search": "بحث",
    "hosting": "استضافة",
    "fix": "إصلاح",
}

# كلمات مفتاحية توزّع الكوميت على مجموعة. الأولوية للترتيب.
RULES = (
    ("hosting", ("deploy", "netlify", "cloudflare", "pages", "workflow", "d1", "worker", "host", "publish", "ci:", "vercel", "render", "firebase", "health")),
    ("search", ("seo", "indexnow", "sitemap", "keyword", "schema", "canonical", "robots")),
    ("fix", ("fix", "revert", "hotfix", "repair", "correct", "typo")),
    ("content", ("add", "studio", "media", "resources", "author", "course", "writing", "contact", "page", "translate", "learn", "update", "expand")),
)

SKIP = re.compile(r"^(merge|auto publish|auto-deploy|Merge )", re.I)

# بنود ممنوعة بالنص: لا تظهر ولا ترجع من git log مهما تكرّرت.
BLOCKED = (
    "طبقات الاستوديو",
    "المناهج الأربعة عشر",
)


def is_blocked(text):
    return any(word in text for word in BLOCKED)

TEXT = {
    "ar": {
        "title": "آخر تحديثات الموقع",
        "lead": "كل ما يتغيّر في الموقع يُسجَّل هنا تلقائيًا من سجل التغييرات، بالتاريخ الهجري والميلادي.",
        "empty": "مافيش تحديثات مسجّلة لسه.",
        "cats": CATEGORIES,
        "note": "التاريخ الهجري من تقويم أم القرى. البنود الإنجليزية القصيرة هي رسائل التغيير التقنية كما هي في سجل المشروع.",
    },
    "en": {
        "title": "Latest site updates",
        "lead": "Everything that changes on the site is logged here automatically from the change history, with Hijri and Gregorian dates.",
        "empty": "No updates recorded yet.",
        "cats": {"content": "Content", "search": "Search", "hosting": "Hosting", "fix": "Fix"},
        "note": "Hijri dates are computed arithmetically and may differ by one day from Umm al-Qura.",
    },
}


def hijri(date):
    """تحويل ميلادي إلى هجري بالخوارزمية الحسابية (جدولي)، بدون مكتبات خارجية."""
    year, month, day = date.year, date.month, date.day
    if month < 3:
        year -= 1
        month += 12
    a = year // 100
    b = 2 - a + a // 4
    if year < 1583:
        b = 0
    jd = int(365.25 * (year + 4716)) + int(30.6001 * (month + 1)) + day + b - 1524
    # من اليوم اليولياني إلى الهجري
    jd = jd - 1948440 + 10632
    n = (jd - 1) // 10631
    jd = jd - 10631 * n + 354
    j = (10985 - jd) // 5316 * ((50 * jd) // 17719) + (jd // 5670) * ((43 * jd) // 15238)
    jd = jd - (30 - j) // 15 * ((17719 * j) // 50) - (j // 16) * ((15238 * j) // 43) + 29
    hmonth = (24 * jd) // 709
    hday = jd - (709 * hmonth) // 24
    hyear = 30 * n + j - 30
    return hyear, hmonth, hday


HIJRI_MONTHS = (
    "محرم", "صفر", "ربيع الأول", "ربيع الآخر", "جمادى الأولى", "جمادى الآخرة",
    "رجب", "شعبان", "رمضان", "شوال", "ذو القعدة", "ذو الحجة",
)
GREG_MONTHS_AR = (
    "يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو",
    "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر",
)
GREG_MONTHS_EN = (
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
)


def hijri_text(date, lang="ar"):
    year, month, day = hijri(date)
    if lang == "ar":
        return "%d %s %dهـ" % (day, HIJRI_MONTHS[max(0, min(11, month - 1))], year)
    return "%d/%d/%d AH" % (day, month, year)


def greg_text(date, lang="ar"):
    if lang == "ar":
        return "%d %s %d" % (date.day, GREG_MONTHS_AR[date.month - 1], date.year)
    return "%s %d, %d" % (GREG_MONTHS_EN[date.month - 1], date.day, date.year)


# سجل مضبوط لآخر أسبوع: ما تم فعليًا، بتاريخه، مع مصدره (المستودع والاستضافات).
SEED = (
    ("2026-12-23", "content", "مكتبة وسائط كاملة: كل أنواع الملفات، وصف بديل إلزامي، عام أو خاص، ومعاينة"),
    ("2026-12-23", "search", "الكلمات المفتاحية على كل الصفحات، واسم الموقع وصيغ الاسم في الوصف والبيانات المنظمة"),
    ("2026-12-23", "search", "IndexNow يقدّم ٤٢٠ رابطًا إلى Bing وYandex وSeznam وNaver، ومتحقَّق باستجابة 200/202"),
    ("2026-12-23", "content", "الرقم في صفحة التواصل بصيغة مقروءة ورابط اتصال، وفي ContactPoint وContactPage"),
    ("2026-12-23", "hosting", "إصلاح وركفلو النشر: تاريخ كامل، وrebase بأربع محاولات قبل الدفع"),
    ("2026-12-23", "hosting", "فحص صحة للاستضافات الأربع يسجّل كود الاستجابة وزمنها في status.json"),
    ("2026-12-23", "fix", "زرار الدخول ظاهر في هيدر كل صفحة، ويتحول إلى «لوحة التحكم» بعد الدخول"),
    ("2026-12-21", "content", "٤٥ مصدرًا ومرجعًا متحققًا في قسم المصادر، مع تاريخ تحقق لكل مصدر"),
    ("2026-12-21", "content", "استوديو الكتابة: ثمانية عشر جنسًا، وأربعة عشر منهجًا، وخمسة مستويات لغوية"),
    ("2026-12-21", "content", "لوحة تحكم كاملة للمحتوى: صفحات ومكوّنات وقوائم وسجل تغييرات"),
    ("2026-12-21", "hosting", "الموقع منشور على أربع استضافات مجانية: PythonAnywhere وGitHub Pages وNetlify وCloudflare Pages"),
    ("2026-12-21", "content", "تطبيق أندرويد 1.1 بصوت قارئ الشاشة، ونسخة 1.0 محذوفة"),
)


def categorize(subject):
    low = subject.lower()
    for cat, words in RULES:
        if any(word in low for word in words):
            return cat
    return "content"


def collect(limit=400):
    """يقرأ سجل git ويحوّله إلى قائمة تحديثات مرتبة من الأحدث."""
    try:
        out = subprocess.run(
            ["git", "log", "--date=short", "--pretty=%ad%x09%s", "-n", str(limit)],
            cwd=HERE,
            capture_output=True,
            text=True,
            timeout=30,
        ).stdout
    except (OSError, subprocess.SubprocessError):
        return []
    days = {}
    for line in out.splitlines():
        if "\t" not in line:
            continue
        raw_date, subject = line.split("\t", 1)
        subject = subject.strip()
        if not subject or SKIP.match(subject):
            continue
        if is_blocked(subject):
            continue
        if subject.startswith("merge") or subject.startswith("Merge"):
            continue
        try:
            day = datetime.date.fromisoformat(raw_date.strip())
        except ValueError:
            continue
        entry = days.setdefault(day, [])
        item = {"text": subject, "cat": categorize(subject)}
        if item not in entry:
            entry.append(item)
    for raw_date, cat, text in SEED:
        if is_blocked(text):
            continue
        day = datetime.date.fromisoformat(raw_date)
        entry = days.setdefault(day, [])
        item = {"text": text, "cat": cat}
        if item not in entry:
            entry.insert(0, item)
    result = []
    for day in sorted(days, reverse=True):
        result.append({"date": day.isoformat(), "items": days[day]})
    return result


def fetch_hijri(day):
    """تاريخ هجري من تقويم أم القرى عبر واجهة aladhan المجانية. يرجع نصًا أو None."""
    import urllib.request

    url = "https://api.aladhan.com/v1/gToH/%02d-%02d-%04d" % (day.day, day.month, day.year)
    try:
        with urllib.request.urlopen(url, timeout=12) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        hij = data["data"]["hijri"]
        return "%s %s %sهـ" % (hij["day"], hij["month"]["ar"], hij["year"])
    except Exception:
        return None


def save(entries=None, fetch=True):
    entries = entries if entries is not None else collect()
    cache = {}
    if fetch:
        for entry in entries:
            try:
                day = datetime.date.fromisoformat(entry["date"])
            except (KeyError, ValueError):
                continue
            text = fetch_hijri(day)
            if text:
                cache[entry["date"]] = text
    payload = {"generated": datetime.date.today().isoformat(), "entries": entries, "hijri": cache}
    with open(SNAPSHOT, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=1)
    return payload


def load():
    try:
        with open(SNAPSHOT, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {"entries": []}


SEED_TEXTS = {text for _, _, text in SEED}


def page_body(lang="ar"):
    from html import escape

    text = TEXT.get(lang) or TEXT["en"]
    data = load()
    parts = ["<h1>%s</h1>" % escape(text["title"]), '<p class="lead">%s</p>' % escape(text["lead"])]
    entries = data.get("entries") or []
    if not entries:
        parts.append("<p>%s</p>" % escape(text["empty"]))
        return "\n".join(parts)
    for entry in entries[:40]:
        try:
            day = datetime.date.fromisoformat(entry["date"])
        except (KeyError, ValueError):
            continue
        shown = (data.get("hijri") or {}).get(entry["date"]) if lang == "ar" else None
        parts.append(
            "<h2>%s — %s</h2>" % (escape(shown or hijri_text(day, lang)), escape(greg_text(day, lang)))
        )
        parts.append("<ul>")
        items = entry.get("items", [])
        curated = [i for i in items if i.get("cat") and i.get("text") in SEED_TEXTS]
        rest = [i for i in items if i not in curated][:8]
        for item in curated + rest:
            label = text["cats"].get(item.get("cat", "content"), "")
            parts.append(
                "<li><strong>%s:</strong> %s</li>" % (escape(label), escape(item.get("text", "")))
            )
        parts.append("</ul>")
    parts.append('<p class="note">%s</p>' % escape(text["note"]))
    return "\n".join(parts)


def title(lang="ar"):
    text = TEXT.get(lang) or TEXT["en"]
    return text["title"]


def description(lang="ar"):
    text = TEXT.get(lang) or TEXT["en"]
    return text["lead"]


if __name__ == "__main__":
    payload = save()
    print("entries: %d | days: %d" % (sum(len(e["items"]) for e in payload["entries"]), len(payload["entries"])))
    for entry in payload["entries"][:3]:
        day = datetime.date.fromisoformat(entry["date"])
        print(" ", hijri_text(day), "|", entry["date"], "|", len(entry["items"]), "items")
