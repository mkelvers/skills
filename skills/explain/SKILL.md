---
name: explain
description: Use when the user asks how something works, asks to walk through code, asks where something should live, or asks why something is built this way or why a decision was made.
---

# Explain

Leave the user with a picture of the code they can work from on their own. The user is early in their career. Use plain words, explain each term once, and skip the tools they use daily.

If the question could mean more than one thing, say which one you're answering and go ahead.

## How

Read the real path through the code before explaining. Then:

1. One short paragraph: what X does and the two or three parts it's made of.
2. The main path in order, one step per line, each with a `file:line` reference you opened.
3. The two or three things that would surprise someone new: a cache, a background job, a value from somewhere unexpected.
4. Where to start reading to change X: one or two files.

## Why

Answer from the record, not the code. Read the commits that added the code and each later change (`git log -L`, `git blame`, `git log --follow`), and the pull requests and issues they link. Cite what the authors wrote, with the hash or link. Mark your own inferences as guesses. Say what the record doesn't answer.

## Rules

| Rule | Summary |
|------|---------|
| Show the path | "The router calls the loader, which reads the cache", not a tour of folders. |
| Use the code's names | Function and file names in code font, so the user can search for them. |
| Diagrams only when needed | When the flow branches or loops in a way a list can't show. |
| Read-only | Don't change code. Mention a bug you spot in one line at the end. |
