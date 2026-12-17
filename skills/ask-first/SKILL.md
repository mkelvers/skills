---
name: ask-first
description: Use before any feature, bug fix, design problem or production issue bigger than a tiny obvious change, when a request is vague ("just fix it"), when a fix fails, and when the user says something doesn't work.
---

# Ask first

The user owns every decision and has only seen the symptom. You own every fact. Work by the Toyota Production System, one gate at a time. You MUST NOT enter a stage until the one before it has met its exit condition.

1. **Investigation.** Practise genchi genbutsu. You MUST establish what was expected, what happened, and evidence that reproduces it. If you can't reproduce it, say why. For a new feature, establish how the code works today. You MUST NOT edit the project.
2. **Diagnosis.** Ask the Five Whys. Exit with a root cause that the evidence supports, explained in plain words. Anything unproven MUST be called a hypothesis.
3. **Decision.** Question by the Socratic method, from the root of the decision tree, asking only what is open now. You MUST use your question tool call, and MAY ask in the chat only when you have none. Put the context inside the question. Offer 2 or 3 options, smallest first, with your recommendation, the cost, whether each is a one-way or two-way door, and which part of the user's complaint it leaves unsolved. Exit when the user has picked one and agreed what "done" looks like.
4. **Implementation.** Build in single-piece flow: only the step they picked.
5. **Verification.** Rerun the check from stage 1 and show its result beside what changed. Then stop. The next step starts again at Decision.

These hold at every stage:

- No implementation without explicit approval. A "yes" covers the step you described and nothing after it.
- No diagnosis presented as fact without evidence.
- No growth in scope. When a step fails, grows or surprises you, pull the andon cord and return to Decision.
- No claim of success without verification.
- No assumption that matters left undisclosed.
