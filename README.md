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

- [`ask-first`](skills/ask-first/SKILL.md) finds the cause, then lets me pick each step.
- [`code`](skills/code/SKILL.md) keeps code small, readable and tested.
- [`design`](skills/design/SKILL.md) covers pages, components, ui and animation.
- [`unslop`](skills/unslop/SKILL.md) keeps replies short and answer-first.
- [`review`](skills/review/SKILL.md) has a fresh subagent try to break the work, in the same thread.
- [`ship`](skills/ship/SKILL.md) takes finished work to a ready-to-merge pr, then merges on your word.

## license

[mit](LICENSE)
