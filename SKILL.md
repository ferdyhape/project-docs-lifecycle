---
name: project-docs-lifecycle
description: Standard documentation set for a software project, from pre-development to testing/release - source specification, PRD per module, architecture (ADR, overview, plus optional data model, flow diagrams, design system), AGENTS.md/CLAUDE.md, roadmap, checklist, git-workflow, codebase-map, work-log, revision-log, UAT checklist, code-vs-docs audit, fix-log, re-audit, client-review, and a client review package built to PDF. Use when starting a new project and needing the standard doc set scaffolded, when writing/filling/updating any of these documents, or when the user mentions scaffolding docs, AGENTS.md, PRD modules, phased roadmap, revision log, UAT checklist, audit, client review document, "same docs as the previous project", or "set up project documentation".
---

# Project Docs Lifecycle

A reusable documentation set for software projects, from idea to go-live. This skill stores the **purpose, format, and intent** of each document, not the content of any particular project. Content is always gathered fresh from the project at hand.

Skill instructions are in English. Generated project documents follow the user's language; ask at kickoff (e.g. Indonesian or English) and keep it consistent across the set.

## Principles that tie all documents together

Read [references/principles.md](references/principles.md) once at the start of a session. In short:

1. **One source of truth per kind of information.** Requirements in the PRD, the data model (if the project has one) in its own document, process in `development/`. Never duplicate.
2. **Requirement changes are always two-way.** Change the PRD, then update the source spec and any affected architecture document in the same change, and log it in the revision log.
3. **Never assume; ask with concrete examples**, then record the answer before coding.
4. **Record decisions BEFORE coding**, not afterwards.
5. **Code is truth; documents are claims.** Audits compare the two. Do not trust a "done" marker.
6. **Be honest about limits.** State what was not verified and what is still a guess.

## Document map by phase

| Phase | Document | Purpose | Detail |
| --- | --- | --- | --- |
| 1. Pre-development | `docs/spec/` | Source of truth for domain/business rules + numbered decision history | [01](references/01-source-spec.md) |
| | `docs/prd/` | Per-module requirements + open-question log | [02](references/02-prd.md) |
| | `docs/architecture/` | Stack ADR and overview (core); data model, flow diagrams, design system (optional packs) | [03](references/03-architecture.md) |
| | `AGENTS.md`, `CLAUDE.md`, `.github/copilot-instructions.md`, `docs/INDEX.md` | Agent instructions + documentation map | [04](references/04-agent-instructions.md) |
| 2. Development | `docs/development/`: roadmap, checklist, git-workflow, codebase-map, work-log, revision-log | Daily working process: order, definition of done, branching, progress and decision trail | [05](references/05-development-process.md) |
| 3. Release (optional packs `uat`, `server-access`) | `uat-checklist.md`, `server-access.md` | Owner sign-off before release; server access notes (never committed) | [06](references/06-release-and-ops.md) |
| 4. Verification (optional pack `audit`) | `docs/audit/` (+ fix-log, reaudit, client-review) | Compare code vs docs, fix, re-test, collect decisions for the client | [07](references/07-audit.md) |
| 5. Client review (optional pack `review-package`) | `docs/review-package/` + PDF | Ready-to-send package: seeded data, decisions for the client, test scenarios | [08](references/08-review-package.md) |

Correct reading order: Spec (what and why) → PRD (detail per module) → Architecture (how it is built) → Development (how it is worked) → Audit/Review (does it match).

## How to use this skill

### Hard rule: never assume project facts

Everything about the project (name, roles, rules, stack, modules, branch strategy, language, scale) must come from the user or from material the user points you to. **Ask before writing.** Follow the gated question list in [references/00-intake.md](references/00-intake.md), using AskUserQuestion for choices and chat for free text. If an answer is missing, leave `<!-- FILL: ... -->` or tag `(assumed, confirm)`; never state a guess as fact. After each document or gate, report what came from the user, what is assumed, and what is still empty.

### Terminology (three different "phases")

- **Document phase** (table above): pre-development, development, release, verification, client review.
- **Core vs optional packs**: `scaffold.sh` always creates the core set; optional packs (`data-model`, `flows`, `design-system`, `uat`, `server-access`, `audit`, `review-package`, `copilot`) are added only with `--with` after the user chooses them.
- **Roadmap phase**: a unit of work in the project's own `roadmap.md` (Phase 0, 1, …). "Documentation checkpoint every 0.5–1 phase" refers to this one.

### If you cannot ask the user (non-interactive/one-shot run)

Do not scaffold or draft content. Output the Gate 0 question list from [00-intake.md](references/00-intake.md) and stop. Never fill project facts to "keep moving".

### A. Starting a new project

1. **Intake first** (do not scaffold blindly): complete Gate 0 in [00-intake.md](references/00-intake.md), then summarize your understanding and let the user correct it. Use the question format in [principles.md](references/principles.md) for any ambiguity.
2. **Scaffold** the document skeleton, only after Gate 0 is answered:
   ```bash
   ~/.claude/skills/project-docs-lifecycle/scripts/scaffold.sh <project-folder> "<Project Name>" --confirmed [--with <pack,...>]
   ```
   The script refuses to run without `--confirmed` (your statement that Gate 0 was answered). Check for leftovers any time with `scaffold.sh <project-folder> --check`.
   - **Language:** templates are generated in English. If the user chose another language at Gate 0, translate EVERY scaffolded file before you report it done, including `docs/INDEX.md`, `CLAUDE.md`, pointer files, and the boilerplate of the work-log and revision-log; keep file names and structure unchanged. Also translate links that scripts add later (e.g. INDEX entries for packs), but keep the `scaffold:optional-docs` marker comment in `docs/INDEX.md` untouched.
   - **Section-rule blockquotes:** once a file is filled, remove its `> **Section rule: …**` blockquote (it is instruction to the agent, not project content).
   - **Dropping documents:** the script has no per-file filter. Delete the unwanted file, then find every reference (links, names in the INDEX folder tree, and comment lines above `.gitignore` entries) with `grep -rn "<file-name>" AGENTS.md docs` and remove those links (typically `docs/INDEX.md`, `docs/architecture/README.md`, `AGENTS.md`; the INDEX architecture line lists several links, so edit the link, not the whole line). Log the removal in the revision log. Also check `.gitignore` (e.g. a `.venv-pdf/` line left by the review package) and the PDF build files if present. Run `--check` afterwards.
   - **Templates are skeletons, not decisions.** Anything in them that reads like a rule (hard constraints, checklist items, library lists) is a CANDIDATE: keep it only if the user confirmed it fits this project, otherwise delete or rewrite it. In particular, do not assume a web stack, migrations, roles, or a GitHub host.
   - **Core (always):** `AGENTS.md`, `CLAUDE.md`, `docs/INDEX.md`, spec, PRD (README, overview, module template, open-questions log), architecture (README, ADR, overview), development (roadmap, checklist, git-workflow, codebase-map, work-log, revision-log).
   - **Optional packs (`scaffold.sh --list-packs`):** offer them at Gate 0 and add only the ones the user wants; add later ones with `--with <pack> --packs-only` so dropped core files are not recreated. Never scaffold a pack "just in case".
   - The script never overwrites existing files.
3. **Fill in order**: spec → PRD (module by module) → architecture → roadmap/checklist → agent instructions. (`AGENTS.md` is scaffolded first but filled last, because its constraints depend on the earlier documents.) Before each, run its intake gate (1–4) from [00-intake.md](references/00-intake.md); only then draft. Follow each document's reference. Every `{{...}}` or `<!-- FILL: ... -->` placeholder must be replaced or removed; none may remain in a final document.
4. Finish the PRD before architecture (all open questions resolved before the architecture is declared final); finish architecture before the roadmap, because the roadmap orders phases by module dependency.

### Core templates are neutral

The core templates contain no roles table, database, server, review-process, or web assumptions. Anything of that kind is an **optional block** ([09-optional-blocks.md](references/09-optional-blocks.md)): ask, get a yes, then add it, citing its source.

### B. Working on a single document

Open the matching reference from the table. Each reference states: purpose, readers, when to create/update, required structure, content rules, and common mistakes. Skeletons live in `templates/`.

### C. During development

Follow the loop in [05](references/05-development-process.md): read docs → mark tracker in-progress → branch → work through the checklist → log decisions in the revision log → update the work log → tracker done → PR. Documentation checkpoint every 0.5–1 phase.

### D. Approaching release

Add the packs the user wants (`--with audit,review-package,uat --packs-only`), then in order: UAT checklist → audit → fix-log → re-audit → client-review → review package (PDF). Details in [07](references/07-audit.md) and [08](references/08-review-package.md).

## Per-project adaptation

This skill is stack-agnostic. The following **must** be adapted, not copied from an earlier project:

- Stack, mandatory libraries, and the "do not reinvent" rules in AGENTS.md and the ADR.
- PRD module list and roadmap phases.
- Role names, business rules, domain terms.
- Branch strategy (is there a `develop`?), commit format, who opens PRs.
- Core sections that do not apply are marked `Not applicable — decided YYYY-MM-DD by <who>` and logged in the revision log; do not delete silently and do not fill them to look complete. Content that only some projects need lives in [references/09-optional-blocks.md](references/09-optional-blocks.md) and is added only after the user confirms.

Do not carry names, numbers, or decisions from a previous project into a new one. Examples in the references only illustrate shape.
