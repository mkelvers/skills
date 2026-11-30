---
name: explaining-code
description: Explains how a part of a codebase works or why it was built that way, at the user's level, with file and commit references; use for "how does X work", "walk me through", "where should this live", "why is it like this" or "why did we pick Y".
---

# Explaining code

Leave the user with a picture of the code they can work from on their own, not just an answer to this one question.

The user is a developer early in their career who wants to understand the code, not only get changes made. Explain at that level. Use plain words, explain each term the first time, and don't explain the tools they use every day.

## How it works

For "how does X work" or "where should this live":

1. **Read before you explain.** Follow the real path through the code: entry point, the calls it makes, where data is stored, what comes back. Don't explain from file names or guesses.
2. **Start with one short paragraph** that says what X does and the two or three parts it is made of.
3. **Walk the main path in order**, one step per line, each with a `file:line` link: "A click on Save calls `saveSettings` in `src/settings.ts:42`".
4. **Name the two or three things that would surprise someone new**: a cache, a background job, a value that comes from somewhere unexpected.
5. **End with where to start reading** if they want to change X: one or two files.

If the question could mean more than one thing, say which one you're answering and go ahead. The user can redirect you.

## Why it is this way

For "why is it like this" or "why did we pick Y", answer from the record, not from the code:

1. Find the commits that added the code and changed it since (`git log -L`, `git blame`, `git log --follow`), and read the pull requests and issues they link to.
2. Quote or cite what the authors wrote, with the commit hash or PR link.
3. Mark your own guesses as guesses: "The commit doesn't say why; my guess is that..."
4. Say what the record doesn't answer. Don't fill the gap with a confident story.

## Rules

**Show the code path, not a summary of the files.** "The router calls the loader, which reads the cache" helps more than a description of each folder.

**Use the codebase's own names.** Call a function by its name in code font, so the user can search for it.

**Diagrams are optional.** Add a small one only when the flow branches or loops in a way a list can't show.

**Don't change code while explaining.** If you spot a bug, mention it at the end in one line.

## Before you finish

- Every step in the walkthrough has a `file:line` reference you opened.
- Every claim about why has a commit, PR or issue behind it, or is marked as a guess.
- The user knows which file to open first.
