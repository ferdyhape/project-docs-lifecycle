# Documentation Index — {{PROJECT_NAME}}

Single entry point to all project documentation, for the process owner and AI agents (see [AGENTS.md](../AGENTS.md) for agent working instructions).

## Structure

```
docs/
├── spec/            ← source of truth for domain & business (written by Owner/PM)
├── prd/             ← product requirements per module, translated from the spec
├── architecture/    ← technical decisions: stack, data model, diagrams, design system
└── development/     ← working process: roadmap, checklist, git workflow, logs
```

**Correct reading flow:** Spec (what & why) → PRD (module detail) → Architecture (how it is built) → Development (how it is worked daily). Do not start from Architecture/Development without understanding the PRD.

## 1. Source Spec
- [spec/specification.md](spec/specification.md) — business rules + numbered Decision History.

## 2. PRD
- [prd/README.md](prd/README.md) — module index + reading order.
- [prd/00-overview.md](prd/00-overview.md) — problem, metrics, scope.
- [prd/99-open-questions-and-assumptions.md](prd/99-open-questions-and-assumptions.md) — log of resolved questions.

## 3. Architecture
- [architecture/README.md](architecture/README.md) — index + review boundary.
- [00-tech-stack-adr.md](architecture/00-tech-stack-adr.md), [01-architecture-overview.md](architecture/01-architecture-overview.md), [02-data-model-erd.md](architecture/02-data-model-erd.md), [03-flow-diagrams.md](architecture/03-flow-diagrams.md), [04-design-system.md](architecture/04-design-system.md).

## 4. Development
- [roadmap.md](development/roadmap.md) · [checklist.md](development/checklist.md) · [git-workflow.md](development/git-workflow.md) · [work-log.md](development/work-log.md) · [revision-log.md](development/revision-log.md) · [codebase-map.md](development/codebase-map.md) · [uat-checklist.md](development/uat-checklist.md)

## Keeping Documentation in Sync

1. **One source of truth per kind of information** — requirements in the PRD, schema in the ERD, process in `development/`. Never duplicate the same information in two places.
2. **Requirement changes are ALWAYS two-way** — if the PRD changes because of a finding during coding, update the source spec and related ERD in the same PR and log it in [revision-log.md](development/revision-log.md).
3. **Never assume when ambiguous** — ask first with a concrete example (see [AGENTS.md](../AGENTS.md)).
