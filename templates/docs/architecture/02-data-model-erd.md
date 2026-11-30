# Data Model / ERD — {{PROJECT_NAME}}

**Status:** Draft · **Related:** [00-tech-stack-adr.md](00-tech-stack-adr.md), all files in [docs/prd/](../prd/)

High-level diagram first, then field detail per domain (following the mapping in [01-architecture-overview.md](01-architecture-overview.md)). Table names are proposals until migrations are written. After migrations exist, **update this ERD in the same PR whenever a migration deviates.**

## 1. Relationship Diagram (High-Level)

```mermaid
erDiagram
    USERS ||--o{ EXAMPLE : "relation"
```
> Note: the diagram simplifies some many-to-many/polymorphic relations. Not drawn in detail: <!-- FILL: package-defined tables -->.

## 2. <!-- FILL: Domain, e.g. Identity & Access -->

**table_name** — id, column (type, constraint), …, timestamps. <!-- Mention data principles: snapshot, append-only, traceability. -->
