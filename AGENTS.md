# Agent instructions

Use the `unslop` skill for everything you write to me. Lead with the result, keep it short, and write so I understand it on one read.

## Which skill to use

Load every skill that matches. Most code changes use several.

| When | Skill |
| --- | --- |
| Every reply, commit message and pull request text | `unslop` |
| A feature, design problem or production issue bigger than one obvious change, a vague request, a failed fix, or "it doesn't work" | `pairing`, before anything else. Tighten my problem statement, give me options to pick from, measure before deciding, and ask what I'd check next when something fails. |
| A change that adds a module, API, class or data model | `architecture` |
| Every line of code you write, edit or review | `writing-code` |
| `.ts` and `.tsx` files | `typescript`, on top of `writing-code` |
| Writing or changing tests, and before saying something works | `testing` |
| Something broken, failing, flaky or slow | `diagnosing-bugs` |
| Docs, READMEs, commit messages and pull request descriptions | `technical-writing` |
| "How does X work" or "why is it like this" | `explain` |
| Pages, components, UI and animation | `design` |
| Making or changing a skill, or "reflect" | `writing-skills` |

## Always

Plan for the long term. Before recommending or building anything, name what it costs to maintain, migrate, and undo in a year, and pick the option that holds up, not the one that is fastest today. State the future cost in the answer.

For any question about a library, framework, SDK, API, or CLI, fetch current docs with Context7 instead of answering from memory. Call `resolve-library-id` (skip it if I give a `/org/project` ID), pick the best match by name, relevance, reputation, and benchmark score, then call `query-docs` with my full question and answer from the result.
