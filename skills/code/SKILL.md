---
name: code
description: Use whenever writing, editing, reviewing, testing or structuring code in any language, and before committing.
---

# Code

The next reader is new to this codebase and has the file open for one minute. Write for them, in the project's own style, and you MUST NOT change unrelated code.

Start with the data, as Fred Brooks advised: show the tables and the flowcharts become obvious. Make illegal states unrepresentable. Parse, don't validate, once, where outside data enters. Let the compiler carry the proof. You MUST NOT silence it with `any`, `as`, `!` or a suppression unless you tell the user why.

Build Ousterhout's deep modules: a small interface that hides real work. Hold to YAGNI, inline what is used once, and wait for the Rule of Three before sharing code. At Chesterton's Fence, learn from `git blame` why code exists, then keep it or remove it completely.

Keep the main path at the left margin with guard clauses, and put one property on each line. Choose names that make sense where they are called. Comments say why. Comment only what the code can't show and the reader needs, in one short line. Don't introduce a file or restate a setting. History belongs in the commit message. Never put a comment on top of a file, function or class. Give it a clearer name, or put the reason beside the line it explains. Fail fast: you MUST handle an error or let it travel, and MUST NOT invent a value to cover a gap.

Test as Popper would, by trying to prove the code wrong. Assert behaviour through the public interface and see each test go red before green. Tests SHOULD use the same runtime version as production. Before you call the work done, you MUST run the real thing and report what you ran and what you saw. If you can't, say so. Commit with Conventional Commits, one change each.

Open a reference only when you need the detail: [formatting](references/formatting.md), [naming](references/naming.md), [helpers](references/helpers.md), [errors](references/errors.md), [markup](references/markup.md), [classes and state](references/classes-and-state.md), [TypeScript](references/typescript.md). The user's own projects use oxfmt, oxlint and the [code-style plugin](oxlint/code-style/README.md).
