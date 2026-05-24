# Contributing

This repo accepts book-derived skills that are useful, narrow enough to trigger reliably, and safe to publish.

## What Makes A Good Book Skill

- It turns the book's ideas into an agent workflow.
- It names the task clearly in `description`, because agents use that field for skill discovery.
- It avoids copyright problems by using original wording, brief attribution, and procedural summaries.
- It includes references only when they help the agent perform the task.
- It has a focused scope. Prefer several small skills over one large catch-all skill.

## Add A New Title

1. Open an issue using the "New book skill" template.
2. Create or choose `books/<book-id>/`.
3. Create `books/<book-id>/skills/<skill-id>/SKILL.md`.
4. Add optional files under `references/`, `scripts/`, or `assets/`.
5. Add the book and skill entry to `catalog.json`.
6. Run `python3 scripts/validate_catalog.py`.
7. Open a pull request.

## Required Skill Metadata

Every `SKILL.md` needs YAML frontmatter:

```yaml
---
name: skill-id
description: Use when the user needs ...
---
```

The `name` must match the skill folder name and the nested skill id in `catalog.json`.

## Copyright Rules

Do not submit:

- Copied chapters, pages, exercises, or appendices.
- Long quoted passages.
- Condensed chapter-by-chapter summaries that replace the book.
- Proprietary diagrams, worksheets, or tables.

Do submit:

- Original workflows inspired by the book.
- Short attributed quotes when needed.
- Practical checklists written in your own words.
- References that tell an agent when to apply a concept.

## Pull Request Review

All PRs should explain:

- Which book the skill is based on.
- What tasks should trigger the skill.
- What files were added or changed.
- How copyright risk was handled.
- How validation was run.

Maintainers may ask for narrower scope, clearer trigger descriptions, or removal of source text.
