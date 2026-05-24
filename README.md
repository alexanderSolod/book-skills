# Book Skills

A public catalog of agent skills distilled from books.

This repository is meant to be useful to both people and agents:

- People can browse the catalog, read what each skill does, and install a skill folder.
- Agents can discover skills from `catalog.json`, then load only the relevant `SKILL.md` and references.
- Contributors can propose new book-derived skills through pull requests.

## Catalog

| Skill | Source | Use it for |
| --- | --- | --- |
| [`elements-of-style`](skills/elements-of-style/SKILL.md) | *The Elements of Style* by William Strunk Jr. and E. B. White | Rewriting prose for clarity, brevity, and vigor |
| [`pitch-builder`](skills/pitch-builder/SKILL.md) | *Pitch Anything* by Oren Klaff | Building persuasive pitch scripts and narratives |
| [`pitch-review`](skills/pitch-review/SKILL.md) | *Pitch Anything* by Oren Klaff | Auditing pitches, proposals, and sales copy |
| [`frame-control`](skills/frame-control/SKILL.md) | *Pitch Anything* by Oren Klaff | Preparing for negotiation and meeting power dynamics |

Agents should start with [`catalog.json`](catalog.json).

## Repository Layout

```text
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
git clone https://github.com/alexanderSolod/book-skills.git
cp -R book-skills/skills/elements-of-style ~/.codex/skills/
```

For agents, use the `install_path` field in `catalog.json`.

## Contribute A Skill

1. Create a new folder under `skills/<skill-id>/`.
2. Add `skills/<skill-id>/SKILL.md` with valid YAML frontmatter.
3. Add the skill to `catalog.json`.
4. Run validation:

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
