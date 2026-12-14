# Playbook: code/bugfix

## Use when
A specific wrong behaviour in a code repo that someone can describe: what happens, what should happen. Not for features, refactors or performance work.

## Kind of goal
One-off. One goal per bug.

## Done shape
1. The pinned reproduction test `<path>::<name>` passes.
2. The repo's local checks (PROJECT.md) pass, with passed count ≥ baseline and skipped count ≤ baseline.
3. No Protected file changed since the pin (MANIFEST.sha256 holds).
4. The fix is committed on branch `<branch>` with a message that names the bug.

## Pin recipe (design session)
1. Reproduce the bug by hand first (run the code, read logs). Record the exact input and the wrong output in GOAL.md → Why.
2. Write the reproduction test at the level the bug lives (integration if it crosses modules). It asserts the correct behaviour, not the current one.
3. Run it: it must **fail, and fail because of the bug** (the assertion on the wrong output), not because of an import error or a missing fixture. Paste the failure into the Baseline.
4. Run the full local checks: everything else passes. Record passed and skipped counts as the baseline.
5. Commit the test on the goal's branch (Leftovers), list it under Protected files, write MANIFEST.sha256.
The implementer never writes or edits the reproduction test.

## Tool checklist
- Sense: the app's logs or error tracker for this bug, a DB read-only connection if data is involved, the test runner, a browser tool for UI bugs.
- Act: the repo, a local stack if the bug needs one.
- Notify: chat by default.

## Roles
implement → review → verify. Ship only if After done asks for a PR.
- Reviewer: also asks "does the fix address the cause, or only the test's input?"

## Default gates
Commit on the goal branch: auto. Push the goal branch: approve (auto once the user allows it in PROJECT.md). Open PR: approve. Touch other branches, prod or shared data: never.

## Fast path
Decide alone: the branch name, the test location, limits (no progress after 3 cycles). Ask only: tools the user must grant, and one final approval of the summary. If the bug can't be reproduced in 2 real attempts, stop and ask for more detail instead of guessing.

## After done (default)
Write in the last cycle record which lint rule, type or test would catch this class of bug, as a proposal. Open a PR only if the user said so.

## Known traps
- none yet
