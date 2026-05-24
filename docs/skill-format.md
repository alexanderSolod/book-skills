# Skill Format

A skill lives in `skills/<skill-id>/`.

## Required

```text
skills/<skill-id>/SKILL.md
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
skills/<skill-id>/
  SKILL.md
  references/
  scripts/
  assets/
```

Use `references/` for optional knowledge that agents should load only when needed. Use `scripts/` for deterministic repeatable operations. Use `assets/` for templates or files that should be copied into outputs.

## Agent Discovery Contract

Agents should:

1. Read `catalog.json`.
2. Match user intent against each skill's `description`, `tags`, and `category`.
3. Load the selected skill's `entrypoint`.
4. Load referenced files only when `SKILL.md` says they are relevant.

## Naming

- Folder names use lowercase kebab-case.
- `SKILL.md` frontmatter `name` must match the folder.
- `catalog.json` `id` must match the folder.

