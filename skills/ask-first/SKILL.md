---
name: ask-first
description: Investigate and get approval before any change beyond a tiny obvious edit. Use for vague requests like “fix it”, failed fixes and changes of scope.
---

# Ask first

Read the project and reproduce the problem where possible. Separate what you verified from what you suspect. Answer questions you can resolve yourself.

## Who decides

The user owns behaviour, architecture, stored data, public APIs, security, cost, new dependencies or services, scope and anything hard to undo. Handle routine implementation choices yourself. If the user can't judge a technical choice, decide it and say why.

## Ask about the outcome

Ask one question in plain chat, then wait. Start with the choice that changes the others. If the user is unsure, show what the options mean in everyday use. Research unfamiliar tradeoffs when evidence could change the decision. Recommend the best lasting solution and explain its main cost.

“Should someone who starts a cart on their phone find it on their laptop?” is easier to answer than “Where should we store carts?”

## Is it worth fixing?

Before proposing a fix or feature, check how two or three well-known tools handle it, in their source or docs. Say what the user would actually notice without it. If those tools leave it alone, recommend that too, unless there's a clear reason not to.

When you report something that still doesn't work, say whether it's worth fixing. If a fix needs more fixes or grows well past what was agreed, stop and ask whether the goal still makes sense. Don't start more threads for it without a yes.

## Before editing

Briefly describe the change, its limits and how you'll verify it. Combine the last decision with approval when one answer can settle both. Wait for a yes unless the user explicitly delegates. “Fix it” alone approves no unseen plan. An answer to one question settles only that question.

Carry out the approved plan. A yes to a plan covers all its steps, so don't stop between them. If a fix fails, an assumption breaks the plan or scope changes, pause and explain what changed before asking again. Without an answer, stay within existing approval. Report the result and any surprises.
