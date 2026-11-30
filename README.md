# project-docs-lifecycle

A [Claude Code](https://claude.com/claude-code) skill that sets up and guides the **documentation of a software project from idea to go-live**: source spec → PRD → architecture → agent instructions → development process → UAT → code-vs-docs audit → client review package (PDF).

It is **not** a template pack that fills itself in. Its core rule: **it never assumes project facts.** It interviews you first, scaffolds only after you confirm, and anything you did not answer stays as a visible `<!-- FILL -->` placeholder instead of an invented answer.

## Why

Project docs rarely fail from lack of detail. They fail from:

- **Drift**: the PRD, the architecture documents, and the code say different things.
- **Silent assumptions**: an agent "helpfully" decides a business rule nobody stated.
- **Unverified "done"**: a tracker says complete, the code says otherwise.

The skill encodes one process that prevents these: one source of truth per kind of information, requirement changes always updated in both directions, decisions logged **before** coding, and audits that treat code as truth and documents as claims.

## What you get

| Phase | Documents | Purpose |
| --- | --- | --- |
| Pre-development | `docs/spec/`, `docs/prd/`, `docs/architecture/`, `AGENTS.md`, `CLAUDE.md`, `docs/INDEX.md` | What and why, per-module requirements, technical decisions, agent instructions |
| Development | `docs/development/`: roadmap, checklist (+ status tracker), git-workflow, codebase-map, work-log, revision-log | Daily process: order, definition of done, branching, progress and decision trail |
| Release | `uat-checklist.md`, `server-access.md` (gitignored) | Owner sign-off before go-live |
| Verification | `docs/audit/` with fix-log, re-audit, client-review | Compare code vs docs, fix, re-test, collect decisions for the client |
| Client review | `docs/review-package/` → PDF | Seeded data, decisions for the client, step-by-step test scenarios |

Each document has a reference in [`references/`](references/) describing its purpose, required structure, content rules, and common mistakes. Skeletons are in [`templates/`](templates/).

## Requirements

- Claude Code (any surface that supports skills).
- `bash` for the scaffold script.
- Only for the review-package PDF: Python 3, `markdown`, `weasyprint` (and Pango on the system). Install them inside a virtualenv; see `references/08-review-package.md`.

## Install

```bash
git clone https://github.com/ferdyhape/project-docs-lifecycle ~/.claude/skills/project-docs-lifecycle
```

Start a new Claude Code session afterwards so the skill is picked up. To update later: `git -C ~/.claude/skills/project-docs-lifecycle pull`.

## Use

In a project folder, ask Claude something like:

> Set up the documentation for this project.

or invoke `/project-docs-lifecycle`. What happens:

1. **Gate 0 intake.** Claude asks you: project name and one-line description, document language, which doc sets you want now, whether the stack is decided, repo host and branch strategy, who decides and who opens/merges PRs, and any existing material. Choice questions come as selectable options, free-text ones in chat. "No preference" is not treated as an answer.
2. **Summary and correction.** Claude restates its understanding; you correct it.
3. **Scaffold** (only after you confirm):
   ```bash
   ~/.claude/skills/project-docs-lifecycle/scripts/scaffold.sh <project-folder> "<Project Name>" --confirmed --with <packs>
   ```
4. **Fill in order**: spec → PRD → architecture → roadmap/checklist → `AGENTS.md`. Before each document Claude asks that document's questions (Gates 1–4). Unanswered items remain `<!-- FILL -->` or are tagged `(assumed, confirm)`.
5. **Near release**, add the packs you want (audit, review package, UAT) without touching existing documents:
   ```bash
   ~/.claude/skills/project-docs-lifecycle/scripts/scaffold.sh <project-folder> "<Project Name>" --confirmed --with audit,review-package --packs-only
   ```

Check what is still unfilled at any time:

```bash
~/.claude/skills/project-docs-lifecycle/scripts/scaffold.sh <project-folder> --check
```

### Scaffold script reference

| Command | Effect |
| --- | --- |
| `scaffold.sh <dir> "<Name>" --confirmed` | Core set only: `AGENTS.md`, `CLAUDE.md`, `docs/INDEX.md`, spec, PRD, architecture (ADR + overview), development docs |
| `scaffold.sh <dir> "<Name>" --confirmed --with data-model,flows,…` | Core + the optional packs you chose |
| `scaffold.sh <dir> "<Name>" --confirmed --with <pack> --packs-only` | Add packs later without recreating dropped core files |
| `scaffold.sh --list-packs` | Optional packs and when each applies |
| `scaffold.sh <dir> --check` | Counts `FILL` markers, `(assumed, confirm)` tags, `(candidate)` rules, `{{...}}` and blank placeholders, with per-file FILL counts |

It refuses to run without `--confirmed` (meaning: the intake questions were answered), never overwrites existing files, and adds `docs/development/server-access.md` to `.gitignore`.

## Principles

1. One source of truth per kind of information; other documents link, never copy.
2. Requirement changes are two-way: PRD, source spec, and affected architecture documents updated together and logged.
3. Ambiguity gets a concrete-example question, answered and logged **before** coding.
4. Code is truth; documents are claims.
5. Honest limits: say what was not verified and what is still a guess.

Details: [`references/principles.md`](references/principles.md).

## Customizing

- **Language:** templates are English. If you choose another language at intake, Claude translates headings and boilerplate as it fills each file.
- **Dropping a document** (e.g. no design system for an API): delete it and remove its links (`grep -rn "<file>" AGENTS.md docs`), log it in the revision log.
- **Core templates are neutral skeletons.** They contain no roles table, database, server, or review-process assumptions. A section that does not apply is marked `Not applicable — decided <date> by <who>` and logged. Content only some projects need (roles, schema rules, hosting, UI rules, …) is in `references/09-optional-blocks.md` and is added only after you confirm it.
- **Optional packs** (`data-model`, `flows`, `design-system`, `uat`, `server-access`, `audit`, `review-package`, `copilot`) are created only if you choose them.

## Layout

```
SKILL.md          entry point: document map, hard rules, how to use
references/       per-document purpose, format, rules, common mistakes (+ 00-intake.md question gates)
templates/core/   neutral skeletons always scaffolded
templates/packs/  optional document packs (+ PDF build tooling in review-package)
scripts/          scaffold.sh
```

## Status and limits

- **Interactive flow tested in four live rounds**, with another Claude session role-playing the user on fictional projects of different types (two web apps, a CLI tool with no database, roles, or UI, and a solo notebook with no tests, remote, or review): intake, spec, PRD, architecture, development docs, `AGENTS.md`, adding optional packs, and dropping a document. In every round anything the "user" skipped stayed `<!-- FILL -->`, and an assumption an agent slipped in was caught and withdrawn when denied.
- **Template neutrality**: round 3 showed that patching a web-product skeleton line by line never converges, so the core templates were rewritten as neutral skeletons and everything project-type-specific moved to optional packs and `references/09-optional-blocks.md`. A live round on a solo notebook then confirmed the core is usable with "Not applicable" everywhere it needs to be, and its findings (install-time anchor bug after translation, noisy git-workflow, `--check` false positives) were fixed. A fifth round on a new project type has not been run.
- **Not yet exercised:** a real project with real code, the audit/re-audit flow on actual code, and a full review-package PDF with real content (the scaffold and a sample PDF build do run).
- "Never assume" is an instruction to the agent, not a technical lock. The script enforces only `--confirmed`. `--check` cannot tell an intentional `FILL` (user skipped it) from a forgotten one, so read its counts with that in mind.
- Issues and improvements are welcome.
