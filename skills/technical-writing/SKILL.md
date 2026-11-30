---
name: technical-writing
description: Docs, READMEs, commit messages and pull request descriptions. Use whenever writing or editing any of these.
---

# Technical writing

Write so a tired developer understands it on the first read. Apply **unslop** to everything this skill produces.

- Cut every word that does no work.
- Write the real symbol, file, flag or command name, in code font.
- Use the words a developer would say out loud. Explain a term the first time.

## Pick one mode

One document, one mode. When it starts doing two jobs, split it and link.

| Mode | The reader wants | Rule |
|------|------------------|------|
| Tutorial | To learn by building | Every step produces a visible result, and you say what they should see. |
| How-to | To reach a goal | Steps only. Assume the basics. Name it by the task. |
| Reference | To look up a fact | Dry, complete, in the same order as the thing described. |
| Explanation | To understand why | Decisions, constraints, rejected options. Opinion lives here only. |

A README is a short how-to: what it is in one sentence, install, use, where to find more.

## Sentences

| Rule | Summary |
|------|---------|
| Talk to "you" | Present tense, active voice. |
| Steps are commands | Put the condition first: "If the build fails, run `bun install`." |
| One instruction per sentence | Split anything over about 20 words. |
| One name per thing | Call each thing the same name everywhere. |
| No "simply", "just", "easy", "quickly" | In a step, they only make the reader feel slow. |
| Numbered lists for order | Bullets for everything else. Introduce a list with a full sentence. |
| Headings carry the point | Sentence case. One h1 per page. |
| Two-space indents | In code examples. |
| True at this commit | Run every command and check every path and count before you write it down. |

## Commits

The user's repositories use Conventional Commits: `type(scope): summary`, with `feat`, `fix`, `refactor`, `docs`, `chore`, `style`. Follow the repository's own format where it differs.

- The summary says what changed, imperative and lowercase, under about 70 characters.
- Add a body only when the reason isn't obvious. Say why, not how.
- One logical change per commit.

## Pull requests

A reviewer reads the body in under a minute. Link logs instead of pasting them.

```markdown
## Why
One or two sentences on the problem, from the user's side.

## What changed
Three to five bullets naming the file or behaviour.

## How I checked
The commands you ran and what you saw.
```

Adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, MIT. See [LICENSE-pstack.txt](LICENSE-pstack.txt).
