# 03 — Architecture & Technical Design

**Location:** `docs/architecture/` · **Skeleton:** `templates/docs/architecture/`

## Purpose

Technical decisions that answer "how is it built", separate from business requirements. The reference for developers/agents and the basis for migrations, UI components, and complex flows.

## Folder contents

| File | Purpose | Core format |
| --- | --- | --- |
| `README.md` | Index + reading order + decision status + **review boundary** + relation to sibling folders | Numbered list; "Review boundary" paragraph |
| `00-tech-stack-adr.md` | Stack decision as an ADR | Context → Decision → Options Considered (A/B/C, one chosen) → Mitigations → Supporting Libraries → Trade-offs → Consequences → Action Items |
| `01-architecture-overview.md` | System components + module → domain-service mapping + folder structure + cross-domain integration + AJAX/API endpoints + NFRs + error handling + scale & reliability | `mermaid flowchart`; mapping table; numbered sections 1–8 |
| `02-data-model-erd.md` | Data schema | High-level `mermaid erDiagram`, then per-domain field detail (`**table** — columns, types, constraints`) |
| `03-flow-diagrams.md` | The flows most prone to misunderstanding | One section per flow: diagram (`sequenceDiagram`/`stateDiagram`) + "Source requirement" + "Implementation note" |
| `04-design-system.md` | UX principles, layout shell, design tokens, core components, reusability rules, page template per role | Numbered sections 1–7; last section "Not yet decided" |

## Content rules

### ADR (`00`)
- Write **Owner-imposed constraints as constraints, not options** (e.g. an already-fixed stack).
- For decisions with real alternatives, list every option with pros/cons, mark the chosen one and who decided (Owner).
- **"Use proven libraries for generic needs" principle**: list the libraries the user confirms for needs the project actually has, and forbid hand-rolling them. Ask which generic needs exist; do not presume any. The list is repeated as a hard constraint in AGENTS.md.
- Revisions go in a `> Revision YYYY-MM-DD` block at the top, never a silent overwrite.
- Include **Action Items** to complete before project setup.

### Overview (`01`)
- The module → domain/service mapping (one table) is the basis of a domain-oriented code folder structure.
- List the risky cross-domain integrations (who calls whom).
- NFRs short, error handling simple, and scale & reliability **realistic for actual scale** (not enterprise scale nobody needs).

### ERD (`02`)
- The diagram simplifies many-to-many/polymorphic relations; explain what is deliberately not drawn.
- Initial table names are proposals until migrations are written; afterwards the **ERD must be updated whenever a migration deviates**, in the same PR.
- Flag important data principles (traceability, snapshots, append-only) on the related tables.
- Do not document tables whose schema is dictated by a package; just mention them.

### Flow diagrams (`03`)
- Only complex or misunderstanding-prone flows (for example concurrency/locks, calculations, status state machines, multi-party processes; only those that really exist in this project).
- Each diagram ends with two lines: **Source requirement** (link to US/FR) and **Implementation note** (the agreed key mechanism).
- A diagram changed by a revision is updated together with the code.

### Design system (`04`)
- Start from principles (who the users are, desktop/mobile-first, density, status = color + text).
- Visual tokens not yet final are tagged `(assumed, confirm)`; once implemented change the label to `(implemented)`.
- List reusable components that **must be reused**; rule: no duplicated markup, JS via data-attributes + event delegation, no inline scripts.

## Review boundary (paragraph for the architecture README)

Decisions with **cost/vendor/product-direction** impact require Owner confirmation and a record. Pure implementation details (naming conventions, code structure, internal JSON shape, retry counts) are **not** reviewed one by one; they are developer judgment and can be corrected anytime.

## Common mistakes

- ERD and migrations differ with no note.
- Diagrams for every flow (noise) instead of the risky ones.
- Writing a final stack decision without Owner confirmation.
- Designing for a scale that never materializes.
