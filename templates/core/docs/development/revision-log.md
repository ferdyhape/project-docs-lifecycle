# Revision Log — {{PROJECT_NAME}}

**Status:** Living document · **Related:** [roadmap.md](roadmap.md), [checklist.md](checklist.md), [work-log.md](work-log.md)

Log for **statements, concept revisions, or new decisions** that arise DURING development — not progress (that is [work-log.md](work-log.md)). Continues the pattern of the spec's Decision History, which records decisions made before coding.

## When an Entry Is Mandatory

- The user states something that changes or clarifies an existing requirement.
- A developer/agent finds an ambiguous/contradictory requirement while implementing (DO NOT assume; ask first, then log the answer).
- A technical design decision deviates from [docs/architecture/](../architecture/).
- Scope changes.

**Mandatory order:** ask/clarify → get answer → log here → ONLY THEN continue coding. Never code first and log later "for formality".

## After Logging

An entry MUST be propagated to the source documents:
- Business requirement change → update the PRD module + add a Decision History entry in the spec.
- Data/architecture change → update whichever affected architecture documents exist (ADR, overview, and the data-model or flow documents if the project has them).
This file is a chronological INDEX pointing to those changes, not a substitute for them.

## How to Fill (newest first: insert new entries at the TOP, below the `---`)

```markdown
## YYYY-MM-DD — <short topic>

**Type:** decision · scope change · dropped/not-applicable document or section · assumption withdrawn · other
**Context:** what was being done when this came up.
**Statement/revision:** exactly what was stated or changed (quote if relevant).
**Decision:** the outcome.
**Documents updated:** links to PRD/architecture/spec files touched.
**Code impact:** files/modules to adjust (if code already exists).
```

---
