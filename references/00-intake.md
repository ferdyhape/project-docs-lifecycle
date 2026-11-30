# 00 — Intake: Questions to Ask the User (No Assumptions)

This skill NEVER invents project facts. Before scaffolding or writing any document, collect the answers below from the user. Use AskUserQuestion for choices (max 4 questions per call, 4 options each; use `multiSelect` and split long lists across calls) and plain chat for free text. Do not advance to the next gate until the current one is answered.

## Gate 0 — Kickoff (before scaffold)

1. **Project name** and a one-sentence description, **in the user's own words**.
2. **What kind of project is it, and who works on it?** (code application, library, script/notebook, content, other; solo, a team, AI agents). This decides which documents make sense; never infer it from the name.
3. **Document language** (e.g. Indonesian, English).
4. **Stack**: given, or still undecided? If undecided, the ADR stays "Proposed" and the user chooses.
5. **Version control**: is there a repository? Is there a remote host (GitHub/GitLab/other/none)? Which branch strategy, if any? Is there a pull/merge-request or review flow, or none?
6. **Who decides (Owner/PM or the user alone)**, and **who reviews and integrates changes** (a person, none)? Drives the AGENTS.md handoff rule.
7. **Audience and outside parties**: is there a client or an outside reviewer who must approve or read the documents? (Decides whether audit/client-review/review-package make sense.)
8. **Optional packs**: FIRST show the list from `scaffold.sh --list-packs` in chat, **with each pack's presuppositions**, and only then ask which (if any) to add. Never put packs in an AskUserQuestion card before the user has seen the presuppositions. Scaffold only the ones the user picks. Core documents are always created; a core section that does not apply is marked "Not applicable".
9. **Existing material** (brief, notes, transcripts, an old system)? Ask for paths and read them before drafting.

After Gate 0: summarize your understanding once and let the user correct it before scaffolding.

## Gate 1 — Spec

- **Are there different kinds of users or actors with different rights?** If yes: each one and what it may do, and which are deliberately NOT used. If no: record "No roles" as a numbered decision.
- What the system is for, in the user's words; the **business rules** the user states, and any principles they say must never be violated (do not demand a count).
- For every rule you are unsure of: ask with a concrete example (format in principles.md). Unanswered items are `<!-- FILL -->` or `(assumed, confirm)`; never stated as fact.
- Domain terms that need a glossary (only if the user uses terms others would not know).

## Gate 2 — PRD

- Problem statement: who suffers, what, and the cost today; is there a baseline or "not baselined"? Success metrics, if any.
- **Actors** for the stories (or "one kind of user"); **environment** (platforms, operating systems, connectivity, devices) as stated by the user.
- Module list, **in scope / out of scope**, and release scope (single release or phased).
- Per module: stories and acceptance criteria the user gives; open questions are collected and asked in one session with examples; unanswered ones stay in "Still Open".

## Gate 3 — Architecture

- Constraints already fixed by the user (stack, hosting, platform, offline needs, privacy/data-protection rules). Anything with cost/vendor/product-direction impact is confirmed before being written as final.
- Whether write actions must be logged (audit logging): ask; do not presume.
- Expected scale, if any (users, data volume, sites/tenants only if relevant).
- Libraries or dependencies the user mandates or forbids.
- **Stack options when undecided:** the agent may propose 2–3 options at the level of architectural style (no vendor or product names, tagged `[hunch]`); the user chooses; record "Chosen option: pending" until they do.
- Whether the project stores or exchanges structured data (offer the `data-model` pack), has complex flows (`flows`), or has a user interface (`design-system`).

## Gate 4 — Development process

- Is there a build/run step, tests (framework/command), CI, and which environments?
- Phases: the confirmed module order; whether a setup phase, a shared "foundation" phase, or a release/handoff phase exists. Do not add any unconfirmed.
- Commit format, review rule, merge method, and the **handoff rule** for agents (what they hand over; who opens/merges requests; or none).
- Which checklist items apply (each candidate item is confirmed or marked Not applicable).
- **Hard constraints for agents** (AGENTS.md section 4): ask "What must an agent never do in this project?"; write only what the user states, each with its source.
- Codebase map: app folder, entry points, where tests live (or "no code yet").
- Work-log: who writes it and how often.
- Demo/test-data policy (ask whether it is wanted at all).

## Gate 5 — Optional release packs (only for packs chosen at Gate 0)

- **uat:** test environment, who performs UAT, what counts as approval.
- **server-access:** how the server is reached and deployed (method only; never secrets), CI/CD, who maintains it.
- **audit:** comparison baseline (branches/commits); is the audit read-only?
- **review-package:** does seeded/test data and accounts exist; who reads it; document language; may Python + `markdown` + `weasyprint` be installed for the PDF; has the client ever been asked about decisions (decides the honesty note)?
- **copilot:** which AI tools are used.

## Rules while asking

0. **Batching:** AskUserQuestion takes at most 4 questions per call. Put choice items there; put free-text and open items in chat. A batch is not a gate: summarize only after the whole gate is answered.
0a. **If an AskUserQuestion card comes back as "No preference" for every question, switch to chat for the rest of that gate;** cards fit only single-choice items (items 2, 5, 6 of Gate 0 are multi-part, so ask them in chat).
0b. **"No preference", skipped, or no answer is NOT a decision.** Do not pick a default. Re-ask in chat with the options spelled out, or record the item as `<!-- FILL -->` and say so in the report.
1. **Do not fill a placeholder from guesses.** If the user has not answered, leave `<!-- FILL: ... -->` or mark `(assumed, confirm)`, and list those items in your report.
2. Do not carry names, numbers, or decisions from a previous project.
3. After each gate, **summarize your understanding once** and let the user correct it before writing.
4. Record answers that change documented behavior in the revision log (once development has started). If the user changes an earlier answer, update the documents and log it.
5. At the end of any document drafting, report: what came from the user, what is marked assumed, and what is still empty.
