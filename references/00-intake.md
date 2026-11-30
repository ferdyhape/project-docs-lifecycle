# 00 — Intake: Questions to Ask the User (No Assumptions)

This skill NEVER invents project facts. Before scaffolding or writing any document, collect the answers below from the user. Use the AskUserQuestion tool where it fits (choices with a recommended option); use plain chat questions for free-text answers. Ask in batches of at most 4 questions, grouped by topic. Do not proceed to the next gate until the current one is answered.

## Gate 0 — Kickoff (before scaffold)

Must be answered; no defaults may be silently chosen:

1. **Project name** and a one-sentence description of what it is.
2. **Document language** (e.g. Indonesian, English). Applies to all generated project docs.
3. **Which phases/documents are wanted now**: early set only, or also audit/review package later? Any document the user wants dropped (e.g. design system for an API-only project, review package when there is no external client)?
4. **Stack**: given, or still to be decided? If undecided, the ADR is written as "Proposed" with options, and the user decides.
5. **Repo host and branch strategy**: GitHub/GitLab/other; use `develop` or branch straight from `main`?
6. **Who is the decision-maker (Owner/PM)** and who opens/merges PRs? (Drives the AGENTS.md handoff rule.)
7. **Existing material**: is there a brief, notes, transcripts, or an old system to read? Ask for the paths; read them before drafting.

## Gate 1 — Spec

- Roles and what each may do (ask for each role; do not infer from the project type). Also ask which roles are deliberately NOT used.
- Core business rules and the 3–5 principles that must never be violated.
- For every rule you are unsure of: ask with a concrete example (format in principles.md). Unanswered items are written as `(assumed, confirm)` or left as `<!-- FILL -->`; never stated as fact.

## Gate 2 — PRD

- Problem statement, who suffers, and the cost today (does a baseline exist, or "not baselined"?).
- Module list and release scope (single release or phased).
- Per module: open questions are collected and asked in one session with examples.

## Gate 3 — Architecture

- Constraints already fixed by the Owner (stack, hosting, platform, offline needs).
- Any decision with cost/vendor/product-direction impact is confirmed before being written as final.
- Expected scale (users, branches/tenants, data volume), for the scale & reliability section.
- Libraries the user mandates or forbids.
- **Stack options (when the stack is undecided):** the agent may propose 2–3 options at the level of architectural style (no vendor or product names, tagged `[hunch]`), but the user chooses. Record "Chosen option: pending" until they do.
- Data protection or privacy rules, and whether write actions need audit logging (ask; do not presume).

## Gate 4 — Development process

- Test framework/command, CI availability, environments (local/staging/prod).
- Commit format preference and review rule (who reviews).
- Seeder/demo data policy and which environments may run it (ask whether a seeder is wanted at all).
- Which roadmap phases exist and whether a shared "foundation" phase (auth, roles, logging) is wanted; confirm the module order.
- Which checklist items apply to this project (each candidate item is confirmed or deleted).

## Gate 5 — Release / audit / review package

- Is there a staging/alpha environment, and who performs UAT?
- Has the client ever been asked about decisions? (Determines the honesty note in the review package.)
- Which comparison baseline for the audit (branches/commits)? Should the audit be read-only?

## Rules while asking

0. **Batching:** Gate 0 has 7 items. Ask the first four choice items (language, scope, stack status, branch strategy) in one AskUserQuestion batch (max 4). Ask everything else in chat: repo host, name/description, owner and PR handling, existing material. A batch is not a gate: summarize only after the whole gate is answered.
0b. **"No preference", skipped, or no answer is NOT a decision.** Do not pick a default. Re-ask in chat with the options spelled out, or record the item as `<!-- FILL -->` and say so in the report.

1. **Do not fill a placeholder from guesses.** If the user has not answered, leave `<!-- FILL: ... -->` or mark `(assumed, confirm)`, and list those items in your report.
2. Do not carry names, numbers, or decisions from a previous project.
3. After each gate, **summarize your understanding once** and let the user correct it before writing.
4. Record answers that change documented behavior in the revision log (once development has started).
5. At the end of any document drafting, report: what came from the user, what is marked assumed, and what is still empty.
