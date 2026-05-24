# GitHub Setup

After creating the public GitHub repo, use these settings.

## Branch Protection

Protect `main`:

- Require a pull request before merging.
- Require approvals.
- Require review from Code Owners.
- Optionally require status checks after adding a validation workflow.
- Do not allow bypassing the above settings unless you want emergency maintainer access.

With `CODEOWNERS` set to `@alexanderSolod`, GitHub will request your review on every pull request.

## Suggested Repo Metadata

- Description: `Agent skills distilled from books`
- Topics: `agents`, `skills`, `codex`, `books`, `prompt-engineering`
- Visibility: public

## Publish Commands

From this folder:

```bash
git remote add origin https://github.com/alexanderSolod/skill-library.git
git branch -M main
git add .
git commit -m "Initial book skills repository"
git push -u origin main
```

## Optional CI

The repo includes `scripts/validate_catalog.py`. To add GitHub Actions validation later, authenticate the GitHub CLI with the `workflow` scope and add a workflow that runs:

```bash
python3 scripts/validate_catalog.py
```
