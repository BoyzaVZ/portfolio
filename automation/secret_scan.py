#!/usr/bin/env python3
"""Scan a folder for likely secrets before publishing it.

Usage:
    python3 secret_scan.py [path]

Flags credential-shaped strings (API keys, tokens, private keys,
password assignments, .env files). Exit code 1 if anything is found.
This is a seatbelt, not a guarantee — still eyeball the diff.
"""
import os
import re
import sys

PATTERNS = [
    ("private key", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("aws key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("github token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b")),
    ("openai-style key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("bearer token", re.compile(r"Bearer\s+[A-Za-z0-9._-]{20,}")),
    ("password assignment",
     re.compile(r"(?i)\b(password|passwd|secret|api[_-]?key|token)\s*[:=]\s*['\"][^'\"]{6,}['\"]")),
    ("env-style secret",
     re.compile(r"(?m)^[A-Z0-9_]*(KEY|TOKEN|SECRET|PASSWORD)[A-Z0-9_]*=\S+")),
]
SKIP_DIRS = {".git", "__pycache__", "node_modules"}
TEXT_EXT = {".py", ".md", ".txt", ".json", ".yml", ".yaml", ".toml",
            ".js", ".ts", ".html", ".css", ".sh", ".cfg", ".ini", ""}


def scan(root):
    hits = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            path = os.path.join(dirpath, name)
            if name.startswith(".env"):
                hits.append((path, 0, ".env file"))
                continue
            if os.path.splitext(name)[1] not in TEXT_EXT:
                continue
            try:
                lines = open(path, encoding="utf-8",
                             errors="strict").read().splitlines()
            except (UnicodeDecodeError, OSError):
                continue
            for lineno, line in enumerate(lines, 1):
                for label, pattern in PATTERNS:
                    if pattern.search(line):
                        hits.append((path, lineno, label))
    return hits


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    hits = scan(root)
    for path, lineno, label in hits:
        print(f"HIT  {path}:{lineno}  {label}")
    print(f"scanned {root}: {len(hits)} hits")
    sys.exit(1 if hits else 0)


if __name__ == "__main__":
    main()
