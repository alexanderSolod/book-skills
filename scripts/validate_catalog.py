#!/usr/bin/env python3
"""Validate catalog.json and skill frontmatter."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog.json"
BOOKS = ROOT / "books"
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


def validate_skill(book_id: str, book_dir: Path, entry: dict, seen_skills: set[str]) -> None:
    skill_id = entry.get("id")
    if not isinstance(skill_id, str) or not ID_RE.match(skill_id):
        fail(f"invalid skill id: {skill_id!r}")
    if skill_id in seen_skills:
        fail(f"duplicate skill id: {skill_id}")
    seen_skills.add(skill_id)

    for field in ["name", "description", "install_path", "entrypoint", "tags"]:
        if field not in entry:
            fail(f"{book_id}/{skill_id} is missing catalog field {field}")

    skill_dir = ROOT / entry["install_path"]
    entrypoint = ROOT / entry["entrypoint"]
    expected_dir = book_dir / "skills" / skill_id
    if skill_dir != expected_dir:
        fail(f"{skill_id} install_path must be {expected_dir.relative_to(ROOT)}")
    if entrypoint != skill_dir / "SKILL.md":
        fail(f"{skill_id} entrypoint must be {expected_dir.relative_to(ROOT)}/SKILL.md")
    if not entrypoint.exists():
        fail(f"{entry['entrypoint']} does not exist")

    metadata = read_frontmatter(entrypoint)
    if metadata.get("name") != skill_id:
        fail(f"{entry['entrypoint']} frontmatter name must be {skill_id}")
    if not metadata.get("description"):
        fail(f"{entry['entrypoint']} frontmatter description is required")
    if not isinstance(entry["tags"], list) or not entry["tags"]:
        fail(f"{skill_id} tags must be a non-empty list")


def main() -> None:
    if not CATALOG.exists():
        fail("catalog.json is missing")
    if not BOOKS.exists():
        fail("books/ is missing")

    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    books = catalog.get("books")
    if not isinstance(books, list) or not books:
        fail("catalog.json must contain a non-empty books list")

    seen_books: set[str] = set()
    seen_skills: set[str] = set()
    skill_count = 0

    for book in books:
        book_id = book.get("id")
        if not isinstance(book_id, str) or not ID_RE.match(book_id):
            fail(f"invalid book id: {book_id!r}")
        if book_id in seen_books:
            fail(f"duplicate book id: {book_id}")
        seen_books.add(book_id)

        for field in ["title", "authors", "category", "description", "path", "skills"]:
            if field not in book:
                fail(f"{book_id} is missing book field {field}")
        if not isinstance(book["authors"], list) or not book["authors"]:
            fail(f"{book_id} authors must be a non-empty list")

        book_dir = ROOT / book["path"]
        if book_dir != BOOKS / book_id:
            fail(f"{book_id} path must be books/{book_id}")
        if not book_dir.exists():
            fail(f"{book['path']} does not exist")

        skills = book["skills"]
        if not isinstance(skills, list) or not skills:
            fail(f"{book_id} must contain a non-empty skills list")

        catalog_skill_ids: set[str] = set()
        for entry in skills:
            validate_skill(book_id, book_dir, entry, seen_skills)
            catalog_skill_ids.add(entry["id"])
            skill_count += 1

        skills_dir = book_dir / "skills"
        if not skills_dir.exists():
            fail(f"{book_id} is missing skills/")
        skill_dirs = {path.name for path in skills_dir.iterdir() if path.is_dir()}
        missing_from_catalog = sorted(skill_dirs - catalog_skill_ids)
        if missing_from_catalog:
            fail(f"{book_id} skill folders missing from catalog: {', '.join(missing_from_catalog)}")

    book_dirs = {path.name for path in BOOKS.iterdir() if path.is_dir()}
    missing_books = sorted(book_dirs - seen_books)
    if missing_books:
        fail(f"book folders missing from catalog: {', '.join(missing_books)}")

    print(f"Validated {len(books)} books and {skill_count} skills.")


if __name__ == "__main__":
    main()
