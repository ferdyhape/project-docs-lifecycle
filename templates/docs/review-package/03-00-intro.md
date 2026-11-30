# Part 3 — Test Scenarios (Flows F1–F<n>)

## How to use this part

Step-by-step runs of each application flow on the test server and the expected result. Can be run by the developer or the client. Each flow lists: goal, accounts, preparation, numbered steps, expected results, failure cases, and what to re-check after audit fixes. Record **Pass** or **Fail** and findings at the end of each flow.

**Accounts and data:** names and numbers refer to Part 1. Use a separate browser window (or private mode) per role so sessions do not mix.

**Markers in steps:**

| Marker | Meaning |
| --- | --- |
| `[EXTRA-DATA]` | Needs data the seeder does not create; the tester creates it |
| `[NOT-VIA-UI]` | Cannot/should not be tested from the screen (browser dev tools, server access, no UI exists) |
| `[POST-FIX]` | Behavior fixed by the audit; check specifically |
| `[NEEDS-CHECK]` | Exact text/behavior cannot be confirmed from code; verify on screen and record |

**General rules:**

1. <!-- FILL: number/decimal/currency display formats -->
2. <!-- FILL: how access denial appears and whether it is logged -->
3. <!-- FILL: validation that the browser blocks before reaching the server (use dev tools; mark [NOT-VIA-UI]) -->
4. <!-- FILL: time zone shown on screen -->

**Recommended execution order:** <!-- FILL: which flows first, which change another flow's baseline -->
