# ARCHITECTURE: <goal title>

<!-- Written in goalpost:design Phase 3 (mode: together | let me). Part of the contract: goalpost:run never edits it,
     and it is pinned in verify/MANIFEST.sha256. A change goes to the user as a proposal (gate: approve).
     System level only: components, boundaries, state, data flow. Internals of each component are the run's call. -->

- **Mode:** together | let me
- **Agreed:** YYYY-MM-DD

## Today
<The systems this change touches as they are now: components, data stores, callers, external services. A list or small ASCII diagram.>

## Chosen shape
<Components (new and changed), one line each: what it does.>
<Data flow, as a list or ASCII diagram.>

## State owners
| State | Owner (only writer) | Readers |
|---|---|---|
| ... | ... | ... |

## Seams
<Each boundary another component or the user depends on. Each maps to a Done item and a verifier test.>
| Seam | Interface (types / signature / route / event shape) | Done item |
|---|---|---|
| ... | ... | ... |

## Rules
<Boundaries the run must keep, e.g. "exporter never imports the web layer", "only OrderService writes orders". Mark each: (script) checked by the verifier, or (review) checked by the reviewer.>

## Why this shape
- One owner per state: ...
- One way per task: ...
- Callers know least: ...

## Rejected shape
<The other sketch, in 2–4 lines, and why it lost.>
