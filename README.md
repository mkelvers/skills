# Skills

My agent skills for Claude Code and Codex.

AI makes it easy to ship a lot of code and hard to ship good code. These skills push the other way: a clear brief before the work, the data shape before the logic, tests that check behaviour, and replies short enough to read. Each skill does one job, and `AGENTS.md` tells the agent which ones to use when.

Fork it and make it yours.

## Install

Clone the repository to a stable path, then link every skill and `AGENTS.md` into Claude Code and Codex:

```sh
git clone https://github.com/mkelvers/skills.git ~/.config/agents
cd ~/.config/agents
python3 link.py
```

`link.py` refreshes the symlinks and removes broken ones that point into this checkout. It skips regular files and reports them.

To update, pull and link again, so renamed and new skills are picked up:

```sh
git pull --ff-only && python3 link.py
```

Start a new agent session after linking. To uninstall, remove the symlinks that point into the checkout, then the checkout.

## Get started

You don't need to call most skills. `AGENTS.md` routes each situation to the right ones, and they load on their own.

Start any task bigger than one obvious change with a brief. The agent drafts one if you don't:

```text
Goal:        users can pick video quality, and the best one plays by default
Now:         the player picks quality on its own, there's no menu
Constraints: no new backend services
Done when:   first load picks the highest quality; the choice survives a reload
Not doing:   thumbnail sharpness
```

New here? [docs/writing-a-brief.md](docs/writing-a-brief.md) shows how to write a clear brief, and [docs/workflow.md](docs/workflow.md) shows how the skills fit together.

## Skills

| Skill | Use it when |
|-------|-------------|
| [`pairing`](skills/pairing/SKILL.md) | A task is bigger than one obvious change, a request is vague, or a fix failed. Tightens your problem statement, gives you options to pick from, measures before deciding, and asks what you'd check next. |
| [`architecture`](skills/architecture/SKILL.md) | A change adds a module, API, class or data model. Names the data shape first and sketches two designs to choose from. |
| [`writing-code`](skills/writing-code/SKILL.md) | Any code is written, edited or reviewed. Layout, names, helpers, errors, lint, and a slop check before commit. |
| [`typescript`](skills/typescript/SKILL.md) | Working in `.ts` or `.tsx`. Branded types, discriminated unions, schemas at the boundary, no unchecked casts. |
| [`testing`](skills/testing/SKILL.md) | Writing or changing tests, or before saying something works. Tests check behaviour, not internals. |
| [`diagnosing-bugs`](skills/diagnosing-bugs/SKILL.md) | Something is broken, failing, flaky or slow. Builds a failing check before guessing at causes. |
| [`technical-writing`](skills/technical-writing/SKILL.md) | Writing docs, READMEs, commit messages or pull request descriptions. |
| [`explain`](skills/explain/SKILL.md) | You want to know how code works or why it was built that way, with file and commit references. |
| [`design`](skills/design/SKILL.md) | Building or reviewing pages, components, UI and animation. |
| [`unslop`](skills/unslop/SKILL.md) | Always. Replies lead with the answer, stay short and drop AI patterns. |
| [`/simpler`](skills/simpler/SKILL.md) | A reply was hard to follow. Restates it in plain words. Runs only when you type it. |
| [`writing-skills`](skills/writing-skills/SKILL.md) | You want to make or change a skill, or say "reflect" to turn a session's lessons into skill edits. |

## Examples

```text
feature:     users should be able to pick video quality, default to the best one
design:      image upscaling is way too slow on the homelab, fix it without new hardware
bug:         the settings page is empty after the last deploy
explain:     how does the subtitle loader decide which file to fetch?
why:         why do we run migrations in the scheduler and not at build time?
skill:       reflect
```

## Credits

The `design` skill adapts work by Emil Kowalski (MIT), Vercel Labs (MIT) and the frontend-design skill (Apache 2.0), and carries their license files.

## License

[MIT](LICENSE)
