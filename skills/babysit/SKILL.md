---
name: babysit
description: Carry a requested change through implementation, review and CI until its pull request is ready to merge.
---

# Babysit

## Own the change

Follow the requested change from the current code through a merge-ready pull request. Read the repo instructions and inspect the branch, working tree and existing PR before changing anything. Use the available GitHub MCP tools in T3 Code to read the PR, diff, comments and checks. If there is no PR yet, create or update one when the task and available tools allow it.

Ask before making product, architecture, scope or other consequential decisions. Keep the change focused. Run the relevant tests, build or compile checks, and report exactly what passed or failed.

Before calling it ready, request an independent review task using Claude Opus 5.6 with medium reasoning. Ask it to look for correctness bugs, missed cases and compile or test failures. If that model or reasoning setting is unavailable, report the limitation and ask before choosing another reviewer. Verify every finding against the code, fix real issues, and repeat review and checks after changes. If a separate reviewer is unavailable, do a focused self-review and say so.

## Review and CI

Handle feedback and checks added since the latest push. Fix verified problems; distinguish real failures from CI flakes. Resolve review threads after addressing them. If review fixes would significantly expand scope, stop and ask.

Never write a polling or sleep loop. Use the available PR watcher in T3 Code and end the turn after starting it. Outside T3 Code, run `scripts/pr-wait <pr> [--repo owner/name] [--until ready|green|any-change]` from this skill’s directory. Exit 0 means ready or merged; exit 1 means action is needed; exit 2 means invalid input. If watching is blocked by GitHub rate limits, check GraphQL capacity and use REST endpoints when needed. If a wake needs no action, end silently.

## Ready to merge

Fetch and check `main` before declaring the PR ready. Rebase if it is behind, dirty, or new base commits touch its files, then rerun relevant checks. If another PR makes this work obsolete, stop and report it.

Report ready only when the review is addressed, required checks pass, and the branch is current with `main`. Merge only when explicitly requested.
