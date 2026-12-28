---
name: design
description: Design or review interfaces, pages, components, Figma files and motion. Use for small layout fixes, mobile behaviour and accessibility too.
---

# Design

Identify what someone needs to do and what gets in their way. Choose the smallest scope that meets the brief.

## Taste

Don't explain the interface with text. Show state through shape, colour or position, and fix confusion with a clearer label. Reuse the components and variants the product already has. Use few borders. Before building anything new, show three previews.

## Existing product

Use the surrounding screens, components and tokens as references. Preserve working behaviour. For a local fix, inspect the affected states and skip unrelated style exploration. In a review, separate observed problems from suggestions.

## New direction

Use supplied examples and [visual guidance](references/visual.md) to plan hierarchy, type, spacing and colour. If taste is unresolved, ask what matters most. Show distinct [prototypes](references/prototype.md) with the same real content outside the project when seeing them would help. Use the [picker](references/prototype-picker.md) for interactive comparisons. Follow ask-first for approval.

## Check the result

Render changes at desktop and phone widths. Inspect screenshots, try the main action with a keyboard and check relevant loading, empty, error and long-content states. Keep essential instructions and errors visible. Remove distractions only when doing so helps the task. State what you couldn't verify.

## Read only what applies

- [Forms, focus and accessibility](references/web-interface-guidelines.md), [components](references/components.md), [landing pages](references/landing-page.md) or [Figma](references/figma.md).
- [Mobile](references/mobile-native.md), [gestures](references/apple-design.md), [stress tests](references/break-ui.md) and [test data](references/break-ui-catalog.md).
- [Motion](references/animation-rules.md), [implementation examples](references/animate-recipes.md) and [springs and interruption](references/emil-design-eng.md).

## Sources

Built on Emil Kowalski's design-engineering skills (MIT, `LICENSE`), Anthropic's `frontend-design` skill (Apache-2.0, `LICENSE-frontend-design.txt`) and Vercel's Web Interface Guidelines (MIT, `LICENSE-vercel.txt`). `components.md` is reworked from the HeroUI v3 design principles. `visual.md` also draws on *Refactoring UI*, Matthew Butterick's *Practical Typography* and Paul Bakaus's Impeccable.
