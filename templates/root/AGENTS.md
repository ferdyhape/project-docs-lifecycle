# AGENTS.md — {{PROJECT_NAME}}

Instructions for any AI coding agent working on this project (Claude Code, GitHub Copilot, Cursor, Antigravity, others). This file is the SINGLE SOURCE of agent instructions; `CLAUDE.md` and `.github/copilot-instructions.md` only point here.

## 1. Project Snapshot

<!-- FILL: what the system is, one paragraph, from the user. -->
Stack: <!-- FILL: from the user -->.
Status text here is a snapshot and is not auto-updated. Always check the tracker in [docs/development/checklist.md](docs/development/checklist.md) for the real status.

## 2. MUST Read Before Starting (in this order; do not reverse)

1. [docs/INDEX.md](docs/INDEX.md) — map of all documentation.
2. [docs/development/checklist.md](docs/development/checklist.md) part 2 — status tracker; know what is done/in progress BEFORE choosing a task.
3. [docs/development/roadmap.md](docs/development/roadmap.md) — find the phase and read its dependencies.
4. The related module PRD in [docs/prd/](docs/prd/) — read ALL of it, not just the title.
5. Relevant parts of [docs/architecture/](docs/architecture/) — especially the ERD and flow diagrams.
6. [docs/development/codebase-map.md](docs/development/codebase-map.md) — find existing entry points before adding files.
7. [docs/development/revision-log.md](docs/development/revision-log.md) — latest entries; a relevant decision may not yet be in the source docs.

**Mandatory documentation checkpoint:** every ~0.5–1 phase of work, and before moving to the next slice/phase, re-check the tracker, roadmap dependencies, full related PRD, relevant architecture, and latest revision log. If implementation and documents disagree, stop and fix the documentation direction before coding.

**If any item above is unread, do NOT start coding.** Rework from wrong assumptions costs far more than ten minutes of reading.

## 3. Working Flow

1. Pick a task from the roadmap in phase order (check each phase's Dependency).
2. Mark the tracker 🟡 with who/which agent is working — BEFORE coding.
3. Create a branch per [git-workflow.md](docs/development/git-workflow.md) (never commit directly to `main`/`develop`).
4. Work through the module checklist in [checklist.md](docs/development/checklist.md) part 1 (the layers listed there for this stack, ending with an idempotent demo seeder where the project uses one, and tests). Update [codebase-map.md](docs/development/codebase-map.md) in the same change when entry points or core responsibilities change.
5. On an ambiguous/contradictory requirement: **DO NOT ASSUME.** Ask with a concrete example (see section 5). After the answer, log it in the revision log BEFORE coding.
6. Tests pass and the module checklist is complete → update [work-log.md](docs/development/work-log.md).
7. Set the tracker to 🟢.
8. When the branch is ready, push it and give the user the compare/merge-request URL of the repo host <!-- FILL: e.g. GitHub `https://github.com/<owner>/<repo>/compare/<base>...<branch>?expand=1`, GitLab merge-request URL -->. **The user opens/merges the PR and reports back; the agent never creates or merges PRs itself.** Wait for merge confirmation before starting dependent phases.

## 4. Hard Constraints (non-negotiable)

<!-- FILL per project from the user's answers. Keep only genuinely non-negotiable items. Every line below is a CANDIDATE: keep it only if the user confirmed it applies; delete the rest. -->
- (candidate) Do not change the stack decisions in [00-tech-stack-adr.md](docs/architecture/00-tech-stack-adr.md) without explicit user approval.
- (candidate) Do not reinvent what a chosen library already does: <!-- FILL: libraries confirmed by the user -->.
- (candidate) No direct commits to protected branches, no force-push to shared branches, no merging your own PR without review.
- (candidate, only if the project has database migrations) Never edit an already-merged migration; always add a new one.
- (candidate, only if the project has roles/permissions) Never enforce authorization in the UI only; enforce it in the backend.
- - <!-- FILL: core domain principles from the spec -->
- Do not delete/alter [docs/prd/](docs/prd/), [docs/architecture/](docs/architecture/), or the source spec without first logging the reason in the revision log.

## 5. When to Ask vs When You May Decide

- **May decide alone:** variable/method naming, folder structure inside one domain, internal JSON shape, choosing between two equally valid technical approaches, small refactors with no behavior change.
- **MUST ask first:** ambiguous business requirements, schema changes that deviate from the ERD, new libraries/services with cost or vendor impact, anything changing behavior documented in a PRD, conflicts between two documents.

### Clarification question format

Separate what is written from what you infer; never present an inference as a documented requirement. A question contains:

- **Source context:** the document/feature and the rule already written.
- **What is unclear:** which decision is not yet made and why the answer affects implementation.
- **Concrete example:** a scenario with real items, quantities, or numbers.
- **Options and impact:** brief options with consequences; a recommendation is allowed with reasons.
- **One direct question:** no unexplained jargon; never repeat an answered question.

After the Owner answers: summarize your understanding once, log it in the revision log and the relevant source docs, then change behavior.

## 6. Quick Reference

| Need to know… | Open |
| --- | --- |
| Business requirement of a module | `docs/prd/<NN>-<module>.md` |
| Database schema | `docs/architecture/02-data-model-erd.md` |
| Complex flows | `docs/architecture/03-flow-diagrams.md` |
| UI components to reuse | `docs/architecture/04-design-system.md` |
| Order & dependencies | `docs/development/roadmap.md` |
| Definition of done / status | `docs/development/checklist.md` |
| Branch / commit / PR rules | `docs/development/git-workflow.md` |
| Latest progress | `docs/development/work-log.md` + tracker |
| Decisions made before coding | `docs/spec/` Decision History |
| Decisions made during coding | `docs/development/revision-log.md` |

## 7. Per-Tool Instructions

- **Claude Code:** see [CLAUDE.md](CLAUDE.md) (thin pointer).
- **GitHub Copilot:** see [.github/copilot-instructions.md](.github/copilot-instructions.md) (thin pointer).
- **Other tools:** follow this file directly.
