# Architecture & Technical Design — {{PROJECT_NAME}}

> Part of the project documentation — see [docs/INDEX.md](../INDEX.md). Continue to [docs/development/](../development/) for the roadmap and working process.

Technical reference for development, separate from business requirements in [docs/prd/](../prd/README.md) and domain rules in [docs/spec/](../spec/). The PRD stays free of implementation detail; stack, data structure, flow diagrams, and UI live here.

## Reading Order

1. [00-tech-stack-adr.md](00-tech-stack-adr.md) — stack ADR, library list, options considered, action items.
2. [01-architecture-overview.md](01-architecture-overview.md) — components, module→domain mapping, folder structure, endpoints, NFRs, error handling, scale.
3. [02-data-model-erd.md](02-data-model-erd.md) — ERD + field detail per domain; basis for the data layer (e.g. migrations, if the stack has them).
4. [03-flow-diagrams.md](03-flow-diagrams.md) — sequence/state diagrams for the most complex flows.
5. [04-design-system.md](04-design-system.md) — UX principles, tokens, components, page templates.

## Status

<!-- FILL: which decisions are confirmed by the Owner (with date) and which are still placeholders and why. -->

**Review boundary:** decisions with cost/vendor/product-direction impact require Owner confirmation and a record. Pure implementation details (naming, code structure, internal JSON shape, retry counts) are NOT reviewed one by one; they are developer judgment and can be corrected anytime.

## Relation to Other Documents

If a requirement change affects the data model/architecture, update this folder in the same PR. Do not let the two drift.
