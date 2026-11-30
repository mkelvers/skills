---
name: architecture
description: Sketch data shapes, state ownership and module structure before code. Use when a change adds a module, API, class or data model, crosses a function boundary, or the user asks how to structure something.
---

# Architecture

Before writing code, trace every system the change touches. Name the data shape first. Then sketch two different shapes (types, signatures, module boundaries) and pick the one where each piece of state has one owner, each task has one way to do it, and callers need to know least. Show both sketches to the user with your pick. Skip the second sketch when only one shape is realistic, and say so.

Follow the project's existing structure. Never add a second style beside it. The principles below are for choices the project leaves open.

## Principles

| Principle | Apply when | Rule |
|-----------|------------|------|
| Foundational thinking | Before any logic | Define the core types, their states and how each is read and written. Choose structures that match the main access paths. |
| Model the domain | Stateful or branchy code | Use a union, state machine, map or typed model instead of scattered booleans and `if` chains. The sign you skipped this: one more `else if`, or a second boolean that must stay in sync with the first. |
| Boundary discipline | Validation, errors, framework adapters | Validate where data enters. Trust types inside. Business logic in plain code with no framework imports. Keep the framework layer thin. |
| Classes for concepts | Operations share state or a value | A class owns the concept. Small stateless work is a function. No piles of loose functions passing the same value, and no swarms of tiny classes. |
| One owner per state | Any mutable state | An instance, closure or framework store. Never a module-level `let`. Derive values instead of syncing them. |
| Minimize reader load | Code that's hard to trace | Inline one-caller wrappers, one-implementation interfaces and forwarding methods. A reader finds where a value comes from in under 30 seconds. |
| Subtract before you add | Additions, refactors, rewrites | Delete dead code and the old way first, then build. |
| Migrate callers, then delete | A new internal API | Move every caller and delete the old API in the same change. |
| Wait for the third case | Shared abstractions | Duplicate until three places need it. No options for callers that don't exist. |
| Redesign, don't patch | The same workaround appears twice | Ask what you'd build if the requirement had existed from the start. Change toward that. |
| Idempotent operations | Commands, jobs, migrations, deploy steps | Running twice, or after a crash at any point, ends in the same state. |

Details and examples for classes and state: [classes-and-state.md](references/classes-and-state.md).

## Example

```ts
// Don't. Two flags that must agree. Nothing stops loading and error both being set.
interface Upload {
  loading: boolean;
  error?: string;
  url?: string;
}

// Do. Each state holds only what exists in it.
type Upload =
  | { status: "loading" }
  | { status: "failed"; error: string }
  | { status: "done"; url: string };
```

## Before you finish

- Core types came before logic.
- Every piece of mutable state has one owner.
- External data is parsed once, at the boundary.
- No new wrapper, interface or option without a second real user.
- The user saw the shapes you considered, or you said there was only one.

Adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, MIT. See [LICENSE-pstack.txt](LICENSE-pstack.txt).
