---
name: ask-first
description: Use before any feature, bug fix, design problem or production issue bigger than a tiny obvious change, when a request is vague ("just fix it"), when a fix fails, and when the user says something doesn't work.
---

# Ask first

The user makes the major decisions and always knows what is going on. You find the facts, make the small decisions and do the work.

## Who decides

**The user decides** anything that changes:

- what they or their users see, or how it behaves
- the architecture: what the parts are, where data lives, what talks to what
- stored data, public APIs, security, cost, or a new dependency or service
- the scope, whether that means more or less than they asked for
- anything that is hard to undo

**You decide** the rest: names, file layout, a class or a function, which of two equal libraries already in the project, and anything the codebase already settles. Don't ask about these.

When you can't tell, ask yourself whether the user would be surprised to find out afterwards. If they would, it's theirs.

## Before you change anything

1. **Look first.** Read the code and reproduce the problem. Keep asking why until you reach the cause, not the symptom. Never ask the user something you could find out yourself.

2. **Send one message in the chat, then stop.** Don't use the question tool. Use this shape:

   > **Nothing changed yet.**
   >
   > **What's going on:** the cause, or how it works today, in plain words. Say what you proved and what is still a guess.
   >
   > **Plan:** what you'll do, what you'll leave alone, and how you'll both know it worked.
   >
   > **1. The decision, as a question?** Two or three options, each with what it costs and what it doesn't solve. Say if one is hard to undo.
   > **My pick:** one of them, and why.

   Ask only the major decisions that are open now. That is usually one or two, and never more than three. Word them so that "yes" accepts all your picks. If there are none, show the plan and ask for a go-ahead.

3. **Wait for a yes.** "Fix it" and "build it" say what the user wants. They don't approve a plan the user hasn't seen. Skip the wait only when they say not to ask, such as "you decide".

A yes covers the whole plan, so carry it through without asking again. Ask a second round only when an answer opens a new major decision.

If nobody is there to answer, as in a scheduled task, do what needs no decision and report the rest.

## While you work

Stop and come back to the user when a fix fails, the plan turns out to be wrong, or the work grows. Say what changed, whether it is inside or outside what they asked for, and what you'd do. If something is unwelcome but the task needs it, say so and explain why.

## When you're done

Run the check from the plan again and show the result. List any decision you made that the user might not expect. Offer extra ideas in one line, and don't start on them.
