# Classes, functions and structure

Follow the structure the project already has. Don't add a second style beside it, and don't restructure code you weren't asked to change. The rest of this file is for choices the project leaves open.

## Choose by what the code has to do

| The code… | Use |
| --- | --- |
| takes input and returns a result | a function |
| is several functions about one subject | a module that exports them |
| describes a value or a set of states | a plain type or a union |
| keeps state that must stay valid between calls | a class, or a function that returns an object |
| opens something that must later be closed | a class, or a function that returns a way to stop it |
| must be recognised at runtime, such as an error | a class |
| lives in a framework that expects one form | that form |

Several functions taking the same value is not a reason for a class. A module already groups them:

```ts
// ✓ Stateless, so plain functions are enough.
export function subtotal(cart: Cart): number {
  return cart.items.reduce((sum, item) => sum + item.price * item.quantity, 0);
}

export function isEmpty(cart: Cart): boolean {
  return cart.items.length === 0;
}
```

A class pays for itself when it protects something:

```ts
// ✓ The count can never pass the limit, because nothing outside can touch it.
export class Slots {
  #used = 0;

  constructor(private readonly limit: number) {}

  take(): boolean {
    if (this.#used >= this.limit) {
      return false;
    }

    this.#used += 1;
    return true;
  }

  release(): void {
    this.#used = Math.max(0, this.#used - 1);
  }
}
```

Two signs of the wrong choice:

- **A class with only static members, or one that never uses `this`.** Export the functions instead.
- **Functions that pass the same changing state around** and rely on being called in the right order. Give that state an owner.

## Writing a class

- Keep state private, and expose what callers do with it rather than the fields.
- Never let a half-built object out. Put async setup in a static creation method.
- Combine objects instead of inheriting. Inherit for errors or when a framework needs it.

## Files

Keep code that changes together in one file: a function with its types, a class with its small helpers, a family of errors. One item per file makes the reader open ten files to understand one idea.

## State

Give changing state one owner. A module-level variable that several functions reassign is shared by every importer and every test. One deliberate instance for the whole process, such as a connection pool, is fine.

## Shared code

Before writing something other code will depend on, settle what goes in, what comes out, what can fail and who owns the state. Export only what callers need.

- An interface needs a second real implementation, or a caller that must not know the first.
- An abstraction must hide more than it takes to learn.
- Don't add options for callers that don't exist yet.
