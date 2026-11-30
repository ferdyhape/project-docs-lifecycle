# 05 — Development Process Documents

**Location:** `docs/development/` · **Skeletons:** `templates/core/docs/development/`

Six living documents that run the daily work. Each has one job; do not let them overlap.

| File | Job | Updated |
| --- | --- | --- |
| `roadmap.md` | **What order**: phases with dependencies and definition of done | When scope/order changes |
| `checklist.md` | **When is a module done** (template DoD) + **where are we** (status tracker) | Tracker at start and end of every phase |
| `git-workflow.md` | **How code moves**: branches, commits, PRs, review, conflicts | Rarely |
| `codebase-map.md` | **Where things live** in code | In the same change as structural changes |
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
- Phases come from the user's confirmed modules and order. A setup phase, a shared "foundation" phase, and a final release/handoff phase exist only if the user confirms them (otherwise `Not applicable`). Independent phases are annotated "can run in parallel".
- Items discovered later (e.g. by an audit) are added with a dated note, not silently inserted.

## checklist.md

Two parts:

1. **Per-module Definition of Done**, reused for every module. Every item is a CANDIDATE: keep it only if the user confirmed it applies, mark the rest `Not applicable — decided …`. Example groups (ask before including any): implementation steps in the order of the confirmed stack; data/schema matches the documented model (update the model if it deviates); access checked with an unauthorized actor, if the project has access control; audit logging, if wanted; tests (command and coverage); demo/test data, if used. Always present: every FR and acceptance criterion checked one by one; deviations logged in the revision log BEFORE handoff; work log updated.
2. **Status tracker table:** `Phase | Module | Status | PR | Notes`. Legend: ⬜ not started · 🟡 in progress · 🟢 done (passed part 1) · 🔴 blocked (reason in Notes + revision log). Update at the start (🟡) **before coding** and at the end (🟢).

## git-workflow.md

Core file `git-workflow.md` is deliberately short: (1) repository and history, (2) commit messages, (3) review, integration, and agent handoff. Team practices (branch naming, merge methods, conflict handling, schema-change rules) are optional blocks in [09-optional-blocks.md](09-optional-blocks.md). Every rule is a candidate until the user confirms it; with no remote host or no review process, write that explicitly instead of copying a team workflow.

Every rule is a candidate. Ask first; write `Not applicable` when it does not fit (solo work, no remote, no review). Common shapes, from [09-optional-blocks.md](09-optional-blocks.md): long-lived branches and naming; commit message format; who reviews and how changes are integrated; the agent handoff rule (what it must hand over, who opens/merges requests); how conflicts are resolved; project-specific rules for schema or demo-data changes. **Concept conflicts** (two changes assume different things) always apply: stop, record an open question, ask, then continue.

## codebase-map.md

Purpose: help a developer/agent find entry points and responsibilities **without** inventorying every file.

- Intro states paths are relative to the app folder; the map intentionally skips small partials/models/components.
- Sections: Entry Points · Areas and Responsibilities (one bullet per area: key files and what they own) · Tests · Map Maintenance. Add more only if the project needs them.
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
**Review/PR (if any):** …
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

read docs in order → pick roadmap task by dependency → tracker 🟡 → branch → implement per checklist → on ambiguity: ask and log → tests pass → work log → tracker 🟢 → hand over per the confirmed handoff rule (if any) → wait for the user's confirmation before dependent work. **Documentation checkpoint** every 0.5–1 phase: re-read tracker, roadmap dependency, full module PRD, relevant architecture, latest revision log; if misaligned, stop and fix docs before coding.
