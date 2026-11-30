---
name: technical-writing
description: Writes and reviews docs, READMEs, code comments meant as documentation, commit messages and pull request descriptions; use whenever writing or editing any of these.
---

# Technical writing

Write so a tired developer understands it on the first read.

Apply the unslop skill to everything this skill produces. Unslop owns the list of AI patterns. This skill owns how documents, commits and pull requests are built.

## Pick one kind of document

A document does one job. When it starts doing two, split it and link between the parts.

- **Tutorial.** The reader learns by building something. Every step produces a visible result, and you say what they should see.
- **How-to.** The reader has a goal and knows the basics. Give the steps and nothing else. Name it by the task: "Deploy to the homelab".
- **Reference.** Facts to look up: options, flags, endpoints. Dry, complete and in the same order as the thing it describes.
- **Explanation.** Why it is built this way: decisions, constraints, the options you rejected. Opinion belongs here and nowhere else.

A README is a short how-to: what this is in one sentence, how to install it, how to use it, where to find more.

## Sentences

- Talk to the reader as "you", in the present tense.
- Write steps as commands. Put the condition before the step: "If the build fails, run `bun install`."
- One instruction per sentence. Split anything over about 20 words.
- Use the real name of the file, command, flag or function, in code font. Don't describe it.
- Call each thing by one name everywhere.
- Explain a term the first time you use it, in a few words.
- Never write "simply", "just", "easy" or "quickly" in a step. If it were easy, the reader wouldn't be reading.
- Numbered lists for steps in order, bullets for everything else.
- Indent code examples with two spaces.
- Every count, path and command in a doc must be true at the commit that adds it. Run the command before you write it down.

## Commit messages

Use the repository's format. The user's repositories use Conventional Commits: `type(scope): summary`, with types such as `feat`, `fix`, `refactor`, `docs`, `chore` and `style`.

- The summary says what changed, in the imperative and lowercase, under about 70 characters: `fix: keep the settings page from loading empty after a deploy`.
- Add a body only when the reason isn't obvious from the summary. Say why, not how.
- One logical change per commit.

## Pull request descriptions

A reviewer reads the description in under a minute.

```markdown
## Why
One or two sentences on the problem, from the user's side.

## What changed
Three to five bullets, each naming the file or behaviour.

## How I checked
The commands you ran and what you saw.
```

Link logs and long output instead of pasting them. Mention anything the reviewer must decide or watch out for, such as a migration or a breaking change.

## Before you finish

- The document does one job.
- Every command and path in it was run or checked at this commit.
- Unslop's patterns are gone.
- A commit summary fits on one line and says what changed.
