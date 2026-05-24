#!/usr/bin/env python3
"""Validate catalog.json and skill frontmatter."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog.json"
SKILLS = ROOT / "skills"
ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    sys.exit(1)


def read_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail(f"{path.relative_to(ROOT)} must start with YAML frontmatter")

    try:
        _, raw, _ = text.split("---\n", 2)
    except ValueError:
        fail(f"{path.relative_to(ROOT)} has invalid YAML frontmatter")

    values: dict[str, str] = {}
    for line in raw.splitlines():
        if not line.strip():
            continue
        if ":" not in line:
            fail(f"{path.relative_to(ROOT)} has unsupported frontmatter line: {line}")
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


def main() -> None:
    if not CATALOG.exists():
        fail("catalog.json is missing")
    if not SKILLS.exists():
        fail("skills/ is missing")

    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    entries = catalog.get("skills")
    if not isinstance(entries, list) or not entries:
        fail("catalog.json must contain a non-empty skills list")

    seen: set[str] = set()
    for entry in entries:
        skill_id = entry.get("id")
        if not isinstance(skill_id, str) or not ID_RE.match(skill_id):
            fail(f"invalid skill id: {skill_id!r}")
        if skill_id in seen:
            fail(f"duplicate skill id: {skill_id}")
        seen.add(skill_id)

        for field in ["name", "description", "category", "install_path", "entrypoint", "tags", "source"]:
            if field not in entry:
                fail(f"{skill_id} is missing catalog field {field}")

        skill_dir = ROOT / entry["install_path"]
        entrypoint = ROOT / entry["entrypoint"]
        if skill_dir != SKILLS / skill_id:
            fail(f"{skill_id} install_path must be skills/{skill_id}")
        if entrypoint != skill_dir / "SKILL.md":
            fail(f"{skill_id} entrypoint must be skills/{skill_id}/SKILL.md")
        if not entrypoint.exists():
            fail(f"{entry['entrypoint']} does not exist")

        metadata = read_frontmatter(entrypoint)
        if metadata.get("name") != skill_id:
            fail(f"{entry['entrypoint']} frontmatter name must be {skill_id}")
        if not metadata.get("description"):
            fail(f"{entry['entrypoint']} frontmatter description is required")

        source = entry["source"]
        if not isinstance(source, dict) or not source.get("title") or not source.get("authors"):
            fail(f"{skill_id} source must include title and authors")
        if not isinstance(entry["tags"], list) or not entry["tags"]:
            fail(f"{skill_id} tags must be a non-empty list")

    skill_dirs = {path.name for path in SKILLS.iterdir() if path.is_dir()}
    missing_from_catalog = sorted(skill_dirs - seen)
    if missing_from_catalog:
        fail(f"skill folders missing from catalog: {', '.join(missing_from_catalog)}")

    print(f"Validated {len(entries)} skills.")


if __name__ == "__main__":
    main()

