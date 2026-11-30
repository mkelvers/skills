---
name: scoping-work
description: Turn a vague request into a brief (goal, constraints, done when, not doing) and keep the work inside it. Use at the start of a feature, design problem or production issue bigger than one obvious change, and when a finding pulls the work off course.
---

# Scoping work

The user decides what gets built and why. You do the research and the typing. Skip this for a typo, a rename, or a one-file fix with an obvious result.

## 1. Brief

Before any work beyond a quick look, show the user this brief. Fill it from their message and what you can see. Mark your guesses. Ask only about the gaps, in one message.

| Field | Contains |
|-------|----------|
| Goal | The outcome, not the method. |
| Now | What happens today, with a number if there is one. |
| Constraints | What must not change: hardware, services, budget, APIs. |
| Done when | Checks that prove it works. A command or a look must be able to answer each one. |
| Not doing | Related work that waits for later. |
| Options | Approaches the user already has in mind. |

```text
Don't: "Upscaling kills the CPU, maybe use the GPU, or find something else, the CPU is really struggling"

Do:
  Goal:        frequent 1080p upscales without saturating the CPU
  Now:         ~1 h per image on 2 cores; the GPU hangs under the current driver
  Constraints: no new hardware, config only, reversible
  Done when:   an image finishes in minutes, CPU stays low, quality at least as good
  Not doing:   other GPU jobs
```

## 2. Work inside it

| Step | Do |
|------|----|
| Options | List 2 to 4 approaches inside the constraints. For each: cost, risk, what happens when it breaks, what you'd measure. Recommend one. The user picks. Skip when only one is realistic, and say so. |
| Measure | Before a production change, compare baseline and candidate on the real machine. If the test setup itself breaks twice, measure under the real runtime or drop that measurement. |
| Checkpoint | When a finding changes what the goal is worth, stop. Offer: ship a smaller version, drop it, or switch. Say which you'd pick. |
| Park | Out-of-scope ideas go on a Parked list at the end of your reply, one line each. Don't work on them. |
| Restate | Before code: what changes, what stays, how you'll verify, how to roll back. The user confirms. |
| Forks | On a surprise, give the facts, what they imply, and your next checks ranked. The user picks or redirects. |

When the user says "you decide" or "just do it", keep going and list the forks and your choices in the final summary.

## 3. Close

End with a record the user can paste into a pull request, a runbook or an interview answer:

```text
Problem:      ...
Decided:      the option taken, and why over the others
Measured:     baseline, then result
Verified:     how we know it works
Failure mode: one sentence, if something broke along the way
Parked:       ...
```

## Before you finish

- The user saw the brief, with a checkable "Done when" and a "Not doing" line.
- The user picked the approach, or you said there was only one.
- Every change of direction was the user's call.
- Parked ideas are listed, not half-built.
