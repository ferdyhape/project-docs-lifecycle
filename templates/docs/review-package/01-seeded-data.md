# Part 1 — Accounts and Sample Data on the Test Server

## Source and certainty

Data comes from **seeder definitions in code** (`<!-- FILL: seeders path -->`), not from the real server database. It is what *should* exist if the seeders ran fully. Verify against the app before using as a test reference.

| Marker | Meaning |
| --- | --- |
| **[Certain]** | Written literally in the seeder |
| **[Computed]** | Arithmetic derived from literal values |
| **[Simulated]** | Produced by a seeded random generator; correct only if the library version matches the lockfile; verify in the app |
| **[Date-dependent]** | Uses the date the seeder first ran; unknowable from code |

> This file contains test passwords. Acceptable only because the repository is private and the passwords are public test values. **Never use on production.**

## 1. How the data is created

Seed command order: <!-- FILL -->. Guards: <!-- FILL: which environments are allowed/refused -->. Re-running: <!-- FILL: idempotent? resets test passwords? -->.

## 2. User accounts

| Name | Email | Role | Password | Branch | Note |
| --- | --- | --- | --- | --- | --- |

## 3… <!-- FILL: one section per kind of sample data the seeders create -->
