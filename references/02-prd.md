# 02 — PRD (Product Requirements Document)

**Location:** `docs/prd/` · **Skeleton:** `templates/docs/prd/` (`README.md`, `00-overview.md`, `_module.md`, `99-open-questions-and-assumptions.md`)

If a `prd-template` skill is available, use it for the writing process (problem statement first, solution later). This reference governs the **shape of the PRD set**.

## Purpose

Translate the spec into requirements that can be built and tested, **split per module**. The PRD is free of implementation detail (no table names or libraries).

## Folder structure

| File | Content |
| --- | --- |
| `README.md` | Module index table: `# | File | Module | Source spec section`; reading order; open-question status; release scope |
| `00-overview.md` | Problem statement, proposed solution, success metrics (with baselines), context, role/persona summary, scope, platform assumptions |
| `01…NN-<module>.md` | One file per business module (copy `_module.md`, rename to the real module name, then delete `_module.md`) |
| `99-open-questions-and-assumptions.md` | Compact log of every resolved open question, table `# | Module | Question | Decision` |

## Structure of each module file (must be uniform)

```
# PRD: <Module>
**Status:** Draft · **Source:** Spec section N · See 00-overview.md

## 1. Overview
Problem Statement · Proposed Solution · Success metric trace (points to a metric in 00-overview)

## 2. User Stories & Acceptance Criteria
**US1 — <title>**
As a <role>, I want <capability>, so that <reason>.
- [x]/[ ] Acceptance criteria that can be proven (checkbox)

## 3. Functional Requirements
Must-have (P0): F1…  ·  Should-have (P1): Fn…

## 4. Non-Functional Requirements
## 5. Dependencies           ← links to other modules + why
## 6. Open Questions         ← or "None — answered by Owner … (Resolved YYYY-MM-DD)"
## Assumptions and gaps
```

## Content rules

1. **Problem statement has no solution language.** One sentence: who, what problem, what it costs if left alone. A stranger must be able to tell what "solved" means.
2. **Success metrics have a baseline**, or are flagged not baselined. Measure the problem, not activity. Tag `[data]` / `[hunch]`.
3. **Every requirement and story traces up to the problem statement**; drop what does not.
4. **Acceptance criteria are provable checkboxes**, not generic sentences. Owner answers are inserted as ACs tagged `(resolved YYYY-MM-DD)`.
5. **Dependencies run both ways**: if A depends on B, B mentions A. These dependencies decide roadmap phase order.
6. **Open questions** use the clarification format (see principles). Once answered: move the answer into the module's AC/FR, tag `(resolved)`, add one line to the master log, and do not delete the question. If the user leaves it open, keep it in the module's section 6 and list it in the "Still Open" table of the master log; an unanswered question is never converted into an assumption.
7. **Cross-module principles** (e.g. "what is sold is the product, not the item", "enforcement in the backend, not only UI") are restated in each module that touches them, not only in the overview.
8. **Release scope** is stated explicitly in the README/overview (phased or single release).

## Suggested authoring process

1. Overview first (problem, metrics, scope).
2. Foundation modules (roles, master data) → transactional modules → reporting/dashboard → supporting modules (content, tracking).
3. Collect every open question, ask the Owner in one session with concrete examples, resolve all of them before architecture is final.
4. Sync answers into the spec (Decision History) and module PRDs.

## Common mistakes

- Modules containing implementation detail (column names, endpoints).
- ACs that are intentions ("system is easy to use") with no criterion.
- An open question answered in chat but not written into the module file and master log.
- One-way dependencies.
