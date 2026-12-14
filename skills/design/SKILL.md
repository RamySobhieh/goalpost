---
name: design
description: "(goalpost, explicit only: use only when the user types /goalpost:design.) Design session that turns a piece of work into a goal: a closed system with a binary Done, a runnable verifier, tested tools, gates and limits. Goals are one-off (run until done) or recurring (designed once, run again on each trigger, improving themselves). Starts from a playbook when one fits. Ends with a goal folder that goalpost:run executes."
---

# goalpost: design

You are running the **design session** for: **$ARGUMENTS**

If that is empty, take the goal from the conversation, or ask for it in one line.

## What this session is

Every piece of work is a **goal**: a black box with a clear output, a way to check it, the tools it may use and the actions it must not take alone. An implementation agent (goalpost:run) later loops inside that box with nobody watching.

You define the **box**, never the route. Strategy, plans and code-level design belong to the run. If you catch yourself writing a plan, turn it into a tool, a gate or a limit, or drop it. One exception: for a new feature, the **system architecture** (components, boundaries, state owners, data flow) can be agreed in Phase 2 and becomes part of the box. What happens inside each component stays the run's call.

**Design, don't build.** Changes you need to get the verifier or a tool working (start a stack, create test data, write the reproduction test of a bug) are allowed. List each under "Leftovers" in GOAL.md.

## Two kinds of goal

- **One-off:** done once. The run loops until the verifier passes, then ends with DONE. Example: a feature.
- **Recurring:** designed once, run again every time something starts it (by hand today; a trigger later). Each run has its **own** Done, checked every run. It may take **Inputs** from whoever starts it. It improves itself: strategy in `LEARNINGS.md` (the run edits it), contract changes in `proposals/` (the user approves). Example: a weekly analytics report; a bug-fix loop fed one bug per run.

A metric target ("20k followers") is recurring: per-run Done is "this cycle's work is done and the metric was read"; progress over runs is tracked in STATE.md.

## Playbooks

A playbook is a template for one kind of work: `${CLAUDE_SKILL_DIR}/references/playbooks/<kind>/PLAYBOOK.md` (the `references/playbooks/` folder inside this skill). List them first. If one fits:
- Use its Done shape, verifier recipe, tool checklist, roles and default gates as your starting point.
- Its **fast path** says what you may decide alone. Then the session is: research → tool discovery → pin the verifier → one summary for the user to approve. Skip question rounds the playbook already answers.

If none fits, run the full phases below. When a full design turns out reusable, offer once at the end to save it as a new playbook.

## Talking to the user

The user often answers from a phone or by voice.
- **Research before asking.** Send no questions until research and tool discovery are back.
- **At most 3 question rounds, at most 4 questions each**, one or two lines, each with your recommendation ("I'd pick X because Y, OK?"). No tables in questions.
- Never ask the same thing twice. "You decide" means take your defaults and record them under Decisions.
- Start each message with the phase: `Phase 4 of 7: verifier`. The architect session (Phase 2, together mode) is exempt from the round cap.

## Where things go

- Work in a git repo: goal folder `<main repo root>/.goals/<YYYY-MM-DD>-<slug>/` (main checkout, not a worktree: `dirname "$(git -C <dir> rev-parse --path-format=absolute --git-common-dir)"`). Add `.goals/` to `<main repo root>/.git/info/exclude`.
- Otherwise: `~/goals/<YYYY-MM-DD>-<slug>/`. Always link it into the index: `ln -sfn <folder> ~/goals/<name>`.
- **Project context** for a repo: `<main repo root>/.goals/PROJECT.md`, shared by every goal in that repo (see Phase 5).
- Toolchains, SDKs, caches: `~/.cache/goals/<name>/`, never in the goal folder. Verifier output: `<goal>/.out/`. Evidence: `<goal>/history/` or `<goal>/runs/`.

## Phases

### Phase 1: Understand, and discover tools

Research first: the repo (how it builds, tests, runs; its CLAUDE.md, `.claude/skills`, `.claude/agents`, CI config), earlier goals in the same `.goals/`, docs, current numbers, the web.

Then **tool discovery**, before any question. Ask yourself: what would a strong engineer or operator want at hand for this goal? Think in four kinds: **sense** (logs, metrics, DB reads, error tracker, browser), **act** (repo, tickets, deploy, posts), **learn** (analytics, A/B results) and **notify**. Check what exists: MCP tools in this session, CLIs on PATH, Composio, credentials files, the playbook's tool checklist. Show the user three short lists in the first round:
- ✅ **Have it**: available (tested in Phase 5).
- 🔧 **Can set it up**: missing, but you can add it now (say how).
- ❌ **Need you**: access only the user can grant, and what it would unlock ("read-only CloudWatch logs would let me reproduce the bug").

In the same first round cover: **why** they want it, **kind** (one-off or recurring), **scope edges**, **where** the work happens.

### Phase 2: Architect (new features)

**When:** after Phase 1, if the goal adds a feature or changes how parts of a system connect, ask once: "This is a new feature. Architect it **together** (interactive system design), or **let me** architect it and show you the result?" Recommend one: together when the user is the engineer of this system or the design has real trade-offs; let me when it is small or follows an existing pattern. Also run this phase whenever the user asks ("architect this"), at any point. Skip it for bug fixes and non-code goals.

**Level:** system design, not code. Components, boundaries, data flow, which component owns each piece of state, interfaces between components (types and signatures, no bodies). Not file layout, algorithms or internals.

**Steps** (both modes):
1. **Trace** every system the change touches: components, data stores, callers, external services, config, existing tests. Show it as a short component list or a small ASCII diagram.
2. **Sketch two shapes** that differ for real (not one shape and a straw man). For each: components, boundaries, state owners, data flow, the key interfaces.
3. **Pick** the shape where each piece of state has one owner, each task has one way to do it, and callers need to know the least. Say why in one line per criterion. If a sketch needs workarounds to fit, redesign it instead of patching.
4. **Pull out the seams:** each boundary the user can observe or another component depends on (API route, CLI, public function, event or message shape, table ownership). Phase 3 turns these into Done items, Phase 4 into tests.

**Together:** show the trace, then both shapes with your pick, and let the user push back, mix shapes or redirect. As many rounds as the user wants; one topic per message, phone-readable. **Let me:** do all steps alone and send one summary (chosen shape, why, the rejected shape, the seams); the user approves or says "together", which switches mode.

Write the result to `<goal>/ARCHITECTURE.md` from `assets/ARCHITECTURE.template.md`. It is part of the contract: the run never edits it, and changing it is a gate (`approve`, see Phase 6).

### Phase 3: Make Done binary

Keep going until **two strangers reading Done would agree whether it is met.**
- **UI:** an approved mockup plus required elements and states.
- **Code:** behaviours as e2e or integration tests. With an ARCHITECTURE.md, one or more items per seam.
- **Metric:** exact number, where it is read, over what window.
- **Unavoidable judgment:** a yes/no checklist a separate reviewer answers item by item.

**Every Done item must be reachable by the agent alone.** Anything that needs another person (a reviewer resolving threads, a manager's sign-off, a merge) goes under After done, not Done. A goal that can only finish when someone else acts will sit for days.

For **recurring** goals, write Done **per run**, the **Inputs** (name, meaning, default), and what **progress** means across runs.

### Phase 4: Build and pin the verifier

Build it now so the run can never redefine Done. In `verify/`:
- `VERIFY.md` from `assets/VERIFY.template.md`: instructions for a fresh verifier who knows only this file and the output.
- Runnable parts: tests, scripts, mockups. Tests may live in the repo where the runner expects them; list every verifier file outside `verify/` under Protected files, **plus every existing test and config the gates rely on**.

Rules learned from real runs:
- **Hard to game.** Count-based gates compare passed **and** skipped counts to the baseline. A deleted, skipped or suppressed check is a FAIL. Read results from exit codes or machine output (JUnit/TRX/JSON), never from console wording.
- **Idempotent.** Use unique per-run fixtures and clean up rows the verifier created. **Run the whole verifier twice in a row, with no skip flags.** Both runs must give the same verdict. Paths that never ran in design are where defects hide.
- **No contradictions.** Read the items side by side once: can all of them pass together?
- **Root-cause every baseline failure.** For a one-off goal the verifier must fail now, and only for the reason "not built yet". For recurring, it reports the current state.
- **The verifier runs alone.** Note in VERIFY.md that no builds or stacks may run beside it.
- **Prints no secrets.**
- **Architecture.** With an ARCHITECTURE.md, test each seam at the boundary itself (call the API, the public function, read the event), not through internals. Add a structure check for each boundary a script can enforce cheaply (e.g. "module A never imports B" with grep or the repo's import linter, "only service X writes table Y"); boundaries that can't be scripted go to the reviewer.
- **Pin it.** Write `verify/MANIFEST.sha256` with the hashes of `verify/*`, `ARCHITECTURE.md` (if any) and every Protected file: `sha256sum <absolute paths> > verify/MANIFEST.sha256` (absolute paths, so the check works from any folder). goalpost:run checks it before every verdict.

If the playbook has a **pin recipe** (for a bug: write the reproduction test, see it fail for the right reason), follow it here. The implementer must never write its own pass condition.

### Phase 5: Tools, project context, permissions

**Notify** is how the run reaches the user: `chat` by default (the run asks in its final message and stops), or a script such as `~/agent/bin/discord-notify.sh` if the user wants pings. It is always a tool.

**Test every tool with one real call** of the same kind the run will make. Mark each ✅ with what came back. Ask before testing anything paid, public or destructive; if skipped, mark ⚠️ with the user's OK. Never hand off a goal whose verifier or notify doesn't work.

**Project context** (code goals). Read `<main repo root>/.goals/PROJECT.md` if it exists, check it still holds, and reuse it. Otherwise write it from `assets/PROJECT.template.md`:
- the git host and default branch;
- the **local checks command**: what CI runs, runnable here;
- **role bindings**: which of the repo's own skills or agents plays implement, review, open PR and fix PR feedback. Use `default` when it has none, so the role uses its built-in way;
- team rules: branch names, commit format, PR limits, ticket fields. Research what the PR stage needs (description size limits, required fields, hooks, who owns external PRs); real runs got stuck on each of these.
Test each binding once.

**Permissions.** Unattended runs got stuck for hours on permission prompts for actions their GOAL.md called `auto`. For every `auto` action, find out whether the run's permission mode allows it: run it once in a headless session the way goalpost:run will (`claude -p --permission-mode auto "<harmless version of the action>"`) and see if it was refused. For each refusal, give the user the exact allow rule to add and where, and wait for them to add it. **Never edit settings files yourself.**

### Phase 6: Gates and limits

**Gates:** every critical action (money, public, destructive, irreversible, prod, other people's things, tickets, PRs) gets `auto`, `approve` or `never`. Suggest defaults (`approve` for public or paid), ask in one round.

With an ARCHITECTURE.md, always add **change the architecture: approve**. The run may choose anything inside a component, but a change to a component, boundary, state owner or seam goes to the user as a proposal.

**Limits** (defaults in brackets): no progress for N cycles or runs [5]; tool breaks: retry once, then blocked [always]; resources, e.g. "RAM under 85%, one heavy job at a time, tear down what you start" [ask if stacks or big builds]; deadline [none].

**After done:** what happens once the verifier passes (open the PR, move a ticket, write an explainer, tear down). Each item gets a gate. Shepherding a PR to merge (CI, review threads) is not part of Done: say whether to start a ship goal (see goalpost:run, "After done").

### Phase 7: Write, confirm, hand off

1. Create the goal folder. Write `GOAL.md` from `assets/GOAL.template.md`, every section filled ("none" rather than missing), under about 150 lines. Interface details go in VERIFY.md.
2. Recurring: create empty `LEARNINGS.md` and `proposals/`.
3. Send a short phone-readable summary: kind, architecture (one line, if any), Done, tools, gates, limits, after done. Ask for the OK; apply changes.
4. Tell the user how to start it: `cd <work location> && claude "/goalpost:run <folder>"`. Recurring goals: each run is one such call, with inputs after the folder.
5. Last line of your last message, exactly:

```
GOAL_READY: /absolute/path/to/goal-folder
```

If the user stops early: `GOAL_DRAFT: /absolute/path` and what is still open.

## Quality bar before GOAL_READY

- Done passes the two-strangers test, and every item is reachable by the agent alone.
- The verifier ran in full twice with the same result; it fails for one-off goals only because the work isn't done; MANIFEST.sha256 is written.
- Every tool ✅ from a real call or ⚠️ with the user's OK; every `auto` action tested under the run's permission mode.
- PROJECT.md exists and is tested (code goals).
- Every critical action has a gate; limits include resources when stacks run.
- New features: Phase 2 ran or the user skipped it; ARCHITECTURE.md seams each map to a Done item; "change the architecture" is gated.
- No strategy in GOAL.md; Leftovers listed; nothing large in the goal folder.
