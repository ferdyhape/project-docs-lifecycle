# Development Checklist — {{PROJECT_NAME}}

**Status:** Draft · **Related:** [roadmap.md](roadmap.md), [git-workflow.md](git-workflow.md)

Two parts: (1) a **standard template checklist** reused for every module, (2) a **status tracker**.

## 1. Per-Module Template (Standard Definition of Done)

A module is NOT done while any item below is unchecked.

> The items below are CANDIDATES. Keep those that fit this project's stack and architecture (confirmed with the user), remove or rewrite the rest, and add stack-specific ones. Example groups: data layer (migrations/schema matches the ERD), authorization tested with an **unauthorized** role (rejected, not merely hidden), business logic in services not controllers, audit logging of writes, request validation, idempotent demo seeder (opt-in, never production), reusable UI components, desktop/mobile checks.

**Backend / data**
- [ ] <!-- FILL: schema/migration matches the ERD; deviations update the ERD and are logged in revision-log.md -->
- [ ] <!-- FILL: authorization checked with an unauthorized role -->
- [ ] <!-- FILL: business logic placement, validation, audit logging -->
- [ ] <!-- FILL: demo seeder, if the project uses one -->

**Frontend / client**
- [ ] <!-- FILL: reuse of components, platform checks -->

**Requirement traceability**
- [ ] Every Functional Requirement checked one by one.
- [ ] Every Acceptance Criterion provable.

**Tests**
- [ ] Unit tests for non-trivial services/calculations.
- [ ] Feature tests: happy path + at least one edge case per module (resolved ambiguities make good edge cases).
- [ ] <!-- FILL: extra test items for this project (e.g. seeder re-run), or delete -->

**Before PR**
- [ ] Run the PR checklist in [git-workflow.md](git-workflow.md).
- [ ] [work-log.md](work-log.md) updated.
- [ ] Any deviation from documents is already logged in [revision-log.md](revision-log.md) BEFORE opening the PR.

## 2. Module Status Tracker

| Phase | Module | Status | PR | Notes |
| --- | --- | --- | --- | --- |
| 0 | Project Setup | ⬜ Not started | | |

**Legend:** ⬜ Not started · 🟡 In progress · 🟢 Done (passed part 1) · 🔴 Blocked (reason in Notes + [revision-log.md](revision-log.md))

> Update at the start (🟡, before coding) and end (🟢) of every phase. Fill the PR column as soon as the PR is opened.
