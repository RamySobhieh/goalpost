<p align="center"><img src="assets/goalpost-icon.svg" width="96" alt="goalpost icon"></p>

# goalpost

Goals as closed loops, packaged as a Claude Code plugin (the rebuild of goal-system).

Something needs doing → a **goal** defines it → **runs** work until the goal is met.

| Part | Where |
|---|---|
| Design a goal (one-off or recurring; from a playbook when one fits; grill the scope of new features, then architect them with you or alone) | `skills/design/` |
| Run a goal (conductor + role agents) | `skills/run/` |
| Status of a goal: done, left, needs you (asks like "how's the run?" trigger it) | `skills/status/` |
| Explain the last message in plain words, zero context assumed | `skills/explain/` |
| Roles: implementer, reviewer (read-only), verifier (fresh), shipper (never merges) | `agents/` |
| Templates for kinds of work | `skills/design/references/playbooks/` (`code-bugfix` first) |
| Test repo with one planted bug | `fixtures/csv-export/` |

## What changed from v1

- Goal kinds: **one-off** and **recurring** (designed once, run per call with inputs, improves itself via `LEARNINGS.md`; contract changes go to `proposals/`).
- **Playbooks** give a fast design path; a bug fix needs one approval.
- **Tool discovery** before any question: have it / can set it up / need you.
- **Project context** per repo (`.goals/PROJECT.md`): role bindings to the repo's own skills, local checks, team rules. Nothing is tied to one company's skills.
- **Review before verify**, checks first; **issues become checks**.
- Fixes from the audit of real v1 runs: `auto` gates tested under the run's permission mode, verifier run twice with no skips and pinned by `MANIFEST.sha256`, Done reachable by the agent alone, strict STATE.md, PR shepherding moved to a separate recurring ship goal.
- Triggers deferred: anything that runs `goalpost:run` on a folder is a trigger.

## Install

- **claude.ai:** Customize → Plugins → Add → Add marketplace → `RamySobhieh/goalpost`
- **Claude Code CLI:**
  ```
  claude plugin marketplace add RamySobhieh/goalpost
  claude plugin install goalpost@goalpost
  ```
- **Try without installing:** `claude --plugin-dir <path to this repo>`

## Use

```
cd <repo> && claude "/goalpost:design <what you want>"
cd <repo> && claude "/goalpost:run <goal folder> [inputs]"
/goalpost:status [goal]     # or just ask "how's the run?"
/goalpost:explain [thing]  # plain words, no jargon
```

## Logo

| File | What |
|---|---|
| `assets/goalpost-icon.svg` / `.png` | App icon: black tile, white `\|•\|` (posts and ball). Plugin logo. |
| `assets/goalpost-icon-inverse.svg` / `.png` | Inverse: white tile, black mark, 8px border. |
| `assets/goalpost-prompt.svg` / `.png` | `> goalpost` prompt lockup, IBM Plex Mono Bold. |
| `assets/goalpost-animation.html` | 6 s logo loop: the dot becomes the `>` prompt, `goalpost` types, back to the icon. Open in a browser. |

Style: IBM Plex Mono 400/700, ink `#111111` on white, square corners, thick borders, green `#00804a` only for PASS.
