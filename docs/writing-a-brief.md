# Starting a task with an agent

You don't need to know the cause of a problem to start. You need to say what you noticed, what you want instead, and what can't change. The `pairing` skill finds the rest with you.

## The three things you always know

```text
Noticed:   what you saw, in your own words
Want:      what should happen instead
Can't:     what must not change (hardware, money, services)
```

That's enough. Leave out guesses about the cause. "Maybe it's Swarm, or the GPU, or something else" sends the agent down your guesses instead of measuring.

```text
Noticed:   the homelab laptop's battery dies whenever upscaling runs
Want:      upscaling shouldn't drain the battery
Can't:     no new hardware
```

## What you add as you learn

Once you know more, from the agent's findings or from before, add these:

```text
Done when:  how you'll check it works ("an image finishes in minutes")
Not doing:  related work that waits ("other GPU jobs")
Options:    approaches you already want considered
```

## A feature

```text
Noticed:    there's no way to pick video quality in the player
Want:       a quality menu in settings; the best quality plays by default
Can't:      no new backend services
Done when:  first load picks the highest quality; a picked quality survives a reload
Not doing:  thumbnail sharpness on the seek bar
```

## A bug after a deploy

```text
Noticed:  settings pages load, but the controls are empty
Since:    the subtitle-settings deploy
Want:     settings work again, and a bad deploy can't do this silently
```

## During the session

- When the agent proposes a plan, say it back in your own words before you approve it. If you can't, ask what you're missing.
- When a finding changes the picture, decide on purpose: keep the goal, shrink it or switch.
- When something fails, pick the next check from the agent's options, or say what you'd try. You'll be wrong sometimes, and that's how you learn the system.
- At the end, read the "Learned" lines. They're what you'll need next time, and in an interview.
