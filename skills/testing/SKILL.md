---
name: testing
description: Tests that check behaviour, not internals, and proof that a change works on the real thing. Use when writing, changing or reviewing tests, or before saying something works.
---

# Testing

A test is a claim about what users of the code can observe through its interface: return values, errors, state they can read back, and effects on outside systems. Private helpers, internal call order and intermediate data are implementation.

Use the project's test runner, layout and helpers. For a regression test after a bug, **diagnosing-bugs** decides where the test goes. This skill decides what it asserts.

## The two-edit check

Judge each test against two imagined edits:

- **Break the behaviour** (a wrong value, a skipped or doubled effect). If the test still passes, it proves nothing. The usual causes are a loose assertion, an expected value computed by the code under test, and an assertion on data the test built itself.
- **Change the internals** and keep every observable result. If the test fails, it is pinned to the implementation.

Keep a test that catches the first edit and survives the second. Rewrite or delete the rest.

## Rules

| Rule | Summary |
|------|---------|
| Expected values from the requirement | Write `1210` because 1000 plus 21% VAT is 1210, not because the function returned it. |
| Drive the public interface | Call the code the way callers do, with a concrete input. |
| Real over mocked | Run the real database, file system and framework test tools. Mock only what can't run locally. |
| Pair "never" with "does" | Next to a test that something doesn't happen, add one where the same setup makes it happen. |
| Assert the error type | Check the type or code callers branch on, not the message. |
| Failing test first, when cheap | For a bug with an obvious test spot, watch the test fail for the right reason, then fix. Skip it when the test needs large new setup or production-only state. No test beats a bad test. |
| Don't weaken assertions | When a test fails after your change, decide whether the code or the requirement is wrong before you touch the assertion. |

```ts
// Don't. Pinned to internals. Passes with a wrong total, fails on a rename.
expect(calculateTax).toHaveBeenCalledWith(cart);

// Do. Checks what the caller sees.
expect(checkout(cart).total).toBe(1210);
```

## Prove it works

Check the real result before saying it works: run the feature, open the page, call the endpoint, read the value back. "It compiles" and "tests pass" are proxies. When a check fails, suspect how you checked before you suspect the system. Script the check when you can, so it reruns.

## Before you finish

- Every new test failed at least once when its behaviour was broken.
- No new test asserts on private helpers or internal call order.
- Mocks cover only what can't run locally.
- Your report says what you ran and what you saw.

Adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, MIT. See [LICENSE-pstack.txt](LICENSE-pstack.txt).
