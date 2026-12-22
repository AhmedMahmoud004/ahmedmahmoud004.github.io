# -*- coding: utf-8 -*-
"""يستخرج معرّف قاعدة D1 بالاسم من مخرجات wrangler --json. يطبع سطرًا واحدًا أو لا شيء."""
import json
import sys

NAME = "egblindtech-content"


def main(path):
    try:
        data = json.load(open(path, encoding="utf-8"))
    except Exception:
        return 0
    if isinstance(data, dict):
        data = data.get("result") or data.get("databases") or []
        if isinstance(data, dict):
            data = [data]
    for item in data or []:
        if isinstance(item, dict) and item.get("name") == NAME:
            print(item.get("uuid") or item.get("id") or "")
            return 0
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/dbs.json"))
