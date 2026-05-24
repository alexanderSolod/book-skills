# Skill Format

Books are the top-level catalog unit. Skills live under the book that inspired them.

## Required

```text
books/<book-id>/skills/<skill-id>/SKILL.md
```

`SKILL.md` must start with YAML frontmatter:

```yaml
---
name: skill-id
description: Use when ...
---
```

## Recommended Structure

```text
books/<book-id>/
  skills/
    <skill-id>/
      SKILL.md
      references/
      scripts/
      assets/
```

Use `references/` for optional knowledge that agents should load only when needed. Use `scripts/` for deterministic repeatable operations. Use `assets/` for templates or files that should be copied into outputs.

## Agent Discovery Contract

Agents should:

1. Read `catalog.json`.
2. Match user intent against each book's `title`, `description`, and `category`.
3. Match within that book against each skill's `description` and `tags`.
4. Load the selected skill's `entrypoint`.
5. Load referenced files only when `SKILL.md` says they are relevant.

## Naming

- Book and skill folder names use lowercase kebab-case.
- `SKILL.md` frontmatter `name` must match the folder.
- `catalog.json` book and skill ids must match their folders.
