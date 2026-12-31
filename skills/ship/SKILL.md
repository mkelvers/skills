---
name: ship
description: Take finished work to a ready-to-merge pull request, then merge on the user's word. Use only when the user says ship, or asks to commit and merge.
---

# Ship

This request approves the commits, push, pull request and checks in one run — don't ask between them. The merge itself stays the user's.

Commit in small steps, update from the default branch, run the checks and open the pull request. Stop for a failing check, a conflict that changes behaviour, or a data change the user hasn't approved. Then hand back the pull request link and the check status, and wait for the go-ahead.

On that go-ahead, merge. If merging deploys, check that it's live. Keep the branch, so the pull request always has a valid reference. Stop everything you started.
