#!/usr/bin/env python3
"""Combine the one-file-per-entry data into single JSON files for the website.

Reads violations/data/officials/*.json and violations/data/reddit/*.json and
writes docs/data/officials.json and docs/data/reddit.json, so the site fetches
two files instead of one request per entry. Run by the Pages workflow on every
push to main; can also be run by hand.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent  # repo root

def combine(kind):
    folder = ROOT / "violations" / "data" / kind
    entries = []
    for path in sorted(folder.glob("*.json")) if folder.exists() else []:
        entries.append(json.loads(path.read_text(encoding="utf-8")))
    entries.sort(key=lambda e: e.get("date", ""), reverse=True)
    out = ROOT / "docs" / "data" / f"{kind}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(entries, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{kind}: {len(entries)} entries -> {out.relative_to(ROOT)}")

combine("officials")
combine("reddit")
