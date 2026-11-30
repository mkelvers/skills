# Writing a brief for an agent

A clear first message saves most of a session. The agent can only aim at what you tell it, and when the goal is vague it picks its own priorities.

## The six lines

Start any task bigger than one obvious change with these:

```text
Goal:        the outcome you want, not how to get there
Now:         what happens today, with a number if you have one
Constraints: what must not change
Done when:   how you'll check that it works
Not doing:   related work that waits for later
Options:     ideas you already have, if any
```

If you skip some, the `scoping-work` skill drafts them and asks you. Writing them yourself is faster, and it makes you think the problem through first.

## A feature

```text
Goal:        users can pick video quality, and the best one plays by default
Now:         the player picks quality on its own, there's no menu
Constraints: no new backend services, use what the player already reports
Done when:   first load picks the highest quality; a picked quality survives a reload;
             the menu matches the settings panel style
Not doing:   thumbnail sharpness on the seek bar
```

## A design problem

```text
Goal:        upscale images often without maxing out the CPU
Now:         about 1 hour per 1080p image on 2 cores; the GPU hangs under the current driver
Constraints: no new hardware, config changes only, must be reversible
Done when:   an image finishes in minutes, CPU stays low, quality is at least as good
Not doing:   other GPU jobs like transcription
Options:     run the job outside the orchestrator to reach the GPU, or a faster CPU path
Measure on the real machine before changing anything in production.
```

## A production bug

```text
Seen:        settings pages load, but the controls are empty
Since:       the subtitle-settings deploy
Suspect:     migrations, or the web and API running different versions
Check, in order:
  1. are the API and web on the same build?
  2. did the latest API start, or did it roll back?
  3. any migration errors in the API logs?
  4. does the API answer the settings endpoints the web calls?
Report what you find before proposing a fix.
```

## During the session

- When the agent proposes a plan, say it back in your own words before you approve it. If you can't, ask what you're missing.
- When a finding changes the picture, decide on purpose: keep the goal, shrink it, or switch. Don't let the session drift.
- When something fails, say what you would check next before the agent runs more experiments. You'll be wrong sometimes, and that's how you learn the system.
- At the end, write down the failure or decision in one sentence. That sentence is what you'll need next time, and in an interview.
