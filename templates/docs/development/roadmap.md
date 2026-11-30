# Development Roadmap — {{PROJECT_NAME}}

**Status:** Draft · **Related:** [architecture overview](../architecture/01-architecture-overview.md) (module mapping & dependencies), [checklist.md](checklist.md) (granular tasks per phase)

Phases are ordered by **module dependency**, not business priority, even if the release is a single big-bang.

## How to Use This Roadmap

- Each phase has: goal, PRD modules, dependency on earlier phases, and a Definition of Done.
- Tick `[ ]` → `[x]` at phase level for quick tracking; use [checklist.md](checklist.md) for granular tasks.
- When a phase finishes, follow [git-workflow.md](git-workflow.md) (branch, commit, PR, review).
- Any decision/concept change mid-way → log in [revision-log.md](revision-log.md) **before** continuing to code.
- Per-session progress → [work-log.md](work-log.md).

## Phase 0 — Project Setup

**Goal:** foundation ready before any business module.

- [ ] Create the project; install core packages; set up build tooling.
- [ ] Create the domain-oriented folder structure per the architecture overview.
- [ ] <!-- FILL: environment/config setup items that apply to the confirmed stack -->

**Definition of Done:** app boots, a base page renders with the base layout, all packages install without error.

## Phase 1 — Foundation & Cross-Cutting

**Goal:** <!-- FILL: what EVERY module needs, if anything (e.g. auth, roles, shared services); delete this phase if the user confirms nothing is shared -->. **Status: not confirmed by the Owner until the user says so.**
**PRD modules:** <!-- FILL -->

- [ ] <!-- FILL -->

**Dependency:** Phase 0.
**Definition of Done:** <!-- FILL: observable result -->

## Phase N — <!-- FILL: module group -->

**Goal:** <!-- FILL -->
**PRD modules:** <!-- FILL -->

- [ ] <!-- FILL: tasks per layer of the confirmed stack -->

**Dependency:** <!-- FILL -->
**Definition of Done:** <!-- FILL: end-to-end observable -->

## Last Phase — Hardening & Go-Live Prep

<!-- FILL: hardening items that apply (e.g. backup, NFR checks, test data) -->, UAT sign-off, go-live approval ([uat-checklist.md](uat-checklist.md)).

<!-- Annotate independent phases "(can run in parallel)". Items discovered later (e.g. by an audit) are added with a dated note, not silently. -->
