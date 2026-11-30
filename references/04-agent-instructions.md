# 04 — Agent Instructions & Documentation Index

**Locations:** `AGENTS.md`, `CLAUDE.md`, `.github/copilot-instructions.md`, `docs/INDEX.md`
**Skeletons:** `templates/root/`, `templates/docs/INDEX.md`

## Purpose

- `AGENTS.md` is the **single source of agent instructions** for any AI coding agent (Claude Code, Copilot, Cursor, Antigravity, others).
- `CLAUDE.md` and `.github/copilot-instructions.md` are **thin pointers** to AGENTS.md. Never duplicate AGENTS.md content into them, because two instruction sources drift.
- `docs/INDEX.md` is the single entry point and map of all documentation, for humans and agents.

## AGENTS.md structure

```
# AGENTS.md — <Project>
Intro: who it is for + statement that CLAUDE.md / copilot-instructions.md only point here.

## 1. Project Snapshot       ← what it is, stack, current status, pointer to the tracker (status here is NOT auto-updated)
## 2. MUST Read Before Starting (ordered; do not reverse)
   1 INDEX → 2 tracker → 3 roadmap → 4 full PRD of the module → 5 relevant architecture → 6 codebase-map → 7 latest revision-log
   + mandatory documentation checkpoint every ~0.5–1 phase
   + "if any item is unread, do NOT start coding"
## 3. Working Flow           ← numbered loop: pick task → mark tracker in-progress → branch → implement per checklist → ask on ambiguity → tests → work-log → tracker done → push + give compare URL
## 4. Hard Constraints (non-negotiable)
## 5. When to Ask vs Decide  ← boundary + the clarification question format + one worked example
## 6. Quick Reference        ← table "Need to know… → open this file"
## 7. Per-Tool Instructions  ← pointers to CLAUDE.md, copilot-instructions.md
```

## Hard constraints: what to put there (adapt per project)

- Do not change stack decisions in the ADR without explicit user approval.
- Do not reinvent what a chosen library already does (list the libraries).
- No direct commits to `main`/`develop`, no force-push to shared branches, no merging your own PR without review.
- Never edit an already-merged migration; always add a new one.
- Never enforce authorization in the UI only; enforce in backend (middleware/policy).
- Project-specific core principles from the spec (e.g. traceability rules).
- Never delete/alter PRD, architecture, or source spec without first logging the reason in the revision log.
- Handoff rule: the agent pushes the branch and gives the compare URL; the **user** opens/merges the PR and reports back.

## Pointer files

`CLAUDE.md` (≈5 lines): "Full instructions are in AGENTS.md; read it first. This file is intentionally thin so there are not two instruction sources; do not copy AGENTS.md content here. No Claude-specific additions."
`.github/copilot-instructions.md`: same idea.

## docs/INDEX.md structure

1. One-line purpose + link to AGENTS.md.
2. Folder tree (`spec/ prd/ architecture/ development/` plus later `audit/ review-package/`) with a one-line role each.
3. Correct reading flow (spec → PRD → architecture → development).
4. One section per folder, listing each file with a one-line description.
5. **"Keeping documentation in sync"**: the three rules (single source of truth, two-way change, never assume).

## Maintenance

- Update INDEX.md whenever a document is added/removed.
- AGENTS.md status text is a snapshot; always point to the tracker for the real status.
- When the reading order or hard constraints change, change them in AGENTS.md only.

## Common mistakes

- Copying AGENTS.md into CLAUDE.md.
- Status in AGENTS.md that contradicts the tracker.
- A hard-constraint list so long it is ignored; keep only genuinely non-negotiable items.
