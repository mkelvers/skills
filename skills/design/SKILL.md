---
name: design
description: Use when building, restyling or reviewing a page, component, landing page, Figma file or animation, or for mobile-web and accessibility work.
---

# Design

The visitor gives this page five seconds and has seen a thousand generated templates. Design by Dieter Rams's rule: as little design as possible.

Get hierarchy, spacing and colour from *Refactoring UI*. Group things by Gestalt proximity. It must pass the squint test: blur the page, and the main action still stands out.

Taste belongs to the user. Get it from examples they like, not by guessing. In an existing product, its components and tokens come first.

## How to work

1. **Understand the intent.** What should a visitor understand and do? Ask only what changes the design, offer a suggestion with each question, and confirm your summary before building.
2. **Get the taste from examples.** Ask for two or three sites or screenshots they like. If they have none, build two or three distinct directions behind a switcher ([prototype.md](references/prototype.md)) and let them pick.
3. **Plan the system before code:** colours, type, spacing, radius and layout. Check the plan against the generated defaults in [visual.md](references/visual.md) and change anything that would fit any similar page.
4. **Build section by section** on that system, with real content.
5. **Look at it.** Render it, screenshot it at desktop and phone widths, critique it, and remove one thing. Most design problems are invisible in code.

## References

[visual.md](references/visual.md) holds the core of this skill. Read it in full for any UI work; the others are for specific jobs.

| The task | Read |
| --- | --- |
| Any page, screen or component | [visual.md](references/visual.md) |
| A landing page or marketing site | [landing-page.md](references/landing-page.md), after visual.md |
| A component library or design system | [components.md](references/components.md) |
| Accessibility, forms, focus, or a code review of UI | [web-interface-guidelines.md](references/web-interface-guidelines.md) |
| Stress-testing UI with worst-case data | [break-ui.md](references/break-ui.md), with [break-ui-catalog.md](references/break-ui-catalog.md) |
| Showing several versions to choose from | [prototype.md](references/prototype.md), with [prototype-picker.md](references/prototype-picker.md) |
| A web app that should feel native on a phone | [mobile-native.md](references/mobile-native.md) |
| Anything in Figma | [figma.md](references/figma.md) |
| Any animation | [animation-rules.md](references/animation-rules.md), then [animate-recipes.md](references/animate-recipes.md) for code |
| Animation reasoning, springs, interruptible motion | [emil-design-eng.md](references/emil-design-eng.md) |
| Gestures, drag, sheets and physical motion | [apple-design.md](references/apple-design.md) |

## Before you finish

- The intent is clear in five seconds, with one primary action per screen.
- Every value comes from the planned system or the product's tokens.
- Nothing on the page is one of the generated defaults unless the brief asked for it.
- No explanatory text the context already makes clear. Any explanation left sits in a tooltip or popover ([visual.md → Copy](references/visual.md#copy)).
- Hover, focus, loading, empty and error states exist.
- You looked at it rendered, at desktop and phone widths.

## Sources

Built on Emil Kowalski's design-engineering skills (MIT, `LICENSE`), Anthropic's `frontend-design` skill (Apache-2.0, `LICENSE-frontend-design.txt`) and Vercel's Web Interface Guidelines (MIT, `LICENSE-vercel.txt`). `components.md` is reworked from the HeroUI v3 design principles. `visual.md` also draws on *Refactoring UI*, Matthew Butterick's *Practical Typography* and Paul Bakaus's Impeccable.
