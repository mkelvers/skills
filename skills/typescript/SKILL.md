---
name: typescript
description: Use when reading, writing or reviewing .ts or .tsx files, or when the user asks to audit or clean up a TypeScript codebase.
---

# TypeScript

Make the compiler reject impossible states, mismatched primitives and unhandled variants.

Apply **writing-code** as well. The project's own validator, error model and rules on assertions come first.

## Principles

- **Brand semantic primitives.** When two values share a primitive type but mean different things, give each its own type. Validate once, where the value is created.
- **External data is untyped until parsed.** JSON, API responses, CLI args, config, environment variables and database rows go through a parse function at the boundary that returns a typed model.
- **Derive types from the schema that owns the shape.** Never hand-write a second type for the same shape.

## Rules

| Rule | Summary |
|------|---------|
| Discriminated unions | Model states as a union with a `kind` literal, not an object of optional fields. |
| Branded types | `string & { readonly __brand: "UserId" }`. The brand comes from a type guard that checks, never from `as`. |
| Constructive types | Shape the type so the bad value can't be built: `[T, ...T[]]` for non-empty, `start` plus `durationMs` for a range. |
| Simplest total type | Keep `T[]` while every use works on an empty array. Strengthen only where the loose type forces `!` or a cast. |
| `unknown`, not `any` | Data from outside is `unknown` until parsed. |
| Schemas before guards | Use the project's schema library and `z.infer` before writing a type guard by hand. |
| No `as` | Cast only after validation. Every other `as` is a crash the compiler can't see. |
| Narrowing order | Discriminant, then `in`, then `typeof` or `instanceof`, then a type guard, then `as`. |
| Honest type guards | A guard checks everything it claims. Name it `isX` or `hasX`. |
| Exhaustive switches | End the `default` arm with `const _exhaustive: never = value;` so a new variant breaks the build. |
| `satisfies`, not `as` | Checks a value against a type without widening its literals. |
| Derived types | `Pick`, `Omit`, `ReturnType`, `Parameters`, `Awaited` and `typeof` before a new interface. |
| Object arguments | Pass one object instead of several positional arguments, except on hot paths. |
| Error classes | Throw classes with a `name` and a `cause`. Narrow caught values with `instanceof`. Never throw strings. |
| Generics | A type parameter links input to output. Start concrete. |
| Absence | `null` or `undefined` only when absence is a real state. |
| TSDoc | On exports whose requirements the types don't show: assumptions, side effects, failures. |

Examples for every rule: [patterns.md](references/patterns.md). For a repository-wide audit or cleanup: [audit.md](references/audit.md).

## Before you finish

- The type check passes with no new suppressions.
- Every external value goes through a schema before the code relies on its shape.
- No new `as`, `!` or `any` without a check right before it.
- Every switch over a union ends in a `never` check.
