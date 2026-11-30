# Cross-Document Principles

These rules apply to every document in this skill. Project documentation rarely fails from lack of detail; it fails from **drift** (two documents disagree), **silent assumptions**, and **unverified "done" claims**.

## 1. One source of truth per kind of information

| Kind of information | Single home |
| --- | --- |
| Initial domain/business rules + decision history | `docs/spec/` |
| Per-module requirements (user stories, acceptance criteria, FRs) | `docs/prd/` |
| Data model (if the project has one) | `docs/architecture/02-data-model.md` |
| Complex flows (if any) | `docs/architecture/03-flow-diagrams.md` |
| Stack decisions | `docs/architecture/00-tech-stack-adr.md` |
| Work order and dependencies | `docs/development/roadmap.md` |
| Definition of done + module status | `docs/development/checklist.md` |
| Decisions that arise during coding | `docs/development/revision-log.md` |
| Progress log | `docs/development/work-log.md` |

Other documents **link**, never copy. `CLAUDE.md` and `copilot-instructions.md` are only pointers to `AGENTS.md`.

## 2. Requirement changes are always two-way

When the PRD changes because of a finding during coding, the source spec and the related architecture documents are updated **in the same change**, and an entry is added to the revision log. The revision log is a chronological index pointing at the changes; it does not replace updating the source documents.

## 3. Mandatory order when a requirement is ambiguous

`ask with concrete examples → get answer → summarize understanding once → record in revision log (and source docs) → ONLY THEN code`. Never reverse this into "code first, log later for formality".

### Clarification question format

Separate **what is written** from **what is inferred**. Never present an inference as a documented requirement. Each question contains:

1. **Source context**: the document/feature and the rule already written.
2. **What is unclear**: which decision is not yet made, and why the answer affects implementation.
3. **Concrete example**: a scenario with real items, quantities, branches, or numbers.
4. **Options and impact**: brief options with consequences; a recommendation is allowed, with reasons.
5. **One direct question**: no unexplained jargon, and do not repeat an already-answered question in new words.

Illustrative shape only: "The PRD says <rule>. It does not say what happens when <edge case>. Example: <concrete scenario with real numbers>. Options: (a) <option and consequence>, (b) <option and consequence>. Which do you want?"

### Ask vs decide boundary

- **May decide alone:** naming, folder structure inside one domain, internal JSON shape, choices between two equally valid technical approaches, small refactors with no behavior change.
- **Must ask:** ambiguous business requirement, change that deviates from a documented data model, new library/service with cost or vendor impact, anything changing behavior documented in the PRD, a conflict between two documents.

## 4. Provenance: mark where facts come from

Mark claims that are not verified facts:

- `[data]` measured/proven, `[hunch]` guess, `(assumed, confirm)` assumption needing confirmation, `(resolved YYYY-MM-DD)` already answered.
- In the review package: `[Certain]`, `[Computed]`, `[Simulated]`, `[Date-dependent]` (see reference 08).

A number without a baseline is written as "not baselined", never invented.

## 5. Code is truth, documents are claims

A done marker in the tracker, "tests pass" in the work log, and a statement in the PRD are **hypotheses** until matched against code (`path:line`) or a real run. In an audit, do not trust claims; find evidence. When writing a document that describes application behavior (e.g. test scenarios), follow the code, not the docs.

## 6. Documentation checkpoint

Every ~0.5–1 phase of work, and before moving to the next slice/phase: re-check the tracker, roadmap dependencies, the full PRD of the related module, relevant architecture, and the latest revision-log entries. If implementation and documents disagree: **stop, fix the documentation direction, then continue coding.**

## 7. Honest reporting

- State limits: what was not run, not verified, or only read.
- Never write "done" for something partial. Use graded statuses (matches / partial / deviates / missing).
- List remaining risks explicitly at the end of a report.

## 8. Hygiene

- Never commit credentials, server IPs/hosts, or `.env`. Server-access notes are gitignored.
- A document containing test passwords must be clearly labeled and live only in a private repo.
- Living documents (work log, revision log, tracker) never lose old content; add new entries, keep history.
- Chronological logs put the newest entry on top.
