# 05 — Development Process Documents

**Location:** `docs/development/` · **Skeletons:** `templates/docs/development/`

Six living documents that run the daily work. Each has one job; do not let them overlap.

| File | Job | Updated |
| --- | --- | --- |
| `roadmap.md` | **What order**: phases with dependencies and definition of done | When scope/order changes |
| `checklist.md` | **When is a module done** (template DoD) + **where are we** (status tracker) | Tracker at start and end of every phase |
| `git-workflow.md` | **How code moves**: branches, commits, PRs, review, conflicts | Rarely |
| `codebase-map.md` | **Where things live** in code | In the same PR as structural changes |
| `work-log.md` | **What was done** per session (chronological) | Every session |
| `revision-log.md` | **What was decided/changed** mid-development | Before coding the affected change |

## roadmap.md

- Header: status, related docs, one paragraph on why order is by **dependency**, not business priority (even if release is single big-bang).
- "How to use" bullets: per-phase tracking here, granular tasks in the checklist, branch per git-workflow, decisions to the revision log **before** coding, progress to the work log.
- One section per phase, `## Phase N — <Name>`, each with:
  - **Goal** (one sentence)
  - **PRD modules** (links)
  - Checkbox task list (migration → model → service → endpoints → jobs → …)
  - **Dependency:** which earlier phases
  - **Definition of Done:** an observable end-to-end result, not "code written"
- Phase 0 = project setup (framework, packages, tooling, folder structure, env). Phase 1 = foundation & cross-cutting (auth, roles, audit log, shared services). Last phase = hardening & go-live prep. Independent phases (e.g. content/CMS, HR) are annotated "can run in parallel".
- Items discovered later (e.g. by an audit) are added with a dated note, not silently inserted.

## checklist.md

Two parts:

1. **Per-module template DoD**, reused for every module. Groups:
   - *Backend:* migration matches ERD (else update ERD), models/relations, policies tested with an **unauthorized role** (must be rejected, not just hidden), service classes for non-trivial logic, activity-log on every create/update/delete, controllers/routes, form-request validation, idempotent demo seeder wired to an opt-in demo seeder.
   - *Frontend:* reuse existing components, JS in the components folder via data-attributes, desktop check.
   - *Requirement traceability:* every FR checked one by one; every acceptance criterion provable.
   - *Tests:* unit for non-trivial services, feature for happy path + at least one edge case per module (resolved ambiguities are good edge cases), seeder re-run does not duplicate records.
   - *Before PR:* git-workflow PR checklist, work log updated, any deviation already logged in the revision log.
2. **Status tracker table:** `Phase | Module | Status | PR | Notes`. Legend: ⬜ not started · 🟡 in progress · 🟢 done (passed part 1) · 🔴 blocked (reason in Notes + revision log). Update at the start (🟡) **before coding** and at the end (🟢).

## git-workflow.md

Sections: (1) branch strategy, (2) team split with minimal conflict, (3) commit message, (4) migration & database rules, (5) PR & review, (6) conflicts, (7) AI-agent rules.

- **Branches:** `main` always deployable; `develop` integration (decide at kickoff and log it; small teams may skip). Names `<type>/<phase>-<short-desc>`; types `feature/ fix/ chore/ hotfix/`. **Golden rule: one branch = one module/phase.**
- **Team split:** assign per domain folder, not cross-domain feature; never two people on the same phase without a clear file split; check the tracker first.
- **Commits:** `type(scope): description`; no generic messages (`update`, `wip` only temporarily, squashed on merge).
- **Migrations:** always a new migration after merge; descriptive names; if schema deviates from the ERD, update the ERD in the same PR; demo seeder rules.
- **PR:** pre-PR checklist (rebase, tests green, module checklist ticked, no secrets), PR body links phase + PRD module + revision-log entry for deviations, ≥1 reviewer (human or separate agent), **squash merge**.
- **Handoff for AI agents:** agent pushes and posts `https://github.com/<owner>/<repo>/compare/<base>...<branch>?expand=1`; the user opens/merges the PR and reports status; agent waits for merge confirmation before starting dependent phases.
- **Conflicts:** code conflicts resolved on your own branch by rebase, never force-push shared branches; **concept conflicts** (two PRs assume different things) → stop, record as an open question, ask, then continue.

## codebase-map.md

Purpose: help a developer/agent find entry points and responsibilities **without** inventorying every file.

- Intro states paths are relative to the app folder; the map intentionally skips small partials/models/components.
- Sections: Routing & Access · Domains & Services (one bullet per domain: key service files and what they own) · HTTP & Interfaces (controllers, endpoints, JS components) · Schema, Demo & Tests · (dated) remediation notes · Map Maintenance.
- **Maintenance rule:** update it in the same change that adds/removes a domain entry point or changes a core file's responsibility. Document responsibilities and relationships, not file lists.

## work-log.md

Chronological, **newest on top**, never delete old entries. One entry per work session:

```
## YYYY-MM-DD — <Person / Agent> — <Phase/Module>
**Done:** bullets
**Files changed:** `path` — short description
**Module status:** 🟡/🟢 (also update the checklist tracker)
**Verification:** test command and result (counts)
**Blockers/notes (optional)**
**PR:** #<n>
```

It records *what was done*, not *what was decided* (that is the revision log).

## revision-log.md

For statements, concept revisions, or new decisions that arise **during** development.

- **When mandatory:** Owner states something that changes/clarifies a requirement; agent finds an ambiguity/contradiction (ask first); a technical design deviates from architecture docs; scope changes.
- **Order:** ask → answer → log → code.
- **Follow-through:** each entry must be propagated to source docs (PRD + spec Decision History if business; architecture if data/design). The log is an index, not a substitute.
- Entry format (newest first):

```
## YYYY-MM-DD — <short topic>
**Context:** what was being done when this came up.
**Statement/revision:** what exactly was stated or changed (quote if relevant).
**Decision:** the outcome.
**Documents updated:** links.
**Code impact:** modules/files to adjust (if code already exists).
```

## Development loop (what AGENTS.md section 3 expands)

read docs in order → pick roadmap task by dependency → tracker 🟡 → branch → implement per checklist → on ambiguity: ask and log → tests pass → work log → tracker 🟢 → push + compare URL → wait for user merge confirmation. **Documentation checkpoint** every 0.5–1 phase: re-read tracker, roadmap dependency, full module PRD, relevant architecture, latest revision log; if misaligned, stop and fix docs before coding.
