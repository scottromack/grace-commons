---
title: "Bonds: Permission"
nav_order: 4
---

# Bonds: Permission

## Permission

Why a kind: a pattern that gates an action on a standing it does not own, a standing given and taken back with no redeploy, cannot say so with a lock, a key or a journal (their rows, under *What it is*), so permission is written.

Term permission: a subject's standing to take an action of one scope, asked of the atom that holds the standings and answered permitted or denied. The kind has one verb and no more: permitted.

Term permission need fields: subject, the party that calls the gated action; scope, the type of the action scopes its permission checks ask for; actions, the app's actions the need gates (Term closed list), a per-action field (Term per-action field) naming for each action the scopes its permission checks ask for (permission 2), each a word of the type the need names under scope; calls, the permission calls the app makes for it (Term closed list); arms, the permission's answers it reads (Term closed list), a partial failure none of them (Term partial failure).

Term permission offer fields: subject, the subjects a permission check may be asked for; scope, the action scopes a permission check may be asked for; calls, the permission calls offered; arms, every answer each of those calls gives, named per call.

Term permitted: the permission call that asks whether the subject holds the scope, in force as the offer's own rules say.

Term gated action: an action a permission need names under actions.

Term permission check: one permitted call, asked for one gated action under one scope.

Term known caller: of a call of a gated action, the one actor id the app page's Term caller gives the call from the business caller the seam authenticates (Execution Contract Logic confinement 14), one actor id for one business caller, ahead of every permission check; a call to which that Term gives none has no known caller.

A permission need stands on an app's page alone (permission 7), for an action the app gates before it calls an atom's action. An atom's gate on its own call is its admission check, a rule of its offer, the answer it lacks being an input the call takes (Direction 4). An app's gate is no admission check: the app's page offers nothing (Bond 13), so its need's edges run from the page to the offering atoms and none runs to the page (Direction 1). The answer a call gets where a permission check answers denied, and where the call has no known caller, is the app's own, written in its answers (permission 11, permission 12).

```
permission 1: An offer MUST answer permitted ONLY IF the offer's records hold the check's subject with the check's scope in force.
permission 2: A needing atom MUST ask, ahead of EVERY call of a gated action that has a known caller, a permission check for each scope the action is gated on, one at a time in the order the need's actions field names the scopes, AND MUST ask no further check of the call after a permission check answers anything but permitted AND MUST NOT take the action where a permission check answers denied.
permission 3: A needing atom MUST ask a permission check with, as the subject, the known caller of the call the check is asked for.
permission 4: A needing atom MUST NOT read a permission check's answer for a later call of the action AND MUST NOT read one check's answer under a second scope.
permission 5: IF a permission check answers no answer THEN the needing atom MUST NOT take the action the check was asked for.
permission 6: A needing atom MUST NOT take a call of a gated action that has no known caller.
permission 7: A permission need MUST stand on an app's page AND MUST NOT stand on an atom's page.
permission 8: An app whose page carries a permission need MUST declare Term caller on the page.
permission 10: An offer MUST answer denied where the offer's records do not hold the check's subject with the check's scope in force.
permission 11: An app whose page carries a permission need MUST write the answer of EVERY gated action to a call where a permission check answers denied (permission 2).
permission 12: An app whose page carries a permission need MUST write the answer of EVERY gated action to a call that has no known caller (permission 6).
permission 13: An app's page MUST NOT name one action under the actions of two permission needs.
```
