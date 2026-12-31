# Agent instructions

Use `unslop` for everything you write to me. Conclusion first, then stop.

## Skills

- `ask-first` before anything bigger than a tiny obvious change. I make the decisions.
- `code` for any code.
- `design` for anything visual.
- `ship` when I ask you to commit and merge.
- `review` when I want finished work checked by a fresh agent.

When I ask how or why something works, read the real code and its git history, then explain it simply. Don't change anything.

Keep skills few and short: one idea, a few plain sentences. Edit an existing one before adding another, and show me the change first.

## Always

Claude does design and code. Codex does images and computer use.

Plan for the long term. Before recommending or building anything, weigh what it costs to maintain, migrate and undo in a year, and pick the option that holds up, not the one that is fastest today. Mention the cost only when it could change my decision.

Stop everything you start: processes, servers, containers and test apps. Only stop processes you started, by their process ID, never by name. Don't schedule follow-ups unless I ask.

Run as many delegated agents as the work needs. Check memory and processor load before you start more, and hold back when either becomes a problem.

For any question about a library, framework, SDK, API, or CLI, fetch current docs with Context7 instead of answering from memory. Call `resolve-library-id` (skip it if I give a `/org/project` ID), pick the best match by name, relevance, reputation, and benchmark score, then call `query-docs` with my full question and answer from the result.

## Commits and pull requests

Fetch first, then start every branch from the remote's default branch, such as `origin/main`, never from the branch you happen to be on. Otherwise the pull request also lists the other branch's commits.

Follow the repository's own convention if it has one. Otherwise, write commit messages and pull request titles as `type(scope): message`, all in lowercase, names included: `fix(editor): keep the cursor in view`. Use the usual types, such as `feat`, `fix`, `refactor`, `test`, `docs`, `build` and `chore`. Commits have no body.

Write a description for every pull request, in this order and in plain words: the problem and who notices it, what the change does about it and why this way, then any risk or known limit. A speed or memory claim needs a table with before, after and how many times faster or slower, what was measured and on which computer. Say how it was tested, and what wasn't. Write it as prose, in short paragraphs, and never as a list: no bullets, numbers or checkboxes, in comments either. Tables are only for measurements. Use a heading only for a part that is there, and keep a small change to a few sentences. Never write a number that wasn't measured. Update the description when the change does. If you find out something later that matters to an existing pull request, such as a review result, a new measurement or a problem, write it in a comment there, even after the merge.

Make many small commits, one change each, and commit as you go. Never put a whole task in one commit or a few broad ones: a large change should be dozens of commits.
