# PROJECT: <repo name>

<!-- Project context, shared by every goal in this repo. Written and tested by goalpost:design; goalpost:run reads it.
     Update it when a design session finds it out of date. -->

- **Repo:** <absolute path of the main checkout>
- **Git host:** <github | azure-devops | gitlab | none>, remote `<name>`, default branch `<branch>`
- **Local checks:** `<command that runs what CI runs, e.g. "make lint && make test">` (tested YYYY-MM-DD: <result>)
- **Tested:** YYYY-MM-DD

## Role bindings
| Role | Uses | Tested |
|---|---|---|
| implement | <project skill or agent, or "default"> | ✅ |
| review | <e.g. the repo's review skill + its regression agent, or "default"> | ✅ |
| open PR | <project PR skill, or "default" (gh / az repos / glab)> | ✅ |
| fix PR feedback | <project skill, or "default"> | ✅ |

## Team rules
<Branch names, commit format, hooks (e.g. 72-char subject), PR description limits, required ticket fields, push refspec rules, who owns which PRs.>

## Known traps
<Things that cost earlier runs time, one line each, with date. e.g. "Jenkins console returns 403: read CI results from the PR checks instead.">
