---
name: testing
description: Writes and reviews tests that check behaviour rather than internals, and proves work on the real thing before calling it done; use when writing, changing or reviewing tests, or when deciding whether a change needs a test.
---

# Testing

Write tests that fail when the behaviour breaks and keep passing when only the internals change, and prove every change on the real thing before saying it works.

Use the project's test runner, file layout and helpers. For a regression test after a bug, the diagnosing-bugs skill decides where the test goes; this skill decides what it asserts.

## What a test checks

A test is a claim about what users of the code can see: return values, thrown errors, state they can read back, and what reaches outside systems (a request sent, a row written). Private helpers, the order of internal calls and intermediate data are internals.

Judge every test against two imagined edits:

1. **Break the behaviour.** Return a wrong value, skip an effect, do it twice. If the test still passes, it proves nothing. The usual causes are a loose assertion, an expected value computed by the code under test, or an assertion on data the test built itself.
2. **Change the internals** and keep every visible result the same. If the test fails, it is pinned to the implementation and will break on every refactor.

Keep a test that catches the first edit and survives the second. Rewrite or delete the rest.

```ts
// ❌ Pinned to internals: passes even if the total is wrong, fails if the helper is renamed.
expect(calculateTax).toHaveBeenCalledWith(cart);

// ✅ Checks what the caller sees, with the expected value taken from the requirement.
expect(checkout(cart).total).toBe(1210);
```

## Rules

**Derive the expected value from the requirement, not from the code.** Write `1210` because 1000 plus 21% VAT is 1210, not because that's what the function returned when you ran it.

**Run the real thing before mocking it.** Use the real database in a container, the real file system in a temp folder, the framework's own test tools. Mock only what you can't run locally, like a paid third-party API. A test of mocks mostly tests the mocks.

**Pair "never" with "does".** For every test that checks something doesn't happen, add one where the same setup makes it happen. Otherwise a test that can never fail looks like a passing one.

**Assert the error callers branch on.** Check the error type or code, not the message text, which changes freely.

**Write the failing test first when it's cheap.** For a bug or a small feature with an obvious test spot, write the test, watch it fail for the right reason, then fix. When a test would need a large new setup, slow end-to-end runs or production-only state, skip it and use the closest check you can run, such as a script or a curl call. No test is better than a bad test.

**Don't weaken a test to make it pass.** If a test fails after your change, either the code is wrong or the requirement changed. Say which before you edit the assertion.

## Prove it works

Passing tests aren't the end. Before saying something works, check the real result: run the feature, open the page, call the endpoint, read the value from the database. "It compiles" and "the tests pass" are not proof the feature works. When a check fails, suspect how you checked before you suspect the system.

## Before you finish

- Every new test fails when the behaviour it covers breaks. You saw it fail at least once.
- No new test asserts on private helpers or internal call order.
- Mocks cover only what can't run locally.
- You ran the feature itself, and your report says what you ran and what you saw.
