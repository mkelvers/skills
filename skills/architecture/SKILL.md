---
name: architecture
description: Designs the shape of code before writing it (data types, where state lives, modules, classes versus functions, APIs and boundaries); use when a change adds a module, API, class or data model, crosses a function boundary, or the user asks how to structure something.
---

# Architecture

Settle the shape of a change before writing its logic, so each piece of state has one owner and callers need to know as little as possible.

The project decides its overall structure. If it is built from service classes, write service classes. If it is built from functions, hooks or a functional core, write that. Never add a second style beside the existing one, and never restructure code you weren't asked to change. The rules below are for choices the project leaves open.

## How to do it

1. **Trace what the change touches.** Read every file and caller it affects before deciding anything. A shape that looks right from one file is often wrong for the whole repo.
2. **Name the data first.** Write the core types before any logic: what each value holds, which states it can be in, which code reads and writes it. Most messy code starts as a data shape that didn't match how it is used.
3. **Sketch two shapes.** For anything bigger than one function, write two different sketches of types, signatures and modules. Show them to the user with one line on each and a recommendation. Skip this when only one shape is realistic, and say so.
4. **Pick by three tests.** Each piece of state has one owner. Each task has one way to do it. Callers know the least. The sketch that passes all three wins, even if it's more work today.
5. **Then write the code** with the writing-code skill.

## Rules

**Model the domain in a structure, not in conditionals.** Use a discriminated union, a state machine, a map or a typed model instead of scattered booleans and `if` chains. The sign you skipped this: a feature that adds one more `else if`, or a second boolean that must stay in sync with the first. Keep plain code when the shape is small, local and unlikely to grow.

```ts
// ❌ Two booleans that must agree; nothing stops loading and error both being true.
interface Upload {
  loading: boolean;
  error?: string;
  url?: string;
}

// ✅ Each state says exactly what exists in it.
type Upload =
  | { status: "loading" }
  | { status: "failed"; error: string }
  | { status: "done"; url: string };
```

**Check data where it enters, trust it inside.** Validate request bodies, API responses, config and environment variables at the boundary, and turn them into your own types there. Inside, don't check again. Keep business logic in plain functions or classes with no framework imports, and keep the framework layer thin.

**Classes for concepts, functions for small work.** A concept whose operations share state or the same value is a class. Small stateless work is a function. Avoid both piles of loose functions passing the same value around and swarms of tiny classes. See [classes-and-state.md](references/classes-and-state.md).

**Give mutable state an owner.** An instance, a closure or a framework store, never a module-level `let` that several functions reassign. Prefer return values over mutation and derived values over values kept in sync. See [classes-and-state.md](references/classes-and-state.md).

**Remove before you add.** Delete dead code and the old way before building the new one. An agent, or a person, will copy whatever example is nearest. When you add a new internal API, move every caller to it and delete the old one in the same change.

**Count the layers.** A reader should find where a value comes from and what can change it in under 30 seconds. Inline wrappers with one caller, interfaces with one implementation and methods that only forward.

**Wait for the third case.** Don't extract a shared abstraction until three places need it. Duplication is cheaper to undo than the wrong abstraction. Don't add options for callers that don't exist yet.

**Redesign instead of patching.** When the same workaround shows up a second time, stop. Ask what you would build if this requirement had existed from the start, and change the design toward that.

## Before you finish

- The core types came before the logic, and each state can only hold the data that belongs to it.
- Every piece of mutable state has one owner.
- External data is parsed once, at the boundary.
- No new wrapper, interface or option exists without a second real user.
- The user saw the shapes you considered, or you said there was only one.
