---
name: explain
description: "(goalpost, explicit only: use only when the user types /goalpost:explain.) Explains the last message, or the thing named, in plain words to someone with zero context: no jargon, short, like one person talking to another."
---

# goalpost: explain

Explain: **$ARGUMENTS** (if empty: your last message).

The reader has no idea what this is about. They didn't follow the run, don't know the codebase and don't know the terms.

- Start with one line: what this is about and why it matters to them.
- Then what happened or what it means, in at most 5 short sentences. One idea per sentence.
- No jargon. If a term can't be avoided, say what it means in the same sentence ("the verifier, the separate check that decides if the work is done").
- Name things by what they do, not by file or function names, unless the reader must open one.
- If it is about a goal, use STATE.md and GOAL.md for the facts; don't guess.
- If anything needs them, end with the one thing to do, in one line. Otherwise end when the explanation ends.

Don't add new information, opinions or next steps beyond what the original said.
