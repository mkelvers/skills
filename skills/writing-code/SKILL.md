---
name: writing-code
description: Applies the user's rules for how code reads (layout, control flow, names, helpers, errors, comments, markup, lint); use whenever writing, editing or reviewing code in any language or project.
---

# Writing code

Write code that a reader understands on the first pass, in the shape the project already has.

The project owns its architecture, frameworks, linters and naming conventions. The user owns how code reads. Follow the first and bring the second. The user's rules give way only to something the project wrote down: a formatter or linter that enforces a different layout, or instructions that say otherwise. A habit in nearby code is not a rule. Write new code the user's way, and leave code you aren't changing alone.

Ask of every change: would someone new to this codebase understand this faster than the alternative?

Other skills cover the rest:

- Where code lives, classes or functions, who owns state, new modules or APIs: the architecture skill.
- Anything in `.ts` or `.tsx`: the typescript skill as well.
- Writing or changing tests: the testing skill.

## The rules

**Layout.** Put each property of an object on its own line with a trailing comma. Separate declarations, guards, work and result with blank lines. Readers scan down a column and pause at blank lines, so packed code makes them read everything to find anything. See [formatting.md](references/formatting.md).

**Control flow.** Return early on the exceptional case so the main path stays at the left margin. Use `if`/`else` for anything that does work, and a ternary only to pick between two plain values. Give a condition with more than two parts a name. See [formatting.md](references/formatting.md).

**Names.** A name is clear at the call site, as short as that allows, and true. Leave out what the folder, file or owner already says, and don't abbreviate by dropping letters. See [naming.md](references/naming.md).

**Helpers.** Inline a helper used once. Don't write a function that only forwards its arguments. Keep a constant where it's used unless it must be built once. See [helpers.md](references/helpers.md).

**Errors.** Never drop an error and never invent data to cover a gap. Both let the program carry on in a wrong state and hide the cause. See [errors.md](references/errors.md).

**Comments.** Document what a caller can't see from the signature: assumptions, side effects, failure modes, units. Inside code, a comment explains why a non-obvious decision exists. Don't narrate what the code says; those comments go stale and teach readers to skip comments.

**Markup.** Use the element that means the thing, and keep styling on the element or in the component's variants. See [markup.md](references/markup.md).

## Lint and type errors

Run the project's formatter, linter and type checker through its own scripts, and fix what they report in the code.

A suppression comment (`eslint-disable-next-line`, `@ts-expect-error`, `// biome-ignore`) is a last resort, for a rule that misfires on correct code. Disable one rule on one line, give the reason in the comment, and tell the user when you report the work. Never use one to hide a type error or a real bug.

| Excuse | What is true |
| --- | --- |
| "The rule is too strict here." | The fix is usually a small restructure. If the rule really is wrong, tell the user. |
| "TypeScript just can't see it." | Then show it: narrow, parse or annotate. |
| "It's only one line." | Each exception teaches the next change that exceptions are fine. |
| "I'll fix it later." | Later doesn't come. Fix it now or tell the user it's left. |

Don't change the lint config, rename a public API or export an internal just to get a clean run.

## The user's own projects

In projects the user owns, use their toolchain: oxfmt and oxlint with the Ultracite preset for JavaScript and TypeScript, plus the [code-style oxlint plugin](oxlint/code-style/README.md), which enforces much of this skill. Never add these to a project the user doesn't own.

## Before you finish

- The formatter, linter and type checker pass through the project's scripts.
- New code follows the layout, control-flow and naming rules, even where nearby code doesn't.
- No helper exists only to be called once.
- Every error is handled or passed on, with no placeholder data.
- Any suppression is one rule on one line, with a reason the user would accept.

For visual design, use the design skill. For a bug whose cause isn't obvious, use the diagnosing-bugs skill.
