---
name: scoping-work
description: Turns a vague feature, design or production-issue request into a brief with goal, constraints, success criteria and non-goals, then keeps the work inside it; use at the start of any non-trivial task, when planning, or when a finding pulls the work off course.
---

# Scoping work

Keep the user in charge of what gets built and why, and keep the work aimed at one stated goal. Left alone, the agent picks the next probe, the design and the priorities while the user approves. That ships, but the model's curiosity becomes the priority list and the user can't explain the result afterwards. This skill moves the framing and the decisions back to the user while you do the research and the typing.

## When to use it

Use it when a request is bigger than one obvious change: a new feature, a design problem with trade-offs, a performance or infrastructure change, a production issue. Skip it for a typo, a rename, a one-file fix with an obvious result, or a request that already covers the brief below. For finding the cause of a bug, `diagnosing-bugs` runs the investigation; this skill supplies the brief around it.

## 1. Draft the brief before any work

Before reading code or running anything beyond a quick look, write the brief and show it to the user. Fill it from what they said and what you can see, and mark what you guessed. Ask only about the gaps, in one message.

```text
Goal:        one sentence on the outcome, not the method
Now:         what happens today, with a number if there is one
Constraints: what must not change (hardware, services, budget, APIs)
Done when:   checks that prove it works, measurable where possible
Not doing:   related work that is out of scope for now
Options:     approaches the user already has in mind, if any
```

The user's opening messages tend to repeat the worry and mix the goal with possible methods. A brief gives the work something to be checked against, and the "Not doing" line is what stops drift later.

```text
❌ "Upscaling kills the CPU, maybe move off the orchestrator and use the GPU,
   or find something else entirely, the CPU is really struggling"
   → three ideas, no target, no limits; the agent will pick one and run

✅ Goal: frequent 1080p upscales without saturating the CPU.
   Now: ~1 h per image on 2 cores; the GPU hangs under the current driver.
   Constraints: no new hardware, config changes only, reversible.
   Done when: an image finishes in minutes, CPU stays low, quality ≥ today.
   Not doing: other GPU workloads (transcription, embeddings).
   Options: (1) run the job outside the orchestrator to pass the GPU through,
   (2) a faster CPU path, (3) other.
```

Write "Done when" so a check can answer it. "Works well" can't be checked. "First load picks the highest available quality, and the user's choice survives a reload" can.

## 2. Offer options before building

When more than one approach fits, list two to four that stay inside the constraints. For each, give the cost (time, load, money), the risk, what happens when it breaks, and what you'd measure to choose. Recommend one and say why, then stop and let the user pick.

In past sessions the agent found the fix, chose the design and wrote the plan, and the user said yes. The user wants to make that call and be able to defend it later, in a code review or an interview.

Skip this when only one approach is realistic, and say so.

## 3. Measure before changing anything real

Before a production or shared-environment change, propose a measurement on the real machine or real data: the baseline, the candidate, and the numbers you'll compare. Run it, report the numbers, then implement.

Bound fights with the test bench. If the measurement setup itself breaks twice (a library hangs in the sandbox, a script times out), say so, then measure under the real runtime or drop that measurement and note it. The session is for the goal, not for debugging the tooling around it.

## 4. Stop when a finding changes the plan

When you learn something that changes how much the goal is worth, stop and ask before changing direction. Lay out the choices: ship a reduced version, drop it, or switch to the new problem. Say which you'd pick.

```text
❌ Find that most streams offer one quality, then spend the session on thumbnail sharpness
   → the user asked for a quality selector and never decided to switch

✅ "Most sources have a single 1080p variant, so the menu would often show one entry.
   (a) Ship it anyway: Auto plus the levels the player sees, and remember the choice.
   (b) Park it until multi-variant sources appear.
   (c) Switch to thumbnail sharpness, which looks like the bigger visible win.
   I'd do (a) since it's small, then (c)."
```

Anything interesting but outside the goal goes on a "Parked" list at the end of your reply, one line each. Leave it alone until the user moves it into scope.

## 5. Restate the plan, then build

Before writing code, restate the chosen plan in a few lines: what changes, what stays, how you'll verify it, how to roll it back. Ask the user to confirm it or correct it in their own words. A user who approves a plan they couldn't restate is the gap this skill exists to close, and a wrong assumption is cheaper to catch here than in code.

## 6. Keep the user driving at forks

At a surprise (a test fails, a fix doesn't hold, a measurement contradicts the plan), report the facts and what they imply, one sentence each, then the next checks you'd run, ranked. Let the user pick or redirect before running more.

In past sessions the agent diagnosed everything while the user ran commands. One message at each fork lets the user own the causal story without slowing the work much.

When the user says to keep going without them ("you decide", "just do it"), go, and list the forks and what you chose in the final summary.

## 7. Close with a decision record

End a scoped task with a short record the user can paste into a pull request, a runbook or an interview answer:

```text
Problem:      ...
Decided:      the option taken, and why over the others
Measured:     baseline → result
Verified:     how we know it works
Failure mode: one sentence, if something broke along the way
Parked:       ...
```

## Before you finish

- The user saw a brief with a goal, constraints, a checkable "done when" and a "not doing" line.
- The user picked the approach, or you said there was only one.
- Every change of direction was the user's call.
- Out-of-scope findings sit on the Parked list, not half-built.
- The task ends with the decision record.
