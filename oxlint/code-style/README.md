# code-style oxlint plugin

Lint rules for my own JavaScript and TypeScript projects. They are separate from the `code` skill on purpose: a rule applies only in a project that turns it on, and never shapes code elsewhere.

## Setup

1. Copy this folder into the project, for example to `vendor/oxlint/code-style/`.
2. Install `@oxlint/plugins` at the same version as `oxlint`.
3. In the oxlint config, add the folder's `index.ts` to `jsPlugins`, and list the rules in the top-level `rules` at `"error"`. Rules inside an `overrides` entry only apply to the files that entry matches.
4. Optionally, make the lint script run a first pass with every rule off and `reportUnusedDisableDirectives: "error"`. Every disable comment then fails, for projects that allow no suppressions at all.

This folder holds the original. Change a rule here, then copy the folder into each project.

## Rules

| Rule | Reports |
| --- | --- |
| `expand-objects` | Two members of an object or type on one line. Autofixes; run the formatter after. |
| `named-conditions` | An `if`/`while` condition with more than two `&&`/`\|\|` operands. |
| `name-words` | Abbreviations, filler last words, `handle…` names. |
| `name-context` | A value or function that repeats its folder or file name. |
| `name-length` | Names of more than three words. |
| `no-wrappers` | Functions that only forward their arguments to another call. |
| `no-module-let` | Module-level `let` or `var`. |
| `no-loose-functions` | Non-exported top-level functions. Strict: pushes every helper inline or into a class. |
| `no-single-use-constants` | Module-level constants read once. Strict. |
| `no-swallowed-errors` | `catch` blocks and `.catch()` callbacks that drop the error. |
| `no-literal-fallback` | `?? "Unknown"` and similar placeholder text. |
| `no-suppressions` | Every lint, format and type-check suppression comment. Strict: for projects that allow none. |

Svelte component scripts are exempt from the rules that would misread per-instance state.
