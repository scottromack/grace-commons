---
title: Delegation — history
nav_exclude: true
search_exclude: true
---

# Delegation — history

The dated record of how [Delegation](./delegation.idd) got here, moved out of the spec because a reader does not need it to use the spec today. Everything smaller is in `git log -- library/atoms/delegation.idd`.

## Decisions

- **2026-12-21 — Drafted as the atom by which a person lets a client act for them, within a scope, until they revoke it.** *Chose:* a delegation naming the person, the client's credential id, one scope of the app's scope set and the grant instant, standing granted or revoked; a token record joining a delegation to each capability id minted under it, which answers through its delegation, so one revoke ends every token; a person's list of their own granted delegations alone; a revoke of a delegation not there answering none; the delegations of a client whose credential ends revoked by the key need's on end; every record kept in the database. *Over:* the authorization server's rules kept on Shared Todo's page, or a second atom, Authorization Code, for its records. *Because:* Scott's yes of 2026-12-19 5:05 PM Central (the consent screen, the grant, the list of connected clients, revoke) and the design session of 2026-12-21: OAuth 2.1 is how a delegation is rendered on the web, no part of the atom, and Authorization Code's records are Delegation's.

## Gate history

- last gate: none
