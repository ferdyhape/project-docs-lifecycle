# Architecture Overview — {{PROJECT_NAME}}

**Status:** Draft · **Related:** [00-tech-stack-adr.md](00-tech-stack-adr.md)

## 1. System Components

```mermaid
flowchart TB
    Client["Client"] --> App["Application"]
    App --> Data[("Data store (FILL: if any)")]
```
<!-- FILL: replace with real components. Explain the key design note (e.g. monolith vs services) and why. -->

## 2. PRD Module → Domain Service Mapping

| PRD module | Domain / service | Notes |
| --- | --- | --- |
| <!-- FILL --> | | |

## 3. Suggested Code Folder Structure

<!-- FILL: domain-oriented structure. -->

## 4. Cross-Domain Integrations to Watch

<!-- FILL: who calls whom, risky coupling points. -->

## 5. Endpoint Design (AJAX / API)

<!-- FILL: conventions (response envelope, auth, naming) + endpoint list per domain. -->

## 6. Non-Functional Requirements (cross-module summary)
## 7. Error Handling & Retry (kept simple, matched to real scale)
## 8. Scale & Reliability (realistic for the actual user base, not enterprise)
