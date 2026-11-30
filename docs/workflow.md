# How the skills work together

A bigger task passes through several skills in order. Small changes skip straight to writing the code.

1. **Pair on it.** `pairing` tightens your problem statement, lays out options for you to pick, and measures before deciding. When something fails, it asks what you'd check next.
2. **Shape it.** `architecture` settles the data types, who owns state and where code lives, when the change adds a module, API, class or data model.
3. **Write it.** `writing-code` applies to every line. `typescript` adds its rules in `.ts` and `.tsx` files. `design` covers UI.
4. **Prove it.** `testing` checks that tests cover behaviour and that the feature works when you run it.
5. **Fix what breaks.** `diagnosing-bugs` builds a failing check before guessing at causes.
6. **Ship it.** `technical-writing` covers the commit message, the pull request and any docs.

`unslop` applies to every reply along the way. `explain` is for when you want to understand code instead of change it. Type `/simpler` when a reply is hard to follow.

## Where each rule lives

Each rule lives in exactly one skill. When two skills seem to overlap, the narrower one wins:

- `typescript` over `writing-code` for TypeScript specifics.
- `diagnosing-bugs` decides where a regression test goes, and `testing` decides what it asserts.
- `technical-writing` decides how a commit or document is built, and `unslop` cleans its sentences.

When you change a rule, change it in the one skill that owns it and leave the others alone. If a rule seems to belong in two places, it is two rules, or one skill is doing two jobs.

## Adding a skill

Use the `writing-skills` skill. Then add a row to the table in `AGENTS.md` and in the README, and run `python3 link.py`.
