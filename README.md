# Skills

Shared agent skills for Claude Code and Codex. Each skill does one job, starts at its own `SKILL.md`, and links to detailed references. `AGENTS.md` tells the agent which skill to use when.

| Skill | Use it for |
| --- | --- |
| `scoping-work` | Turning a vague request into a brief and keeping the work on it |
| `architecture` | Data shapes, state, modules and APIs, before code |
| `writing-code` | Layout, naming, helpers, errors and lint, in every language |
| `typescript` | Boundary parsing, unions and casts in `.ts` and `.tsx` |
| `testing` | Tests that check behaviour, and proving a change works |
| `diagnosing-bugs` | Finding a bug's cause with a failing check first |
| `technical-writing` | Docs, READMEs, commit messages and pull request descriptions |
| `explaining-code` | How code works and why it was built that way |
| `unslop` | Short, plain, answer-first replies without AI patterns |
| `simpler` | `/simpler` restates the last reply in plain words |
| `design` | Pages, components, UI and animation |
| `skill-creator` | Making a new skill |

The [docs](docs/) folder explains how the skills work together and how to write a clear brief for an agent.

## Install

Keep the checkout at a stable path. To link all skills and the shared `AGENTS.md` into Codex and Claude Code, run this from the repository root:

```sh
python3 link.py
```

The script refreshes symlinks and removes broken skill links into this checkout. It leaves regular files and directories in place and reports those paths as skipped.

To install just one skill, link its entire directory into your agent's skills directory instead. Keep any companion skills beside it so references between skills work. Start a new agent session after linking.

Update the checkout with `git pull --ff-only`, then run `python3 link.py` again so renamed or new skills get linked.

To uninstall, remove only the symlinks pointing into this checkout, including the linked instruction files. Remove the checkout after removing those links.
