# GOAL: <one-line title>

<!-- Written by goalpost:design. Run with goalpost:run. The run reads this file and never edits it.
     Its notes go in STATE.md (and LEARNINGS.md for recurring goals). Keep under ~150 lines. -->

- **Kind:** one-off | recurring
- **Playbook:** <e.g. code/bugfix, or "none">
- **Created:** YYYY-MM-DD
- **Work location:** <absolute path of the repo/worktree + branch, or account/service. goalpost:run cds here first.>
- **Project context:** <path to .goals/PROJECT.md, or "none">
- **Architecture:** <ARCHITECTURE.md (mode: together | let me), or "none">
- **Start a run with:** `cd <work location> && claude "/goalpost:run <this folder> [inputs]"`

## Goal
<What must exist or be true, 1–3 lines. Recurring: what each run produces.>

## Why
<The reason behind it, so the run can make sensible calls in edge cases.>

## Inputs (recurring; "none" for one-off)
| Name | Meaning | Default |
|---|---|---|
| ... | ... | ... |

## Done when
<One-off: the goal is met. Recurring: THIS RUN is done. Binary, item by item, each reachable by the agent alone. The verifier checks exactly this.>
1. ...

**How to verify:** a fresh verifier subagent gets only `verify/VERIFY.md` and access to the output, and ends with a `VERDICT:` line. Before each verdict, `sha256sum -c verify/MANIFEST.sha256` must pass.
**Baseline at handoff:** <date, full verifier result of both design runs, e.g. "2026-12-14: FAIL 0/3 twice">

## Progress (recurring; "n/a" for one-off)
- **Progress means:** <e.g. "follower count higher than 7 runs ago">
- **Checkpoints:** <or "none">

## Workflow
<Team rules not already in PROJECT.md. How to treat any human stop inside the team's skills (skip it, or a gate). "none" if none.>

## Tools
| Tool | Kind | How to call | Tested |
|---|---|---|---|
| notify | notify | chat / `<script> "<msg>"` | ✅ <result> |
| ... | sense/act/learn | ... | ✅ <what the real call returned> / ⚠️ untested: <why, user OK> |

<Credentials by location only. Toolchains and caches in ~/.cache/goals/<folder name>/.>

## Gates
| Action | Rule | Permission tested |
|---|---|---|
| <push to feature branch> | auto | ✅ allowed under auto / rule added by user: `<rule>` |
| <open PR> | approve | - |
| <drop a table> | never | - |
| <change the architecture (ARCHITECTURE.md), if any> | approve | - |

## Limits
- **No progress:** stop after <N> cycles (one-off) or runs (recurring) without progress
- **Tool breaks:** retry once, then the blocked protocol
- **Resources:** <e.g. "RAM under 85% (`free -h`), one heavy job at a time, the verifier runs alone, tear down what you start" or "none">
- **Deadline:** <date or "none">

## After done
<Each with its gate: "open PR to dev (approve)", "start a ship goal for the PR (auto)", "tear down stacks". "none" if none.>

## Out of scope
<From the scope grill (new features). Out: never part of this goal. Later: "follow-up, don't build". "none" if none.>
- ...

## Leftovers from design
<Changes made outside the goal folder: stacks, test data, the pinned reproduction test, tickets. "none" if none.>

## Decisions
- ...
