# Skill Library

A public catalog of agent skills distilled from books.

This repository is meant to be useful to both people and agents:

- People can browse the catalog, read what each skill does, and install a skill folder.
- Agents can discover skills from `catalog.json`, then load only the relevant `SKILL.md` and references.
- Contributors can propose new book-derived skills through pull requests.

## Catalog

| Book | Skills |
| --- | --- |
| *The Elements of Style* by William Strunk Jr. and E. B. White | [`elements-of-style`](books/the-elements-of-style/skills/elements-of-style/SKILL.md) |
| *Pitch Anything* by Oren Klaff | [`pitch-builder`](books/pitch-anything/skills/pitch-builder/SKILL.md), [`pitch-review`](books/pitch-anything/skills/pitch-review/SKILL.md), [`frame-control`](books/pitch-anything/skills/frame-control/SKILL.md) |

Agents should start with [`catalog.json`](catalog.json).

## Repository Layout

```text
books/
  book-id/
    skills/
      skill-id/
        SKILL.md
        references/
catalog.json
scripts/validate_catalog.py
docs/skill-format.md
```

Each skill is self-contained. The only required file is `SKILL.md`.

## Install A Skill

Clone the repo and copy the skill folder into your agent's skills directory:

```bash
git clone https://github.com/alexanderSolod/skill-library.git
cp -R skill-library/books/the-elements-of-style/skills/elements-of-style ~/.codex/skills/
```

For agents, use the `install_path` field in `catalog.json`.

## Contribute A Skill

1. Create or choose a book folder under `books/<book-id>/`.
2. Add a new folder under `books/<book-id>/skills/<skill-id>/`.
3. Add `books/<book-id>/skills/<skill-id>/SKILL.md` with valid YAML frontmatter.
4. Add the book and skill entry to `catalog.json`.
5. Run validation:

```bash
python3 scripts/validate_catalog.py
```

See [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`docs/skill-format.md`](docs/skill-format.md).

## Review Policy

New titles and material changes must be reviewed through pull requests. The repository includes:

- [`CODEOWNERS`](CODEOWNERS), which requests review from the owner for all changes.
- A pull request template that asks contributors to document source, scope, copyright handling, and tests.
- A local validator for catalog and skill metadata.

After publishing on GitHub, enable branch protection for `main` and require CODEOWNER review before merging.

## Copyright Standard

Skills should teach workflows, judgment, and operating procedures inspired by a book. Do not submit copied chapters, long excerpts, tables, proprietary worksheets, or replacement summaries that substitute for reading the book.

Short quotes are allowed only when necessary and properly attributed.
