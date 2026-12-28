---
name: ship
description: Take finished work all the way to merged. Use only when the user says ship, or asks to commit and merge.
---

# Ship

This request approves the commits, push, pull request and merge. Don't ask again between them.

Commit in small steps, update from the default branch, run the checks, open the pull request and merge once checks pass. Stop only for a failing check, a conflict that changes behaviour, or a data change the user hasn't approved.

If merging deploys, check that it's live. Then delete the merged branch and stop everything you started.
