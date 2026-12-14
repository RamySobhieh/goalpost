---
name: status
description: "(goalpost) Short, plain status of a goalpost goal or run: where it is, what is done, what is left, and whether the user must do anything. Use whenever the user asks about a goal or run: \"status\", \"where is the run\", \"how's the goal going\", \"what's left\", \"is it done\", \"does it need me\", \"/goalpost:status\". Read-only."
---

# goalpost: status

Goal: **$ARGUMENTS**

Read-only. Change nothing, start nothing, run no verifier.

## Find the goal

First match wins:
1. A folder or name in the arguments (a name resolves through `~/goals/<name>` or `<repo>/.goals/<name>`).
2. The goal this conversation is running or designing.
3. In a git repo: the folder under `<main repo root>/.goals/` whose `STATE.md` changed last. Otherwise the same under `~/goals/`.

If several goals changed in the last 24 hours and the request doesn't say which, give one line each (name, status, needs you yes/no) and stop.

## Read

- `STATE.md`: Status, Next step, Verdicts, Pending approvals, Blocked, Running resources.
- `GOAL.md`: Goal, Kind, Done when (to count items).
- The last record in `history/` or `runs/`: the latest verifier report.
- `STATE.md`'s modification time (`stat -c %y`). If Status is running and the file is older than 2 hours, the run has probably stopped without saving: say so.
- No STATE.md yet: the goal is designed but never run.

## Answer

Plain words, no jargon, no file names unless the user must open one. Under 12 lines. This exact shape:

```
<goal title>: <what it is for, in one line>. <Status in plain words>, cycle/run <N>, last update <time ago>.

Done: <Done items that pass now, as "2 of 4": one short line each, or "nothing yet">
Left: <failing items and what the run is doing next, one line each>
Needs you: <the exact decision or access, with the run's recommendation, answerable with yes/no> or "nothing"
```

Status words: running → "working on it", waiting → "waiting for you", blocked → "stuck", done → "finished", stopped → "stopped: <limit it hit>".

If Needs you is not "nothing", put it first, before the context line, as `⚠ Needs you: ...`.
