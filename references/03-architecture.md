# 03 — Architecture & Technical Design

**Location:** `docs/architecture/` · **Skeleton:** `templates/core/docs/architecture/` (core) and `templates/packs/{data-model,flows,design-system}/` (optional)

## Purpose

Technical decisions that answer "how is it built", separate from business requirements. The reference for developers/agents and the basis for migrations, UI components, and complex flows.

## Folder contents

| File | Purpose | Core format |
| --- | --- | --- |
| `README.md` | Index + reading order + decision status + **review boundary** + relation to sibling folders | Numbered list; "Review boundary" paragraph |
| `00-tech-stack-adr.md` | Stack decision as an ADR | Context → Decision (chosen option or "pending") → Options Considered (only if undecided or requested) → Libraries/Dependencies → Consequences & Action Items |
| `01-architecture-overview.md` | Components + module → component mapping + code structure + interfaces (CLI, API, UI, files; only what is decided) + NFRs + error handling + scale & reliability | `mermaid flowchart`; mapping table; numbered sections 1–8 |
| `02-data-model.md` *(optional pack `data-model`)* | Data model, only if the project stores or exchanges structured data | Overview of what data exists and where; entities and relationships (diagram optional); detail per entity |
| `03-flow-diagrams.md` | The flows most prone to misunderstanding | One section per flow: diagram (`sequenceDiagram`/`stateDiagram`) + "Source requirement" + "Implementation note" |
| `04-design-system.md` | UX principles, layout shell, design tokens, core components, reusability rules, accessibility and language | Numbered sections 1–6; last section "Not yet decided" |

## Content rules

### ADR (`00`)
- Write **constraints the user imposed as constraints, not options** (e.g. an already-fixed stack).
- For decisions with real alternatives, list every option with pros/cons, mark the chosen one and who decided (Owner).
- **"Use proven libraries for generic needs" principle**: list the libraries the user confirms for needs the project actually has, and forbid hand-rolling them. Ask which generic needs exist; do not presume any. Repeat a library rule in AGENTS.md only if the user confirmed it as a constraint.
- Revisions go in a `> Revision YYYY-MM-DD` block at the top, never a silent overwrite.
- Include **Action Items** to complete before project setup.

### Overview (`01`)
- The module → domain/service mapping (one table) is the basis of a domain-oriented code folder structure.
- List the risky cross-domain integrations (who calls whom).
- NFRs short, error handling simple, and scale & reliability **realistic for actual scale** (not enterprise scale nobody needs).

### Data model (`02`, optional pack)
- The diagram simplifies many-to-many/polymorphic relations; explain what is deliberately not drawn.
- Initial table names are proposals until migrations are written; afterwards the **data model must be updated whenever the implemented structure deviates**, in the same PR.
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

- The data model and the implemented structure differ with no note.
- Diagrams for every flow (noise) instead of the risky ones.
- Writing a final stack decision without Owner confirmation.
- Designing for a scale that never materializes.
