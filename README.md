# project-docs-lifecycle

A Claude Code skill that carries a project's documentation set from pre-development to release: source spec → PRD → architecture → agent instructions → development process docs → UAT → code-vs-docs audit → client review package (PDF).

It stores the **purpose, format, and intent** of each document, not any project's content. It never assumes project facts: it asks first (see `references/00-intake.md`).

## Install

```bash
git clone https://github.com/ferdyhape/project-docs-lifecycle ~/.claude/skills/project-docs-lifecycle
```

## Use

Ask Claude to "set up project documentation" (or invoke `/project-docs-lifecycle`). It runs the intake questions, then scaffolds:

```bash
~/.claude/skills/project-docs-lifecycle/scripts/scaffold.sh <project-folder> "<Project Name>" early --confirmed   # pre-dev + development docs
~/.claude/skills/project-docs-lifecycle/scripts/scaffold.sh <project-folder> "<Project Name>" late --confirmed    # audit + review package
~/.claude/skills/project-docs-lifecycle/scripts/scaffold.sh <project-folder> --check                              # leftover placeholders
```

## Layout

- `SKILL.md` — entry point, document map, usage
- `references/` — per-document purpose, format, rules, common mistakes
- `templates/` — skeletons copied by the scaffold script (+ PDF build tooling)
- `scripts/scaffold.sh` — scaffolder (refuses to run without `--confirmed`)
