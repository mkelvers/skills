---
name: writing-code
description: Use whenever writing, editing or reviewing code in any language, and before committing code or writing a commit message.
---

# Writing code

Write code a new reader understands on the first pass, in the shape the project already has.

The project owns its architecture, frameworks, linters and naming conventions. The user owns how code reads. Where the project wrote a rule down, follow it. A habit in nearby code is not a rule. Leave code you aren't changing alone.

Also apply **architecture** when a change adds a module, API, class or data model, **typescript** in `.ts` and `.tsx`, and **testing** for tests.

## Rules

| Rule | Summary |
|------|---------|
| One property per line | Objects and types put each property on its own line, with a trailing comma. |
| Blank lines between steps | Separate declarations, guards, work and result. |
| Return early | Handle the exceptional case first. The main path stays at the left margin. |
| `if` for work | A ternary only picks between two plain values. |
| Name compound conditions | A condition with more than two parts becomes a named `const`. |
| Names read at the call site | Short, true, and clear where they're used. Don't repeat what the folder or owner says. Don't abbreviate by dropping letters. |
| Inline single-use helpers | A helper used once lives inside its caller. |
| No wrappers | Don't write a function that only forwards its arguments. |
| Constants where used | Module level only for what must be built once: regexes, schemas, formatters, caches. |
| Never drop an error | Handle it or let it travel. No empty `catch`. |
| No fake data | No `?? "Unknown"` or placeholder values covering a gap. |
| Comments say why | Document what the signature can't show. Don't narrate the code. |
| Semantic markup | Use the element that means the thing. Style on the element or in the component's variants. |

Details and examples: [formatting.md](references/formatting.md), [naming.md](references/naming.md), [helpers.md](references/helpers.md), [errors.md](references/errors.md), [markup.md](references/markup.md).

## Lint and type errors

Run the project's formatter, linter and type checker through its own scripts. Fix what they report in the code. Don't change the lint config, rename a public API or export an internal to get a clean run.

A suppression is a last resort, for a rule that misfires on correct code. One rule, one line, a reason in the comment, and tell the user.

| Excuse | What is true |
|--------|--------------|
| "The rule is too strict here." | The fix is usually a small restructure. If the rule is wrong, tell the user. |
| "TypeScript just can't see it." | Then show it. Narrow, parse or annotate. |
| "It's only one line." | Each exception teaches the next change that exceptions are fine. |
| "I'll fix it later." | Fix it now, or tell the user it's left. |

## Before commit

Read the diff against the base branch and remove AI slop:

- Comments that narrate the code or don't match the file's style.
- Defensive checks and `try`/`catch` on code paths that are already trusted.
- `any` or `as` added only to get past a type error.
- Nesting that an early return would flatten.
- Anything inconsistent with the surrounding file.

Keep behaviour unchanged unless you're fixing a clear bug.

## Commits

Use the repository's format. The user's repositories use Conventional Commits: `type(scope): summary`, with `feat`, `fix`, `refactor`, `docs`, `chore` or `style`.

| Rule | Summary |
|------|---------|
| Say what changed | Imperative and lowercase, under about 70 characters. |
| Body only for why | Add one when the reason isn't obvious from the summary. |
| One change per commit | Split unrelated changes. |

## The user's own projects

Use their toolchain: oxfmt and oxlint with the Ultracite preset, plus the [code-style oxlint plugin](oxlint/code-style/README.md), which enforces much of this skill. Never add these to a project the user doesn't own.

## Before you finish

- Formatter, linter and type checker pass through the project's scripts.
- New code follows the rules above, even where nearby code doesn't.
- Every error is handled or passed on.
- Any suppression is one rule on one line with a reason.
