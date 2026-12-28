# Agent instructions

Use `unslop` for everything you write to me. Conclusion first, then stop.

## Skills

- `ask-first` before anything bigger than a tiny obvious change. I make the decisions.
- `code` for any code.
- `design` for anything visual.

MUST, MUST NOT, SHOULD and MAY follow RFC 2119. Treat every methodology a skill names as a requirement, and let the skill's own words override your reading of it. Show evidence that you met it. If you can't meet it, tell me and stop. Knowing a method is not proof that you followed it.

When I ask how or why something works, read the real code and its git history, then explain it simply. Don't change anything.

Keep skills few and short: one idea, a few plain sentences. Edit an existing one before adding another, and show me the change first.

## Always

Plan for the long term. Before recommending or building anything, name what it costs to maintain, migrate, and undo in a year, and pick the option that holds up, not the one that is fastest today. Give the future cost in one short sentence.

For any question about a library, framework, SDK, API, or CLI, fetch current docs with Context7 instead of answering from memory. Call `resolve-library-id` (skip it if I give a `/org/project` ID), pick the best match by name, relevance, reputation, and benchmark score, then call `query-docs` with my full question and answer from the result.

## Commits and pull requests

Follow the repository's own convention if it has one. Otherwise, write commit messages and pull request titles as `type(scope): message`, all in lowercase, names included: `fix(editor): keep the cursor in view`. Use the usual types, such as `feat`, `fix`, `refactor`, `test`, `docs`, `build` and `chore`. Commits have no body. Pull requests may have one.

Make many small commits, one change each, and commit as you go. Never put a whole task in one commit or a few broad ones: a large change should be dozens of commits.
