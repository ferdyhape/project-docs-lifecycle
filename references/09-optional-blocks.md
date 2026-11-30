# 09 — Optional Blocks (add ONLY after the user confirms they apply)

The core templates are deliberately neutral. This file holds content that is common in some projects and wrong in others. **Never copy a block in because the project "looks like" one that needs it.** Ask, get a yes, record the source (user answer, spec or decision number), then add the block.

| Block | Ask first | Where it goes | Content to add |
| --- | --- | --- | --- |
| **Roles table** | "Are there different kinds of users with different rights? Which ones, and which are deliberately not used?" | spec section 2; PRD overview section 3 | Table `Role | Rights & responsibilities`; a "Roles not used" line. If the answer is "no roles", write that as a numbered decision instead of a table. |
| **Authorization rule** | "Must access be enforced, and where (backend only, or also UI)?" | AGENTS.md section 4; checklist item | One sentence per confirmed rule, e.g. "access is enforced in the backend, not only hidden in the UI"; checklist item "access checked with an unauthorized actor". |
| **Audit logging** | "Must write actions be logged? Which, retained how long?" | spec; checklist; ADR | Requirement + checklist item "every write action is recorded". |
| **Schema/data change rules** | "Is there a database or stored data with a schema? How are changes made?" | git-workflow section 6; data-model pack | e.g. "schema changes are new migrations, never edits of shared ones", naming, "update the data model in the same change". |
| **Demo/test data policy** | "Is a demo or test-data seeder wanted? Which environments may run it?" | checklist; git-workflow section 6; review-package | Idempotency, opt-in only, never in production. |
| **Interface conventions** | "How is the system used: CLI, API, UI, files?" | architecture overview section 4 | Command/flag list, endpoint list and response envelope, screen list: only what is decided. |
| **UI reuse rules** | "Is there a user interface with reusable components?" | design-system pack | Reuse list, no duplicated markup, how scripts attach. |
| **Hosting/CI notes** | "Is it deployed to a server? Is there CI/CD?" | server-access pack; roadmap release phase | Connection method, deploy flow, secret names (never values). |
| **Branch and conflict practices** | "Are there branches? How are they named and how are conflicts resolved?" | git-workflow section 1 | Naming pattern, branch granularity, "resolve conflicts on your own branch, never force-push shared branches". |
| **Review process** | "Who reviews, and how are changes integrated?" | git-workflow sections 3–4; AGENTS.md handoff | Reviewer, merge method, who opens/merges requests, what the agent must hand over. |
| **Privacy/data protection** | "Is any data sensitive? Any legal or retention rules?" | ADR constraints; PRD NFR | Only the rules the user states; the rest stays FILL. |
| **Shared foundation phase** | "Is there something every module needs first (auth, shared services, logging)?" | roadmap | A "Foundation" phase listing only confirmed items. |

## How to add a block

1. Ask the question in the clarification format (principles.md). "No preference" or silence is not a yes.
2. If yes: add the block and cite its source. If no: write `Not applicable — decided YYYY-MM-DD by <who>` where the block would go, and log it in the revision log.
3. If unanswered: leave `<!-- FILL -->`; do not add the block.
