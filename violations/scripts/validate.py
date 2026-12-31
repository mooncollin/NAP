#!/usr/bin/env python3
"""Check every data entry against the rules in schema/.

Standard library only, so it runs anywhere and in CI with no installs.
Exits non-zero and prints one line per problem when anything fails.
"""

import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CATEGORIES = {
    "theft",
    "assault",
    "murder",
    "war-military",
    "threat-of-violence",
    "surveillance",
    "conscription",
        "other-coercion",
}

RULES = {
    "officials": {
        "required": [
            "id", "official", "office", "level", "location", "act_type",
            "measure", "date", "categories", "description", "source_url",
        ],
        "enums": {
            "level": {"federal", "state", "county", "city"},
            "act_type": {
                "vote", "sponsorship", "signing", "executive-order",
                "levy", "budget", "other",
            },
            "categories": CATEGORIES,
        },
        "url_field": "source_url",
    },
    "reddit": {
        "required": [
            "id", "username", "permalink", "subreddit", "date", "quote",
            "categories",
        ],
        "enums": {"category": CATEGORIES},
        "url_field": "permalink",
    },
}

ID_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def check_entry(path, entry, rules, seen_ids):
    problems = []
    name = path.relative_to(ROOT)

    for field in rules["required"]:
        if field not in entry:
            problems.append(f"{name}: missing field {field!r}")
        elif isinstance(entry[field], str) and not entry[field].strip():
            problems.append(f"{name}: field {field!r} is empty")

    allowed = set(rules["required"]) | {"note", "borderline"}
    for field in entry:
        if field not in allowed:
            problems.append(f"{name}: unknown field {field!r}")

    entry_id = entry.get("id", "")
    if entry_id:
        if not ID_PATTERN.match(entry_id):
            problems.append(f"{name}: id {entry_id!r} is not lowercase-hyphenated")
        if entry_id != path.stem:
            problems.append(f"{name}: id {entry_id!r} does not match the filename")
        if entry_id in seen_ids:
            problems.append(f"{name}: duplicate id {entry_id!r}")
        seen_ids.add(entry_id)

    for field, values in rules["enums"].items():
        if field in entry:
            vals = entry[field] if isinstance(entry[field], list) else [entry[field]]
            for val in vals:
                if val not in values:
                    problems.append(
                        f"{name}: {field} {val!r} is not one of {sorted(values)}"
                    )

    if "date" in entry:
        try:
            date.fromisoformat(entry["date"])
        except (TypeError, ValueError):
            problems.append(f"{name}: date {entry['date']!r} is not YYYY-MM-DD")

    url = entry.get(rules["url_field"], "")
    if url and not url.startswith("https://"):
        problems.append(f"{name}: {rules['url_field']} must be an https URL")

    return problems


def main():
    problems = []
    counts = {}
    for kind, rules in RULES.items():
        folder = ROOT / "data" / kind
        seen_ids = set()
        files = sorted(folder.glob("*.json")) if folder.exists() else []
        counts[kind] = len(files)
        for path in files:
            try:
                entry = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError) as error:
                problems.append(f"{path.relative_to(ROOT)}: not valid JSON ({error})")
                continue
            if not isinstance(entry, dict):
                problems.append(f"{path.relative_to(ROOT)}: entry is not a JSON object")
                continue
            problems.extend(check_entry(path, entry, rules, seen_ids))

    for problem in problems:
        print(problem)
    if problems:
        print(f"\n{len(problems)} problem(s) found.")
        return 1
    print(
        f"OK: {counts['officials']} official record(s), "
        f"{counts['reddit']} Reddit entr(ies), no problems."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
