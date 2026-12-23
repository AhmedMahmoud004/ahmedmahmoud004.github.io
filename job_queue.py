# -*- coding: utf-8 -*-
"""طابور مهام للوحة التحكم: عمليات ثقيلة تُنفَّذ في الخلفية بدل ما تعلّق الطلب.

كل مهمة صف في جدول cms_jobs. عامل خلفي (خيط واحد) بيسحب المهام بالترتيب،
وبيشتغل على اتصال قاعدة بيانات خاص بيه، فالطلبات على الويب ما بتستناش.
"""
import datetime
import hashlib
import json
import os
import threading
import time

import cms

KINDS = {
    "verify_media": "التحقق من ملفات الوسائط (بصمة وحجم)",
    "reindex": "إعادة بناء فهرس البحث",
    "noop": "مهمة تجريبية",
}

STATUS_LABELS = {
    "queued": "في الانتظار",
    "running": "جاري التنفيذ",
    "done": "انتهت",
    "failed": "فشلت",
}

MAX_ATTEMPTS = 3


def _now():
    return datetime.datetime.utcnow().replace(microsecond=0).isoformat() + "Z"


def ensure(conn):
    conn.executescript(
        """
CREATE TABLE IF NOT EXISTS cms_jobs (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    kind        TEXT NOT NULL,
    payload     TEXT NOT NULL DEFAULT '{}',
    status      TEXT NOT NULL DEFAULT 'queued',
    attempts    INTEGER NOT NULL DEFAULT 0,
    result      TEXT NOT NULL DEFAULT '',
    created_at  TEXT NOT NULL,
    started_at  TEXT NOT NULL DEFAULT '',
    finished_at TEXT NOT NULL DEFAULT ''
);
CREATE INDEX IF NOT EXISTS cms_jobs_status ON cms_jobs (status, id);
"""
    )
    conn.commit()


def enqueue(conn, kind, payload=None):
    if kind not in KINDS:
        return None, "نوع مهمة غير معروف."
    ensure(conn)
    cur = conn.execute(
        "INSERT INTO cms_jobs (kind, payload, status, created_at) VALUES (?, ?, 'queued', ?)",
        (kind, json.dumps(payload or {}, ensure_ascii=False), _now()),
    )
    conn.commit()
    return cur.lastrowid, ""


def claim_next(conn):
    """يسحب مهمة واحدة بشكل ذرّي حتى لو فيه أكتر من عامل."""
    conn.execute("BEGIN IMMEDIATE")
    row = conn.execute(
        "SELECT * FROM cms_jobs WHERE status = 'queued' ORDER BY id LIMIT 1"
    ).fetchone()
    if not row:
        conn.commit()
        return None
    conn.execute(
        "UPDATE cms_jobs SET status = 'running', attempts = attempts + 1, started_at = ? WHERE id = ?",
        (_now(), row["id"]),
    )
    conn.commit()
    return conn.execute("SELECT * FROM cms_jobs WHERE id = ?", (row["id"],)).fetchone()


def finish(conn, job_id, ok, result=""):
    conn.execute(
        "UPDATE cms_jobs SET status = ?, result = ?, finished_at = ? WHERE id = ?",
        ("done" if ok else "failed", result[:500], _now(), job_id),
    )
    conn.commit()


def retry(conn, job_id):
    conn.execute(
        "UPDATE cms_jobs SET status = 'queued', started_at = '', finished_at = '', result = '' WHERE id = ? AND status = 'failed'",
        (job_id,),
    )
    conn.commit()


def jobs(conn, limit=100):
    ensure(conn)
    return conn.execute(
        "SELECT * FROM cms_jobs ORDER BY id DESC LIMIT ?", (limit,)
    ).fetchall()


def stats(conn):
    ensure(conn)
    counts = {key: 0 for key in STATUS_LABELS}
    for row in conn.execute("SELECT status, COUNT(*) AS n FROM cms_jobs GROUP BY status"):
        counts[row["status"]] = row["n"]
    return counts


# ---------------- التنفيذ ----------------

def _run_verify_media(conn, payload):
    """يعيد حساب بصمة sha256 لكل ملف ويقارنها بالمخزّنة، ويصلّح الحجم لو اختلف."""
    rows = conn.execute("SELECT * FROM cms_media").fetchall()
    checked = 0
    problems = []
    for row in rows:
        path = cms.media_path(row)
        if not os.path.exists(path):
            problems.append("%s: الملف مش موجود" % row["filename"])
            continue
        with open(path, "rb") as fh:
            digest = hashlib.sha256(fh.read()).hexdigest()
        checked += 1
        if row["sha256"] and digest != row["sha256"]:
            problems.append("%s: البصمة مختلفة" % row["filename"])
        size = os.path.getsize(path)
        if size != row["bytes"]:
            conn.execute("UPDATE cms_media SET bytes = ? WHERE id = ?", (size, row["id"]))
    conn.commit()
    return "تم فحص %d ملف، ومشاكل: %d" % (checked, len(problems)), problems


def _run_reindex(conn, payload):
    """يعيد بناء جدول فهرس بحث بسيط على صفحات CMS والمقالات المنشورة."""
    conn.executescript(
        """
CREATE TABLE IF NOT EXISTS cms_search_index (
    ref TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    body TEXT NOT NULL
);
DELETE FROM cms_search_index;
"""
    )
    count = 0
    for row in conn.execute("SELECT id, slug, title, body FROM cms_pages").fetchall():
        conn.execute(
            "INSERT OR REPLACE INTO cms_search_index (ref, title, body) VALUES (?, ?, ?)",
            ("page:%s" % row["id"], row["title"] or "", row["body"] or ""),
        )
        count += 1
    conn.commit()
    return "تمت فهرسة %d صفحة" % count, []


def _run_noop(conn, payload):
    time.sleep(0.2)
    return "تمت المهمة التجريبية", []


HANDLERS = {
    "verify_media": _run_verify_media,
    "reindex": _run_reindex,
    "noop": _run_noop,
}


def process_once(connect=cms.connect):
    """ينفّذ مهمة واحدة. يرجع True لو نفّذ حاجة، وFalse لو الطابور فاضي."""
    conn = connect()
    try:
        ensure(conn)
        job = claim_next(conn)
        if not job:
            return False
        handler = HANDLERS.get(job["kind"])
        try:
            if not handler:
                raise ValueError("نوع غير معروف: %s" % job["kind"])
            payload = json.loads(job["payload"] or "{}")
            summary, problems = handler(conn, payload)
            if problems:
                summary += " | " + "; ".join(problems[:5])
            finish(conn, job["id"], True, summary)
        except Exception as exc:  # noqa: BLE001 - نسجّل أي فشل بدل ما نوقّع العامل
            finish(conn, job["id"], False, "%s: %s" % (type(exc).__name__, exc))
        return True
    finally:
        conn.close()


_worker_lock = threading.Lock()
_worker_started = False


def start_worker(interval=2.0, connect=cms.connect):
    """يشغّل عامل خلفي مرة واحدة فقط داخل العملية."""
    global _worker_started
    with _worker_lock:
        if _worker_started:
            return False
        _worker_started = True

    def loop():
        while True:
            try:
                worked = process_once(connect)
            except Exception:
                worked = False
            if not worked:
                time.sleep(interval)

    thread = threading.Thread(target=loop, name="cms-jobs", daemon=True)
    thread.start()
    return True
