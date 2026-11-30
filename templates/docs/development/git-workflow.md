# Git Workflow & Team Working Rules — {{PROJECT_NAME}}

**Status:** Draft · **Related:** [roadmap.md](roadmap.md), [checklist.md](checklist.md)

Goal: many people (or many AI agents) can work **without many conflicts** by splitting work along the domain structure in the [architecture overview](../architecture/01-architecture-overview.md).

## 1. Branch Strategy

- (candidate, confirm) `main` — always production-ready. No direct commits; only via reviewed PRs with passing tests.
- `develop` — daily integration. <!-- FILL: decision for this project (use it or skip it for small teams); log the decision in revision-log.md -->
- Feature branches: `<type>/<phase-or-module>-<short-description>` (e.g. `feature/02-inventory-crud`, `fix/05-pricing-rounding`, `chore/00-setup-tooling`, `hotfix/…` from `main`).
- **Golden rule: one branch = one module/phase** (or a small slice of it).

## 2. Team Split (Minimal Conflict)

- Clarification questions: follow the format in [AGENTS.md](../../AGENTS.md) section 5.
- Documentation checkpoint every ~0.5–1 phase and before the next slice.
- Assign per **domain folder**, not per cross-domain feature.
- Never two people on the same phase in parallel without a clear file split; check the tracker first and mark 🟡 when you start.

## 3. Commit Messages

`type(scope): description` — e.g. `feat(<scope>): <what changed>`. No generic messages (`update`, `fix bug`, `wip`); temporary commits are squashed on merge.

## 4. Data & Schema Changes

<!-- FILL ONLY IF the project has a database/schema: rules for schema changes (e.g. never edit a shared change, always add a new one), naming, ERD sync, demo-data policy. Delete this section if not applicable. Confirm each rule with the user; nothing here is a default. -->

## 5. Pull Requests & Review

**Before opening:** rebase/merge the base branch; run tests (all green); module checklist ticked; no secrets or large files committed. <!-- FILL: project-specific pre-PR items (e.g. seeders, migrations) -->
**PR body:** title in commit format; link to roadmap phase + PRD module; summary; screenshots for UI changes; link to the revision-log entry for any deviation from documents.
**AI agent handoff:** agent pushes and gives `https://github.com/<owner>/<repo>/compare/<base>...<branch>?expand=1`. The user opens/merges the PR and reports; the agent waits for merge confirmation before starting dependent phases.
**Review:** at least one other reviewer (human or separate agent); reviewer checks checklist, PRD conformance (not just code tidiness), and no silent deviation from ERD/flow diagrams. Merge method: **squash**.

## 6. Conflicts

- Code conflicts: resolve on your own branch by rebasing; never force-push shared branches.
- Concept conflicts (two PRs assume different things): STOP, record an open question, ask, then continue.
- Unexpected overlap of files: first-opened PR merges first; the second rebases; then re-evaluate the domain split.

## 7. For AI Agents

See [AGENTS.md](../../AGENTS.md). Agents create their own branch per task, follow the commit format, push, and hand over the compare link. Agents do NOT create or merge PRs.
