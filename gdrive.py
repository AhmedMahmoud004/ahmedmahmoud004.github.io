# -*- coding: utf-8 -*-
"""ربط Google Drive بنطاق drive.file فقط: تفويض، رمز تحديث، مجلد التطبيق، رفع وحذف."""

import json
import os
import urllib.parse
import urllib.error
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
CONFIG = os.path.join(BASE, "instance", "google_oauth.json")
TOKEN = os.path.join(BASE, "instance", "google_token.json")
FOLDER_NAME = "موقع تكنولوجيا الكفيف المصري"
AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
TOKEN_URL = "https://oauth2.googleapis.com/token"
API = "https://www.googleapis.com/drive/v3"
UPLOAD = "https://www.googleapis.com/upload/drive/v3/files"


def configured():
    return os.path.exists(CONFIG)


def _config():
    with open(CONFIG, encoding="utf-8") as fh:
        return json.load(fh)


def connected():
    return os.path.exists(TOKEN)


def _token():
    with open(TOKEN, encoding="utf-8") as fh:
        return json.load(fh)


def _save_token(data):
    with open(TOKEN, "w", encoding="utf-8") as fh:
        json.dump(data, fh)
    try:
        os.chmod(TOKEN, 0o600)
    except OSError:
        pass


def auth_url(state):
    cfg = _config()
    params = {
        "client_id": cfg["client_id"],
        "redirect_uri": cfg["redirect_uri"],
        "response_type": "code",
        "scope": cfg["scope"],
        "access_type": "offline",
        "prompt": "consent",
        "include_granted_scopes": "true",
        "state": state,
    }
    return AUTH_URL + "?" + urllib.parse.urlencode(params)


def _note_error(text):
    try:
        path = os.path.join(BASE, "instance", "oauth_err.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        os.chmod(path, 0o600)
    except Exception:  # noqa: BLE001
        pass


def exchange(code):
    cfg = _config()
    body = urllib.parse.urlencode({
        "code": code,
        "client_id": cfg["client_id"],
        "client_secret": cfg["client_secret"],
        "redirect_uri": cfg["redirect_uri"],
        "grant_type": "authorization_code",
    }).encode("utf-8")
    request = urllib.request.Request(TOKEN_URL, data=body,
                                     headers={"Content-Type": "application/x-www-form-urlencoded"})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:  # noqa: PERF203
        detail = exc.read().decode("utf-8", "replace")[:600]
        _note_error("HTTP %s %s" % (exc.code, detail))
        raise
    except Exception as exc:  # noqa: BLE001
        _note_error("%s: %s" % (type(exc).__name__, exc))
        raise
    if not data.get("refresh_token"):
        _note_error("no refresh token: %s" % json.dumps(data)[:400])
        raise RuntimeError("no refresh token")
    try:
        _save_token({"refresh_token": data["refresh_token"], "access_token": data.get("access_token", "")})
    except Exception as exc:  # noqa: BLE001
        _note_error("save token failed: %s: %s" % (type(exc).__name__, exc))
        raise
    return True


def access_token():
    data = _token()
    body = urllib.parse.urlencode({
        "client_id": _config()["client_id"],
        "client_secret": _config()["client_secret"],
        "refresh_token": data["refresh_token"],
        "grant_type": "refresh_token",
    }).encode("utf-8")
    request = urllib.request.Request(TOKEN_URL, data=body,
                                     headers={"Content-Type": "application/x-www-form-urlencoded"})
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.loads(response.read().decode("utf-8"))
    return payload["access_token"]


def _api(method, url, token, body=None, headers=None):
    merged = {"Authorization": "Bearer " + token}
    merged.update(headers or {})
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        merged["Content-Type"] = "application/json"
    request = urllib.request.Request(url, data=data, headers=merged, method=method)
    with urllib.request.urlopen(request, timeout=60) as response:
        raw = response.read().decode("utf-8")
    return json.loads(raw) if raw.strip() else {}


def ensure_folder(token):
    query = urllib.parse.urlencode({
        "q": "name='%s' and mimeType='application/vnd.google-apps.folder' and trashed=false" % FOLDER_NAME,
        "fields": "files(id,name)",
        "spaces": "drive",
    })
    found = _api("GET", API + "/files?" + query, token)
    files = found.get("files") or []
    if files:
        return files[0]["id"]
    created = _api("POST", API + "/files", token, body={"name": FOLDER_NAME,
                                                        "mimeType": "application/vnd.google-apps.folder"})
    return created["id"]


def upload(name, data, mimetype="application/octet-stream"):
    token = access_token()
    folder = ensure_folder(token)
    boundary = "----ebtboundary7f3c"
    metadata = json.dumps({"name": name, "parents": [folder]}).encode("utf-8")
    body = (
        ("--%s\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n" % boundary).encode("utf-8")
        + metadata
        + ("\r\n--%s\r\nContent-Type: %s\r\n\r\n" % (boundary, mimetype)).encode("utf-8")
        + data
        + ("\r\n--%s--\r\n" % boundary).encode("utf-8")
    )
    request = urllib.request.Request(
        UPLOAD + "?uploadType=multipart&fields=id,name,webViewLink,size",
        data=body,
        headers={"Authorization": "Bearer " + token,
                 "Content-Type": "multipart/related; boundary=%s" % boundary},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=120) as response:
        payload = json.loads(response.read().decode("utf-8"))
    return payload


def delete(file_id):
    token = access_token()
    request = urllib.request.Request(API + "/files/" + urllib.parse.quote(file_id),
                                     headers={"Authorization": "Bearer " + token}, method="DELETE")
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.status in (200, 204)
