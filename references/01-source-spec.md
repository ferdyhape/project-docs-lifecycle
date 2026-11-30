# 01 — Source Specification

**Location:** `docs/spec/specification.md` (rename to `<Project Name> Specification.md` only if you also update every link and INDEX.md) · **Skeleton:** `templates/core/docs/spec/specification.md`

## Purpose

The source of truth for **domain and business rules**, written in business language, not technical language. Written/approved by the Owner/PM. Every derived document (PRD, architecture) translates this one. It is not a place for technical design.

## When created

First, before the PRD. Raw material: brief, requirement notes, clarification notes, discussion transcripts with the Owner. The output is a **clean** distilled version, not a copy of raw notes.

## Structure

```
# <Project Name> Specification
_Basis for the PRD; clean version distilled from <sources>._
> Part of the project documentation, see INDEX.md

## 1. System Summary          ← one paragraph + 3–5 core principles
## 2. Actors & Access        ← who uses the system and what each may do; a roles table ONLY if the user confirmed roles; if there are none, record "No roles" as a numbered decision
## 3…N. One section per business area  ← rules as short bullets, not long paragraphs
## N+1. Appendix: Decision History     ← numbered list, append-only
```

Business-area sections come ONLY from the areas the user describes; do not import section names from other projects.

## Content rules

1. **Core principles in section 1** (the user's own principles; illustrative shape: "<thing A> is counted per <unit X>, not per <unit Y>"). Other documents cite these repeatedly and AGENTS.md turns them into hard constraints.
2. **A rule is a testable sentence.** Short bullets with explicit numbers and conditions.
3. **Decision History is numbered and append-only.** One decision per entry; reference its number from the related rule section ("see Decision #25"). A correction is a new entry that cites the old one, never a silent overwrite.
4. Every decision born from Q&A with the Owner is recorded with its date.
5. No table names, libraries, or endpoints. That is architecture territory.

## Maintenance

Every requirement change during development: add a Decision History entry + update the related rule section, in the same change as the PRD change and the revision-log entry.

## Common mistakes

- Mixing business rules with technical design.
- Writing "probably" or "should" without an `(assumed, confirm)` tag.
- Overwriting an old decision without a trace.
