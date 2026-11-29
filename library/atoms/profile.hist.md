---
title: Profile — history
nav_exclude: true
search_exclude: true
---

# Profile — history

The dated record of how [Profile](./profile.idd) got here, moved out of the spec because a reader does not need it to use the spec today. Everything smaller is in `git log -- library/atoms/profile.idd`.

## Decisions

- **2026-11-29 — Drafted as the atom that holds who a person is to other people: an email and an optional user name under the actor id.** *Chose:* one profile per actor id and at most one per email, the email trimmed and lowered A to Z on every path and never changed, an optional user name with a default cap of 64 code points, never unique, and a display name that falls back to the email; five actions, create, set user name, read profile, find by email and destroy, and a destroy that erases every version so the email is free again. *Over:* a change-email action, a unique user name, or a profile id of its own. *Because:* Scott passed the sketch on 2026-11-29 at 11:24 AM Central ("sure"): "if it is possible to constrain the email input to lowercase life is easier?", "user may paste it in...", "change their email no", "Email is the identity but an optional User Name field can be added by user.", "Delete then they simply start over?". The Grace connector's find over the library named no pattern keeping a person's email and name (Party Identity keeps a legal name for identity proofing and no email).
- **2026-11-29 — The destruction is offered as a follow-up, not needed.** *Chose:* a follow-up offer, after Destroy, answering destroyed, carrying the actor id, and a Composition note that a pattern keeping destructions records this one in Destroy's transaction. *Over:* an erasure need on this atom. *Because:* no bond kind lets an atom need another to record its destruction: a follow-up's need names an action of the needing atom's own (Bonds, *Follow-up*), so the need belongs on Erasure Tombstone, which declares no bond yet, and this atom offers the answer it would follow.
