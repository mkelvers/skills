# Skills

My agent skills for Claude Code and Codex.

AI makes it easy to ship a lot of code and hard to ship good code. These skills push the other way. I stay in the loop on decisions, the data shape comes before the logic, tests check behaviour, and replies stay short enough to read. Each skill does one job, and `AGENTS.md` tells the agent which ones to use when.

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

## Skills

- [`pairing`](skills/pairing/SKILL.md) works through bigger tasks with you, from what you noticed to a fix you understand.
- [`architecture`](skills/architecture/SKILL.md) settles data shapes, state and modules before code.
- [`writing-code`](skills/writing-code/SKILL.md) sets how code reads: layout, names, helpers, errors, lint and commits.
- [`typescript`](skills/typescript/SKILL.md) adds branded types, unions, schemas at the boundary and no unchecked casts.
- [`testing`](skills/testing/SKILL.md) keeps tests on behaviour and proves changes on the real thing.
- [`diagnosing-bugs`](skills/diagnosing-bugs/SKILL.md) builds a failing check before guessing at causes.
- [`explain`](skills/explain/SKILL.md) shows how code works, and why it was built that way from the commit history.
- [`design`](skills/design/SKILL.md) covers pages, components, UI and animation.
- [`unslop`](skills/unslop/SKILL.md) keeps replies short, plain and answer-first.
- [`writing-skills`](skills/writing-skills/SKILL.md) makes and edits skills, and turns a session's lessons into skill edits when you say "reflect".

[docs/writing-a-brief.md](docs/writing-a-brief.md) shows how to start a task, and [docs/workflow.md](docs/workflow.md) shows how the skills fit together.

## Check

Run `python3 check.py` before committing. It validates every skill and checks that the README and `AGENTS.md` list each one. CI runs it on every push.

## License

[MIT](LICENSE)
