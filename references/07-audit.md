# 07 — Audit, Fix-Log, Re-audit, Client-Review

**Location:** `docs/audit/` · **Skeletons:** `templates/packs/audit/` (optional pack `audit`)

## Purpose

Answer: **does the code actually match what the documents claim?** Documents are the comparison; **code is the source of truth**. Run before UAT/go-live or at any major milestone (e.g. when the integration branch has diverged far from the release branch).

## Folder structure

| File | Content |
| --- | --- |
| `README.md` | Header (date, branch, baseline vs target commits, language) · folder index table · **executive summary** (numbered, 4–6 points) · **top findings table** (`# | Severity | Finding`) · **method** · **limits (honest)** |
| `01-timeline-and-progress.md` | Commit/PR chronology (first-parent merges), progress per phase: document claim vs code evidence |
| `02-development-decisions.md` | Decisions made during development (from the revision log) grouped by area, each with a **Code** column: ✅ proven in code · ⚠️ partial · ❌ not met |
| `03-structural-changes.md` | What changed structurally between baseline and target: code, docs, dependencies, infrastructure; sizes via `git diff --stat` |
| `04-code-vs-docs-verification.md` | Per-area table `Claim | Status | Evidence(path:line)`; status ∈ MATCHES · PARTIAL · DEVIATES · MISSING |
| `05-findings-and-recommendations.md` | Findings ordered by severity (High/Medium/Low), each with **Evidence**, **Impact**, **Recommendation**; ★ marks findings re-verified manually |
| `fix-log/` | Remediation process and proof per finding |
| `reaudit/` | Independent re-audit after the fixes |
| `client-review/` | Decisions and new questions to confirm with the client |

## Method (state it in the README)

1. **Git:** `git log`/`diff` baseline..target, first-parent merge history, per-file history of key files.
2. **Documents:** AGENTS.md, roadmap, tracker, work-log, revision-log, codebase-map, PRD, architecture documents (including the data model if one exists), ADR, spec.
3. **Code (the core of the audit):** read-only audits, ideally parallel by area (e.g. phases 0–4, 5–8, 9–14 + cross-cutting): migrations, models, services, controllers, routes, requests, middleware, seeders, scheduler, test contents. Match each document claim to `path:line` evidence.
4. **Re-verify key findings manually** before reporting (mark ★).
5. **Read-only:** the audit changes no code, no existing docs, no config; the only change is the new audit folder on a new branch.

## Honest limits (always write them)

- Whether the test suite was actually run (read-only audits usually do not run it; do not repeat "N tests pass" unless re-run).
- Whether remote refs were fetched; which ref was used as target.
- No runtime/UI testing; behavior judged from code and tests.
- Anything deliberately not quoted (e.g. server access contents).
- Which commits sit outside the compared branches.

## Finding format

```
### T1 ★ <short title>
- **Evidence:** `path:line`, what the code does vs what the document says
- **Impact:** concrete consequence with an example
- **Recommendation:** decision needed? change needed? test needed? data migration needed?
```

Group by severity. A finding needing a **business decision** is routed to client-review, not fixed unilaterally (AGENTS.md section 5).

## fix-log/

- `README.md`: date, branch, source of findings, who executed, status; **Owner decisions that shaped the fixes** (question | decision) logged first in the revision log; summary of what was fixed; what was deliberately not fixed and why.
- `01-per-finding.md`: one block per finding: **Change** (files + behavior) · **Effect** · **Test** (test name) · **Note** (e.g. existing data not converted).
- Verification line: test count/assertions before and after, build result.

## reaudit/

Independent re-audit of the fixed code, with the instruction **"do not trust fix claims; look for regressions and side effects."** Run in parallel by theme (security/config, domain logic, test-suite quality + doc consistency + status matrix of first-audit findings).

README sections: method table (re-audit | focus | result) · findings and their disposition (`# | Severity per re-audit | Finding | Disposition`) · final status matrix (✅ fixed / 🟡 partial / ⏸ waiting on client / ⚙️ operational / 📝 accepted) · **remaining risks (honest)** · conclusion.

## client-review/

**Purpose:** a list the client can answer quickly.

- Header: date, sources, statement that every listed decision is **already running** so any revision is isolated.
- How-to: for each row the client answers **Correct** or **Needs revision** (with a note).
- Table columns: `# | Decision currently running | Example | Client | If revised` (the last column names the code area to size the change).
- Groups: **A** high-priority decisions (money, data integrity, access) · **B** detail decisions · **C** new questions never decided. Mark decisions taken by the Owner with ◆ so they are not mistaken for agent assumptions.

## Common mistakes

- Trusting tracker status instead of code.
- Reporting "N tests pass" without re-running.
- Fixing business-decision findings without asking.
- Leaving no list of residual risks.
