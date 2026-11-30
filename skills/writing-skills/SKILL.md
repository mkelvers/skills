---
name: writing-skills
description: Write, edit or review an agent skill, and turn lessons from a session into skill edits. Use when the user wants to make, change or improve a skill, or says "reflect".
---

# Writing skills

A skill is a folder with a `SKILL.md` that an agent loads at the right moment and follows. Make each one short, specific to this user, and in the voice below.

## Voice

| Rule | Summary |
|------|---------|
| When in doubt, delete | Keep only prose that changes a decision. The agent already knows everything general. |
| Tell, don't justify | Tell the agent to do the thing. Give a reason only when the rule is confusing without one. |
| Rules in a table | `Rule` and `Summary` columns. Add an `Apply when` column for principles. |
| Examples in references | Short `// Don't.` and `// Do.` pairs. Long examples go in `references/patterns.md`. |
| Imperative | "Read the diff first", not "The agent should read the diff". |
| Delegate by name | Point at another skill in bold, such as **testing**. Don't restate it. |
| Structure beats prose | If a lint, type, script or test can enforce a rule, build that instead and drop the prose. |
| Two-space indents | In every code example. |

## Shape

- **Frontmatter.** `name` matches the folder: lowercase, hyphens, a plain noun or an action (`architecture`, `writing-code`). `description` says what it is, then "Use when..." or "Use for..." with the words a user would type. Keep it under 300 characters, with no `<` or `>`. Optional fields: [frontmatter.md](references/frontmatter.md).
- **Body.** A title, one line on the goal, then a rule table or numbered steps. End with "Before you finish" when the output is checkable. Under 100 lines.
- **`references/`** for detail needed only sometimes. Link each file from `SKILL.md`, one level deep.
- **`scripts/`** for work that must be identical every time. Python, standard library only. Run each one before finishing.
- **`agents/openai.yaml`** for Codex: `display_name` and a `short_description` of 25 to 64 characters, both quoted.
- **Slash-only skills** get `disable-model-invocation: true` in the frontmatter, and `policy.allow_implicit_invocation: false` in `openai.yaml`.
- **Copied work** keeps its license. Add the source's license file to the folder and a credit line at the end of `SKILL.md`.

Start from [SKILL.template.md](assets/SKILL.template.md).

## Steps

1. Get from the user, unless they already said: what the agent should do differently, when it should trigger, and one bad result they keep getting.
2. Check that no existing skill covers it. Prefer editing a skill to adding one.
3. Write it in the voice above.
4. Validate: `python3 scripts/validate.py path/to/skill` from this skill's folder.
5. Add a row to the table in `AGENTS.md` and in the README, then run `python3 link.py`.
6. Give the user two or three prompts that should trigger it and one that looks similar but shouldn't. If it doesn't trigger, fix the description first.

## Reflect

When the user says "reflect", or corrects the same mistake twice:

1. Read the whole transcript. Look for corrections, quirks the agent had to discover, context the user gave that the agent could have found, and skills that should have fired.
2. Keep a finding only if it will hold in six months, would change what an agent does, and belongs to one existing skill. Drop one-offs, versions and counts.
3. Read that skill and drop what it already says. A skill that should have fired gets its description fixed. A rule a check could enforce goes to a backlog.
4. Present Accepted (problem, edit, skill), Rejected (reason) and Backlog. Wait for approval before editing.

## Before you finish

- The folder name matches `name`, and the validator passes.
- Every line in the body changes what the agent does.
- `AGENTS.md` and the README list the skill.

Voice and reflect step adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, MIT. See [LICENSE-pstack.txt](LICENSE-pstack.txt).
