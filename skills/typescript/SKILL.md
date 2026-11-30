---
name: typescript
description: Applies the user's TypeScript rules (parse external data at the boundary, no unchecked casts, unions for states, typed errors); use when writing, editing or reviewing .ts or .tsx files, or auditing a TypeScript codebase.
---

# TypeScript

Let the compiler prove the code is right, instead of telling it to trust you.

This adds to the writing-code skill, which still applies. The project's own choices come first: its validator, its error model, its rules on assertions.

## Rules

**External data is `unknown` until a schema checks it.** Types don't exist at runtime, so they can't check a request body, an API response, an environment variable or decoded JSON. Parse it once where it enters, and derive the type from the schema with the project's validator (`z.infer` for Zod). Don't declare an interface beside a schema for the same shape; nothing keeps the two in step.

**Show the compiler the evidence.** Narrow with a discriminant, `in`, `typeof` or a type guard that really checks. `as`, `!` and `as unknown as` tell the compiler to stop checking, and the bug moves to runtime. A type guard that lies is worse than `as`, because its name says it's safe.

**Model states as unions.** A value that can be loading, failed or done is a discriminated union, not an object of optional fields. End a `switch` over it with a `never` check, so adding a state breaks the build where it isn't handled.

```ts
// ❌ The cast hides that the response might not be an order.
const order = (await response.json()) as Order;

// ✅ The schema checks it, and the type follows the schema.
const order = OrderSchema.parse(await response.json());
```

**Prefer `satisfies` to `as`** when you want a literal checked against a type without widening it.

**Derive types instead of copying them.** Reach for `Pick`, `Omit`, `ReturnType`, `Parameters` and `typeof` before declaring a parallel interface.

**Throw `Error` objects with a `cause`.** Never throw strings, and narrow a caught value before reading it.

Details, examples and the review checklist are in [typescript.md](references/typescript.md). For a repository-wide audit or cleanup, read [audit.md](references/audit.md).

## Before you finish

- `tsc` (or the project's type-check script) passes with no new suppressions.
- Every external value goes through a schema before the code relies on its shape.
- No new `as`, `!` or `any`, unless it comes right after a check and says why.
- Every switch over a union ends in a `never` check.
