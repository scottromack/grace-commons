---
title: Contact Layer — history
nav_exclude: true
search_exclude: true
---

# Contact Layer — history

The dated record of how [Contact Layer](./contact-layer.idd) got here, moved out of the spec because a reader does not need it to use the spec today. Everything smaller is in `git log -- library/atoms/contact-layer.idd`.

## Decisions

- **2026-11-29 — One root atom every app copies, holding the layout, the page map and the messages.** *Chose:* one atom with three parts, copied down into each app's `.grace/` and pinned to its commit and digest *Over:* an atom per flow, or a root the apps inherit and cannot change *Because:* Scott, 2026-11-28 9:33 to 9:37 AM Central: "one root UX atom that each app inherits"; "I would rather follow the shadcn style of just copying it down"; flows take hints, which "can iterate if needed".
- **2026-11-29 — A page for each read, and the actions on the page of the read they act on.** *Chose:* Page map 2 through 4, a page for each read and for each action that acts on nothing a read answers *Over:* a page for each job *Because:* a job's check is shown by a read's answer, and the to-do app's four jobs all show on its one read, read list; a page for each job would show one list four times. Drafted for Scott's review (unit `atom: Contact Layer, the root every app inherits`).
