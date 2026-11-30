# Flow & Sequence Diagrams — {{PROJECT_NAME}}

**Status:** Draft · Diagrams for the flows most prone to misunderstanding during implementation. See the related PRD module for full requirements.

## 1. <!-- FILL: flow name -->

```mermaid
sequenceDiagram
    participant A as Actor
    participant S as Service
    A->>S: action
    S-->>A: result
```

**Source requirement:** [prd/NN-module.md](../prd/NN-module.md) US?, F?.
**Implementation note:** <!-- FILL: the agreed key mechanism, e.g. row lock, idempotency, snapshot -->.
