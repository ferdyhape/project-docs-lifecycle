# 06 — Release & Operations Documents

**Location:** `docs/development/uat-checklist.md`, `docs/development/server-access.md` · **Skeletons:** `templates/packs/uat/`, `templates/packs/server-access/` (optional packs)

## uat-checklist.md

**Purpose:** record the Owner's sign-off on core flows before go-live. Run on a UAT/staging environment with test data, never on production.

**Format:**

```
# UAT Checklist — <Project>
**Purpose:** …
**Environment:** ____  **Date:** ____  **Owner/tester:** ____

| Area | UAT scenario | Result |
| --- | --- | --- |
| <one row per module/area> | <one-sentence end-to-end scenario with observable outcome> | ⬜ Pass / ⬜ Fail |

## Go-live approval
Signature/date block + list of accepted open items.
```

**Rules:**
- One row per area, mirroring the roadmap phases (foundation & access, each business module, reporting, dashboard, public content, backup/ops).
- Scenarios are end-to-end and observable ("create a transaction, pay a deposit, open the invoice"), not "feature X works".
- Items fixed after an audit get their own row (e.g. a flow that was previously missing, a time-zone behavior).
- The detailed step-by-step version lives in the review package (reference 08); the UAT checklist is the **sign-off summary**.

## server-access.md

**Purpose:** operational notes for the production/staging server: connection method, deployment layout, CI/CD flow, file ownership, operational chores.

**Hard rule: this file is gitignored and never committed.** It may contain hosts/usernames. Put it in `.gitignore` at creation time and, once the folder is a git repository, verify with `git check-ignore`.

**Sections:** SSH connection (method only; never passwords/keys) · deployment structure (paths, web root, shared vs release dirs) · CI/CD flow (trigger, steps, related workflow files) · required secrets/variables (names only, never values) · file ownership decisions (dated) · operational chores (queue worker, scheduler, backup, log rotation) · notes.

**Other documents must not quote its contents** (IP/host/user); they may only say that it exists and is gitignored.
