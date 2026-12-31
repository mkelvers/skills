---
name: code
description: Write, debug, review, test and commit code in any language. Use for small edits too, especially when parsing data or handling failures.
---

# Code

Read the callers, nearby tests and project rules first. Follow local architecture, tools and style. Keep unrelated code untouched; when you remove a feature, remove all of it — code, types, data, assets and tests. Flag rules that compromise correctness.

## Protect the boundaries

- Validate unfamiliar input where it enters. Reuse an existing parser or verified contract, or the project's schema validator — not hand-written `typeof` or regex checks. Don't invent missing required data.
- Model valid states explicitly. Make new cases fail a check until handled. Narrow unknown values instead of overriding the type checker. Explain unavoidable exceptions.
- Recover from errors you understand. Otherwise propagate them, preserving the original cause when adding context. A failed operation must never look successful. Await async work or give it an explicit failure path.

For TypeScript, consult [type patterns](references/typescript.md) for the relevant boundary or state. For async failures and error types, use [errors](references/errors.md).

## Choose the structure

Keep related errors and the code that changes together in one file unless the project requires a split. Choose a class, function or plain data by the state and behaviour involved. Share logic when callers must follow the same rule. Similar-looking code can change independently.

Make the code itself easy to read first. A comment is never a substitute for a clearer name or simpler code. Write one only where it helps the reader with something the code can't show, such as the reason for a surprising choice. Don't add comments out of habit or because nearby code has them.

For unresolved choices, see [structure](references/structure.md), [helpers](references/helpers.md), [names](references/naming.md), [control flow](references/formatting.md) or [markup](references/markup.md). Treat examples as options. Project conventions win.

## Prove the change

For a bug, reproduce it through the public interface. Watch the regression test fail for the right reason, then pass. For new behaviour, test one observable outcome at a time, including failures. For refactors, verify existing behaviour stays intact.

Exercise the affected path, run project checks and inspect the diff. Fix what a linter or type checker reports; never silence it with an ignore comment or a disabled rule, unless the rule itself is wrong — then say so. Distinguish what passed from what remains unverified. When asked to commit, separate independent changes and follow local history.
