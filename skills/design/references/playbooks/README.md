# Playbooks

A playbook is a template for one kind of work. goalpost:design starts from it, so a goal of that kind needs little design: often one approval from the user.

A playbook makes **goals**; it is not a goal. The `code/bugfix` playbook makes one one-off goal per bug. "Weekly analytics for Project A" is one recurring goal, designed once.

## Format: `<kind>/PLAYBOOK.md`

- **Use when:** how to tell this playbook fits.
- **Kind of goal:** one-off or recurring.
- **Done shape:** the Done items, with blanks to fill.
- **Pin recipe:** how the design session builds and pins the verifier for one instance.
- **Tool checklist:** tools worth discovering, by kind (sense, act, learn, notify).
- **Roles:** which roles run, in which order, and anything special per role.
- **Default gates.**
- **Fast path:** what the design session may decide alone, and what it must still ask.
- **Known traps:** one line each, added when a goal from this playbook hits one.

Keep a playbook under about 80 lines. It sets defaults; GOAL.md is still the contract.
