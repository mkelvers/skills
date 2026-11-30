# skills

my personal agent skills, built around how i work. if one doesn't help, i change it.

## install

```sh
git clone https://github.com/mkelvers/skills.git ~/.config/agents
cd ~/.config/agents
python3 link.py
```

`link.py` links every skill and `AGENTS.md` into claude code and codex. to update, run `git pull --ff-only && python3 link.py`, then start a new session.

## skills

- [`pairing`](skills/pairing/SKILL.md) works through bigger tasks with me, from what i noticed to a fix i understand.
- [`architecture`](skills/architecture/SKILL.md) settles data shapes, state and modules before code.
- [`writing-code`](skills/writing-code/SKILL.md) sets how code reads: layout, names, helpers, errors, lint and commits.
- [`typescript`](skills/typescript/SKILL.md) adds branded types, unions, schemas at the boundary and no unchecked casts.
- [`testing`](skills/testing/SKILL.md) keeps tests on behaviour and proves changes on the real thing.
- [`diagnosing-bugs`](skills/diagnosing-bugs/SKILL.md) builds a failing check before guessing at causes.
- [`explain`](skills/explain/SKILL.md) shows how code works, and why it was built that way.
- [`design`](skills/design/SKILL.md) covers pages, components, ui and animation.
- [`unslop`](skills/unslop/SKILL.md) keeps replies short, plain and answer-first.
- [`writing-skills`](skills/writing-skills/SKILL.md) makes and edits skills, and turns a session's lessons into edits when i say "reflect".

## license

[mit](LICENSE)
