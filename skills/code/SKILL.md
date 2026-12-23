---
name: code
description: Use whenever writing, editing, reviewing, testing or structuring code in any language, and before committing.
---

# Code

Write code that is safe first, then easy to read. The next reader is new to this codebase and has the file open for one minute.

The project decides its architecture, style, libraries and lint rules. Follow them, even where you'd choose differently, and leave unrelated code alone. Don't carry one project's lint rules or habits into another. If a project's rule forces worse code, follow it and tell the user.

## Always

These hold in every project, because breaking them causes bugs that nobody sees until later.

- **Know every type.** Data from outside is unknown until it is checked: API responses, JSON, forms, environment variables, files, database rows. Parse it once, where it enters, with the project's schema library. After that, trust the type.
- **Never silence the compiler.** `any`, `as`, `!` and suppression comments hide the bug instead of fixing it. Narrow, parse or change the type. If one is truly unavoidable, tell the user why. `as const` is fine.
- **Make wrong states impossible to write.** Use a union with one shape per state, not one object full of optional fields.
- **Handle every case.** End a switch over a union with a `never` check, so a new case fails the build.
- **Handle every error or let it travel.** Catch only where you can recover, explain it better or report it. Keep the original as the `cause`. Never catch and carry on as if it worked.
- **Never invent data.** A missing required value is a bug to report, not a gap to fill with `"Unknown"` or `0`.
- **Await every promise**, or give background work its own error handling.

Before you write or review TypeScript, read [typescript.md](references/typescript.md). For error classes and async failures, read [errors.md](references/errors.md).

## Use judgement

There are several good answers here. Pick the simplest one that fits this code, and don't ask the user.

- **Class, function or plain data:** choose by what the code has to do, never by habit. [structure.md](references/structure.md) says when each one fits.
- **Files:** keep things that change together in one file. Split when a part has its own reason to change, not to reach one item per file.
- **Helpers:** extract when the name saves the reader work or the logic must stay the same in several places. Otherwise write it where it's used.
- **Shared code:** wait for the third real use. Copying twice is cheaper to undo than the wrong abstraction.
- **Flow:** handle the exceptional case first and return, so the main path stays unindented.
- **Names:** clear where they're used, without repeating what the file or owner already says.

More detail when you need it: [naming](references/naming.md), [helpers](references/helpers.md), [formatting](references/formatting.md), [markup](references/markup.md).

## Comments

Most code needs none. Write one when the next reader would otherwise have to dig through other files, history or outside docs to understand it:

- why the code does something that looks wrong or odd
- a limit from outside, such as an API quirk, a browser bug or a business rule
- a unit, an order or a condition that the types can't show

Put it beside the line it explains, as short as it can be. Leave out anything that repeats the code, describes your edit ("now uses X") or excuses a workaround you could fix. Nothing goes at the top of a file.

Use a doc comment (`/** */`) only when callers need something the name and types can't tell them, such as when it throws. An export doesn't need one just for being exported.

## Before you call it done

- Test behaviour through the public interface. See each new test fail before it passes, so you know it can.
- Run the project's own checks and the real thing. Report what you ran and what you saw, and say what you didn't check.
- Read your own diff. Remove leftovers, unneeded comments and anything that wasn't asked for.
- Commit in the project's format, one change each. If it has none, use Conventional Commits.
