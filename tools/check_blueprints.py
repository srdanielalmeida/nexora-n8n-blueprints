#!/usr/bin/env python3
"""Sanitization gate for n8n blueprint JSON files.

Fails (exit 1) when a workflow under blueprints/ is empty/non-importable or contains
secrets, real credential ids, private hosts, IPs, phone numbers or personal e-mails.
Standard library only.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
BLUEPRINTS = ROOT / "blueprints"

ALLOWED_HOSTS = {
    "example.com", "example.org", "api.openai.com", "www.googleapis.com", "sheets.googleapis.com",
    "calendar.googleapis.com", "api.apollo.io", "api.hubapi.com", "docs.n8n.io", "n8n.io",
    "nexoratecnologia.com", "your-evolution-api.example.com",
}
PLACEHOLDER = re.compile(r"^(REPLACE_ME[\w\-]*|YOUR_[A-Z0-9_]+|\{\{.*\}\}|=\{\{.*\}\})$")

PATTERNS = {
    "OpenAI-style key": re.compile(r"sk-[A-Za-z0-9_\-]{20,}"),
    "GitHub token": re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}"),
    "Google API key": re.compile(r"AIza[0-9A-Za-z_\-]{30,}"),
    "AWS key": re.compile(r"AKIA[0-9A-Z]{16}"),
    "Bearer token": re.compile(r"Bearer\s+(?!\{\{|YOUR_|REPLACE_ME)[A-Za-z0-9_\-\.]{20,}"),
    "JWT": re.compile(r"eyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}"),
    "IPv4 address": re.compile(r"\b(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)\b"),
    "phone number": re.compile(r"wa\.me/\d{8,}|\+?\d{2}\s?\(?\d{2}\)?\s?9?\d{4}[\-\s]?\d{4}\b"),
    "e-mail": re.compile(r"[A-Za-z0-9._%+\-]+@(?!example\.)[A-Za-z0-9.\-]+\.[a-z]{2,}"),
    "webhook with real id": re.compile(r"/webhook(-test)?/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"),
}


def walk(node, path=""):
    if isinstance(node, dict):
        for k, v in node.items():
            yield from walk(v, f"{path}.{k}")
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from walk(v, f"{path}[{i}]")
    else:
        yield path, node


def check(file: Path) -> list[str]:
    problems: list[str] = []
    raw = file.read_text(encoding="utf-8-sig")
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        return [f"invalid JSON: {exc}"]
    if not isinstance(data, dict) or not data.get("name") or not data.get("nodes"):
        problems.append("not an importable workflow (needs 'name' and a non-empty 'nodes' list)")

    for node in (data.get("nodes") or []) if isinstance(data, dict) else []:
        for cred_type, cred in (node.get("credentials") or {}).items():
            cid = str(cred.get("id", ""))
            if cid and not PLACEHOLDER.match(cid):
                problems.append(f"node '{node.get('name')}': credential id for {cred_type} must be empty or REPLACE_ME*, found '{cid[:12]}…'")

    for path, value in walk(data):
        if not isinstance(value, str):
            continue
        for label, rx in PATTERNS.items():
            if rx.search(value):
                problems.append(f"{label} at {path}")
        for url in re.findall(r"https?://[^\s\"'<>]+", value):
            host = (urlparse(url).hostname or "").lower()
            if host and host not in ALLOWED_HOSTS and not host.endswith(".example.com"):
                problems.append(f"non-allow-listed host '{host}' at {path}")
    return problems


def main() -> int:
    files = sorted(BLUEPRINTS.glob("**/*.json"))
    if not files:
        print("No blueprint files found (nothing to check).")
        return 0
    failed = False
    for f in files:
        probs = check(f)
        rel = f.relative_to(ROOT)
        if probs:
            failed = True
            print(f"FAIL {rel}")
            for p in sorted(set(probs)):
                print(f"   - {p}")
        else:
            print(f"OK   {rel}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
