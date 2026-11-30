---
name: typescript
description: TypeScript best practices. Use when reading, writing or reviewing any .ts or .tsx file, or auditing a TypeScript codebase.
paths: ["**/*.ts", "**/*.tsx"]
---

# TypeScript best practices

Apply **writing-code** too. The project's own choices come first: its validator, its error model, its rules on assertions.

## Type system discipline

Make the compiler reject impossible states, mismatched primitives and unhandled variants.

- **Brand semantic primitives.** If two arguments share a primitive type but mean different things, give each its own type. Validate once at creation.
- **External data is untyped until parsed.** JSON, RPC payloads, CLI args, config, environment variables and database rows go through a parse function at the boundary that returns the typed model.
- **Derive types from authoritative schemas.** When a schema owns a shape, derive the type from it instead of hand-rolling a parallel one.

## Rules

| Rule | Summary |
|------|---------|
| Discriminated unions | Model variants with a `kind` literal discriminant so impossible states can't be represented. No optional-field bags. |
| Branded types | Brand primitives with `& { readonly __brand: "X" }` so they can't be mixed up. Validate once at the boundary. A brand comes from a verifying type guard (`input is AgentId`), never from `as`. |
| Constructive modeling | Build the shape so the illegal value can't be constructed. `[T, ...T[]]` for non-empty, `[T, T][]` for even length, `start` plus `duration` for a range. |
| Simplest total type | Keep `T[]` while every operation on it stays total. Strengthen to `NonEmpty<T>` only where the loose type forces `!`, a cast, or a "should never happen" throw. |
| `unknown` over `any` | External data is `unknown`. |
| Schemas before guards | Before hand-writing a type guard, use the repository's schema library and infer the type from the schema, such as `z.infer`. |
| No `as` casts | Every `as` is a runtime crash waiting. Cast only after validation. |
| Narrowing hierarchy | Discriminant switch > `in` operator > `typeof`/`instanceof` > user-defined type guard > `as`. |
| Type guards | Must verify the claim. A lying guard is worse than `as`. Name them `isX` or `hasX`. |
| Exhaustiveness | Inline `const _exhaustive: never = value;` in default arms so adding a variant breaks the build. |
| `satisfies` over `as` | Validates the value without widening literal types. |
| Boundary validation | Parse where data crosses in, into a named domain type. Trust types inside. |
| Schema-derived types | Reach for `Pick`/`Omit`/`Parameters`/`ReturnType`/`Awaited`/`typeof` before declaring a new interface. |
| Object args | Pass objects, not positional args, so order is self-documenting. Skip on hot paths. |
| Error classes | Throw classes with a `name`, keep the `cause`, narrow caught values with `instanceof`. Never throw strings. |
| Generics | A type parameter links input to output. Start concrete. |
| Absence | `null` or `undefined` only for a real state. Don't make a field optional to avoid deciding. |
| TSDoc | Document exports whose requirements the types don't show: assumptions, side effects, failures. |

Examples: [references/patterns.md](references/patterns.md). Repository-wide audit or cleanup: [references/audit.md](references/audit.md).

## Before you finish

- The type check passes with no new suppressions.
- Every external value goes through a schema before the code relies on its shape.
- No new `as`, `!` or `any` without a check right before it.
- Every switch over a union ends in a `never` check.

Adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, MIT. See [LICENSE-pstack.txt](LICENSE-pstack.txt).
