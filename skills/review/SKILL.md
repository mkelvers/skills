---
name: review
description: Have a fresh subagent try to break finished work, in the thread that did it, then fix what it finds. Use when the user says review, wants a second opinion, or asks if something is ready to merge.
---

# Review

**Always review with a subagent of the thread that did the work. Never open a separate thread for a review.** The work, its review and the fixes stay in one place. When you hand work to another thread, tell it to run this review itself.

Commit first, so the reviewer can see the work. In T3 Code, call `delegate_task` with role `review`, isolation `worktree`, model `claude-opus-5-6` and effort `medium`. Elsewhere, use a native subagent. If neither is available, say so.

The reviewer starts fresh and knows only what you tell it, so don't fork yourself or pass on your conclusions.

Give it the request, the commit and its base, the intended behaviour, known limits and how to test safely. Ask it to break the work without changing it, and to return a verdict, steps to reproduce each problem, and what it didn't check.

Confirm each finding yourself. Fix the real ones this work caused, then rerun the tests. Report older problems without starting on them. End with ready or not ready, and what nobody checked.
