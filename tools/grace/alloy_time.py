#!/usr/bin/env python3
"""The time-model printer: from an atom's resolved rules, an Alloy 6 model of its records over time, with the rules
that compare states across time stated as temporal assertions (unit `proof: generated Alloy 6 time models catch Task's
three missed twins`). Nothing in the model is written by hand: every
signature, step and assertion is printed from the page's own lines, and a rule or phrase the printer has no form for is
reported, never filled in.

    python3 tools/grace/alloy_time.py library/atoms/task.idd [--out <file.als>] [--plant <fault>] [--steps N]
                                      [--scope N] [--json] [--plants]

What it reads: group.py's grouping (each action's signature and its effect rules), resolve.py's shapes for those rules,
and the page's Term lines for a set an effect's condition names (Term active set). What it prints:

- one signature for the record (`Identity 1: The atom MUST identify a <record> by the <key>`), with a `var` relation
  for its key and for each field a stated rule or a printed condition reads; a field of an instant is printed as the
  set of records that carry one, since a condition reads only whether it is there (Term removed: carrying a removal
  instant); a field no stated rule and no printed condition reads is left out, and named in the report;
- the store as a `var` set of records, and the seam's allocation as a `var` set of keys (`Identity 2: The host MUST
  allocate a <key> for [<Action>] at the atom's seam`): an allocation takes a key the seam has never allocated
  (Execution Contract Logic confinement 16: an id the host allocates is supplied to one call);
- one step per action that writes, printed from its effect shapes: `record EXACTLY ONE <record>` under its condition
  (where the condition does not hold the call writes nothing), `give <field> <input>`, `stand the <record> in
  <member>`, `stamp <field> from the injected now`, `replace <field> with blank | <normalized input>`, and `take out
  EVERY <record> carrying <input>`; the journal's `append` and the event's `carry` write no record and are not
  printed; a call whose key addresses no record in the store writes nothing (the refusal not-known writes nothing);
  every other guard is left out, which lets more calls write than the page does, so an assertion that holds holds of
  the page's steps too, and a counterexample is read against the page before it is reported;
- the rules over time (three forms from Task; the rest added by `proof: generated checks for List`):
    `The atom|host MUST NOT reuse a <key>`: a key that enters the store was never carried by a record in it;
    `[<Action>] MUST NOT take a <key> from the business caller`, and `[<Action>] MUST give the <record> the <key> the
      host allocated for the call`: the key of a record <Action> records is the one the seam allocates in that step;
    `The atom MUST NOT identify a <record> by the <field>`: a record that enters the store does not take the key of a
      record that carried a matching <field> in the store before;
    `A <key> MUST NOT name two <record> records`: no two records the store holds carry one key, and a key that enters
      the store was never carried before;
    `A <key> a deleted <record> carried MUST NOT name a <record> again`, and `The atom MUST NOT take a deleted
      <record> back`: a key whose record leaves the store is carried by no record in it ever after (a record is its
      key, Identity 1, so a record back is its key back);
    `A <record>'s <field> MUST NOT change between two versions of the <record>`: two records carrying one key in two
      states one after the other carry one <field>;
    `An action MUST NOT change a <record>'s <key>`, `A <key> MUST NOT change` and `The atom MUST NOT reassign a <key>`:
      a record the store holds in two states one after the other carries one key in both;
  and, added by `proof: generated checks for Event Log`, the rules of every state the steps reach and of the log:
    `The host MUST allocate a <key> at the atom's seam` (naming no action): the seam allocates for every action that
      records one, and the key of a record that enters is the one the seam allocates in that step;
    `EVERY <record> MUST carry <field>, ... and <field>`: in every state each held record carries each field;
    `Two [distinct] [landed] <record>s [of one <field>] MUST NOT share a <field>`, and `Two <record>s one <x> carries
      MUST NOT share a <field>`: in every state no two held records (of one <field>) carry one <field>;
    `A [landed] <record> MUST carry a <number> above EVERY <number> landed earlier in the <record>'s <field>`: a record
      that enters carries a number above every one a record of its <field> carried in the store before;
    `A <record> in the <x> MUST remain in the <x> ...` and `The atom MUST NOT remove | erase | prune a <record>`: no
      held record leaves the store;
    `EVERY <value set> of a [landed] <record> MUST NOT change` (Term <value set>: a | b | ...): a record held in two
      states one after the other carries one value of each field the set names;
    `The atom MUST NOT append | record two <record>s in one call to [<Action>]`: a step records one record at most;
    `The <log> MUST carry <field>`, `The <log> MUST carry the <field> of EVERY <per> a [landed] <record> carries`,
      `The <log> MUST begin the <field> of EVERY <per> at one`: the log (a type other than the record's whose fields
      the rules name as `The <its last word> MUST`, Event Log's `the log`) carries the field in every state, carries
      the field kept per the <per> of every held record, and the first record that enters carrying a <per> carries
      the record field the log field names (Term next sequence number: `the sequence number the next event landed in
      the stream carries`) at one.
  A field whose Term is an integer (Term sequence number), or a log field that names one, is an Int; the checks then
  widen the integers to hold steps + 2.
  A rule the one-call printer (rocq_statements.py) leaves, by resolve.py's verdict, that no form matches is reported
  under `no form` (the identity and seam rules the model is built from aside, and the Checks, which restate rules).
- an action the seam allocates a key for whose effect gives the record that key records one record (List's [Make
  List]); `give` or `replace` of a carried field takes the input the call carries (List's [Rename List], Task's
  [Move]); `take out the <record>` takes out the record the call's key addresses (List's [Delete List]); an action
  whose writes touch only fields the model leaves out is still a step, its record keeping every carried field; a
  field a recording step gives no value is reported under `fields left free`. Added by Event Log's unit: an input of
  the call named as a field of the record, given it by no effect, is that field (`append(data)`); a value the seam
  supplies for the call (`the supplied stream`) is one more input of the step; `give <field> the supplied <x>` takes
  it; `stamp` of a value field gives some value (the injected now is the host's); `record ... the event carrying the
  <log field> of the supplied <per>` reads the log; `replace the <log field> of the supplied <per> with the
  <derived>` writes the log by the derived term's expression (Term following sequence number: `(next sequence number
  + 1)`), every other value kept (State 10's frame); the log's fields a fresh log carries are those `The deployment
  MUST supply the <field> of EVERY <log> instance`, and a stream with no row yet begins where `The log MUST begin`
  says.

`--plant <fault>` prints the model with one planted fault, written against the page's rule of the form it breaks
(`--plants` lists the plants a page takes, each with that rule):
    identify-by-description  (identify) [Add] records the new task under the key of a task in the store that carries
                             the description, a removed one included (the twin task-buggy-add-reuses-deleted-id);
    take-caller-key          (caller) the allocating action takes a key input from the caller and records under it,
                             allocating nothing (the twin task-buggy-add-takes-caller-id);
    reuse-freed-key          (reuse) the seam allocates a key no record in the store carries, rather than one it never
                             allocated (the twin task-buggy-add-reuses-freed-id);
    rewrite-key              (key fixed) the first step that writes an addressed record writes it under another key,
                             one no record in the store carries (Task: [Edit], as task-buggy-edit-renumbers);
    change-fixed-field       (field fixed) the first step that writes an addressed record changes the field the rule
                             fixes (List: [Rename List] changes the author).
  Added by `proof: generated checks for Event Log`, each for the twin of that atom it names (event-log-buggy-<x>):
    mint-key                 (seam) the allocating step records under a key it picks itself, allocating nothing
                             (id-minted);
    unstamped                (carry every) a stamp of a value field gives none (instant-unstamped);
    drop-log-field           (log carries) the recording step leaves the log without the field (name-dropped);
    drop-per-row             (log carries per) the step leaves the log no value for the supplied <per> (next-dropped);
    begin-at-zero            (begin at) a <per> with no value yet begins at zero (begins-at-zero);
    not-raised               (share) the step writes back the log value it read (next-not-raised);
    falls                    (above earlier) the step writes the log value less one (next-falls);
    reset-per-row            (above earlier) a step of its own, a restart, loses the log's values kept per a field
                             while the records stay (event-log-buggy.tla);
    forget-allocation        (reuse) a step of its own, a restart, loses the seam's allocation (event-log-buggy-eid.tla);
    remove-record            (remain) a step of its own takes a held record out (event-log-buggy-remove.tla);
    edit-field               (fields fixed) a step of its own changes a held record's first carried field, an edit
                             surface (no twin; for the form);
    two-per-call             (one per call) the recording step records a second record (no twin; for the form).
  rewrite-key takes a step of its own the same way where no step of the page writes an addressed record.

A page whose record is keyed by several fields and kept in a run (`For each <x>, the atom MUST hold ONE <group>, the
<field>s running from the first <field> to the last with none missing`: Ordering 1) is printed by build_run instead
(unit `proof: generated checks for Ordering`): the record and its group by their Identity rules, the run's field an
Int, each step renumbering the groups it touches by rank, and six forms over time (build_run's docstring). Its plants
(RUN_PLANTS, each for the form it breaks): place-at-top, no-close and move-past-last (the run); place-twice (share,
within one group); place-unplaced (carry every); move-swaps and reverse-close (the order a move, or a remove, keeps);
take-other-groups (a step given a group key writes only that group).

A page whose record stands in a lifecycle (`EVERY <record> MUST stand in EXACTLY ONE OF <a>, <b>`: Permissions State 1)
is printed by build_lifecycle (unit `proof: generated checks for Permissions`): the member field a set of members, the
instants two rules order read off one clock that never goes back, the recording step under its `no <member> <record>
matches the <pair>` condition, the addressed step under its member guard, and thirteen forms over time beside build's
(build_lifecycle's docstring). Its plants (LIFE_PLANTS) are named for the twins whose faults they are
(permissions-buggy-<name>): permissions-buggy (stand one of); grant-status-unwritten, grant-id-unwritten,
revoke-fields-dropped (carry every); revoke-unstamped (a member carries); revoke-restamps-grant, grant-held-restamps
(recorded fields fixed); grant-held-recorded, grant-held-records, grant-guard-outside-transaction (held once);
grant-id-from-pair (identify); grant-reactivates (no move); grant-rounds-up, revoke-backdated (precede);
read-purges-revoked, revoke-deletes (remain); revoke-reissues-id (key fixed); revoke-by-subject (not in bulk).

Grown by `proof: generated checks for Session`, each piece taken only where the page says it, so the earlier pages print
as before: a field named with an article (`EVERY session MUST carry a session id`) is the field; the key the host
allocates as the digest of what it allocates (`[Issue] MUST give the session the session token digest of the session
token the host allocates`) makes [Issue] the allocating action; a field the host allocates beside the key (`the
session id the host allocated for the call`) is one no record held has carried; `give the <record> the <input> the
call carries [as the <field>]` gives it, on the recording or the addressed step; where a rule says a stood record
carries a field `that DOES NOT EQUAL blank`, an input a guard `IF [...AND] <input> EQUALS blank THEN ... answer`
refuses is read as none where blank, carried on one Call each step, and the step writes only where it is carried;
which action stood a record in a member (`A session [Revoke] stood in revoked MUST carry ...`) is kept as the model's
history (stood_by); a member a rule says no record carries stored (`A session MUST NOT carry a stored expired status`)
joins the enum; and `[A] MUST stand in <member> EVERY <member> <record> that carries the <input>` is a bulk step (Revoke
Sessions For Credential). Its forms: reuse (a key that enters was never carried before), host fresh (Invariant 7.2),
allocated of (Operation 58), allocated field (Identity 13, 14, Operation 62), stood carries and stood one field (State
4, 17, Invariant 8.2, 8.3), member carries for `EVERY <member> <record>` (Invariant 8.1), no move out (State 10,
Invariant 5.1), remain for `remove ... from the database` and `a removal surface` (State 11, Invariant 9.1), count kept
(Invariant 9.2), key fixed for `MUST NOT change a <key>` (Identity 6), recorded fixed for `MUST NOT change a recorded
<field>` (Invariant 2.1), only writes (Invariant 1.2: the revocation fields read as the ones State 4 lists), per call
(Concurrency 4), not propagate (Non-goal 14: a step addressing one record by its key cancels one at most), no lapse
write (Expiry 2, Invariant 12.3: every step is an action's call or writes nothing) and no stored (Invariant 12.1). Its
plants are Session's own table (SESSION_PLANTS, LIFE_PLANTS_OF), each named for a session-buggy-<name> twin.

Grown by `proof: generated checks for Actor Identity`, on build's page (an attestation stands in one member and no
lifecycle), each wording taken only as that page words it, so the earlier pages print as before: the allocation `at the
atom's seam on [Attest]` (seam), `The business caller MUST NOT supply an <key> to [A]` (caller), `identify ... by
<field>` with no article (identify), `EVERY <field set> of a recorded <record> MUST NOT change` (fields fixed), `MUST NOT
delete` and `a deletion surface` (remain), `[A] MUST record EXACTLY ONE <record> per admitted <call>` (one per call),
`The deployment MUST supply at the seam on [A] an <key> no <record> has carried` (reuse); an input named apart from the
field it is recorded as (`action ref`, the action reference) and the proof the deployment supplies are the step's
inputs; a record effect of the page's other record (Mint Actor Id's actor) is left out of the model and reported. Its
plants are the page's own table (ACTOR_IDENTITY_PLANTS, PLANTS_OF), each named for an actor-identity-buggy-<name>
twin and mapped to build's plant, with recycle-held-key (the seam may hand out a key a held record carries) its own.

Grown by `proof: generated checks for Profile`, on build's page, each wording taken only as that page words it, so the
earlier pages print as before: `An action MUST NOT change a <record>'s <field>` for a field other than the key (field
fixed: Profile 3, 5), `Two <record> records MUST NOT share an <field>` (share: Invariant 1.1, 1.2), a list joined by AND
in capitals (`owner, email AND creation instant`, State 1); `EVERY <record> MUST carry an <field> that ... | with ...`
is what a value is, which the model's values do not hold, and is reported under no form (the one-call printer states
it). The key the calls carry under another name (`the actor id as the profile's owner`) is the step's key, and a
recording step that carries it records under it, no seam allocating one; its refusals `IF a <record> carries the
<input> ...` (Operation 4, 5) are the step's guard, the model's values standing for normalized forms; `give the
<record> the normalized <input>` gives the input; `[A] MUST identify` is a lookup, no write; `erase EVERY version of the
<record>` takes the addressed record out. Its plants are the page's own table (PROFILE_PLANTS, PLANTS_OF): Profile has no
twin, so faults of its own stand in, mapped to build's plants, with drop-guard (the recording step leaves out one of
those refusals) its own.

A page one of whose actions replaces the record it addresses by a successor it records (the action's effect rules name
the prior and the successor: Credential's [Rotate], Operation 35 to 39) is printed by build_chain instead (unit `proof:
generated checks for Credential`): the record by its Identity rule, its key the id material the seam supplies, its
member field the members Term <field> lists, with a member a rule forbids storing (State 6: expired), every other field a
value; the recording, replacing and addressed steps; and the forms over time chain_forms reads, each for its wording on
that page (build_chain's docstring). No clock is kept, so a window reading (Term live, lapsed) is left out of a guard and
reported, and a rule that reads one (Invariant 2.1) is reported under no form. Its plants are the page's own table
(CREDENTIAL_PLANTS, CHAIN_PLANTS_OF), each named for a credential-buggy-<name> twin.

A page one of whose actions writes the record it addresses as the old and records the new in the same step (the
resolver's roles old and new: Assignment's [Reassign], Operation 18, 19, 30b, 38), whose Term terminal <field> lists the
members no action moves a record out of, is printed by build_handoff (unit `proof: generated checks for Assignment`):
the record by its Identity rule, its key from the seam, its member field a set of members (State 1 a rule the model
states), each stamp an Int off one clock that never goes back, and the call each step made (its action, the records it
addressed, the task and assignee a holding it began is for, its now), which the rules over the calls made read
(Invariant 7.2, 9.1, 9.2); the recording, addressed, by-input and handing steps, and the forms handoff_forms reads,
each for its wording on that page (build_handoff's docstring). Its plants are the page's own table (ASSIGNMENT_PLANTS,
HANDOFF_PLANTS_OF), each named for an assignment-buggy-<name> twin.

A page whose record is resolved at most once, by one of the actions Term resolving write lists, to a member Term stored
terminal lists (Invitation: accepted, declined or revoked; Term resolution field the fields a resolving write records)
is printed by build_resolution (unit `proof: generated checks for Invitation`): the record by its Identity rule, its key
the digest of the token material the seam supplies and never one a record held before, the field the host allocates
for the recording action (the invitation id) likewise, its member field with the member a rule says is never stored
(State 7: expired) among its values, each instant an Int off one clock that never goes back, the window a Term reads
(Term lapsed: now not before the expiry instant), the lifespan bounds and default lifespan the deployment declares, which
action stood a record in its member, and the call each step made; the recording, resolving and bulk steps, and the
forms resolution_forms reads, each for its wording on that page (build_resolution's docstring). Its plants are the
page's own table (INVITATION_PLANTS, RESOLUTION_PLANTS_OF), each named for an invitation-buggy-<name> twin.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from resolve import old_definition  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

# a plant: the form of the rule it breaks (the page's rule of that form is named in the model's head)
PLANTS = {
    "identify-by-description": "identify",
    "take-caller-key": "caller",
    "reuse-freed-key": "reuse",
    "rewrite-key": "key fixed",
    "change-fixed-field": "field fixed",
    # added by `proof: generated checks for Event Log`, each for the twin of that atom named
    "mint-key": "seam",                 # event-log-buggy-id-minted
    "unstamped": "carry every",         # event-log-buggy-instant-unstamped
    "drop-log-field": "log carries",    # event-log-buggy-name-dropped
    "drop-per-row": "log carries per",  # event-log-buggy-next-dropped
    "begin-at-zero": "begin at",        # event-log-buggy-begins-at-zero
    "not-raised": "share",              # event-log-buggy-next-not-raised
    "falls": "above earlier",           # event-log-buggy-next-falls
    "reset-per-row": "above earlier",   # event-log-buggy.tla (a restart loses the next sequence numbers)
    "forget-allocation": "reuse",       # event-log-buggy-eid.tla (a restart loses the allocation)
    "remove-record": "remain",          # event-log-buggy-remove.tla
    "edit-field": "fields fixed",       # no twin: an edit surface (State 9), for the form
    "two-per-call": "one per call",     # no twin: two records in one call (Non-goal 15), for the form
}

# a plant on a page that keeps its records in a run (build_run): the form of the rule it breaks
RUN_PLANTS = {
    "place-at-top": "run",              # a record enters at the first place, the others not moved down
    "place-twice": "share",             # the record step records again where the call's key has a record
    "place-unplaced": "carry every",    # the record enters carrying no place
    "no-close": "run",                  # no step renumbers the rest of a group
    "move-past-last": "run",            # a move takes a destination one past the last place
    "move-swaps": "order kept",         # a move swaps the record with the one at the destination
    "reverse-close": "order kept",      # a take out renumbers the rest of the group in reverse
    "take-other-groups": "own group",   # a take out by the call's key takes the record of every group
}

# a plant on a page whose records stand in a lifecycle (build_lifecycle, added by `proof: generated checks for
# Permissions`), each named for the twin of that atom whose fault it is (permissions-buggy-<name>, or the plain
# permissions-buggy.als): the forms of the rules it breaks
LIFE_PLANTS = {
    "permissions-buggy": ("stand one of",),                  # [Revoke] leaves the record active beside revoked
    "grant-status-unwritten": ("carry every",),              # the recording step writes no status
    "grant-id-unwritten": ("carry every",),                  # the recording step writes no key
    "revoke-fields-dropped": ("carry every",),               # [Revoke] writes the patch as the record
    "revoke-unstamped": ("member carries",),                 # [Revoke] stamps no revocation instant
    "revoke-restamps-grant": ("recorded fixed",),            # [Revoke] restamps the grant instant (.als and .tla)
    "grant-held-restamps": ("recorded fixed",),              # [Grant] over a held pair restamps the held grant
    "grant-held-recorded": ("held once", "set held once", "in all"),   # [Grant] records with no read of the pair
    "grant-held-records": ("held once", "set held once", "in all"),    # the same fault, the TLA+ twin
    "grant-guard-outside-transaction": ("held once", "set held once", "in all"),  # the guard read a step early
    "grant-id-from-pair": ("identify",),                     # the key computed from the pair
    "grant-reactivates": ("no move",),                       # [Grant] brings a revoked grant over the pair back
    "grant-rounds-up": ("precede",),                         # the grant instant one after now
    "revoke-backdated": ("precede",),                        # a revocation instant at or before now, any
    "read-purges-revoked": ("remain",),                      # a read takes the revoked records out
    "revoke-deletes": ("remain",),                           # [Revoke] takes the record out
    "revoke-reissues-id": ("key fixed",),                    # [Revoke] re-keys the record under a fresh key
    "revoke-by-subject": ("not in bulk",),                   # [Revoke] withdraws every grant of the subject
}

# Session's plants (unit `proof: generated checks for Session`), each named for the twin of that atom whose fault it is
# (session-buggy-<name>.als or .tla): the forms of the rules it breaks. A page's plants are its own table
# (LIFE_PLANTS_OF), since two atoms' twins share names (revoke-unstamped, revoke-deletes) and a name is one fault.
SESSION_PLANTS = {
    "issue-drops-issuer": ("carry every",),                  # the recording step writes no issued by reference
    "issue-principal-unguarded": ("carry every",),           # a blank principal reference recorded (Operation 4 dropped)
    "issue-issuer-unguarded": ("carry every",),              # a blank issued by reference recorded (Operation 5 dropped)
    "issue-no-default": ("carry every",),                    # no expiry instant where the call supplies no duration
    "issue-mints-token": ("allocated of",),                  # the step picks its own digest, the seam's not taken
    "issue-schedules-revocation": ("member carries not",),   # [Issue] stamps a revocation instant at the deadline
    "issue-upserts-principal": ("per call", "recorded fixed"),  # [Issue] overwrites the principal's active session
    "host-recycles-token": ("reuse", "host fresh", "share"),  # the seam hands out a digest a revoked session carries
    "revoke-adds-revoked": ("stand one of",),                # [Revoke] adds revoked beside active
    "revoke-keeps-active": ("member carries not",),          # [Revoke] writes the revocation fields, the status kept
    "revoke-stores-expired": ("stand one of", "no stored"),  # [Revoke] of a lapsed session stores expired
    "revoke-unstamped": ("stood carries", "member carries"),  # [Revoke] stamps no revocation instant
    "revoke-actor-unguarded": ("stood carries",),            # a blank revoked by reference recorded (Operation 25 dropped)
    "revoke-reason-unguarded": ("stood carries",),           # a blank reason recorded (Operation 26 dropped)
    "revoke-by-principal": ("not propagate",),               # [Revoke] cancels every active session of the principal
    "revoke-deletes": ("remain", "count kept"),              # [Revoke] takes the session out
    "revoke-rotates-token": ("key fixed",),                  # [Revoke] rotates the digest to a fresh one
    "revoke-toggles": ("no move out",),                      # [Revoke] of a revoked session puts it back in active
    "read-materializes": ("no stored", "stand one of"),      # [Read] stores the expired it derives
    "tick-expires": ("no lapse write", "no stored", "stand one of"),  # the clock reaching a deadline stores expired
    "validate-slides": ("recorded fixed",),                  # [Validate] pushes the expiry instant on
}
LIFE_PLANTS_OF = {"session": SESSION_PLANTS}

# Actor Identity's plants (unit `proof: generated checks for Actor Identity`), on build's page (its record stands in one
# member, attested, and no lifecycle): each named for the twin of that atom whose fault it is
# (actor-identity-buggy-<name>.tla), as (build's plant, the field it reads or None). recycle-held-key is this table's
# alone: the seam hands out a key a held record carries.
ACTOR_IDENTITY_PLANTS = {
    "attest-upserts-by-action": ("identify-by-description", "action reference"),   # a second attest of an action writes over the first
    "attest-upserts-by-actor": ("identify-by-description", "actor reference"),     # an actor's second attest writes over the first
    "attest-upserts-by-instant": ("identify-by-description", "attestation instant"),  # a second attest at one instant writes over
    "attest-mints-id": ("mint-key", None),               # the step picks its own key, the seam's not taken (the .als twin)
    "host-recycles-id": ("recycle-held-key", None),      # the seam hands out a key a held attestation carries
    "verify-drops-unknown-actor": ("remove-record", None),  # [Verify] takes an attestation out
}
# Profile's plants (unit `proof: generated checks for Profile`): Profile has no buggy twin, so faults of its own stand in,
# each named for the QuickChick plant of the same fault where there is one (demos/todo/profile/proof/checks/plants.py),
# as (build's plant, the field it reads or None). drop-guard is this table's alone: the recording step leaves out the
# page's refusal of a call whose input a held record carries in that field (Operation 4, 5).
PROFILE_PLANTS = {
    "create-twice": ("drop-guard", "owner"),                         # [Create] makes a second profile for one owner
    "create-email-taken-unchecked": ("drop-guard", "email"),         # [Create] takes an email a held profile carries
    "name-changes-email": ("change-fixed-field", "email"),           # [Set User Name] changes the email
    "name-restamps": ("change-fixed-field", "creation instant"),     # [Set User Name] stamps the creation instant again
    "name-rekeys": ("rewrite-key", None),                            # [Set User Name] writes the profile under another owner
}
PLANTS_OF = {"actor-identity": ACTOR_IDENTITY_PLANTS, "profile": PROFILE_PLANTS}
# Credential's plants (unit `proof: generated checks for Credential`), on build_chain's page (a credential replaced by a
# successor): each named for the twin of that atom whose fault it is (credential-buggy-<name>.als, or .tla; `buggy` the
# plain credential-buggy.tla), as the forms of the rules it breaks and, where one form holds several of the page's
# rules, the rules of it the fault breaks (by label: the page's own table).
CREDENTIAL_PLANTS = {
    "id-reused": ("share",),                                   # the successor takes the prior's key, the link the fresh one
    "revoke-rotated": ("terminal kept",),                      # [Revoke] reads no stored member: a rotated one revoked
    "revoke-unstamped": ("member carries", "Invariant 9.3"),   # [Revoke] stamps no revocation instant
    "revoke-unstood": ("member carries no",),                  # [Revoke] records the revocation, the member kept
    "rotation-unstamped": ("member carries", "State 3"),       # [Rotate] stamps no rotation instant on the prior
    "successor-pair-unset": ("successor carries",),            # the successor's pair left free
    "successor-unrecorded": ("names one",),                    # no successor recorded, the link written
    "blank-reason": ("member carries not blank", "Invariant 9.2"),   # [Revoke] admits a blank reason
    "blank-revoker": ("member carries not blank", "Invariant 9.1"),  # [Revoke] admits a blank revoked by reference
    "buggy": ("member carries", "names one", "State 3", "Invariant 7.1"),  # [Rotate] writes no link on the prior
    "stored-expiry": ("no stored",),                           # a sweep stores expired on a lapsed credential
}
CHAIN_PLANTS_OF = {"credential": CREDENTIAL_PLANTS}
# Notification's plants (unit `proof: generated checks for Notification`), on build_terminal's page (a record ended by one
# of several terminal transitions): each named for the twin of that atom whose fault it is (notification-buggy-<name>.tla
# or .als; `buggy` the plain notification-buggy.als), as the rules it breaks, by label (the page's own table)
NOTIFICATION_PLANTS = {
    "create-accepts-blank": ("State 2", "Invariant 9.3"),                          # a blank recipient recorded as none
    "create-leaves-id-blank": ("Identity 2", "State 2", "Invariant 5.1", "Invariant 9.3"),  # no id written
    "create-reopens": ("Invariant 2.2", "State 9"),                                 # a failed record stood pending again
    "create-stamps-caller-instant": ("State 7", "Invariant 8.1", "Invariant 8.2", "Invariant 8.3"),  # any instant
    "deliver-refused-restamps": ("Invariant 1.2",),                                # a refused deliver restamps
    "deliver-rewrites-creation": ("Invariant 1.1",),                               # deliver restamps the creation instant
    "deliver-stamps-transport-instant": ("State 8", "Invariant 8.1"),              # any delivery instant
    "deliver-status-lost": ("State 6", "Invariant 4.2"),                           # deliver stamps, the status kept
    "expire-deletes": ("State 10", "Invariant 9.1", "Invariant 9.2"),             # expire takes the record out
    "expire-stamps-window-instant": ("State 8", "Invariant 8.3"),                  # any lapse instant
    "expire-stands-failed": ("State 4", "Invariant 4.6"),                          # expire stands the record failed
    "fail-after-delivered": ("Invariant 2.3", "State 9"),                         # fail admits a delivered record
    "fail-reads-as-expired": ("State 5", "Invariant 4.4"),                         # fail stands the record expired
    "fail-stamps-transport-instant": ("State 8", "Invariant 8.2"),                  # any failure instant
    "id-from-content": ("Identity 5", "Identity 6", "Identity 7", "Invariant 6.1"),  # the key of a held record's content
    "pending-for-sweeps": ("Non-goal 15",),                                        # a read expires pending records
    "no-pending-guard": ("Invariant 2.3", "State 9", "Invariant 1.2"),            # no pending guard on the terminal steps
    "payload-rewritten": ("Invariant 1.1", "Payload retention 1"),                 # deliver rewrites the payload
    "stray-timestamps": ("State 6", "Invariant 4.2", "Invariant 4.4", "Invariant 4.6"),  # stamps on, the status kept
    "buggy": ("Invariant 4.2", "Invariant 3.1"),                                   # fail, expire stamp a delivery instant
}
TERMINAL_PLANTS_OF = {"notification": NOTIFICATION_PLANTS}
# Assignment's plants (unit `proof: generated checks for Assignment`), on build_handoff's page (a record ended by a recall,
# or handed on by a call that records its successor): each named for the twin of that atom whose fault it is
# (assignment-buggy-<name>.als; `buggy` the plain assignment-buggy.tla; the twins retired 2026-12-23 at parity, and git
# holds them), as the rules it breaks, by label (the page's
# own table)
ASSIGNMENT_PLANTS = {
    "assignee-copied": ("Invariant 9.1",),                                   # the new holder's assignee is the old's
    "id-minted": ("Identity 2", "Invariant 5.1"),                            # [Assign] picks its own key, none allocated
    "id-reused": ("Identity 2", "Invariant 5.1", "Invariant 6.1"),           # the new record takes the old one's key
    "instant-copied": ("Operation 30b", "Invariant 9.2"),                    # the new record takes the old's instant
    "old-left-active": ("Invariant 1.1", "Invariant 7.2"),                   # [Reassign] leaves the old in its status
    "recall-backdated": ("State 6", "Invariant 8.1"),                        # any recall instant, the caller's
    "recall-misfiled": ("State 3", "State 6", "State 15"),                   # [Recall] stamps the transfer instant
    "state-added": ("State 1", "State 14"),                                  # [Recall] adds recalled beside active
    "task-not-carried": ("State 2", "Invariant 9.1"),                        # the new record carries no task reference
    "transfer-backdated": ("State 7", "Invariant 8.2"),                      # any transfer instant, the caller's
    "transfer-unstamped": ("State 4", "State 7"),                            # [Reassign] stamps no transfer instant
    "buggy": ("Invariant 1.1",),                                             # [Reassign] in two steps, the new first
}
HANDOFF_PLANTS_OF = {"assignment": ASSIGNMENT_PLANTS}
# Invitation's plants (unit `proof: generated checks for Invitation`), on build_resolution's page (a record resolved at
# most once, by a resolving write, to a stored terminal): each named for the twin of that atom whose fault it is
# (invitation-buggy-<name>.als or .tla; `buggy` the plain invitation-buggy.tla; the twins retired 2026-12-23 at parity,
# and git holds them), as the rules it breaks, by label (the
# page's own table). Five twins are no fault of a step: bare-resolved and lapse-as-resolved (what a refusal names),
# derivation and terminal-lapse (what a read derives) and lapsed-admitted (a guard no rule over time reads, Operation
# 20); the one-call printer's statements take them (demos/todo/invitation/proof/checks/plants.py).
INVITATION_PLANTS = {
    "accept-unstamped": ("State 3",),                                         # [Accept] records no acceptance instant
    "accept-unstood": ("State 6", "Invariant 2.2"),                           # [Accept] leaves the invitation pending
    "blank-identity": ("State 3", "Invariant 3.1"),                           # [Accept] admits no accepting identity
    "blank-reason": ("State 5", "Invariant 8.2"),                             # [Revoke] admits no reason
    "blank-revoker": ("State 5", "Invariant 8.1"),                            # [Revoke] admits no revoked by reference
    "decline-unstamped": ("State 4",),                                        # [Decline] records no declination instant
    "no-default-admitted": ("State 1", "Invariant 9.1"),                      # no lifespan, no expiry instant
    "re-resolved": ("Invariant 2.1", "Invariant 2.2", "Invariant 5.1"),       # no stored-terminal guard on the writes
    "revoke-unstamped": ("State 5", "Invariant 8.3"),                         # [Revoke] records no revocation instant
    "token-folded": ("Invariant 11.1",),                                      # the writes look the digest up folded
    "stored-expiry": ("State 7", "Invariant 12.1"),                           # a sweep stores expired once a window closes
    "buggy": ("Invariant 2.1", "Invariant 2.2"),                              # [Accept] drops the pending guard
}
RESOLUTION_PLANTS_OF = {"invitation": INVITATION_PLANTS}
# added by `proof: generated checks for Favorite`, each named for the favorite-buggy-<name> twin whose fault it is
FAVORITE_PLANTS = {
    "mark-normalizes-item": ("Identity 4",),                                  # [Mark] records the item reference folded
    "remark-fields-dropped": ("State 1",),                                    # a re-mark writes no first marked instant
    "remark-records-anew": ("Invariant 1.1",),                                # [Mark] looks for a marked favorite only
    "remark-restamps": ("Invariant 2.1",),                                    # a re-mark stamps the instant again
    "unmark-adds-status": ("State 2",),                                       # [Unmark] adds unmarked beside marked
    "unmark-case-folded": ("Identity 3", "Identity 5"),                       # [Unmark] finds the favorite folded
    "unmark-removes": ("State 3",),                                           # [Unmark] takes the favorite out
    "unmark-upsert-case-folded": ("Invariant 2.2", "Invariant 2.3"),          # folded, and the call's spelling written
}
TOGGLE_PLANTS_OF = {"favorite": FAVORITE_PLANTS}
# added by `proof: generated checks for Due Date`, each named for the rule it breaks (Due Date has no buggy twin; the
# same names as demos/todo/due-date/proof/checks/plants.py where QuickChick plants the same fault)
DUE_DATE_PLANTS = {
    "set-normalizes-reference": ("Identity 2",),                              # [Set] records the item reference folded
    "set-compares-normalized": ("Identity 3",),                               # [Set] finds the due date folded
    "set-rekeys": ("Invariant 2.1",),                                         # a move gives the due date a folded reference
    "set-range-unchecked": ("Invariant 3.1",),                                # [Set] admits a day out of the date range
    "set-records-anew": ("Invariant 1.1",),                                   # [Set] records a second due date for an item
    "set-moves-to-no-day": ("State 1",),                                      # a move writes no due day
}
UPSERT_PLANTS_OF = {"due-date": DUE_DATE_PLANTS}
# added by `proof: generated checks for Deletion Record`, each named for the deletion-record-buggy-<name> twin whose fault
# it is (the names demos/todo/deletion-record/proof/checks/plants.py gives them)
DELETION_RECORD_PLANTS = {
    "actor-ref-case-folded": ("Identity 4", "String 4"),                      # records the actor reference folded
    "actor-unguarded": ("Invariant 4.3", "State 1"),                          # admits a call carrying no actor reference
    "actor-unwritten": ("State 1", "Invariant 4.3"),                          # records no actor reference
    "authority-ref-trimmed": ("Identity 3", "String 2"),                      # records the authority reference trimmed
    "authority-whitespace": ("Invariant 4.2", "State 1"),                     # admits a call carrying no authority reference
    "caller-instant": ("Clock dependence 2",),                                # stamps the instant the call carries
    "duplicate-overwrites": ("Invariant 1.1", "Operation 22"),                # writes the call's values over the record
    "duplicate-unguarded": ("Invariant 2.1", "Invariant 2.2"),                # records a second for one pair
    "id-blank-unguarded": ("State 1",),                                       # admits a call carrying no destroyed id
    "id-normalized": ("Identity 2", "String 3"),                              # records the destroyed id normalized
    "kind-unchecked": ("Invariant 4.1",),                                     # records a kind not recognized
    "pattern-case-folded": ("String 4",),                                     # records the destroyed pattern folded
    "payload-accepted": ("Invariant 3.2",),                                   # records for a call supplying more inputs
    "payload-kept": ("Invariant 3.1", "State 4", "Invariant 3.2"),            # keeps them on the record
    "purge-tombstone": ("Invariant 1.2", "State 3", "Operation 23", "Non-goal 13"),  # a purge takes a record out
    "record-twice": ("Invariant 2.1", "Invariant 2.2"),                       # records a second for one pair
    "storage-failure-writes": ("Operation 10",),                              # the record lands on a refused write
}
ONCE_PLANTS_OF = {"deletion-record": DELETION_RECORD_PLANTS}
BASE_FORMS = {"recycle-held-key": "reuse", "drop-guard": "share"}


def ident(words: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", words.lower()).strip("_")


def sig(words: str) -> str:
    return "".join(w.capitalize() for w in re.split(r"[^A-Za-z0-9]+", words) if w)


def strip_the(t: str) -> str:
    t = re.sub(r"^(the|a|an)\s+", "", t.strip())
    t = re.sub(r"^\w+ 's ", "", t)            # "the task 's description" -> "description"
    return t


def an(words: str) -> str:
    """The words with their article (`an assignment`, `a task reference`)."""
    return f"{'an' if words[:1] in 'aeiou' else 'a'} {words}"


def supplied_fields(shapes) -> list[str]:
    """The fields of the values the seam supplies that a step's shapes name (`the supplied stream`), at any depth."""
    out = []

    def walk(x):
        if isinstance(x, dict):
            d = x.get("detail")
            if isinstance(d, dict) and d.get("constant") == "supplied" and d.get("field"):
                out.append(d["field"])
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(shapes)
    return out


def value_set_members(terms: dict[str, str]) -> dict[str, str]:
    """The members the `Term value sets` line gives a name: `{name: "a | b | c"}` (a set's note after its members is no member). A declaration
    is said once (unit `spec-first: a declaration is said once, first on List, Credential and Task`): a set's members stand there, and its own
    Term line says what it is; `Printer.listed` gives the readers that take a set's members from the front of its Term line the line they read."""
    out: dict[str, str] = {}
    for part in re.split(r"(?:;|\.)\s+(?=[a-z][A-Za-z ]+ (?:=|\u2014) )", terms.get("value sets", "").rstrip(".")):
        m = re.match(r"\s*([a-z][a-z ]*?) (?:=|\u2014) (.*)", part)
        if m and "|" in m.group(2).split(" \u2014 ")[0].split(";")[0]:
            out[m.group(1)] = m.group(2).split(" \u2014 ")[0].split(";")[0].strip().rstrip(".")
    return out


class Printer:
    def __init__(self, page: Path):
        self.page = page
        self.text = page.read_text()
        self.rules = {}
        for line in self.text.splitlines():
            m = re.match(r"^\s*([A-Z][\w -]*? \d+(?:\.\d+)?[a-z]?): (.*)$", line)
            if m:
                self.rules[m.group(1)] = m.group(2)
        self.terms = {}
        for line in self.text.splitlines():
            m = re.match(r"^Term ([^:]+): (.*)$", line)
            if m:
                body, dot = (m.group(2)[:-1], ".") if m.group(2).endswith(".") else (m.group(2), "")
                self.terms[m.group(1).strip()] = old_definition(m.group(1).strip(), body, page) + dot
        self.vsets = value_set_members(self.terms)
        self.group = json.loads(self._run("group.py", "--json"))
        resolved = json.loads(self._run("resolve.py", "--json"))
        self.shapes = {r["label"]: r for r in resolved}
        self.report = {"page": str(page), "stated": [], "unstated": [], "fields left out": [], "effects left out": [],
                       "steps": [], "steps left": [], "guards left out": [], "no form": [],
                       "fields left free": []}

    _cache: dict = {}

    def listed(self, name: str) -> str:
        """A name's Term line with its members in front (`active | rotated | revoked \u2014 the value a credential stores.`): the line as it stands where it
        lists them, else the `Term value sets` line's members put in front of what the Term line says (or alone, where the page has no such line)."""
        text = self.terms.get(name, "")
        if "|" not in re.split(r" \u2014 ", text)[0] and name in self.vsets:
            return self.vsets[name] + (" \u2014 " + text if text else ".")
        return text

    def _run(self, tool: str, *args: str) -> str:
        # group.py and resolve.py read the page alone, so one page is read once per process (the plants reprint it)
        k = (tool, str(self.page), self.text, args)
        if k in Printer._cache:
            return Printer._cache[k]
        p = subprocess.run([sys.executable, str(HERE / tool), str(self.page), *args], capture_output=True, text=True,
                           check=True, cwd=ROOT)
        Printer._cache[k] = p.stdout
        return p.stdout

    # ---- the record, its key, the seam ---------------------------------------------------------------
    def record_and_key(self):
        for lab, t in self.rules.items():
            m = re.match(r"The atom MUST identify an? (.+?) by the (.+?)\.$", t)
            if m and lab.startswith("Identity"):
                # "by the list's list id": the key is the record's own field
                return m.group(1), re.sub(rf"^{re.escape(m.group(1))}'s ", "", m.group(2)), lab
        raise SystemExit("no `The atom MUST identify a <record> by the <key>` rule: nothing to print")

    def key_inputs(self, key: str) -> set[str]:
        """The inputs the page names as the key (`the actor id as the profile's owner`, Profile Operation 4, 6, 10, 21:
        the calls carry the owner as the actor id), each the key's input wherever a call takes it (unit `proof:
        generated checks for Profile`)."""
        out = set()

        def walk(x):
            if isinstance(x, dict):
                if x.get("as") == key and x.get("input"):
                    out.add(x["input"])
                for v in x.values():
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
        for r in self.shapes.values():
            walk(r.get("shapes"))
        return out

    def held_guards(self, name: str, record: str, key: str, fields: dict, pnames: dict) -> list[tuple[str, str, str]]:
        """The action's refusals of the form `IF a <record> carries the <input> [as the <record>'s <field>] THEN [A]
        MUST answer <refusal>` (Profile Operation 4, 5), each (rule, field, the step's input), where the model carries
        the field and the step the input; a normalized input stands for its value, as the model's values do."""
        out = []
        for g in self.group.get(name, {}).get("guard", []):
            lab = g["label"] if isinstance(g, dict) else str(g)
            d = ((self.shapes.get(lab, {}).get("cond") or {}).get("pred") or {}).get("detail") or {}
            where = d.get("where") or {}
            if d.get("predicate") != "exists" or d.get("negated") or d.get("record") != record or len(where) != 1:
                continue
            f, v = next(iter(where.items()))
            vd = v.get("detail") or {}
            inp = vd.get("input") or ((vd.get("of") or {}).get("detail") or {}).get("input") if vd.get("by") in (None, "normalize") else None
            if (f == key or f in fields) and pnames.get(inp):
                out.append((lab, f, pnames[inp]))
        return out

    def seam_actions(self, key: str):
        out = []
        for lab, t in self.rules.items():
            m = re.match(rf"The host MUST allocate (?:an?|the) {re.escape(key)} for \[([^\]]+)\] at the atom's seam\.$", t) \
                or re.match(rf"The host MUST allocate (?:an?|the) {re.escape(key)} at the atom's seam on \[([^\]]+)\]\.$", t)
            if m:
                # (`at the atom's seam on [Attest]`: Actor Identity's Identity 2)
                out.append((m.group(1), lab))
            elif re.match(rf"The host MUST allocate (?:an?|the) {re.escape(key)} at the atom's seam\.$", t):
                # naming no action (Event Log's Identity 2): the seam allocates for every action that records one
                for name, a in self.group.items():
                    if any(s["shape"] == "effect" and s["detail"].get("verb") == "record"
                           for e in a.get("effect", []) for s in self.shapes.get(e["label"], {}).get("shapes", [])):
                        out.append((name, lab))
        return out

    # ---- the fields and the log ------------------------------------------------------------------------
    def field_owners(self) -> dict[str, str]:
        """`#### <Name>` / `Kind: Field` / `Field of: <Type>`: each field's words, and the type it is a field of."""
        return {m.group(1).strip().lower(): m.group(2).strip()
                for m in re.finditer(r"^#### (.+)\n\nKind:\s+Field\nField of:\s+(.+)$", self.text, re.M)}

    def log_type(self, record: str) -> str | None:
        """A type other than the record's whose fields the rules name as `The <its last word> MUST ...` (Event Log:
        `The log MUST carry the next sequence number ...`): the log the records are kept in, with fields of its own."""
        for owner in dict.fromkeys(self.field_owners().values()):
            if owner.lower() in (record, f"{record} record"):
                continue
            h = owner.split()[-1].lower()
            if any(re.match(rf"The {h} MUST ", t) for t in self.rules.values()):
                return owner
        return None

    def log_field_names(self, f: str) -> str | None:
        """Term next sequence number: `of a stream, the sequence number the next event landed in the stream
        carries`: the record field a log field kept per a field gives the next record."""
        m = re.match(r"of an? [\w ]+?, the (.+?) the next ", self.terms.get(f, ""))
        return m.group(1) if m else None

    def field_kind(self, f: str) -> str:
        """number: a field whose Term is an integer or a whole number (Term sequence number), or a log field that
        gives one (Term next sequence number); value otherwise."""
        if re.match(r"the (?:integer|whole number)\b", self.terms.get(f, "")):
            return "number"
        n = self.log_field_names(f)
        return self.field_kind(n) if n and n != f else "value"

    def value_set(self, name: str) -> list[str] | None:
        """Term event field: event id | stream | ...: the fields a value set names."""
        t = self.terms.get(name)
        if not t or "|" not in t:
            return None
        return [x.strip().rstrip(".") for x in t.split("|")]

    @staticmethod
    def words_list(t: str) -> list[str]:
        # (`owner, email AND creation instant`: Profile State 1, the list's AND in capitals)
        return [x.strip() for x in re.split(r",\s*(?:(?:and|AND)\s+)?|\s+(?:and|AND)\s+", t) if x.strip()]

    def deployment_supplies(self, log: str) -> set[str]:
        """`The deployment MUST supply the <field> of EVERY <log> instance`: a field a fresh log carries."""
        h = log.split()[-1].lower()
        return {m.group(1) for t in self.rules.values()
                if (m := re.match(rf"The deployment MUST supply the (.+?) of EVERY {h} instance\b", t))}

    @staticmethod
    def log_field_of_supplied(s: dict, log, logf: dict, pnames: dict):
        """A field shape naming a log field kept per a field, of the value the seam supplies (`the next sequence
        number of the supplied stream`): (log field, the step's input for the supplied value, the record field)."""
        d = s.get("detail", {}) if s.get("shape") == "field" else {}
        of = (d.get("of") or {}).get("detail", {})
        if log and d.get("owner") == log and d.get("per") and of.get("constant") == "supplied" and d.get("field") in logf:
            sv = pnames.get(f"supplied {d['per']}")
            if sv:
                return d["field"], sv, d.get("names")
        return None

    def derived_expr(self, dv: dict, lf: str, cur: str) -> str | None:
        """Term following sequence number: `of a stream, (next sequence number + 1)`: the expression, over the log's
        value for the one supplied."""
        t = self.terms.get(dv["detail"].get("term", ""), "")
        m = re.search(r"\((.+?) ([+-]) (\d+)\)", t)
        if not m or m.group(1) != lf:
            return None
        return f"{'plus' if m.group(2) == '+' else 'minus'}[{cur}, {m.group(3)}]"

    # ---- the term a condition names --------------------------------------------------------------------
    def set_clauses(self, name: str, record: str):
        """Term <name>: of one <x>, the <record>s that carry the <x>'s <field>, whose <field> EQUALS <member> and that
        carry no <field>. Returns [(kind, field, value)], or None with why."""
        t = self.terms.get(name)
        if t is None:
            return None, f"no Term {name}"
        m = re.match(rf"of one (\w[\w ]*?), the {record}s (.*)\.$", t)
        if not m:
            return None, f"Term {name} is not of the form `of one <x>, the {record}s ...`"
        rest = m.group(2)
        out = []
        for part in re.split(r",\s*(?:and\s+)?|\s+and\s+", rest):
            part = part.strip()
            if not part:
                continue
            if mm := re.match(r"that carry the \w[\w ]*?'s (.+)$", part):
                out.append(("param", mm.group(1), None))
            elif mm := re.match(r"whose (.+?) EQUALS (\S+)$", part):
                out.append(("equals", mm.group(1), mm.group(2)))
            elif mm := re.match(r"that carry no (.+)$", part):
                out.append(("absent", mm.group(1), None))
            else:
                return None, f"Term {name}: no form for `{part}`"
        return out, None

    @staticmethod
    def input_field(effects, p: str) -> str | None:
        """The field a record effect records the call's input p as, where the two are named apart (`action ref`, the
        action reference), or None."""
        for _, verb, sh, _ in effects:
            for s in sh:
                d = s.get("detail") or {}
                if verb == "record" and s["shape"] == "input" and d.get("field") and d.get("input") != d.get("field") \
                        and d.get("input") == p:
                    return d["field"]
        return None

    @staticmethod
    def gives_allocated_key(shapes, key: str) -> bool:
        """`give the <record> the <key> the host allocated for the call`: the key, from the seam's allocation."""
        return any(s["shape"] == "constant" and s["detail"].get("constant") == "allocated"
                   and s["detail"].get("field") == key for s in shapes)

    # ---- the rules over time -------------------------------------------------------------------------------
    def over_time(self, record: str, key: str, extra: list | None = None):
        """Every rule of the page a form below matches, as (form, label, argument, text). A rule the one-call printer
        (rocq_statements.py) leaves, by resolve.py's verdict (a test or a contract not lowered, or a phrase that stops),
        that no form matches is reported under `no form`: the model does not state it."""
        R, K = re.escape(record), re.escape(key)
        forms = [
            ("reuse", rf"The (?:atom|host) MUST NOT reuse an? {K}\.$"),
            ("caller", rf"\[([^\]]+)\] MUST NOT take an? {K} from the business caller\.$"),
            ("allocated", rf"\[([^\]]+)\] MUST give the {R} the {K} the host allocated for the call\.$"),
            ("identify", rf"The atom MUST NOT identify an? {R} by the (?:{R}'s )?(.+?)\.$"),
            ("names one", rf"An? {K} MUST NOT name two {R} records\.$"),
            ("never again", rf"An? {K} an? deleted {R} carried MUST NOT name an? {R} again\.$"),
            ("never again", rf"The atom MUST NOT take an? deleted {R} back\.$"),
            ("field fixed", rf"An? {R}'s (.+?) MUST NOT change between two versions of the {R}\.$"),
            ("key fixed", rf"An action MUST NOT change an? {R}'s {K}\.$"),
            ("key fixed", rf"An? {K} MUST NOT change\.$"),
            # added by `proof: generated checks for Event Log`
            ("seam", rf"The host MUST allocate (?:an?|the) {K} at the atom's seam\.$"),
            ("key fixed", rf"The atom MUST NOT reassign an? {K}\.$"),
            ("carry every", rf"EVERY {R} MUST carry (.+)\.$"),
            ("one per call", rf"The atom MUST NOT (?:append|record) two {R}s in one call to \[([^\]]+)\]\.$"),
            ("share", rf"Two (?:distinct )?(?:landed )?{R}s of one (.+?) MUST NOT share an? (.+?)\.$"),
            ("share", rf"Two {R}s (?:one .+? carries )?MUST NOT share an? (.+?)\.$"),
            ("above earlier", rf"An? (?:landed )?{R} MUST carry an? (.+?) above EVERY (.+?) landed earlier in the {R}'s (.+?)\.$"),
            ("remain", rf"An? {R} in the (.+?) MUST remain in the .+\.$"),
            ("remain", rf"The atom MUST NOT (?:remove|erase|prune) an? {R}\.$"),
            ("fields fixed", rf"EVERY (.+?) of an? (?:landed )?{R} MUST NOT change\.$"),
            # added by `proof: generated checks for Actor Identity`, each for its wording there
            ("seam", rf"The host MUST allocate (?:an?|the) {K} at the atom's seam on \[([^\]]+)\]\.$"),  # Identity 2
            ("caller", rf"The business caller MUST NOT supply an? {K} to \[([^\]]+)\]\.$"),          # Identity 4
            ("identify", rf"The atom MUST NOT identify an? {R} by (?!the )(.+?)\.$"),                  # Identity 8
            ("fields fixed", rf"EVERY (.+?) of a recorded {R} MUST NOT change\.$"),                   # Invariant 1.1
            ("remain", rf"The atom MUST NOT delete an? {R}\.$"),                                       # Invariant 9.1
            ("remain", r"The atom MUST NOT offer a deletion surface\.$"),                              # State 6
            ("one per call", rf"\[([^\]]+)\] MUST record EXACTLY ONE {R} per admitted \w+\.$"),       # Operation 2
            ("reuse", rf"The deployment MUST supply at the seam on \[[^\]]+\] an? {K} no {R} has carried\b.*\.$"),  # Capability requirement 6
            # added by `proof: generated checks for Profile`, each for its wording there
            ("field fixed", rf"An action MUST NOT change an? {R}'s (?!{K}\.)(.+?)\.$"),                # Profile 3, 5
            ("share", rf"Two {R} records MUST NOT share an? (.+?)\.$"),                              # Invariant 1.1, 1.2
        ]
        log = self.log_type(record)
        if log:
            H = re.escape(log.split()[-1].lower())
            forms += [
                ("log carries per", rf"The {H} MUST carry the (.+?) of EVERY (.+?) an? (?:landed )?{R} carries\.$"),
                ("log carries", rf"The {H} MUST carry (?:the )?([\w ]+)\.$"),
                ("begin at", rf"The {H} MUST begin the (.+?) of EVERY (.+?) at (one|zero|\d+)\.$"),
            ]
        forms += extra or []
        out = []
        for lab, t in self.rules.items():
            for kind, pat in forms:
                if m := re.match(pat, t):
                    g = m.groups()
                    arg = (g[0] if len(g) == 1 else g) if g else None
                    if kind == "carry every" and re.search(r" (?:that|with) ", arg or ""):
                        # `EVERY profile MUST carry an email that IS IN the valid emails` (Profile Invariant 2.1, 3.1,
                        # 3.2): what a value is, which the model's values do not hold; the one-call printer states it
                        # (rocq_statements.py, the invariant form)
                        break
                    out.append((kind, lab, arg, t))
                    break
        matched = {lab for _, lab, _, _ in out}
        structure = {lab for lab, t in self.rules.items()
                     if re.match(rf"The atom MUST identify an? {R} by ", t)
                     or re.match(rf"The host MUST allocate (?:an?|the) {K} for ", t)}
        for lab, t in self.rules.items():
            sh = self.shapes.get(lab, {})
            left = sh.get("verdict") == "stop" or (sh.get("kind") in ("test", "contract") and sh.get("verdict") == "not lowered here")
            if left and lab not in matched and lab not in structure and not lab.startswith("Check"):
                self.report["no form"].append(f"{lab}: {t}")
        return out

    # ---- the steps ---------------------------------------------------------------------------------------
    def build(self, plant: str | None, steps: int, scope: int) -> str:
        if tog := self.read_toggle():
            return self.build_toggle(plant, steps, scope, tog)
        if ups := self.read_upsert():
            return self.build_upsert(plant, steps, scope, ups)
        if once := self.read_once():
            return self.build_once(plant, steps, scope, once)
        if run := self.read_run():
            return self.build_run(plant, steps, scope, run)
        if plant in RUN_PLANTS:
            raise SystemExit(f"--plant {plant}: the page keeps no run")
        if res := self.read_resolution():
            return self.build_resolution(plant, steps, scope, res)
        if hand := self.read_handoff():
            return self.build_handoff(plant, steps, scope, hand)
        if term := self.read_terminal():
            return self.build_terminal(plant, steps, scope, term)
        if life := self.read_lifecycle():
            return self.build_lifecycle(plant, steps, scope, life)
        if chain := self.read_chain():
            return self.build_chain(plant, steps, scope, chain)
        if plant in LIFE_PLANTS or any(plant in t for t in LIFE_PLANTS_OF.values()):
            raise SystemExit(f"--plant {plant}: the page's records stand in no lifecycle")
        record, key, id_rule = self.record_and_key()
        R, K = sig(record), sig(key)
        kf = ident(key)
        self.report["record"] = f"{record}, keyed by {key} ({id_rule})"
        # a page's own plant, named for its twin, is build's plant of that name (ACTOR_IDENTITY_PLANTS)
        plant_field, named = None, plant
        if plant in PLANTS_OF.get(self.page.stem, {}):
            plant, plant_field = PLANTS_OF[self.page.stem][plant]
        allocs = self.seam_actions(key)
        alloc_actions = {a for a, _ in allocs}

        # the rules over time, matched first: they decide which fields the model carries
        over_time = self.over_time(record, key)
        against = None
        if plant:
            form = PLANTS.get(plant) or BASE_FORMS.get(plant)
            if form is None:
                raise SystemExit(f"--plant {plant}: a plant of another page")
            against = next((x for x in over_time if x[0] == form and (plant_field is None or x[2] == plant_field)), None)
            if against is None:
                raise SystemExit(f"--plant {plant}: the page has no rule of the form it breaks ({form})")
        planted = False
        fields = {}                      # field words -> kind: value | instant | member | number
        log = self.log_type(record)      # the type the record's log fields are fields of (Event Log), or None
        logf: dict = {}                  # a log field -> None (one value) or the record field it is kept per
        for kind, lab, arg, t in over_time:
            if kind in ("identify", "field fixed"):
                fields[arg] = "value"
            elif kind == "carry every":
                for f in self.words_list(arg):
                    if f != key:
                        fields.setdefault(f, self.field_kind(f))
            elif kind == "fields fixed":
                for f in self.value_set(arg) or []:
                    if f != key:
                        fields.setdefault(f, self.field_kind(f))
            elif kind == "share":
                for f in (arg if isinstance(arg, tuple) else (arg,)):
                    if f and f != key:
                        fields.setdefault(f, self.field_kind(f))
            elif kind == "above earlier":
                for f in (arg[0], arg[2]):
                    fields.setdefault(f, self.field_kind(f))
            elif kind == "log carries" and log:
                logf.setdefault(arg, None)
            elif kind in ("log carries per", "begin at") and log:
                logf[arg[0]] = arg[1]
                fields.setdefault(arg[1], self.field_kind(arg[1]))
        L_ = sig(log) if log else None
        # a log field kept per a record field: what each holds, and the value a fresh one begins at (`The log MUST begin
        # the <field> of EVERY <per> at one`)
        begins = {arg[0]: {"one": 1, "zero": 0}.get(arg[2], arg[2]) for kind, _, arg, _ in over_time if kind == "begin at"}
        if plant == "begin-at-zero" and begins:
            begins, planted = {f: 0 for f in begins}, True
        supplied_log = self.deployment_supplies(log) if log else set()

        # each writing action's effects, from the shapes
        actions = []
        for name, a in self.group.items():
            sigline = a.get("signature", "")
            m = re.match(r"(\w+)\((.*)\)$", sigline)
            if not m:
                continue
            fn, params = m.group(1), [p.strip() for p in m.group(2).split(",") if p.strip()]
            effects = []
            for e in a.get("effect", []):
                r = self.shapes.get(e["label"], {})
                sh = r.get("shapes", [])
                verbs = [s["detail"]["verb"] for s in sh if s["shape"] == "effect"]
                if not verbs:
                    continue
                other = next((s["detail"]["record"] for s in sh if s["shape"] == "lookup" and verbs[0] == "record"
                              and s["detail"].get("new") and s["detail"].get("record") not in (None, record)), None)
                if other:
                    # `[Mint Actor Id] MUST record EXACTLY ONE actor per admitted call` (Actor Identity Operation 43): a
                    # record of its own, which the model of the page's record does not carry
                    self.report["effects left out"].append(f"{name} {e['label']}: records an {other}, a record the model does not carry")
                    continue
                effects.append((e["label"], verbs[0], sh, r.get("cond")))
            if not any(v not in ("append", "carry", "order", "identify") for _, v, _, _ in effects):
                # (`[Find By Email] MUST identify a profile by the profile's email`, Profile Identity 2: a lookup, no
                # write)
                continue
            actions.append((name, fn, params, effects))

        # what the conditions read: the set a `record` condition names
        conds = {}
        for name, fn, params, effects in actions:
            for lab, verb, sh, cond in effects:
                if verb == "record" and cond and "pred" in cond:
                    d = cond["pred"]["detail"]
                    rt = d.get("right", {}).get("detail", {})
                    setname = (rt.get("filter") or {}).get("in")
                    if d.get("predicate") == "matches" and d.get("negated") and setname:
                        clauses, why = self.set_clauses(setname, record)
                        if clauses is None:
                            self.report["unstated"].append(f"{lab}: {why}")
                            continue
                        left = d["left"]["detail"]
                        of = (left.get("of") or {}).get("detail", {}).get("input") or left.get("input")
                        param = rt["filter"]["of"]["detail"].get("input")
                        conds[(name, lab)] = (setname, clauses, of, param)
                        for k, f, v in clauses:
                            fields.setdefault(f, "instant" if k == "absent" else ("member" if k == "equals" else "value"))
                        matched = self.terms.get("matches", "")
                        if "normalized form" in matched:
                            # the description a record carries is the normalized one (Operation 1's derived value), so
                            # two match where they are equal; the model's values stand for normalized forms
                            fields.setdefault(strip_the(d["left"]["text"]).replace("normalized ", ""), "value")

        # the members a `stand` effect names, for a member field
        members = {}
        for name, fn, params, effects in actions:
            for lab, verb, sh, cond in effects:
                if verb == "stand":
                    for s in sh:
                        if s["shape"] == "member" and (s["detail"].get("sets") or s["detail"].get("of")):
                            members.setdefault(s["detail"].get("sets") or s["detail"].get("of"), set()).add(s["detail"]["member"])
        # a member field's value set: the members `stand` gives, and any a condition names
        for (_, _), (setname, clauses, _, _) in conds.items():
            for k, f, v in clauses:
                if k == "equals":
                    members.setdefault(f, set()).add(v)

        def ftype(f: str) -> str:
            return "Int" if fields.get(f) == "number" or self.field_kind(f) == "number" else sig(f)

        # ---- print ----
        L = []
        L.append(f"-- {self.page.stem}_time.als: generated by tools/grace/alloy_time.py from {self.page}; do not edit.")
        L.append(f"-- The {record} records over time, the seam's allocation of the {key}, one step per action that writes,")
        L.append("-- and the page's rules over time as temporal assertions. Read the printer's docstring for each form.")
        if plant:
            L.append(f"-- PLANTED FAULT: {named} (against {against[1]}); not the page.")
        L.append(f"module {ident(self.page.stem)}_time")
        L.append("")
        L.append(f"sig {K} {{}}")
        for f, kind in fields.items():
            if kind == "value":
                L.append(f"sig {sig(f)} {{}}")
            elif kind == "member":
                ms = sorted(members.get(f, []))
                if not ms:
                    self.report["unstated"].append(f"field {f}: no member is named for it")
                    continue
                L.append(f"enum {sig(f)} {{ {', '.join(ms)} }}")
        for f, per in logf.items():
            if per is None and self.field_kind(f) == "value":
                L.append(f"sig {sig(f)} {{}}")
        L.append("")
        L.append(f"-- the {record}s the store may hold (slots); which are held is {R}s below")
        body = [f"  var {kf}: lone {K}"]
        for f, kind in fields.items():
            if kind in ("value", "member", "number"):
                body.append(f"  var {ident(f)}: lone {ftype(f)}")
        L.append(f"sig {R} {{\n" + ",\n".join(body) + "\n}")
        L.append(f"var sig {R}s in {R} {{}}                 -- the {record}s the store holds")
        for f, kind in fields.items():
            if kind == "instant":
                L.append(f"var sig {sig(f)} in {R} {{}}        -- the {record}s carrying a {f} (Term removed reads only that)")
        L.append(f"var sig Allocated in {K} {{}}          -- the {key}s the seam has allocated ({', '.join(l for _, l in allocs)}; Logic confinement 16)")
        if logf:
            # the log: its fields (Field of: <log>), one value each, or one per value of the record field it is kept per
            lbody = []
            for f, per in logf.items():
                vt = "Int" if self.field_kind(f) == "number" else sig(f)
                lbody.append(f"  var {ident(f)}: " + (f"lone {vt}" if per is None else f"{ftype(per)} -> lone {vt}"))
            L.append(f"one sig {L_} {{                 -- the {log.lower()}: its fields (Field of: {log})\n" + ",\n".join(lbody) + "\n}")
        L.append("")
        inst = [f for f, k in fields.items() if k == "instant"]
        init = f"fact init {{ no {R}s and no Allocated" + "".join(f" and no {sig(f)}" for f in inst)
        for f, per in logf.items():
            if per is not None:
                init += f" and no {L_}.{ident(f)}"
            elif f in supplied_log:
                init += f" and some {L_}.{ident(f)}"
        L.append(init + " }")
        if logf:
            notes = [f"{f} (the deployment supplies it)" for f, p in logf.items() if p is None and f in supplied_log]
            notes += [f"no {f} of any {p}" for f, p in logf.items() if p is not None]
            L.append(f"-- a fresh {log.lower()}: " + "; ".join(notes))
        L.append("")
        # frame helper: every record but those named keeps every field
        flds = [kf] + [ident(f) for f, k in fields.items() if k in ("value", "member", "number")]
        L.append(f"pred keep[t: {R}] {{ " + " and ".join(f"t.{x}' = t.{x}" for x in flds) + " }")
        L.append("pred keep_sets[ex: set " + R + "] {")
        for f in inst:
            L.append(f"  {sig(f)}' - ex = {sig(f)} - ex")
        L.append("}")
        keep_log = ""
        if logf:
            L.append(f"pred keep_log {{ " + " and ".join(f"{L_}.{ident(f)}' = {L_}.{ident(f)}" for f in logf) + " }")
            keep_log = " and keep_log"
        L.append("pred stutter { " + f"{R}s' = {R}s and Allocated' = Allocated" + "".join(f" and {sig(f)}' = {sig(f)}" for f in inst)
                 + f"{keep_log} and all t: {R} | keep[t] }}")
        for f, per in logf.items():
            if per is not None:
                lf = f"{L_}.{ident(f)}"
                dflt = begins.get(f)
                vt = "Int" if self.field_kind(f) == "number" else sig(f)
                if dflt is None:
                    L.append(f"fun {ident(f)}_of[x: {ftype(per)}]: {vt} {{ {lf}[x] }}")
                else:
                    L.append(f"fun {ident(f)}_of[x: {ftype(per)}]: {vt} {{ some {lf}[x] implies {lf}[x] else {dflt} }}"
                             f"   -- none yet: the {f} begins at {dflt}")
        L.append("")

        trans = ["stutter"]
        stated_guards: dict[str, set] = {}   # an action's guards the recording step states (held_guards)
        for name, fn, params, effects in actions:
            pdecl, pnames = [], {}
            for p in params:
                if p == key or p in self.key_inputs(key):
                    pdecl.append(f"k: {K}")
                    pnames[p] = "k"
                elif p in fields and fields[p] in ("value", "number"):
                    pdecl.append(f"in_{ident(p)}: {ftype(p)}")
                    pnames[p] = f"in_{ident(p)}"
                elif p.startswith("new ") and p[4:] in fields and fields[p[4:]] == "value":
                    pdecl.append(f"in_{ident(p)}: {sig(p[4:])}")
                    pnames[p] = f"in_{ident(p)}"
                elif (fi := self.input_field(effects, p)) and fields.get(fi) == "value":
                    # an input named apart from the field a record effect records it as (Actor Identity's action ref,
                    # recorded as the action reference: Operation 38, 39; unit `proof: generated checks for Actor
                    # Identity`): the field's value, under the field's name too
                    pdecl.append(f"in_{ident(fi)}: {sig(fi)}")
                    pnames[p] = pnames[fi] = f"in_{ident(fi)}"
                else:
                    pnames[p] = None
            # a value the seam supplies for the call (`the supplied stream`, Term supplied stream: the app supplies it
            # at the seam), named by an effect: one more input of the step, any value the model can draw
            for f in sorted({x for _, _, sh, _ in effects for x in supplied_fields(sh)}):
                if f in fields and fields[f] in ("value", "number") and f"supplied {f}" not in pnames:
                    pdecl.append(f"in_supplied_{ident(f)}: {ftype(f)}")
                    pnames[f"supplied {f}"] = f"in_supplied_{ident(f)}"
            planted_caller = plant == "take-caller-key" and name in alloc_actions
            if planted_caller:
                pdecl.append(f"in_caller_{kf}: {K}")
            lines, used = [], []
            record_eff = [e for e in effects if e[1] == "record"]
            takeout_eff = [e for e in effects if e[1] == "take out"]
            if not takeout_eff and not any(e[1] == "record" for e in effects):
                # `IF a profile carries the actor id as the profile's owner THEN [Destroy] MUST erase EVERY version of
                # the profile` (Profile 6): the store takes the addressed record out, every version of it
                takeout_eff = [e for e in effects if e[1] == "erase"]
            # `[Make List] MUST give the list the list id the host allocated for the call`: an action the seam
            # allocates a key for, giving the record that key, records one record (Identity 2's action)
            alloc_give = [e for e in effects if e[1] == "give" and self.gives_allocated_key(e[2], key)]
            if not record_eff and name in alloc_actions and alloc_give:
                record_eff = alloc_give[:1]
            if record_eff:
                lab, verb, sh, cond = record_eff[0]
                c = conds.get((name, lab))
                new_assign, log_assign = [], {}
                for lab2, verb2, sh2, cond2 in effects:
                    if verb2 == "give" and self.gives_allocated_key(sh2, key):
                        used.append(lab2)          # the key line below gives it
                    elif verb2 == "give":
                        f = next((s["detail"]["field"] for s in sh2 if s["shape"] == "field"), None)
                        inp = next((s["detail"]["input"] for s in sh2 if s["shape"] == "input"), None)
                        sup = next((s["detail"]["field"] for s in sh2 if s["shape"] == "constant"
                                    and s["detail"].get("constant") == "supplied"), None)
                        nin = next((s["detail"]["of"]["detail"].get("input") for s in sh2 if s["shape"] == "derived"
                                    and s["detail"].get("by") == "normalize" and s["detail"].get("of")), None)
                        if f in fields and pnames.get(inp):
                            new_assign.append(f"r.{ident(f)}' = {pnames[inp]}")
                            used.append(lab2)
                        elif f in fields and not inp and nin and pnames.get(nin):
                            # `[Create] MUST give the profile the normalized email` (Profile 1): the model's values
                            # stand for normalized forms, as for Task's matched description
                            new_assign.append(f"r.{ident(f)}' = {pnames[nin]}")
                            used.append(lab2)
                        elif f in fields and sup and pnames.get(f"supplied {sup}"):
                            # `[Append] MUST give the event the supplied stream`
                            new_assign.append(f"r.{ident(f)}' = {pnames[f'supplied {sup}']}")
                            used.append(lab2)
                        else:
                            self.report["effects left out"].append(f"{name} {lab2}: give {f} (a field no stated rule or condition reads)")
                    elif verb2 == "stand":
                        mem = [s["detail"]["member"] for s in sh2 if s["shape"] == "member" and (s["detail"].get("sets") or s["detail"].get("of")) in fields]
                        fset = next((s["detail"].get("sets") or s["detail"].get("of") for s in sh2 if s["shape"] == "member" and (s["detail"].get("sets") or s["detail"].get("of")) in fields), None)
                        if fset in fields:
                            new_assign.append(f"r.{ident(fset)}' = {mem[0]}")
                            used.append(lab2)
                    elif verb2 == "record":
                        for s in sh2:
                            d2 = s.get("detail") or {}
                            if s["shape"] == "input" and d2.get("field") in fields and d2.get("field") != d2.get("input") \
                                    and pnames.get(d2["field"]):
                                # `[Attest] MUST record the action reference the call carries` (Actor Identity)
                                new_assign.append(f"r.{ident(d2['field'])}' = {pnames[d2['field']]}")
                            elif s["shape"] == "constant" and d2.get("constant") == "supplied" and d2.get("field") in fields \
                                    and pnames.get(f"supplied {d2['field']}"):
                                # `[Attest] MUST record the proof the deployment supplies at the seam` (Actor Identity
                                # Operation 1): the step's input for it
                                new_assign.append(f"r.{ident(d2['field'])}' = {pnames['supplied ' + d2['field']]}")
                            if s["shape"] == "derived" and "normalized" in s["text"]:
                                inp = s["detail"]["of"]["detail"]["input"]
                                f = inp
                                if f in fields and pnames.get(inp):
                                    new_assign.append(f"r.{ident(f)}' = {pnames[inp]}")
                            # `the event carrying the next sequence number of the supplied stream`: the record field
                            # the log field names, from the log's value for the supplied one
                            lg = self.log_field_of_supplied(s, log, logf, pnames)
                            if lg and lg[2] in fields:
                                new_assign.append(f"r.{ident(lg[2])}' = {ident(lg[0])}_of[{lg[1]}]")
                        used.append(lab2)
                    elif verb2 == "stamp":
                        f = next((s["detail"]["field"] for s in sh2 if s["shape"] == "field"), None)
                        if f in fields and fields[f] == "instant":
                            new_assign.append(f"r in {sig(f)}'")
                            used.append(lab2)
                        elif f in fields:
                            # the injected now is the host's: the record carries some instant, any the model can draw
                            new_assign.append(f"no r.{ident(f)}'" if plant == "unstamped" and not planted else f"some r.{ident(f)}'")
                            planted = planted or plant == "unstamped"
                            used.append(lab2)
                        else:
                            self.report["effects left out"].append(f"{name} {lab2}: stamp {f} (a field no stated rule or condition reads)")
                    elif verb2 == "replace" and log and any(self.log_field_of_supplied(s, log, logf, pnames) for s in sh2):
                        # `[Append] MUST replace the next sequence number of the supplied stream with the following
                        # sequence number`: the log's value for the supplied one, from the derived term's expression
                        lf, sv, _ = next(self.log_field_of_supplied(s, log, logf, pnames) for s in sh2
                                         if self.log_field_of_supplied(s, log, logf, pnames))
                        dv = next((s for s in sh2 if s["shape"] == "derived"), None)
                        expr = self.derived_expr(dv, lf, f"{ident(lf)}_of[{sv}]") if dv else None
                        if expr is None:
                            self.report["effects left out"].append(f"{name} {lab2}: replace {lf} (no form for its new value)")
                            continue
                        if plant == "not-raised":
                            expr, planted = f"{ident(lf)}_of[{sv}]", True
                        elif plant == "falls":
                            expr, planted = expr.replace("plus[", "minus[", 1), True
                        if plant == "drop-per-row":
                            log_assign[lf] = f"{L_}.{ident(lf)}' = {L_}.{ident(lf)} - ({sv} -> Int)"
                            planted = True
                        else:
                            log_assign[lf] = f"{L_}.{ident(lf)}' = {L_}.{ident(lf)} ++ {sv} -> {expr}"
                        used.append(lab2)
                    elif verb2 in ("append", "carry"):
                        pass
                    else:
                        self.report["effects left out"].append(f"{name} {lab2}: {verb2} (no form beside record)")
                # an input of the call that names a field of the record, given it by no effect, is that field (Event
                # Log's `append(data)`: Term data, the bytes a composing pattern supplies)
                given0 = {a.split("'")[0].split(".", 1)[1] for a in new_assign if a.startswith("r.")}
                for p in params:
                    if p != key and p in fields and fields[p] in ("value", "number") and ident(p) not in given0 and pnames.get(p):
                        new_assign.append(f"r.{ident(p)}' = {pnames[p]}")
                        self.report["steps"].append(f"{name}: the {record} carries the call's {p} (an input named as its field)")
                for f in inst:
                    if not any(a.startswith(f"r in {sig(f)}'") for a in new_assign):
                        new_assign.append(f"r not in {sig(f)}'")
                # the log: a field no effect writes is kept (the call leaves it, State 10's frame for the others)
                for f in logf:
                    if f not in log_assign:
                        if plant == "drop-log-field" and logf[f] is None and not planted:
                            log_assign[f] = f"no {L_}.{ident(f)}'"
                            planted = True
                        else:
                            log_assign[f] = f"{L_}.{ident(f)}' = {L_}.{ident(f)}"
                # the condition
                guard = "none"
                if c:
                    setname, clauses, of, param = c
                    parts = []
                    for k, f, v in clauses:
                        if k == "param":
                            parts.append(f"t.{ident(f)} = {pnames.get(param)}")
                        elif k == "equals":
                            parts.append(f"t.{ident(f)} = {v}")
                        elif k == "absent":
                            parts.append(f"t not in {sig(f)}")
                    match_field = of
                    parts.append(f"t.{ident(match_field)} = {pnames.get(of)}")
                    guard = f"(no t: {R}s | " + " and ".join(parts) + ")"
                elif cond and "pred" in cond:
                    self.report["unstated"].append(f"{name} {lab}: condition `{cond['pred']['text']}` has no form here")
                # the action's refusals of a call whose input a held record carries (`IF a profile carries the actor
                # id as the profile's owner THEN [Create] MUST answer profile-exists`, Profile Operation 4, 5): the
                # step writes nothing where one holds (unit `proof: generated checks for Profile`)
                held = self.held_guards(name, record, key, fields, pnames) if self.key_inputs(key) else []
                if held:
                    hparts = [f"(no t: {R}s | t.{ident(f)} = {v})" for _, f, v in held
                              if not (plant == "drop-guard" and f == plant_field)]
                    planted = planted or plant == "drop-guard" and any(f == plant_field for _, f, _ in held)
                    if hparts:
                        guard = " and ".join(([guard] if guard != "none" else []) + hparts)
                    self.report["steps"].append(f"{name}: writes nothing where {', '.join(lab_ for lab_, _, _ in held)} refuses")
                    stated_guards[name] = {lab_ for lab_, _, _ in held}
                # the key
                if planted_caller:
                    key_line = f"r.{kf}' = in_caller_{kf} and Allocated' = Allocated"
                    planted = True
                elif plant == "mint-key" and name in alloc_actions:
                    key_line = f"(some i: {K} | r.{kf}' = i) and Allocated' = Allocated"
                    planted = True
                elif name in alloc_actions:
                    pool = f"{K} - {R}s.{kf}" if plant == "reuse-freed-key" else f"({K} - Allocated) + {R}s.{kf}" if plant == "recycle-held-key" \
                        else f"{K} - Allocated"
                    planted = planted or plant in ("reuse-freed-key", "identify-by-description", "recycle-held-key")
                    key_line = f"(some i: {pool} | r.{kf}' = i and Allocated' = Allocated + i)"
                    if plant == "identify-by-description":
                        mf = plant_field or [f for f, k in fields.items() if k == "value"][0]
                        # a field no input gives (Actor Identity's attestation instant, the injected now): the value the
                        # step gives the record
                        mv = pnames.get(mf) if pnames.get(mf) or not plant_field else f"r.{ident(mf)}'"
                        key_line = (f"((some q: {R}s | q.{ident(mf)} = {mv}) implies "
                                    f"(some q: {R}s | q.{ident(mf)} = {mv} and r.{kf}' = q.{kf} and Allocated' = Allocated) "
                                    f"else {key_line})")
                elif "k" in pnames.values() and any(s["shape"] == "input" and s["detail"].get("as") == key
                                                    for _, v_, sh_, _ in record_eff for s in sh_):
                    # `[Create] MUST record EXACTLY ONE profile, carrying the actor id as the profile's owner` (Profile
                    # Operation 6): the key is the one the call carries
                    key_line = f"r.{kf}' = k and Allocated' = Allocated"
                else:
                    self.report["unstated"].append(f"{name}: records a {record} and no rule says where its {key} comes from")
                    continue
                given = {a.split("'")[0].split(".", 1)[1] for a in new_assign if a.startswith("r.")}
                free = [f for f, k in fields.items() if k in ("value", "member", "number") and ident(f) not in given
                        and not any(a == f"some r.{ident(f)}'" for a in new_assign)]
                if free:
                    self.report["fields left free"].append(
                        f"{name}: {', '.join(free)} (no rule of the page gives it; any value the model can draw)")
                two = plant == "two-per-call" and not planted
                if two:
                    planted = True
                slots = f"some r: {R} - {R}s, r2: {R} - {R}s - r |" if two else f"some r: {R} - {R}s |"
                lines.append(f"  {guard} implies ({slots}" if guard != "none" else f"  ({slots}")
                lines.append(f"      {R}s' = {R}s + r{' + r2' if two else ''} and {key_line} and")
                if new_assign:
                    lines.append("      " + " and ".join(new_assign) + " and")
                if logf:
                    lines.append("      " + " and ".join(log_assign[f] for f in logf) + " and")
                lines.append(f"      (all t: {R} - r{' - r2' if two else ''} | keep[t]) and keep_sets[r])")
                if guard != "none":
                    lines.append("  else stutter")
                self.report["steps"].append(f"{name}: record, under {c[0] if c else 'no condition'} ({', '.join(sorted(set(used)))})")
            elif takeout_eff:
                lab, verb, sh, cond = takeout_eff[0]
                look = next((s for s in sh if s["shape"] == "lookup"), None)
                carr = (look or {}).get("detail", {}).get("filter", {}).get("carrying", {}).get("detail", {}).get("input")
                erased = verb == "erase" and look and look["detail"].get("which") == "addressed" \
                    and look["detail"].get("versions") == "every" and "k" in pnames.values()
                addressed = erased or not look and "k" in pnames.values() and any(
                    s["shape"] == "derived" and s["detail"].get("term") == record or strip_the(s["text"]) == record
                    for s in sh if s["shape"] in ("derived", "field"))
                if look and look["detail"].get("quant") == "every" and carr in fields and pnames.get(carr):
                    lines.append(f"  {R}s' = {R}s - {{ t: {R}s | t.{ident(carr)} = {pnames[carr]} }} and Allocated' = Allocated and")
                    lines.append(f"  (all t: {R} | keep[t]) and keep_sets[none]{keep_log}")
                    self.report["steps"].append(f"{name}: take out every {record} carrying the {carr} ({lab})")
                elif addressed:
                    # `[Delete List] MUST take out the list`: the record the call's key addresses
                    lines.append(f"  (some r: {R}s | r.{kf} = k and {R}s' = {R}s - r and Allocated' = Allocated and")
                    lines.append(f"      (all t: {R} | keep[t]) and keep_sets[none]{keep_log}")
                    lines.append(f"  ) or ((no r: {R}s | r.{kf} = k) and stutter)")
                    self.report["steps"].append(f"{name}: take out the addressed {record} ({lab}); no {record} carries the {key}: writes nothing")
                else:
                    self.report["unstated"].append(f"{name} {lab}: take out of no form here")
                    continue
            else:
                if "k" not in pnames.values():
                    self.report["unstated"].append(f"{name}: writes, and its call carries no {key} to address a record")
                    continue
                sets, assigns, labs = {}, [], []
                for lab2, verb2, sh2, cond2 in effects:
                    if verb2 in ("append", "carry"):
                        continue
                    vi = next(i for i, s in enumerate(sh2) if s["shape"] == "effect")
                    fl = [s for s in sh2[vi:] if s["shape"] in ("field", "fields")] or [s for s in sh2 if s["shape"] in ("field", "fields")]
                    f = strip_the(fl[0]["text"]) if fl else None
                    if verb2 == "stamp" and f in fields and fields[f] == "instant":
                        sets[f] = f"{sig(f)}' = {sig(f)} + r"
                        labs.append(lab2)
                    elif verb2 == "stamp" and f in fields:
                        assigns.append(f"some r.{ident(f)}'")
                        labs.append(lab2)
                    elif verb2 == "replace" and f in fields and fields[f] == "instant":
                        if any(s["shape"] == "constant" and s["detail"].get("constant") == "blank" for s in sh2):
                            sets[f] = f"{sig(f)}' = {sig(f)} - r"
                            labs.append(lab2)
                    elif verb2 in ("replace", "give") and f in fields and fields[f] == "value":
                        # the normalized input (Task's [Edit]) or the input as the call carries it (List's [Rename
                        # List], Task's [Move]), named after the effect verb
                        inp = next((s["detail"]["of"]["detail"]["input"] for s in sh2 if s["shape"] == "derived" and s["detail"].get("of")), None)
                        inp = inp or next((s["detail"]["input"] for s in sh2[vi:] if s["shape"] == "input"), None)
                        if pnames.get(inp):
                            assigns.append(f"r.{ident(f)}' = {pnames[inp]}")
                            labs.append(lab2)
                        else:
                            self.report["effects left out"].append(f"{name} {lab2}: {verb2} {f} (from no input the model carries)")
                    elif verb2 == "stand":
                        mem = [s["detail"]["member"] for s in sh2 if s["shape"] == "member" and (s["detail"].get("sets") or s["detail"].get("of")) in fields]
                        fset = next((s["detail"].get("sets") or s["detail"].get("of") for s in sh2 if s["shape"] == "member" and (s["detail"].get("sets") or s["detail"].get("of")) in fields), None)
                        if fset in fields and mem:
                            assigns.append(f"r.{ident(fset)}' = {mem[0]}")
                            labs.append(lab2)
                    else:
                        self.report["effects left out"].append(f"{name} {lab2}: {verb2} {f or ''} (a field no stated rule or condition reads)".replace("  ", " "))
                if not labs:
                    self.report["steps"].append(f"{name}: the addressed {record} keeps every field the model carries "
                                                f"(its writes touch only fields left out); no {record} carries the {key}: writes nothing")
                changed = {a.split("'")[0].split(".")[1] for a in assigns}
                keep_l = [f"r.{x}' = r.{x}" for x in flds if x not in changed]
                # rewrite-key: the first step that writes an addressed record writes it under another key, one no
                # record in the store carries; change-fixed-field: it changes the field the rule fixes
                hit = {"rewrite-key": kf, "change-fixed-field": ident(against[2]) if against and isinstance(against[2], str) else None}.get(plant or "")
                if hit and not planted and f"r.{hit}' = r.{hit}" in keep_l:
                    extra = f" and r.{hit}' not in {R}s.{hit}" if plant == "rewrite-key" else ""
                    keep_l[keep_l.index(f"r.{hit}' = r.{hit}")] = f"r.{hit}' != r.{hit} and some r.{hit}'{extra}"
                    planted = True
                keeps = " and ".join(keep_l)
                lines.append(f"  (some r: {R}s | r.{kf} = k and")
                lines.append("      " + " and ".join(assigns + [keeps] if keeps else assigns) + " and")
                lines.append(f"      {R}s' = {R}s and Allocated' = Allocated and (all t: {R} - r | keep[t]){keep_log} and")
                for f in inst:
                    lines.append("      " + sets.get(f, f"{sig(f)}' = {sig(f)}") + " and")
                lines[-1] = lines[-1].rstrip(" and")
                lines.append(f"  ) or ((no r: {R}s | r.{kf} = k) and stutter)")
                if labs:
                    self.report["steps"].append(f"{name}: the addressed {record} ({', '.join(labs)}); no {record} carries the {key}: writes nothing")
            L.append(f"pred {fn}[{', '.join(pdecl)}] {{")
            L.extend(lines)
            L.append("}")
            L.append("")
            args = ", ".join(d.split(":")[0] for d in pdecl)
            decl = ", ".join(pdecl)
            trans.append(f"(some {decl} | {fn}[{args}])" if pdecl else f"{fn}")

        # a planted step no action of the page has, the fault a twin added as a step of its own (the TLA+ twins'
        # restarts and remove, an edit surface): written only into a planted model
        extra = self.planted_step(plant, planted, R, K, kf, flds, inst, logf, L_, keep_log, fields)
        if extra:
            L.extend(extra)
            L.append("")
            trans.append("planted_step")
            planted = True
        L.append("fact transitions { always (" + "\n  or ".join(trans) + ") }")
        L.append("")

        # the guards left out
        for name, fn, params, effects in actions:
            g = [x for x in self.group[name].get("guard", [])
                 if (x["label"] if isinstance(x, dict) else str(x)) not in stated_guards.get(name, set())]
            if g:
                self.report["guards left out"].append(f"{name}: {', '.join(x['label'] if isinstance(x, dict) else str(x) for x in g)}")

        # ---- the assertions ----
        checks = []
        for kind, lab, arg, t in over_time:
            L.append(f"-- {lab}: {t}")
            if kind == "reuse":
                L.append(f"-- A {key} that enters the store was never carried by a {record} in it.")
                L.append(f"assert {sig(lab)} {{ always all i: {K} | (some r: {R}s' - {R}s | r.{kf}' = i) implies not (once i in {R}s.{kf}) }}")
            elif kind in ("caller", "allocated", "seam"):
                who = f"[{arg}]" if arg else "an action"
                L.append(f"-- The {key} of a {record} {who} records is the one the seam allocates in that step.")
                L.append(f"assert {sig(lab)} {{ always all r: {R}s' - {R}s | r.{kf}' in Allocated' - Allocated }}")
            elif kind == "identify":
                f = arg
                if fields.get(f) != "value":
                    L.pop()
                    self.report["unstated"].append(f"{lab}: {f} is no value field the model carries")
                    continue
                L.append(f"-- A {record} that enters the store does not take the {key} of a {record} that carried a matching {f} in it before.")
                L.append(f"assert {sig(lab)} {{ always all i: {K}, d: {sig(f)} | (some r: {R}s' - {R}s | r.{kf}' = i and r.{ident(f)}' = d) implies not (once some q: {R}s | q.{kf} = i and q.{ident(f)} = d) }}")
            elif kind == "names one":
                L.append(f"-- No two {record}s the store holds carry one {key}, and a {key} that enters the store with a {record} was never carried by one before.")
                L.append(f"assert {sig(lab)} {{ always ((all i: {K} | lone r: {R}s | r.{kf} = i) and "
                         f"(all i: {K} | (some r: {R}s' - {R}s | r.{kf}' = i) implies not (once i in {R}s.{kf}))) }}")
            elif kind == "never again":
                L.append(f"-- A {key} whose {record} leaves the store (taken out) is carried by no {record} in it ever after.")
                L.append(f"assert {sig(lab)} {{ always all i: {K} | (some r: {R}s - {R}s' | r.{kf} = i) implies after always i not in {R}s.{kf} }}")
            elif kind == "field fixed":
                L.append(f"-- Two versions of a {record}, in two states one after the other, carry one {arg} (a {record} is its {key}: Identity 1).")
                L.append(f"assert {sig(lab)} {{ always all r: {R}s, q: {R}s' | q.{kf}' = r.{kf} implies q.{ident(arg)}' = r.{ident(arg)} }}")
            elif kind == "key fixed":
                L.append(f"-- A {record} the store holds in two states one after the other carries one {key} in both.")
                L.append(f"assert {sig(lab)} {{ always all r: {R}s & {R}s' | r.{kf}' = r.{kf} }}")
            elif kind == "carry every":
                fs = self.words_list(arg)
                miss = [f for f in fs if f != key and f not in fields]
                if miss:
                    L.pop()
                    self.report["unstated"].append(f"{lab}: {', '.join(miss)} no field the model carries")
                    continue
                L.append(f"-- In every state, every {record} the store holds carries each of these fields.")
                L.append(f"assert {sig(lab)} {{ always all r: {R}s | " + " and ".join(f"some r.{kf if f == key else ident(f)}" for f in fs) + " }")
            elif kind == "log carries":
                L.append(f"-- In every state, the {log.lower()} carries its {arg}.")
                L.append(f"assert {sig(lab)} {{ always some {L_}.{ident(arg)} }}")
            elif kind == "log carries per":
                f, per = arg
                L.append(f"-- In every state, the {log.lower()} carries the {f} of every {per} a {record} the store holds carries.")
                L.append(f"assert {sig(lab)} {{ always all r: {R}s | some {L_}.{ident(f)}[r.{ident(per)}] }}")
            elif kind == "begin at":
                f, per, v = arg
                names = self.log_field_names(f)
                if names not in fields:
                    L.pop()
                    self.report["unstated"].append(f"{lab}: Term {f} names no field the model carries")
                    continue
                v = {"one": 1, "zero": 0}.get(v, v)
                L.append(f"-- The first {record} that enters the store carrying a {per} (none carried it before) carries {names} {v}.")
                L.append(f"assert {sig(lab)} {{ always all x: {ftype(per)}, n: {ftype(names)} | ((some r: {R}s' - {R}s | r.{ident(per)}' = x and "
                         f"r.{ident(names)}' = n) and not (once some q: {R}s | q.{ident(per)} = x)) implies n = {v} }}")
            elif kind == "share":
                of, g = arg if isinstance(arg, tuple) else (None, arg)
                gf = kf if g == key else ident(g)
                if of:
                    L.append(f"-- In every state, no two {record}s the store holds that carry one {of} carry one {g}.")
                    L.append(f"assert {sig(lab)} {{ always all a, b: {R}s | (a != b and a.{ident(of)} = b.{ident(of)}) implies a.{gf} != b.{gf} }}")
                else:
                    L.append(f"-- In every state, no two {record}s the store holds carry one {g}.")
                    L.append(f"assert {sig(lab)} {{ always all a, b: {R}s | a != b implies a.{gf} != b.{gf} }}")
            elif kind == "above earlier":
                g, _, per = arg
                if fields.get(g) != "number":
                    L.pop()
                    self.report["unstated"].append(f"{lab}: {g} is no number the model carries")
                    continue
                L.append(f"-- A {record} that enters the store carries a {g} above every {g} a {record} of its {per} carried in it before.")
                L.append(f"assert {sig(lab)} {{ always all x: {ftype(per)}, n: Int | (some r: {R}s' - {R}s | r.{ident(per)}' = x and "
                         f"r.{ident(g)}' = n) implies not (once some q: {R}s | q.{ident(per)} = x and q.{ident(g)} >= n) }}")
            elif kind == "remain":
                L.append(f"-- No {record} the store holds leaves it.")
                L.append(f"assert {sig(lab)} {{ always {R}s in {R}s' }}")
            elif kind == "fields fixed":
                fs = self.value_set(arg) or []
                miss = [f for f in fs if f != key and f not in fields]
                if not fs or miss:
                    L.pop()
                    self.report["unstated"].append(f"{lab}: Term {arg} is no value set of fields the model carries")
                    continue
                L.append(f"-- A {record} the store holds in two states one after the other carries one value of each {arg} in both.")
                L.append(f"assert {sig(lab)} {{ always all r: {R}s & {R}s' | " + " and ".join(
                    f"r.{x}' = r.{x}" for x in (kf if f == key else ident(f) for f in fs)) + " }")
            elif kind == "one per call":
                L.append(f"-- A step records one {record} at most.")
                L.append(f"assert {sig(lab)} {{ always lone {R}s' - {R}s }}")
            checks.append(sig(lab))
            self.report["stated"].append(f"{lab}: {t}")
            L.append("")
        # a sequence number counts the steps: the integers reach steps + 2 with room for the sign
        ints = any(k == "number" for k in fields.values()) or any(self.field_kind(f) == "number" for f in logf)
        bound = f"for {scope} but {max(4, (steps + 2).bit_length() + 1)} Int, {steps} steps" if ints else f"for {scope} but {steps} steps"
        for c in checks:
            L.append(f"check {c} {bound}")
        # a run, so a check that holds is not vacuous: some record is recorded, taken out and recorded again
        if takeout := [a for a in actions if any(e[1] == 'take out' for e in a[3])]:
            L.append(f"run SomeKeyEntersTwice {{ eventually (some {R}s and eventually (no {R}s and eventually some {R}s)) }} {bound}")
        else:
            L.append(f"run SomeRecord {{ eventually some {R}s }} {bound}")
        self.report["checks"] = checks
        if plant and not planted:
            raise SystemExit(f"--plant {plant}: no step of this page takes it")
        return "\n".join(L) + "\n"

    # ---- records that stand in a lifecycle (added by `proof: generated checks for Permissions`) --------------
    def read_lifecycle(self):
        """`EVERY <record> MUST stand in EXACTLY ONE OF <a>, <b>` (Permissions State 1), the record named as its
        Identity rule names it: (label, the field the members are of, the members), the field read off a `stand`
        effect setting one of the members (`[Revoke] MUST stand the grant in revoked`: the status), or None. Task's
        `EVERY known task MUST stand in ...` names a qualified record and stays with build."""
        try:
            record, _, _ = self.record_and_key()
        except SystemExit:
            return None
        hit = next(((lab, self.words_list(m.group(1))) for lab, t in self.rules.items()
                    if (m := re.match(rf"EVERY {re.escape(record)} MUST stand in EXACTLY ONE OF (.+)\.$", t))), None)
        if not hit:
            return None
        lab, members = hit
        for a in self.group.values():
            for e in a.get("effect", []):
                for x in self.shapes.get(e["label"], {}).get("shapes", []):
                    d = x.get("detail") or {}
                    if x["shape"] == "member" and d.get("member") in members and d.get("sets"):
                        return lab, d["sets"], members
        return None

    def pair_fields(self, term: str) -> list[str] | None:
        """Term pair: `one subject reference with one action scope, ...`: the fields a pair carries, or None."""
        m = re.match(r"one (.+?) with one (.+?)(?:,|\.|$)", self.terms.get(term, ""))
        return [m.group(1), m.group(2)] if m else None

    def set_member(self, term: str, mfield: str) -> str | None:
        """Term active grant set: `the grants of the grant set whose status EQUALS active`: the member, or None."""
        m = re.search(rf"whose {re.escape(mfield)} EQUALS (\w+)", self.terms.get(term, ""))
        return m.group(1) if m else None

    def life_forms(self, record: str, key: str, mfield: str, members: list[str]) -> list:
        """The forms over time of a record that stands in a lifecycle (build_lifecycle's docstring)."""
        R, K, F = re.escape(record), re.escape(key), re.escape(mfield)
        M = "|".join(re.escape(x) for x in members)
        cite = r"(?: \(.*\))?\.$"
        return [
            ("stand one of", rf"EVERY {R} MUST stand in EXACTLY ONE OF (.+)\.$"),
            ("member carries not", rf"An? ({M}) {R} MUST NOT carry (.+)\.$"),
            ("member carries", rf"An? ({M}) {R} MUST carry (.+)\.$"),
            ("member fixed", rf"An? ({M}) {R}'s (.+?) MUST NOT change\.$"),
            ("recorded fixed", rf"An? recorded {R}'s (.+?) MUST NOT change\.$"),
            ("no move", rf"An? {F} MUST NOT move from ({M}) to ({M})\.$"),
            ("held once", rf"An? (.+?) MUST NOT hold two ({M}) {R}s over one (.+?){cite}"),
            ("set held once", rf"The (.+?) MUST NOT hold two {R}s over one (.+?){cite}"),
            ("not in set", rf"An? ({M}) {R} MUST NOT stand in the (.+?){cite}"),
            ("precede", rf"IF (.+?) DOES NOT EQUAL blank THEN \1 MUST NOT PRECEDE (.+?){cite}"),
            ("remain", rf"The atom MUST NOT delete an? {R}(?: record)?\.$"),
            ("not in bulk", rf"The atom MUST NOT (\w+) an? (.+?)'s {R}s in bulk\.$"),
            ("caller", rf"The business caller MUST NOT supply an? {K} to \[([^\]]+)\]\.$"),
            ("in all", rf"IF no ({M}) {R} matches the (.+?) THEN the admitted concurrent \[([^\]]+)\] calls on the \2, "
                       rf".*MUST record EXACTLY ONE {R} in all{cite}"),
            # added by `proof: generated checks for Session`
            ("stood one field", rf"EVERY {R} \[([^\]]+)\] stood in ({M}) MUST carry (.+?) as the {R}'s one (.+?) field\.$"),
            ("stood carries", rf"(?:An?|EVERY) {R} \[([^\]]+)\] stood in ({M}) MUST carry (.+?)( that DOES NOT EQUAL blank)?\.$"),
            ("member carries", rf"EVERY ({M}) {R} MUST carry (.+)\.$"),
            ("no move out", rf"The atom MUST NOT offer a transition out of ({M})\.$"),
            ("no move out", rf"An? ({M}) {R} MUST NOT leave ({M})\.$"),
            ("remain", rf"The atom MUST NOT remove an? {R} from the database\.$"),
            ("remain", r"The atom MUST NOT offer a removal surface\.$"),
            ("count kept", rf"An action the atom offers MUST NOT reduce the {R} count\.$"),
            ("key fixed", rf"The atom MUST NOT change an? {K}\.$"),
            ("recorded fixed", rf"An action MUST NOT change an? recorded (.+?)\.$"),
            ("only writes", rf"An? {R}'s {F} and (.+?) fields MUST stand as the only fields a later action writes\.$"),
            ("allocated of", rf"\[([^\]]+)\] MUST give the {R} the {K} of the (.+?) the host allocates{cite}"),
            ("allocated field", rf"\[([^\]]+)\] MUST give the {R} the (.+?) the host allocated for the call{cite}"),
            ("allocated field", rf"The host MUST allocate an? (.+?) for \[([^\]]+)\] at the atom's seam\.$"),
            ("allocated field", rf"\[([^\]]+)\] MUST NOT take an? (.+?) from the business caller\.$"),
            ("host fresh", rf"The host MUST NOT allocate an? (.+?) whose {K} any {R} carries\.$"),
            ("per call", rf"Two concurrent \[([^\]]+)\] calls carrying one (.+?) MUST record two {R}s\.$"),
            ("not propagate", rf"The atom MUST NOT propagate a revocation across an? (.+?)'s other {R}s\.$"),
            ("no lapse write", rf"An? lapse MUST NOT (?:fire a transition|write to the {R})\.$"),
            ("no stored", rf"An? {R} MUST NOT carry a stored (\w+) {F}\.$"),
        ]

    def build_lifecycle(self, plant: str | None, steps: int, scope: int, life) -> str:
        """The time model of a record that stands in a lifecycle (Permissions: a grant, active or revoked): the record
        by its Identity rule, its key from the seam, the member field a set of members (State 1 says how many), a
        field stamped from the injected now an Int read off one clock that never goes back (Execution Contract Logic
        confinement 24 and 25) where a rule orders two instants, every other field a value; one step per writing
        action, printed from its effect shapes:
            the recording step (an effect `record`): under its condition `no <member> <record> matches the <pair>`
              (Term pair: `one <a> with one <b>`) it records one record, `the <record> carrying the <pair>` giving
              both fields from the call's inputs (an input named by a prefix of the field's words: `subject ref`),
              `stand ... in <member>`, `stamp <field> from the injected now`, and the key the seam allocates; a
              field no effect gives is absent (a revocation instant before any revoke); where the condition does
              not hold it writes nothing (Operation 33, 34);
            the addressed step (the call carries the key): the record the key addresses, `stand ... in <member>`
              and `stamp <field> from the injected now`, under the guards `IF the <record>'s <member field>
              EQUALS <member> THEN [A] MUST answer <refusal>` (it writes only where the field is not that member);
              a key that addresses no record writes nothing; every other guard is left out and reported.
        The forms over time, beside build's (seam, identify, carry every, key fixed, share):
            `EVERY <record> MUST stand in EXACTLY ONE OF <members>`: in every state a held record stands in one;
            `A <member> <record> MUST [NOT] carry <field>`: in every state such a record carries it (or not);
            `A <member> <record>'s <field> MUST NOT change`: a record standing in it keeps the field across a step;
            `A recorded <record>'s <fields> MUST NOT change`: a held record keeps each across a step;
            `A <member field> MUST NOT move from <a> to <b>`: no held record goes from a to b in a step;
            `A <x> MUST NOT hold two <member> <record>s over one <y>`, and `The <set> MUST NOT hold two <record>s over
              one <pair>` (Term <set>: `whose <member field> EQUALS <member>`): in every state no two held records in
              the member share both fields;
            `A <member> <record> MUST NOT stand in the <set>`: in every state no held record in it is in the set;
            `IF <a> DOES NOT EQUAL blank THEN <a> MUST NOT PRECEDE <b>`: in every state a held record carrying both
              carries an a at or after its b;
            `The atom MUST NOT delete a <record> record`: no held record leaves the store;
            `The business caller MUST NOT supply a <key> to [<A>]`: the key of a record that enters is the one the
              seam allocates in that step;
            `IF no <member> <record> matches the <pair> THEN the admitted concurrent [<A>] calls on the <pair>, ...,
              MUST record EXACTLY ONE <record> in all`: the steps are serialized (Execution Contract Database 2), so
              a record enters over a pair only where no record in the member is held over it.
        Its plants (LIFE_PLANTS) are named for the twins whose faults they are."""
        llab, mfield, members = life
        record, key, id_rule = self.record_and_key()
        R, K, kf, F, mf = sig(record), sig(key), ident(key), sig(mfield), ident(mfield)
        RS = f"{R}s"
        self.report["record"] = f"{record}, keyed by {key} ({id_rule}); stands in {' or '.join(members)} ({llab})"
        allocs = self.seam_actions(key)
        alloc_actions = {a for a, _ in allocs}
        over_time = self.over_time(record, key, self.life_forms(record, key, mfield, members))
        LP = self.life_table()
        if plant and plant not in LP:
            raise SystemExit(f"--plant {plant}: the page's records stand in a lifecycle; one of {', '.join(LP)}")
        against = None
        if plant:
            against = next((x for x in over_time if x[0] in LP[plant]), None)
            if against is None:
                raise SystemExit(f"--plant {plant}: the page has no rule of the form it breaks ({LP[plant][0]})")
        planted = False
        # added by `proof: generated checks for Session`: the actions a rule names as standing a record in a member
        # (`A <record> [<A>] stood in <member> MUST carry ...`), which the model records (stood_by, a history the model
        # keeps, no field of the page); a blank input read as none where a rule says a stood record carries a field
        # `that DOES NOT EQUAL blank` (the inputs the guards `IF <input> EQUALS blank THEN ... answer` refuse then
        # vary each step on the one Call); a stored member beside the lifecycle's where a rule says a record MUST NOT
        # carry it (`A session MUST NOT carry a stored expired status`)
        stood_acts = list(dict.fromkeys(arg[0] for kind, _, arg, _ in over_time if kind in ("stood carries", "stood one field")))
        blankable = any(kind == "stood carries" and arg[3] for kind, _, arg, _ in over_time)
        extra_members = [arg for kind, _, arg, _ in over_time if kind == "no stored" and arg not in members]
        for kind, lab, arg, _ in over_time:
            if kind == "allocated of" and arg[0] not in alloc_actions:
                # `[Issue] MUST give the session the session token digest of the session token the host allocates`
                allocs.append((arg[0], lab))
                alloc_actions.add(arg[0])
        fresh: list[str] = []          # a field the host allocates beside the key (`... the session id the host allocated`)

        # the fields: what the rules over time name; an instant two of them order is read off the clock
        fields: dict[str, str] = {mfield: "member"}
        ordered = {f for kind, _, arg, _ in over_time if kind == "precede" for f in arg}
        pair_of: dict[str, list[str]] = {}
        owners = self.field_owners()

        def nf(f: str) -> str:
            # `a session id` (State 15): the field's name, an article taken off where only the rest names a field
            m = re.match(r"an? (.+)$", f)
            return m.group(1) if m and f not in owners and m.group(1) in owners else f

        def add(f: str):
            f = nf(f)
            if f != key and f not in fields:
                fields[f] = "clock" if f in ordered else "value"
        for kind, lab, arg, t in over_time:
            if kind == "carry every":
                for f in self.words_list(arg):
                    add(f)
            elif kind == "identify":
                for f in re.split(r" with the ", arg):
                    add(f)
            elif kind in ("member carries", "member carries not", "member fixed"):
                for f in self.words_list(arg[1]):
                    add(f)
            elif kind == "recorded fixed":
                for f in self.words_list(arg):
                    add(f)
            elif kind == "precede":
                for f in arg:
                    add(f)
            elif kind in ("stood carries", "stood one field"):
                for f in self.words_list(arg[2]):
                    add(f)
            elif kind == "share":
                g = arg if isinstance(arg, str) else arg[-1]
                if nf(g) in owners and stood_acts:
                    add(g)
            elif kind == "allocated field":
                f = next((nf(x) for x in arg if nf(x) in owners), None)
                if f and f != key:
                    add(f)
                    if f not in fresh:
                        fresh.append(f)
            elif kind in ("held once", "set held once", "in all"):
                pf = self.pair_fields(arg[-1]) if kind != "held once" else [arg[0], arg[2]]
                if kind == "in all":
                    pf = self.pair_fields(arg[1])
                if pf:
                    pair_of[lab] = pf
                    for f in pf:
                        add(f)
        clocks = [f for f, k in fields.items() if k == "clock"]

        def ftype(f: str) -> str:
            return "Int" if fields.get(f) == "clock" else sig(f)

        def pair_match(t: str, pf: list[str], ins: dict[str, str], primed: bool = False) -> str:
            q = "'" if primed else ""
            return " and ".join(f"{t}.{ident(f)}{q} = {ins[f]}" for f in pf)

        # each writing action's effects, from the shapes
        actions = []
        for name, a in self.group.items():
            m = re.match(r"(\w+)\((.*)\)$", a.get("signature", ""))
            if not m:
                continue
            fn, params = m.group(1), [p.strip() for p in m.group(2).split(",") if p.strip()]
            effects = []
            for e in a.get("effect", []):
                r = self.shapes.get(e["label"], {})
                verbs = [x["detail"]["verb"] for x in r.get("shapes", []) if x["shape"] == "effect"]
                if verbs:
                    effects.append((e["label"], verbs[0], r.get("shapes", []), r.get("cond")))
            if any(v not in ("append", "carry", "order") for _, v, _, _ in effects):
                actions.append((name, fn, params, effects))

        def gives(effects) -> dict[str, str]:
            """`[A] MUST give the <record> the <input> the call carries [as the <field>]`: the input's words, the field."""
            out = {}
            for _, verb, sh, _ in effects:
                if verb == "give":
                    f = next((x["detail"]["field"] for x in sh if x["shape"] == "field"), None)
                    i = next((x["detail"]["input"] for x in sh if x["shape"] == "input"), None)
                    if f and i:
                        out[i] = f
            return out

        def blank_guards(name: str) -> dict[str, str]:
            """The guards `IF [the <record>'s <member field> EQUALS <member> AND] <input> EQUALS blank THEN [A] MUST
            answer <refusal>` of an action, read where `blankable`: the input's words, the guard's label."""
            out = {}
            if not blankable:
                return out
            for gd in self.group.get(name, {}).get("guard", []):
                gl = gd["label"] if isinstance(gd, dict) else str(gd)
                c = self.shapes.get(gl, {}).get("cond") or {}
                parts = c.get("and") or [c]
                ins = [(x.get("left") or {}).get("detail", {}).get("input") for x in parts
                       if x.get("cmp") == "Equals" and (x.get("left") or {}).get("shape") == "input"
                       and ((x.get("right") or {}).get("detail") or {}).get("constant") == "blank"]
                mem = [x for x in parts if x.get("cmp") == "Equals" and ((x.get("left") or {}).get("detail") or {}).get("field") == mfield
                       and ((x.get("right") or {}).get("detail") or {}).get("member") in members]
                if len(ins) == 1 and ins[0] and len(ins) + len(mem) == len(parts):
                    out[ins[0]] = gl
            return out

        def field_of(p: str, effects) -> str | None:
            f = next((x for x, k in fields.items() if k == "value" and (x == p or x.startswith(p + " ")
                                                                         or x.startswith(p) and len(p) > 4)), None)
            if f is None:
                g = gives(effects).get(p)
                f = g if g in fields and fields[g] == "value" else None
            return f

        call_in = {}       # a blankable input's field: the Call's relation for it
        for name, fn, params, effects in actions:
            for i in blank_guards(name):
                f = field_of(i, effects)
                if f:
                    call_in[f] = f"Call.in_{ident(f)}"

        L = []
        L.append(f"-- {self.page.stem}_time.als: generated by tools/grace/alloy_time.py from {self.page}; do not edit.")
        L.append(f"-- The {record} records over time, each standing in {' or '.join(members)}, the seam's allocation of the {key},")
        L.append("-- one step per action that writes, and the page's rules over time as temporal assertions. Read the printer's")
        L.append("-- docstring (build_lifecycle) for each form.")
        if plant:
            L.append(f"-- PLANTED FAULT: {plant} (against {against[1]}); not the page.")
        L.append(f"module {ident(self.page.stem)}_time")
        L.append("")
        L.append(f"sig {K} {{}}")
        L.append(f"enum {F} {{ {', '.join(members + extra_members)} }}")
        for f, k in fields.items():
            if k == "value":
                L.append(f"sig {sig(f)} {{}}")
        if clocks:
            L.append("one sig Clock { var now: Int }   -- the injected now: one clock, never going back (Logic confinement 24, 25)")
        if stood_acts:
            L.append(f"enum StoodBy {{ {', '.join('by_' + ident(a) for a in stood_acts)} }}   -- which action stood a {record} in {members[-1]} (the model's history)")
        if call_in:
            L.append("one sig Call {   -- the inputs a guard refuses blank, none where the call carries them blank; free each step")
            L.append(",\n".join(f"  var in_{ident(f)}: lone {sig(f)}" for f in call_in))
            L.append("}")
        if plant == "grant-id-from-pair":
            pf = next(iter(pair_of.values()))
            L.append(f"one sig PairKey {{ of: {sig(pf[0])} -> {sig(pf[1])} -> one {K} }}   -- PLANTED: a key computed from the pair")
        L.append("")
        L.append(f"-- the {record}s the store may hold (slots); which are held is {RS} below")
        body = [f"  var {kf}: lone {K}", f"  var {mf}: set {F}"]
        body += [f"  var {ident(f)}: lone {ftype(f)}" for f, k in fields.items() if k != "member"]
        if stood_acts:
            body.append("  var stood_by: lone StoodBy")
        L.append(f"sig {R} {{\n" + ",\n".join(body) + "\n}")
        L.append(f"var sig {RS} in {R} {{}}                 -- the {record}s the store holds")
        L.append(f"var sig Allocated in {K} {{}}          -- the {key}s the seam has allocated ({', '.join(l for _, l in allocs)}; Logic confinement 16)")
        L.append("")
        L.append(f"fact init {{ no {RS} and no Allocated" + (" and Clock.now >= 0" if clocks else "") + " }")
        if clocks:
            L.append("fact clock { always Clock.now' >= Clock.now }")
        L.append("")
        flds = [kf, mf] + [ident(f) for f, k in fields.items() if k != "member"]
        if stood_acts:
            flds.append("stood_by")
        L.append(f"pred keep[t: {R}] {{ " + " and ".join(f"t.{x}' = t.{x}" for x in flds) + " }")
        L.append(f"pred stutter {{ {RS}' = {RS} and Allocated' = Allocated and all t: {R} | keep[t] }}")
        L.append("")

        trans = ["stutter"]
        step_of: dict = {}
        for name, fn, params, effects in actions:
            pdecl, pnames = [], {}
            for p in params:
                if p == key:
                    pdecl.append(f"k: {K}")
                    pnames[p] = "k"
                    continue
                f = field_of(p, effects)
                if f and f in call_in and p in blank_guards(name):
                    pnames[f] = call_in[f]
                elif f:
                    pdecl.append(f"in_{ident(f)}: {sig(f)}")
                    pnames[f] = f"in_{ident(f)}"
            admit = [f"some {pnames[f]}" for f in pnames if pnames[f].startswith("Call.")]
            lines, used = [], []
            rec = [e for e in effects if e[1] == "record" and any(
                x["shape"] == "lookup" and (x.get("detail") or {}).get("new") and not x["detail"].get("in all")
                for x in e[2])]
            if rec:
                lab, verb, sh, cond = rec[0]
                if name not in alloc_actions:
                    self.report["unstated"].append(f"{name}: records a {record} and no rule says where its {key} comes from")
                    continue
                # the condition: `no <member> <record> matches the <pair>`
                guard, gpair, gmem = None, None, None
                if cond:
                    d = (cond.get("pred") or {}).get("detail") or {}
                    lt, rt = (d.get("left") or {}).get("detail") or {}, (d.get("right") or {}).get("detail") or {}
                    gmem = (lt.get("filter") or {}).get("state")
                    gpair = self.pair_fields(rt.get("term", ""))
                    if d.get("predicate") == "matches" and lt.get("quant") == "none" and gmem in members and gpair \
                            and all(f in pnames for f in gpair):
                        guard = f"(no t: {RS} | t.{mf} = {gmem} and {pair_match('t', gpair, pnames)})"
                    else:
                        self.report["unstated"].append(f"{name} {lab}: condition `{cond['pred']['text']}` has no form here")
                        continue
                bg = blank_guards(name)
                if admit:
                    # the guards that refuse a blank input (Operation 4, 5, 66): the step records only where each is carried
                    if plant == "issue-principal-unguarded":
                        admit, planted = [a for a in admit if "principal" not in a], True
                    if plant == "issue-issuer-unguarded":
                        admit, planted = [a for a in admit if "issued_by" not in a], True
                    guard = "(" + " and ".join(admit + ([guard] if guard else [])) + ")" if admit else guard
                assign = {}
                for lab2, verb2, sh2, cond2 in effects:
                    if verb2 == "record":
                        if any(x["shape"] == "lookup" and (x.get("detail") or {}).get("in all") for x in sh2):
                            used.append(f"{lab2} (the steps are serialized: its condition is the step's)")
                            continue
                        for x in sh2[[y["shape"] for y in sh2].index("effect") + 1:]:
                            pf = self.pair_fields((x.get("detail") or {}).get("term", "")) if x["shape"] == "derived" else None
                            if pf and all(f in pnames for f in pf):
                                for f in pf:
                                    assign[f] = f"r.{ident(f)}' = {pnames[f]}"
                        used.append(lab2)
                    elif verb2 == "stand":
                        mem = next((x["detail"]["member"] for x in sh2 if x["shape"] == "member"
                                    and x["detail"].get("sets") == mfield), None)
                        if mem:
                            assign[mfield] = f"r.{mf}' = {mem}"
                            used.append(lab2)
                    elif verb2 == "stamp":
                        f = next((x["detail"]["field"] for x in sh2 if x["shape"] == "field"), None)
                        now = any(x["shape"] == "constant" and x["detail"].get("constant") == "injected now" for x in sh2)
                        if f in fields and fields[f] == "clock" and now:
                            assign[f] = f"r.{ident(f)}' = Clock.now"
                            used.append(lab2)
                        elif f in fields:
                            assign[f] = f"some r.{ident(f)}'"
                            used.append(lab2)
                        else:
                            self.report["effects left out"].append(f"{name} {lab2}: stamp {f} (a field no stated rule reads)")
                    elif verb2 == "give" and self.gives_allocated_key(sh2, key):
                        used.append(lab2)
                    elif verb2 == "give" and (gf := next((x["detail"]["field"] for x in sh2 if x["shape"] == "field"), None)) in fresh \
                            and any(x["shape"] == "constant" and x["detail"].get("constant") == "allocated" for x in sh2):
                        # `give the <record> the <field> the host allocated for the call` (Operation 62): one no record
                        # held has carried (Capability requirement 14: a session id no session has carried)
                        g = ident(gf)
                        assign[gf] = f"(some j: {sig(gf)} | r.{g}' = j and not (once some q: {RS} | q.{g} = j))"
                        used.append(lab2)
                    elif verb2 == "give" and (gf := next((x["detail"]["field"] for x in sh2 if x["shape"] == "field"), None)) in pnames:
                        # `give the <record> the <input> the call carries` (Operation 50, 51, 67)
                        assign[gf] = f"r.{ident(gf)}' = {pnames[gf]}"
                        used.append(lab2)
                    else:
                        self.report["effects left out"].append(f"{name} {lab2}: {verb2} (no form beside record)")
                for f in fields:
                    if f not in assign:
                        assign[f] = f"no r.{ident(f)}'"
                        self.report["steps"].append(f"{name}: the {record} it records carries no {f} (no effect gives it)")
                key_line = f"(some i: {K} - Allocated | r.{kf}' = i and Allocated' = Allocated + i)"
                if plant == "grant-status-unwritten":
                    assign[mfield], planted = f"no r.{mf}'", True
                if plant == "grant-id-unwritten":
                    key_line, planted = f"no r.{kf}' and Allocated' = Allocated", True
                if plant == "grant-id-from-pair":
                    k_ = "PairKey.of[" + "][".join(pnames[f] for f in gpair) + "]"
                    key_line, planted = f"r.{kf}' = {k_} and Allocated' = Allocated + {k_}", True
                if plant == "grant-rounds-up":
                    f = next(f for f in clocks if assign[f].endswith("Clock.now"))
                    assign[f], planted = f"r.{ident(f)}' = plus[Clock.now, 1]", True
                if plant in ("grant-held-recorded", "grant-held-records"):
                    guard, planted = None, True
                if plant == "grant-guard-outside-transaction":
                    guard, planted = f"(before {guard})", True
                # Session's plants on the recording step
                if plant == "issue-drops-issuer" and "issued by reference" in assign:
                    assign["issued by reference"], planted = "no r.issued_by_reference'", True
                if plant == "issue-no-default" and "expiry instant" in assign:
                    # PLANTED: a call supplying no session duration (which the model does not carry) records no expiry instant
                    assign["expiry instant"], planted = "lone r.expiry_instant'", True
                if plant == "issue-schedules-revocation" and "revocation instant" in assign:
                    assign["revocation instant"], planted = "some r.revocation_instant'", True
                if plant == "issue-mints-token":
                    key_line, planted = f"some r.{kf}' and Allocated' = Allocated", True
                if plant == "host-recycles-token":
                    key_line = (f"(some i: {K} - {{ t: {RS} | t.{mf} = {members[0]} }}.{kf} | r.{kf}' = i and Allocated' = Allocated + i)")
                    planted = True
                stood_new = " and no r.stood_by'" if stood_acts else ""
                rec_body = [f"(some r: {R} - {RS} |",
                            f"      {RS}' = {RS} + r and {key_line} and",
                            "      " + " and ".join(assign[f] for f in fields) + stood_new + " and",
                            f"      (all t: {R} - r | keep[t]))"]
                if plant == "issue-upserts-principal":
                    # PLANTED: where an active session carries the call's principal reference, the call rewrites it
                    pr = next(f for f in fields if f.startswith("principal"))
                    sub = lambda x: re.sub(r"\br\.", "u.", x)
                    up = (f"(some u: {RS} | u.{mf} = {members[0]} and u.{ident(pr)} = {pnames[pr]} and {RS}' = {RS} and "
                          + sub(key_line) + " and " + " and ".join(sub(assign[f]) for f in fields) + sub(stood_new)
                          + f" and (all t: {R} - u | keep[t]))")
                    rec_body = [f"((some u: {RS} | u.{mf} = {members[0]} and u.{ident(pr)} = {pnames[pr]}) implies {up}",
                                "    else " + rec_body[0]] + rec_body[1:] + [")"]
                    planted = True
                if plant == "grant-reactivates":
                    # PLANTED: where a grant over the pair stands revoked, it is brought back instead
                    back = (f"(some q: {RS} | q.{mf} = {members[-1]} and {pair_match('q', gpair, pnames)})")
                    rec_body = [f"({back} implies (some q: {RS} | q.{mf} = {members[-1]} and {pair_match('q', gpair, pnames)} and",
                                f"      q.{mf}' = {gmem} and " + " and ".join(f"q.{x}' = q.{x}" for x in flds if x != mf)
                                + f" and (all t: {R} - q | keep[t]) and {RS}' = {RS} and Allocated' = Allocated)",
                                "    else " + rec_body[0]] + rec_body[1:] + [")"]
                    planted = True
                held = "stutter"
                if plant == "grant-held-restamps":
                    # PLANTED: the call over a held pair restamps the held record's instant
                    f = next(f for f in clocks if assign[f].endswith("Clock.now"))
                    held = (f"(some q: {RS} | q.{mf} = {gmem} and {pair_match('q', gpair, pnames)} and q.{ident(f)}' = Clock.now and "
                            + " and ".join(f"q.{x}' = q.{x}" for x in flds if x != ident(f))
                            + f" and (all t: {R} - q | keep[t]) and {RS}' = {RS} and Allocated' = Allocated)")
                    planted = True
                if guard:
                    lines.append(f"  {guard} implies {rec_body[0]}")
                    lines.extend(rec_body[1:])
                    lines.append(f"  else {held}")
                else:
                    lines.append(f"  {rec_body[0]}")
                    lines.extend(rec_body[1:])
                gl = [gd["label"] if isinstance(gd, dict) else str(gd) for gd in self.group[name].get("guard", [])]
                gl = [x for x in gl if x not in bg.values() or not admit]
                if bg and admit:
                    used.append(f"only where {', '.join(bg)} carried: {', '.join(bg.values())}")
                if gl:
                    self.report["guards left out"].append(f"{name}: {', '.join(gl)}")
                self.report["steps"].append(f"{name}: record, under {cond['pred']['text'] if cond else 'no condition'} "
                                            f"({', '.join(used)}); otherwise writes nothing")
            elif "k" in pnames.values():
                # the guards the step honours: `IF the <record>'s <member field> EQUALS <member> THEN ... answer`
                not_in, left = [], []
                for gd in self.group[name].get("guard", []):
                    gl = gd["label"] if isinstance(gd, dict) else str(gd)
                    c = self.shapes.get(gl, {}).get("cond") or {}
                    lf, rt = (c.get("left") or {}).get("detail") or {}, (c.get("right") or {}).get("detail") or {}
                    if c.get("cmp") == "Equals" and lf.get("field") == mfield and lf.get("which") == "addressed" \
                            and rt.get("member") in members:
                        not_in.append((rt["member"], gl))
                    elif c.get("exists") and any((x.get("detail") or {}).get("input") == key for x in c["exists"]):
                        pass        # `IF no <record> EXISTS for the <key>`: the step's lookup by key
                    elif admit and gl in blank_guards(name).values():
                        pass        # `IF ... <input> EQUALS blank THEN ... answer`: the step writes only where it is carried
                    else:
                        left.append(gl)
                if left:
                    self.report["guards left out"].append(f"{name}: {', '.join(left)}")
                assign, labs = {}, []
                for lab2, verb2, sh2, cond2 in effects:
                    if verb2 == "stand":
                        mem = next((x["detail"]["member"] for x in sh2 if x["shape"] == "member"
                                    and x["detail"].get("sets") == mfield), None)
                        if mem:
                            assign[mf] = f"r.{mf}' = {mem}"
                            if name in stood_acts:
                                assign["stood_by"] = f"r.stood_by' = by_{ident(name)}"
                            labs.append(lab2)
                            continue
                    if verb2 == "give":
                        gf = next((x["detail"]["field"] for x in sh2 if x["shape"] == "field"), None)
                        if gf in pnames:
                            # `give the <record> the <input> the call carries [as the <field>]` (Operation 30, 31)
                            assign[ident(gf)] = f"r.{ident(gf)}' = {pnames[gf]}"
                            labs.append(lab2)
                            continue
                    if verb2 == "stamp":
                        f = next((x["detail"]["field"] for x in sh2 if x["shape"] == "field"), None)
                        now = any(x["shape"] == "constant" and x["detail"].get("constant") == "injected now" for x in sh2)
                        if f in fields and fields[f] == "clock" and now:
                            assign[ident(f)] = f"r.{ident(f)}' = Clock.now"
                            labs.append(lab2)
                            continue
                        if f in fields:
                            assign[ident(f)] = f"some r.{ident(f)}'"
                            labs.append(lab2)
                            continue
                    self.report["effects left out"].append(f"{name} {lab2}: {verb2} (no form for an addressed record)")
                stamped = [x for x in assign if x not in (mf, "stood_by")]
                if plant == "revoke-adds-revoked":
                    assign[mf], planted = f"r.{mf}' = r.{mf} + {members[-1]}", True
                if plant == "revoke-keeps-active":
                    assign[mf], planted = f"r.{mf}' = r.{mf}", True
                if plant == "revoke-stores-expired" and extra_members:
                    # PLANTED: a lapsed session (the model leaves open which are) stored in the derived member instead
                    assign[mf], planted = f"r.{mf}' in {members[-1]} + {extra_members[0]}", True
                if plant == "revoke-actor-unguarded":
                    admit, planted = [a for a in admit if "revoked_by" not in a], True
                if plant == "revoke-reason-unguarded":
                    admit, planted = [a for a in admit if "reason" not in a], True
                if plant == "permissions-buggy":
                    assign[mf], planted = f"r.{mf}' = {' + '.join(members)}", True
                if plant == "revoke-unstamped" and stamped:
                    del assign[stamped[0]]
                    planted = True
                if plant == "revoke-backdated" and stamped:
                    assign[stamped[0]] = f"some r.{stamped[0]}' and r.{stamped[0]}' <= Clock.now"
                    planted = True
                if plant == "revoke-fields-dropped":
                    for f, k in fields.items():
                        if k != "member" and ident(f) not in assign:
                            assign[ident(f)] = f"no r.{ident(f)}'"
                    planted = True
                if plant == "revoke-restamps-grant":
                    f = next((ident(f) for f in clocks if ident(f) not in assign), None)
                    if f:
                        assign[f], planted = f"r.{f}' = Clock.now", True
                key_line = "Allocated' = Allocated"
                if plant in ("revoke-reissues-id", "revoke-rotates-token"):
                    assign[kf] = f"(some h: {K} - Allocated | r.{kf}' = h and Allocated' = Allocated + h)"
                    key_line, planted = None, True
                held = f"{RS}' = {RS}"
                others = f"(all t: {R} - r | keep[t])"
                if plant == "revoke-by-subject":
                    # PLANTED: every other grant in the first member carrying the record's first pair field goes too
                    pf0 = ident(next(iter(pair_of.values()))[0])
                    a, b = members[0], members[-1]
                    others = (f"(all t: {R} - r | (t in {RS} and t.{mf} = {a} and t.{pf0} = r.{pf0}) implies "
                              f"(t.{mf}' = {b} and " + " and ".join(
                                  f"t.{x}' = " + ("Clock.now" if x in [ident(c) for c in clocks] and assign.get(x, "").endswith("Clock.now") else f"t.{x}")
                                  for x in flds if x != mf) + ") else keep[t])")
                    planted = True
                if plant == "revoke-by-principal":
                    # PLANTED: every other active session of the record's principal reference is cancelled with it
                    pr = ident(next(f for f in fields if f.startswith("principal")))
                    a, b = members[0], members[-1]
                    others = (f"(all t: {R} - r | (t in {RS} and t.{mf} = {a} and t.{pr} = r.{pr}) implies "
                              f"(t.{mf}' = {b} and " + " and ".join(
                                  (f"t.{x}' = r.{x}'" if x in assign else f"t.{x}' = t.{x}") for x in flds if x != mf)
                              + ") else keep[t])")
                    planted = True
                if plant == "revoke-deletes":
                    held, planted = f"{RS}' = {RS} - r", True
                keeps = [f"r.{x}' = r.{x}" for x in flds if x not in assign]
                when = "".join(f" and r.{mf} != {m}" for m, _ in not_in)
                if plant == "revoke-toggles":
                    # PLANTED: a revoked session is put back in the first member, an un-revoke
                    when = "".join(f" and r.{mf} != {m}" for m, _ in not_in if m != members[-1])
                    assign[mf] = f"(r.{mf} = {members[-1]} implies r.{mf}' = {members[0]} else r.{mf}' = {members[-1]})"
                    planted = True
                when += "".join(f" and {a}" for a in admit)
                lines.append(f"  (some r: {RS} | r.{kf} = k{when} and")
                lines.append("      " + " and ".join(list(assign.values()) + keeps) + " and")
                lines.append(f"      {held}" + (f" and {key_line}" if key_line else "") + f" and {others}")
                lines.append(f"  ) or ((no r: {RS} | r.{kf} = k{when}) and stutter)")
                self.report["steps"].append(
                    f"{name}: the addressed {record} ({', '.join(labs)})" +
                    "".join(f"; one standing in {m} writes nothing ({gl})" for m, gl in not_in) +
                    f"; no {record} carries the {key}: writes nothing")
            elif bulk := next(((lab2, x["detail"]) for lab2, verb2, sh2, _ in effects if verb2 == "stand" for x in sh2
                                if x["shape"] == "lookup" and (x.get("detail") or {}).get("quant") == "every"
                                and ((x["detail"].get("filter") or {}).get("carrying") or {}).get("shape") == "input"), None):
                # `[A] MUST stand in <member> EVERY <member> <record> that carries the <input>` (Session Operation 68,
                # added by `proof: generated checks for Session`): each such record held, in one step; a stamp from the
                # injected now on each; nothing else written (`MUST NOT record`, `MUST NOT write a <record> other than`)
                lab2, d = bulk
                st, inp = d["filter"].get("state"), d["filter"]["carrying"]["detail"]["input"]
                f = field_of(inp, effects) or (inp if inp in fields else None)
                to = next((x["detail"]["member"] for _, v, sh2, _ in effects if v == "stand" for x in sh2
                           if x["shape"] == "member" and x["detail"].get("sets") == mfield), None)
                if not (f and st in members and to):
                    self.report["unstated"].append(f"{name}: writes EVERY {st} {record} carrying {inp}, a form not read here")
                    continue
                if f not in pnames:
                    pdecl.append(f"in_{ident(f)}: {sig(f)}")
                    pnames[f] = f"in_{ident(f)}"
                ch = {mf: f"t.{mf}' = {to}"}
                labs = [lab2]
                if name in stood_acts:
                    ch["stood_by"] = f"t.stood_by' = by_{ident(name)}"
                for l3, v3, sh3, _ in effects:
                    if v3 == "stamp":
                        sf = next((x["detail"]["field"] for x in sh3 if x["shape"] == "field"), None)
                        if sf in fields:
                            ch[ident(sf)] = f"some t.{ident(sf)}'"
                            labs.append(l3)
                ch.update({x: f"t.{x}' = t.{x}" for x in flds if x not in ch})
                lines.append(f"  {RS}' = {RS} and Allocated' = Allocated and")
                lines.append(f"  (all t: {R} | (t in {RS} and t.{mf} = {st} and t.{ident(f)} = {pnames[f]}) implies")
                lines.append("      (" + " and ".join(ch[x] for x in flds) + ")")
                lines.append("    else keep[t])")
                self.report["steps"].append(f"{name}: EVERY {st} {record} carrying the {f} ({', '.join(labs)}); "
                                            "every other kept; none: writes nothing")
            else:
                self.report["unstated"].append(f"{name}: writes, and its call carries no {key} to address a record")
                continue
            L.append(f"pred {fn} {{" if call_in and not pdecl else f"pred {fn}[{', '.join(pdecl)}] {{")
            L.extend(lines)
            L.append("}")
            L.append("")
            args = ", ".join(d.split(":")[0] for d in pdecl)
            trans.append(f"(some {', '.join(pdecl)} | {fn}[{args}])" if pdecl else fn)
            step_of[name] = (fn, pdecl, args, list(admit), dict(pnames), "k" in pnames.values())
        calls = list(trans)
        if plant in ("read-materializes", "tick-expires") and extra_members:
            # PLANTED: a [Read] (read-materializes) or the clock reaching a deadline (tick-expires) stores the derived
            # member on the active records it reads as lapsed (which the model leaves open)
            who = "a read" if plant == "read-materializes" else "the clock reaching a deadline, no call,"
            L.append(f"-- PLANTED: {who} stores {extra_members[0]} on some {members[0]} {record}s")
            L.append(f"pred planted_step {{ {RS}' = {RS} and Allocated' = Allocated and some {{ t: {RS} | t.{mf} = {members[0]} }} and "
                     f"all t: {R} | (t in {RS} and t.{mf} = {members[0]} and t.{mf}' = {extra_members[0]} and "
                     + " and ".join(f"t.{x}' = t.{x}" for x in flds if x != mf) + ") or keep[t] }")
            L.append("")
            trans.append("planted_step")
            planted = True
        if plant == "validate-slides" and "expiry instant" in fields:
            # PLANTED: a valid [Validate] pushes the expiry instant of an active record on
            L.append(f"-- PLANTED: a valid validate pushes an {members[0]} {record}'s expiry instant on")
            L.append(f"pred planted_step {{ {RS}' = {RS} and Allocated' = Allocated and some r: {RS} | r.{mf} = {members[0]} and "
                     f"r.expiry_instant' != r.expiry_instant and some r.expiry_instant' and "
                     + " and ".join(f"r.{x}' = r.{x}" for x in flds if x != "expiry_instant") + f" and (all t: {R} - r | keep[t]) }}")
            L.append("")
            trans.append("planted_step")
            planted = True
        if plant == "read-purges-revoked":
            L.append(f"-- PLANTED: a read takes the {record}s standing in {members[-1]} out of the store")
            L.append(f"pred planted_step {{ {RS}' = {RS} - {{ t: {RS} | t.{mf} = {members[-1]} }} and Allocated' = Allocated and all t: {R} | keep[t] }}")
            L.append("")
            trans.append("planted_step")
            planted = True
        L.append("fact transitions { always (" + "\n  or ".join(trans) + ") }")
        L.append("")

        # ---- the assertions ----
        checks = []
        for kind, lab, arg, t in over_time:
            L.append(f"-- {lab}: {t}")
            if kind in ("caller", "allocated", "seam"):
                who = f"[{arg}]" if arg else "an action"
                L.append(f"-- The {key} of a {record} {who} records is the one the seam allocates in that step.")
                L.append(f"assert {sig(lab)} {{ always all r: {RS}' - {RS} | r.{kf}' in Allocated' - Allocated }}")
            elif kind == "identify":
                fs = re.split(r" with the ", arg)
                if any(f not in fields for f in fs):
                    L.pop()
                    self.report["unstated"].append(f"{lab}: {arg} names no field the model carries")
                    continue
                vs = ", ".join(f"d{i}: {ftype(f)}" for i, f in enumerate(fs))
                now_ = " and ".join(f"r.{ident(f)}' = d{i}" for i, f in enumerate(fs))
                was = " and ".join(f"q.{ident(f)} = d{i}" for i, f in enumerate(fs))
                L.append(f"-- A {record} that enters the store does not take the {key} of a {record} that carried a matching {arg} in it before.")
                L.append(f"assert {sig(lab)} {{ always all i: {K}, {vs} | (some r: {RS}' - {RS} | r.{kf}' = i and {now_}) "
                         f"implies not (once some q: {RS} | q.{kf} = i and {was}) }}")
            elif kind == "carry every":
                fs = self.words_list(arg)
                L.append(f"-- In every state, every {record} the store holds carries each of these fields.")
                L.append(f"assert {sig(lab)} {{ always all r: {RS} | " + " and ".join(f"some r.{kf if nf(f) == key else ident(nf(f))}" for f in fs) + " }")
            elif kind == "key fixed":
                L.append(f"-- A {record} the store holds in two states one after the other carries one {key} in both.")
                L.append(f"assert {sig(lab)} {{ always all r: {RS} & {RS}' | r.{kf}' = r.{kf} }}")
            elif kind == "share":
                g = arg if isinstance(arg, str) else arg[-1]
                gf = kf if g == key else ident(g)
                L.append(f"-- In every state, no two {record}s the store holds carry one {g}.")
                L.append(f"assert {sig(lab)} {{ always all a, b: {RS} | a != b implies a.{gf} != b.{gf} }}")
            elif kind == "stand one of":
                L.append(f"-- In every state, every {record} the store holds stands in exactly one of {', '.join(members)}.")
                L.append(f"assert {sig(lab)} {{ always all r: {RS} | one r.{mf} and r.{mf} in {' + '.join(self.words_list(arg))} }}")
            elif kind in ("member carries", "member carries not"):
                m, fs = arg[0], self.words_list(arg[1])
                q = "no" if kind == "member carries not" else "some"
                L.append(f"-- In every state, a {record} the store holds standing in {m} carries {'none of' if q == 'no' else 'each of'} these.")
                L.append(f"assert {sig(lab)} {{ always all r: {RS} | r.{mf} = {m} implies " + " and ".join(f"{q} r.{ident(nf(f))}" for f in fs) + " }")
            elif kind == "member fixed":
                m, fs = arg[0], self.words_list(arg[1])
                L.append(f"-- A {record} the store holds standing in {m} keeps these across a step.")
                L.append(f"assert {sig(lab)} {{ always all r: {RS} & {RS}' | r.{mf} = {m} implies " + " and ".join(f"r.{ident(f)}' = r.{ident(f)}" for f in fs) + " }")
            elif kind == "recorded fixed":
                fs = self.words_list(arg)
                L.append(f"-- A {record} the store holds in two states one after the other carries one value of each of these in both.")
                L.append(f"assert {sig(lab)} {{ always all r: {RS} & {RS}' | " + " and ".join(
                    f"r.{kf if f == key else ident(nf(f))}' = r.{kf if f == key else ident(nf(f))}" for f in fs) + " }")
            elif kind == "no move":
                a, b = arg
                L.append(f"-- No {record} the store holds goes from {a} to {b} in a step.")
                L.append(f"assert {sig(lab)} {{ always all r: {RS} & {RS}' | r.{mf} = {a} implies r.{mf}' != {b} }}")
            elif kind in ("held once", "set held once"):
                m = arg[1] if kind == "held once" else self.set_member(arg[0], mfield)
                pf = pair_of.get(lab)
                if not m or not pf:
                    L.pop()
                    self.report["unstated"].append(f"{lab}: no member or no pair the model carries")
                    continue
                L.append(f"-- In every state, no two {record}s the store holds standing in {m} carry one {pf[0]} and one {pf[1]}.")
                L.append(f"assert {sig(lab)} {{ always all a, b: {RS} | (a != b and a.{mf} = {m} and b.{mf} = {m}) implies "
                         f"not (a.{ident(pf[0])} = b.{ident(pf[0])} and a.{ident(pf[1])} = b.{ident(pf[1])}) }}")
            elif kind == "not in set":
                m, sm = arg[0], self.set_member(arg[1], mfield)
                if not sm:
                    L.pop()
                    self.report["unstated"].append(f"{lab}: Term {arg[1]} names no member")
                    continue
                L.append(f"-- In every state, a {record} the store holds standing in {m} is not in the {arg[1]} (its {mfield} EQUALS {sm}).")
                L.append(f"assert {sig(lab)} {{ always all r: {RS} | r.{mf} = {m} implies r.{mf} != {sm} }}")
            elif kind == "precede":
                a, b = arg
                L.append(f"-- In every state, a {record} the store holds carrying a {a} carries one at or after its {b}.")
                L.append(f"assert {sig(lab)} {{ always all r: {RS} | (some r.{ident(a)} and some r.{ident(b)}) implies r.{ident(a)} >= r.{ident(b)} }}")
            elif kind == "remain":
                L.append(f"-- No {record} the store holds leaves it.")
                L.append(f"assert {sig(lab)} {{ always {RS} in {RS}' }}")
            elif kind == "not in bulk":
                # `The atom MUST NOT revoke a subject's grants in bulk`: a step (one call: the steps are serialized)
                # moves one record at most from the first member to the last
                a, b = members[0], members[-1]
                L.append(f"-- A step moves one {record} at most from {a} to {b} (one call; no {arg[0]} in bulk).")
                L.append(f"assert {sig(lab)} {{ always lone {{ r: {RS} & {RS}' | r.{mf} = {a} and r.{mf}' = {b} }} }}")
            elif kind == "in all":
                m, pf = arg[0], pair_of.get(lab)
                if not pf:
                    L.pop()
                    self.report["unstated"].append(f"{lab}: Term {arg[1]} is no pair the model carries")
                    continue
                L.append(f"-- The steps are serialized (Execution Contract Database 2): a {record} enters over a {arg[1]} only where no {record} standing in {m} is held over it.")
                L.append(f"assert {sig(lab)} {{ always all r: {RS}' - {RS} | no q: {RS} | q.{mf} = {m} and "
                         f"q.{ident(pf[0])} = r.{ident(pf[0])}' and q.{ident(pf[1])} = r.{ident(pf[1])}' }}")
            # added by `proof: generated checks for Session`
            elif kind == "reuse":
                L.append(f"-- A {key} that enters the store was never carried by a {record} in it before.")
                L.append(f"assert {sig(lab)} {{ always all r: {RS}' - {RS}, i: {K} | r.{kf}' = i implies not (once some q: {RS} | q.{kf} = i) }}")
            elif kind == "host fresh":
                L.append(f"-- The seam hands out no {key} a {record} the store holds carries.")
                L.append(f"assert {sig(lab)} {{ always all r: {RS}' - {RS} | no q: {RS} | q.{kf} = r.{kf}' }}")
            elif kind == "allocated of":
                L.append(f"-- The {key} of a {record} [{arg[0]}] records is that of the {arg[1]} the seam allocates in that step.")
                L.append(f"assert {sig(lab)} {{ always all r: {RS}' - {RS} | r.{kf}' in Allocated' - Allocated }}")
            elif kind == "allocated field":
                f = next((nf(x) for x in arg if nf(x) in fields), None)
                if not f:
                    L.pop()
                    self.report["unstated"].append(f"{lab}: names no field the model carries")
                    continue
                g = ident(f)
                L.append(f"-- A {record} that enters the store carries a {f} no {record} in it carried before (the host's, for the call).")
                L.append(f"assert {sig(lab)} {{ always all r: {RS}' - {RS} | some r.{g}' and (all j: {sig(f)} | r.{g}' = j implies not (once some q: {RS} | q.{g} = j)) }}")
            elif kind in ("stood carries", "stood one field"):
                a, m, fs = arg[0], arg[1], [nf(x) for x in self.words_list(arg[2])]
                if any(f not in fields for f in fs):
                    L.pop()
                    self.report["unstated"].append(f"{lab}: names a field the model does not carry")
                    continue
                cl = [f"some r.{ident(f)}" for f in fs]
                if kind == "stood one field":
                    group = [nf(x) for k2, _, a2, _ in over_time if k2 == "stood carries" and a2[1] == m for x in self.words_list(a2[2])]
                    cl += [f"no r.{ident(g)}" for g in dict.fromkeys(group) if g not in fs]
                blank = " (a blank one is none)" if kind == "stood carries" and arg[3] else ""
                L.append(f"-- In every state, a {record} the store holds that [{a}] stood in {m} carries {'only ' if kind == 'stood one field' else ''}these{blank}.")
                L.append(f"assert {sig(lab)} {{ always all r: {RS} | (r.{mf} = {m} and r.stood_by = by_{ident(a)}) implies " + " and ".join(cl) + " }")
            elif kind == "no move out":
                m = arg if isinstance(arg, str) else arg[0]
                L.append(f"-- A {record} the store holds standing in {m} stands in {m} after a step.")
                L.append(f"assert {sig(lab)} {{ always all r: {RS} & {RS}' | r.{mf} = {m} implies r.{mf}' = {m} }}")
            elif kind == "count kept":
                L.append(f"-- No step lowers the number of {record}s the store holds.")
                L.append(f"assert {sig(lab)} {{ always #{RS}' >= #{RS} }}")
            elif kind == "only writes":
                group = {ident(nf(x)) for k2, _, a2, _ in over_time if k2 == "stood carries" and a2[1] == members[-1]
                         for x in self.words_list(a2[2])}
                fixed = [x for x in flds if x not in (mf, "stood_by") and x not in group]
                L.append(f"-- A {record} the store holds in two states one after the other keeps every field but its {mfield} and the "
                         f"{arg} fields (those a {record} stood in {members[-1]} carries: {', '.join(sorted(group))}).")
                L.append(f"assert {sig(lab)} {{ always all r: {RS} & {RS}' | " + " and ".join(f"r.{x}' = r.{x}" for x in fixed) + " }")
            elif kind == "per call":
                st = step_of.get(arg[0])
                f = nf(arg[1])
                if not st or f not in st[4]:
                    L.pop()
                    self.report["unstated"].append(f"{lab}: no step of [{arg[0]}] carrying the {arg[1]}")
                    continue
                fn_, pd, ar, adm, pn, _ = st
                call = f"{fn_}[{ar}]" if pd else fn_
                pre = f"all {', '.join(pd)} | " if pd else ""
                L.append(f"-- The steps are serialized: an admitted [{arg[0]}] step records one new {record} carrying its {f}, "
                         f"whatever {record} the store holds carries it.")
                L.append(f"assert {sig(lab)} {{ always ({pre}({' and '.join([call] + adm)}) implies "
                         f"(one {RS}' - {RS} and ({RS}' - {RS}).{ident(f)}' = {pn[f]})) }}")
            elif kind == "not propagate":
                outs = [(n, st) for n, st in step_of.items() if st[5]]
                if not outs:
                    L.pop()
                    self.report["unstated"].append(f"{lab}: no step addresses one {record}")
                    continue
                a, b = members[0], members[-1]
                L.append(f"-- A step of an action addressing one {record} by its {key} moves one at most from {a} to {b}.")
                L.append(f"assert {sig(lab)} {{ always (" + " and ".join(
                    f"(all {', '.join(st[1])} | {st[0]}[{st[2]}] implies lone {{ r: {RS} & {RS}' | r.{mf} = {a} and r.{mf}' = {b} }})"
                    for _, st in outs) + ") }")
            elif kind == "no lapse write":
                L.append(f"-- Every step is a call of an action or writes nothing: no step comes of the clock alone.")
                L.append(f"assert {sig(lab)} {{ always (" + " or ".join(calls) + ") }")
            elif kind == "no stored":
                L.append(f"-- In every state, no {record} the store holds stands in {arg}.")
                L.append(f"assert {sig(lab)} {{ always all r: {RS} | {arg} not in r.{mf} }}")
            else:
                L.pop()
                self.report["unstated"].append(f"{lab}: the form {kind} has no lifecycle statement")
                continue
            checks.append(sig(lab))
            self.report["stated"].append(f"{lab}: {t}")
            L.append("")
        bound = f"for {scope} but {max(5, (steps + 2).bit_length() + 2)} Int, {steps} steps" if clocks else f"for {scope} but {steps} steps"
        for c in checks:
            L.append(f"check {c} {bound}")
        # a run, so a check that holds is not vacuous: a record leaves the first member, and a record enters again
        # over its pair where there is one
        pf = next(iter(pair_of.values()), None)
        again = (f" and eventually (some q: {RS} - r | q.{mf} = {members[0]} and "
                 + " and ".join(f"q.{ident(f)} = r.{ident(f)}" for f in pf) + ")") if pf else ""
        L.append(f"run SomeRecordLeavesAndEntersAgain {{ eventually (some r: {RS} | r.{mf} = {members[-1]}{again}) }} {bound}")
        self.report["checks"] = checks
        if plant and not planted:
            raise SystemExit(f"--plant {plant}: no step of this page takes it")
        return "\n".join(L) + "\n"

    def life_table(self) -> dict:
        """The lifecycle plants this page takes: its own table (LIFE_PLANTS_OF, by the page's name), else Permissions'."""
        return LIFE_PLANTS_OF.get(self.page.stem, LIFE_PLANTS)

    def life_plants(self) -> list[tuple[str, str, list[str]]]:
        """The plants a page whose records stand in a lifecycle takes (LIFE_PLANTS), each with the label of the first
        rule it breaks and the checks of the forms it breaks."""
        out = []
        for p, kinds in self.life_table().items():
            saved = json.dumps(self.report)
            try:
                self.build(p, 8, 4)
            except SystemExit:
                continue
            finally:
                self.report = json.loads(saved)
            record, key, _ = self.record_and_key()
            life = self.read_lifecycle()
            ot = self.over_time(record, key, self.life_forms(record, key, life[1], life[2]))
            self.report = json.loads(saved)
            labs = [lab for kind, lab, _, _ in ot if kind in kinds]
            out.append((p, labs[0], [sig(x) for x in labs]))
        return out

    # ---- a record kept in a run (added by `proof: generated checks for Ordering`) ----------------------------
    def read_run(self):
        """`For each <x>, the atom MUST hold ONE <group>, the <field>s running from the first <field> to the last with
        none missing` (Ordering 1), where the record is keyed by several fields (`Identity N: The atom MUST identify an
        <record> by the <record>'s <a> and <b>`) and the group by one of them (`... a <group> by the <group>'s <a>`):
        (label, record, key parts, group, group key, field), or None. Every write that changes which records a group
        holds, or the field of one of them, renumbers the group so the run holds, keeping the others' order, as
        lower_actions.py's read_run reads it: one form, read once."""
        run = next(((lab, m.group(1), m.group(2)) for lab, t in self.rules.items()
                    if (m := re.match(r"For each \w[\w ]*?, the atom MUST hold ONE (\w+), the (\w+)s running from the first "
                                      r"\2 to the last with none missing\.$", t))), None)
        if not run:
            return None
        lab, grp, fld = run
        keyed = {}
        for t in self.rules.values():
            if m := re.match(r"The atom MUST identify an? (\w+) by the (?:\1's )?(.+?)\.$", t):
                keyed[m.group(1)] = [re.sub(r"^the ", "", k) for k in re.split(r"\s+and\s+", m.group(2))]
        rec = next((r for r, ks in keyed.items() if len(ks) > 1), None)
        if rec is None or keyed.get(grp, [None])[0] not in keyed[rec]:
            return None
        return lab, rec, keyed[rec], grp, keyed[grp][0], fld

    def run_term(self, term: str, fld: str, group_of: str) -> str | None:
        """A Term of the run as an Alloy integer: `the <field> <n>`; `the <field> equal to the number of <records> a
        <group> holds` (the group of the call's key); `the <field> one after the <term>`."""
        d = self.terms.get(term, "")
        if m := re.match(rf"the {re.escape(fld)} (\d+)\b", d):
            return m.group(1)
        if re.match(rf"the {re.escape(fld)} equal to the number of \w+ an? \w+ holds\b", d):
            return f"#group[{group_of}]"
        if (m := re.match(rf"the {re.escape(fld)} one after the ([a-z ]+?)(?:,|\.|$)", d)) and m.group(1) in self.terms:
            inner = self.run_term(m.group(1), fld, group_of)
            return f"plus[{inner}, 1]" if inner else None
        return None

    def build_run(self, plant: str | None, steps: int, scope: int, run) -> str:
        """The time model of a record kept in a run (Ordering): the record keyed by several fields, its group, the run's
        field an Int; one step per writing action, printed from its effect shapes, each renumbering the groups it
        touches by rank so the run holds and the others keep their order; and the rules over time. The forms:
            `EVERY <record> MUST carry <fields>`: in every state each held record carries each;
            `For each <x>, the atom MUST hold ONE <group>, the <field>s running ...` (the run): in every state the
              <field>s of each group's records are 1 to the number the group holds, no two the same;
            `Two <records> one <group> carries MUST NOT share an? <field>`: in every state no two held records of one
              group share the field (the group by its key);
            `A <noun> MUST NOT change the relative order of the <records> the <noun> does not carry | leaves`: in a step
              of an action named for the noun (`move`: [Move Item]; `remove`: [Remove ...]), two records held before
              and after, of one group, not the one the step carries, keep their order;
            `IF an action given a <group key> reads OR writes an <record> THEN the <record> MUST carry the action's
              <group key>`: a step given one records, changes and takes out only records carrying it.
        The steps: `record ONE <record>, the <record> carrying the <run Term>` where no record carries the call's key;
        `replace the <record>'s <field> with the <input>` on the record the call's key addresses, under the action's
        guards the run needs (an absence by key: the record is there; NOT IN the run's range: the input in it) and the
        effect's own condition; `take out the <record>` the call's key addresses; `take out EVERY <record> that carries
        the <input>`. Every other guard is left out and reported."""
        rlab, record, keys, grp, gkey, fld = run
        rs = record[:-1] + "ies" if record.endswith("y") else record + "s"     # entry: entries
        R, G, RS = sig(record), sig(gkey), sig(rs)
        kfs = [ident(k) for k in keys]
        pf = ident(fld)
        self.report["record"] = f"{record}, keyed by {' and '.join(keys)}, kept in a run of {fld} per {grp} ({rlab})"
        forms = [
            ("carry every", rf"EVERY {record} MUST carry (.+)\.$"),
            ("run", r"For each \w[\w ]*?, the atom MUST hold ONE \w+, the \w+s running from the first \w+ to the last with none missing\.$"),
            ("share", rf"Two {rs} one (\w+) carries MUST NOT share an? (.+?)\.$"),
            ("order kept", rf"An? (\w+) MUST NOT change the relative order of the {rs} the \1 (does not carry|leaves)\.$"),
            ("own group", rf"IF an action given an? {re.escape(gkey)} reads OR writes an? {record} THEN the {record} MUST "
                          rf"carry the action's {re.escape(gkey)}\.$"),
        ]
        over = []
        for lab, t in self.rules.items():
            for kind, pat in forms:
                if m := re.match(pat, t):
                    over.append((kind, lab, m.groups(), t))
                    break
        matched = {lab for _, lab, _, _ in over}
        structure = {lab for lab, t in self.rules.items() if re.match(r"The atom MUST identify an? \w+ by ", t)}
        for lab, t in self.rules.items():
            sh = self.shapes.get(lab, {})
            left = sh.get("verdict") == "stop" or (sh.get("kind") in ("test", "contract") and sh.get("verdict") == "not lowered here")
            if left and lab not in matched and lab not in structure and not lab.startswith("Check"):
                self.report["no form"].append(f"{lab}: {t}")
        want = RUN_PLANTS.get(plant or "")
        if plant and not any(k == want for k, _, _, _ in over):
            raise SystemExit(f"--plant {plant}: the page has no rule of the form it breaks ({want})")
        planted = False

        L = [f"-- {self.page.stem}_time.als: generated by tools/grace/alloy_time.py from {self.page}; do not edit.",
             f"-- The {record} records over time, kept in a run of {fld} per {grp} ({rlab}), one step per action that",
             "-- writes, and the page's rules over time as temporal assertions. Read build_run's docstring for each form."]
        if plant:
            noun = "move" if plant.startswith("move") else "remove"     # the order a move keeps, or a remove
            against = next(l for k, l, a, _ in over if k == want and (k != "order kept" or a[0] == noun))
            L.append(f"-- PLANTED FAULT: {plant} (against {against}); not the page.")
        L += [f"module {ident(self.page.stem)}_time", ""]
        for k in keys:
            L.append(f"sig {sig(k)} {{}}")
        L += ["", f"-- the {rs} the store may hold (slots); which are held is {RS} below",
              f"sig {R} {{\n" + ",\n".join([f"  var {ident(k)}: lone {sig(k)}" for k in keys] + [f"  var {pf}: lone Int"]) + "\n}",
              f"var sig {RS} in {R} {{}}                 -- the {rs} the store holds",
              "abstract sig Action {}",
              ]
        actions = []
        for name, a in self.group.items():
            m = re.match(r"(\w+)\((.*)\)$", a.get("signature", ""))
            effects = [(e["label"], self.shapes.get(e["label"], {})) for e in a.get("effect", [])]
            effects = [(lab, r) for lab, r in effects if any(s["shape"] == "effect" for s in r.get("shapes", []))]
            if m and effects:
                actions.append((name, m.group(1), [p.strip() for p in m.group(2).split(",") if p.strip()], effects,
                                a.get("guard", [])))
        L.append(f"one sig {', '.join(sig(n) for n, *_ in actions)} extends Action {{}}")
        L += ["var lone sig Done in Action {}           -- the action of the step into this state (none: no write)",
              f"var sig Carried in {R} {{}}               -- the {record} that step records or moves (its own effect)",
              f"var sig Given in {G} {{}}                 -- the {gkey} that step's call is given, if any",
              "", f"fact init {{ no {RS} and no Done and no Carried and no Given }}", ""]
        flds = kfs + [pf]
        L.append(f"pred keep[t: {R}] {{ " + " and ".join(f"t.{x}' = t.{x}" for x in flds) + " }")
        L.append(f"pred stutter {{ {RS}' = {RS} and no Done' and no Carried' and no Given' and all t: {R} | keep[t] }}")
        L.append(f"fun group[g: {G}]: set {R} {{ {{ e: {RS} | e.{ident(gkey)} = g }} }}")
        L.append(f"-- the run ({rlab}): a record's rank among the kept records of its {grp}, by {fld}")
        L.append(f"fun rank[e: {R}, kept: set {R}]: Int {{ plus[#{{ o: kept | o.{ident(gkey)} = e.{ident(gkey)} and o.{pf} < e.{pf} }}, 1] }}")
        L.append(f"-- the kept records of the touched {grp}s take their rank, one place left open at `at` in the {grp} `ag`;")
        L.append(f"-- every other record keeps every field")
        close = (f"pred close[kept: set {R}, touched: set {G}, ag: set {G}, at: Int] {{ all o: kept | o.{ident(gkey)} in touched implies "
                 f"({' and '.join(f'o.{x}' + chr(39) + f' = o.{x}' for x in kfs)} and o.{pf}' = "
                 f"((o.{ident(gkey)} in ag and rank[o, kept] >= at) implies plus[rank[o, kept], 1] else rank[o, kept])) else keep[o] }}")
        if plant == "no-close":
            close = (f"pred close[kept: set {R}, touched: set {G}, ag: set {G}, at: Int] {{ all o: kept | keep[o] }}"
                     f"   -- PLANTED: no record is renumbered")
            planted = True
        elif plant == "reverse-close":
            close = (f"pred close[kept: set {R}, touched: set {G}, ag: set {G}, at: Int] {{ all o: kept | o.{ident(gkey)} in touched implies "
                     f"({' and '.join(f'o.{x}' + chr(39) + f' = o.{x}' for x in kfs)} and o.{pf}' = "
                     f"((o.{ident(gkey)} in ag and rank[o, kept] >= at) implies plus[rank[o, kept], 1] else "
                     f"(no ag implies minus[plus[#{{ q: kept | q.{ident(gkey)} = o.{ident(gkey)} }}, 1], rank[o, kept]] else rank[o, kept]))) else keep[o] }}"
                     f"   -- PLANTED: a take out renumbers the rest of the group in reverse")
            planted = True
        L += [close, ""]
        trans = ["stutter"]
        for name, fn, params, effects, guards in actions:
            pdecl, pn = [], {}
            for p in params:
                if p in keys:
                    pn[p] = f"in_{ident(p)}"
                    pdecl.append(f"{pn[p]}: {sig(p)}")
                elif re.match(rf"the {re.escape(fld)}\b|.*— an? \[{sig(fld)}\]", self.terms.get(p, "")) or \
                        f"[{sig(fld)}]" in self.terms.get(p, ""):
                    pn[p] = f"in_{ident(p)}"
                    pdecl.append(f"{pn[p]}: Int")
            gv = pn.get(gkey)
            given = f"Given' = {gv}" if gv else "no Given'"
            addr = " and ".join(f"e.{ident(k)} = {pn[k]}" for k in keys) if all(k in pn for k in keys) else None
            body, why = None, []
            for lab, r in effects:
                sh = r.get("shapes", [])
                vi = next(i for i, s in enumerate(sh) if s["shape"] == "effect")
                verb = sh[vi]["detail"]["verb"]
                objs = sh[vi + 1:]
                cond = r.get("cond")
                if verb == "record" and addr and cond and (cond.get("pred") or {}).get("detail", {}).get("negated") \
                        and set((cond["pred"]["detail"].get("where") or {})) == set(keys):
                    term = next((o["detail"].get("term") for o in objs if o["shape"] == "derived"), None)
                    v = self.run_term(term or "", fld, gv) if gv else None
                    if v is None:
                        self.report["unstated"].append(f"{name} {lab}: a record carrying {term!r}, no Term of the run")
                        continue
                    if plant == "place-at-top":
                        v, planted = "1", True
                    unplaced = plant == "place-unplaced"
                    planted = planted or unplaced
                    guard = f"(no e: {RS} | {addr})"
                    if plant == "place-twice":
                        guard, planted = "(some e: Done + Carried + Given + univ | e = e)", True
                    body = [f"  {guard} implies (some r: {R} - {RS} |",
                            f"      {RS}' = {RS} + r and " + " and ".join(f"r.{ident(k)}' = {pn[k]}" for k in keys)
                            + (f" and no r.{pf}'" if unplaced else f" and r.{pf}' = {v}") + " and",
                            f"      Done' = {sig(name)} and Carried' = r and {given} and (all t: {R} - r | keep[t]))",
                            "  else stutter"]
                    why.append(f"{lab}: records one {record} carrying the {term} where none carries the call's key; "
                               f"the others keep (the bottom opens no place)")
                elif verb == "replace" and addr and objs and objs[0]["shape"] == "field" \
                        and objs[0]["detail"].get("field") == fld and len(objs) > 1 and objs[1]["shape"] == "input":
                    d = pn.get(objs[1]["detail"]["input"])
                    conds, left = [addr], []
                    for g in guards:
                        gl = g["label"] if isinstance(g, dict) else str(g)
                        gc = self.shapes.get(gl, {}).get("cond") or {}
                        if "exists" in gc:
                            continue      # the absence by key: the addressed record is there (`some e`)
                        if gc.get("cmp") == "NotIn" and (gc["right"].get("detail") or {}).get("range") \
                                and pn.get(gc["left"]["detail"].get("input")) == d:
                            rg = gc["right"]["detail"]["range"]
                            lo, hi = self.run_term(rg["from"], fld, gv), self.run_term(rg["to"], fld, gv)
                            if plant == "move-past-last":
                                hi, planted = f"plus[{hi}, 1]", True
                            conds.append(f"{d} >= {lo} and {d} =< {hi}")
                        else:
                            left.append(gl)
                    if left:
                        self.report["guards left out"].append(f"{name}: {', '.join(left)}")
                    if cond and cond.get("cmp") == "NotEquals" and (cond["right"].get("detail") or {}).get("field") == fld:
                        conds.append(f"{d} != e.{pf}")
                    if plant == "move-swaps":
                        others = (f"(all o: {RS} - e | o.{ident(gkey)} = {gv} and o.{pf} = {d} implies "
                                  f"({' and '.join(f'o.{x}' + chr(39) + f' = o.{x}' for x in kfs)} and o.{pf}' = e.{pf}) else keep[o])")
                        planted = True
                    else:
                        others = f"close[{RS} - e, {gv}, {gv}, {d}]"
                    body = (["  -- PLANTED: the record at the destination swaps with the one moved"] if plant == "move-swaps" else []) + [
                            f"  (some e: {RS} | {' and '.join(conds)}) implies (some e: {RS} | {' and '.join(conds)} and",
                            f"      {RS}' = {RS} and " + " and ".join(f"e.{x}' = e.{x}" for x in kfs) + f" and e.{pf}' = {d} and",
                            f"      {others} and (all t: {R} - {RS} | keep[t]) and",
                            f"      Done' = {sig(name)} and Carried' = e and {given})",
                            "  else stutter"]
                    why.append(f"{lab}: the {record} the call's key addresses takes the {objs[1]['detail']['input']}; the rest "
                               f"of its {grp} renumbered around it")
                elif verb == "take out" and objs and objs[0]["shape"] == "lookup":
                    lk = objs[0]["detail"]
                    if lk.get("addressed") and sorted(lk.get("by") or []) == sorted(keys) and addr:
                        taken = f"{{ e: {RS} | {addr} }}"
                    elif lk.get("quant") == "every" and "carrying" in (lk.get("filter") or {}) \
                            and pn.get(lk["filter"]["carrying"]["detail"].get("input")):
                        inp = lk["filter"]["carrying"]["detail"]["input"]
                        taken = f"{{ e: {RS} | e.{ident(inp)} = {pn[inp]} }}"
                    else:
                        self.report["unstated"].append(f"{name} {lab}: take out of no form here")
                        continue
                    if plant == "take-other-groups" and addr:
                        taken, planted = f"{{ e: {RS} | e.{ident(keys[-1])} = {pn[keys[-1]]} }}", True
                    body = [f"  let taken = {taken} | some taken implies (",
                            f"      {RS}' = {RS} - taken and close[{RS} - taken, taken.{ident(gkey)}, none, 0] and"
                            f" (all t: {R} - ({RS} - taken) | keep[t]) and",
                            f"      Done' = {sig(name)} and no Carried' and {given})",
                            "  else stutter"]
                    why.append(f"{lab}: takes them out; each {grp} it touched closes")
                else:
                    self.report["effects left out"].append(f"{name} {lab}: {verb} (no form beside record, replace of the "
                                                           f"run's {fld}, take out)")
            if body is None:
                continue
            g_all = [g["label"] if isinstance(g, dict) else str(g) for g in guards]
            if not any(name in x for x in self.report["guards left out"]) and verb != "replace":
                self.report["guards left out"].append(f"{name}: {', '.join(g_all)}")
            self.report["steps"].append(f"{name}: " + "; ".join(why))
            L.append(f"pred {fn}[{', '.join(pdecl)}] {{")
            L.extend(body)
            L.append("}")
            L.append("")
            trans.append(f"(some {', '.join(pdecl)} | {fn}[{', '.join(d.split(':')[0] for d in pdecl)}])")
        L.append("fact transitions { always (" + "\n  or ".join(trans) + ") }")
        L.append("")
        checks = []
        for kind, lab, arg, t in over:
            L.append(f"-- {lab}: {t}")
            if kind == "carry every":
                fs = self.words_list(arg[0])
                if any(f not in keys + [fld] for f in fs):
                    L.pop()
                    self.report["unstated"].append(f"{lab}: a field the model does not carry")
                    continue
                L.append(f"-- In every state, every {record} the store holds carries each of these fields.")
                L.append(f"assert {sig(lab)} {{ always all r: {RS} | " + " and ".join(f"some r.{ident(f)}" for f in fs) + " }")
            elif kind == "run":
                lo = self.run_term(f"first {fld}", fld, "g") or "1"
                L.append(f"-- In every state, the {fld}s of each {grp}'s {rs} run from {lo} to the number it holds, none twice.")
                L.append(f"assert {sig(lab)} {{ always all g: {G} | (all e: group[g] | e.{pf} >= {lo} and e.{pf} =< minus[plus[#group[g], {lo}], 1]) "
                         f"and (all a, b: group[g] | a != b implies a.{pf} != b.{pf}) }}")
            elif kind == "share":
                carrier, f = arg
                if self.read_run() and carrier != grp or f not in keys + [fld]:
                    L.pop()
                    self.report["unstated"].append(f"{lab}: {carrier} is no group the model keys")
                    continue
                L.append(f"-- In every state, no two {rs} the store holds of one {grp} ({gkey}) carry one {f}.")
                L.append(f"assert {sig(lab)} {{ always all a, b: {RS} | (a != b and a.{ident(gkey)} = b.{ident(gkey)}) implies a.{ident(f)} != b.{ident(f)} }}")
            elif kind == "order kept":
                noun, which = arg
                acts = [sig(n) for n, *_ in actions if n.split()[0].lower() == noun]
                if not acts:
                    L.pop()
                    self.report["unstated"].append(f"{lab}: no action is named for a {noun}")
                    continue
                kept = f"({RS} & {RS}') - Carried'" if which == "does not carry" else f"{RS} & {RS}'"
                L.append(f"-- In a step of {', '.join(acts)}, two {rs} held before and after, of one {grp}"
                         + (", neither the one it carries," if which == "does not carry" else "") + " keep their order.")
                L.append(f"assert {sig(lab)} {{ always (Done' in {' + '.join(acts)} implies all a, b: {kept} | "
                         f"(a.{ident(gkey)} = b.{ident(gkey)} and a.{pf} < b.{pf}) implies a.{pf}' < b.{pf}') }}")
            elif kind == "own group":
                L.append(f"-- A step given a {gkey} records, changes and takes out only {rs} carrying it.")
                L.append(f"assert {sig(lab)} {{ always (some Given' implies all e: ({RS} - {RS}') + ({RS}' - {RS}) + "
                         f"{{ o: {RS} & {RS}' | not keep[o] }} | e.{ident(gkey)} in Given' or e.{ident(gkey)}' in Given') }}")
            checks.append(sig(lab))
            self.report["stated"].append(f"{lab}: {t}")
            L.append("")
        bound = f"for {scope} but {max(4, (scope + 2).bit_length() + 1)} Int, {steps} steps"
        for c in checks:
            L.append(f"check {c} {bound}")
        L.append(f"run SomeKeyEntersTwice {{ eventually (some {RS} and eventually (no {RS} and eventually some {RS})) }} {bound}")
        self.report["checks"] = checks
        if plant and not planted:
            raise SystemExit(f"--plant {plant}: no step of this page takes it")
        return "\n".join(L) + "\n"

    def planted_step(self, plant, planted, R, K, kf, flds, inst, logf, L_, keep_log, fields):
        """The step a plant adds, where the twin's fault is a step of its own: a restart that loses the log's rows
        kept per a field (event-log-buggy.tla) or the seam's allocation (event-log-buggy-eid.tla), a remove
        (event-log-buggy-remove.tla), and, where no step of the page writes an addressed record, an edit of one."""
        keep_all = f"(all t: {R} | keep[t]) and keep_sets[none]"
        same = f"{R}s' = {R}s and Allocated' = Allocated"
        if plant == "reset-per-row":
            rows = [f for f, p in logf.items() if p is not None]
            if not rows:
                return None
            return ["-- PLANTED: a restart loses the log's committed rows; the records stay",
                    "pred planted_step { " + f"{same} and {keep_all} and "
                    + " and ".join(f"no {L_}.{ident(f)}'" for f in rows)
                    + "".join(f" and {L_}.{ident(f)}' = {L_}.{ident(f)}" for f, p in logf.items() if p is None) + " }"]
        if plant == "forget-allocation":
            return ["-- PLANTED: a restart loses the seam's allocation; the records stay",
                    f"pred planted_step {{ {R}s' = {R}s and no Allocated' and {keep_all}{keep_log} }}"]
        if plant == "remove-record":
            return ["-- PLANTED: a step takes a held record out of the store",
                    f"pred planted_step {{ (some r: {R}s | {R}s' = {R}s - r) and Allocated' = Allocated and {keep_all}{keep_log} }}"]
        if plant in ("rewrite-key", "edit-field") and not planted:
            f = kf if plant == "rewrite-key" else next((x for x in flds if x != kf), None)
            if f is None:
                return None
            others = " and ".join(f"r.{x}' = r.{x}" for x in flds if x != f)
            return [f"-- PLANTED: a step changes the {f} of a held record (an edit surface)",
                    f"pred planted_step {{ (some r: {R}s | r.{f}' != r.{f} and some r.{f}'" + (f" and {others}" if others else "")
                    + f" and (all t: {R} - r | keep[t])) and {same} and keep_sets[none]{keep_log} }}"]
        return None

    def plants(self) -> list[tuple[str, str, list[str]]]:
        """The plants this page takes, each with the label of the rule it breaks and the checks of that rule's form."""
        if self.read_toggle():
            return self.toggle_plants()
        if self.read_upsert():
            return self.upsert_plants()
        if self.read_once():
            return self.once_plants()
        if self.read_run():
            return self.run_plants()
        if self.read_resolution():
            return self.resolution_plants()
        if self.read_handoff():
            return self.handoff_plants()
        if self.read_terminal():
            return self.terminal_plants()
        if self.read_lifecycle():
            return self.life_plants()
        if self.read_chain():
            return self.chain_plants()
        record, key, _ = self.record_and_key()
        forms, kept = {}, list(self.report["no form"])
        by = []
        for kind, lab, arg, _ in self.over_time(record, key):
            forms.setdefault(kind, []).append(lab)
            by.append((kind, lab, arg))
        self.report["no form"] = kept
        out = []
        if table := PLANTS_OF.get(self.page.stem):
            # the page's own plants, each against the rules of the form it breaks (of its field, where it reads one)
            for p, (base, fld) in table.items():
                f = PLANTS.get(base) or BASE_FORMS[base]
                labs = [lab for kind, lab, arg in by if kind == f and (fld is None or arg == fld)]
                if not labs:
                    continue
                saved = json.dumps(self.report)
                try:
                    self.build(p, 8, 4)
                except SystemExit:
                    continue
                finally:
                    self.report = json.loads(saved)
                out.append((p, labs[0], [sig(x) for x in labs]))
            return out
        for p, f in PLANTS.items():
            if f not in forms:
                continue
            saved = json.dumps(self.report)
            try:
                self.build(p, 8, 4)
            except SystemExit:
                continue
            finally:
                self.report = json.loads(saved)
            out.append((p, forms[f][0], [sig(x) for x in forms[f]]))
        return out


    # ---- a record replaced by a successor (added by `proof: generated checks for Credential`) ------------------
    def read_chain(self):
        """An action whose effect rules name the record it addresses as the prior and the one it records as the
        successor (Credential's [Rotate], Operation 35 to 39): (action, the record's member field, its members), the
        members Term <field> lists (`Term status: active | rotated | revoked`), else None."""
        try:
            record, key, _ = self.record_and_key()
        except SystemExit:
            return None
        act = None
        for name, a in self.group.items():
            for e in a.get("effect", []):
                for x in self.shapes.get(e["label"], {}).get("shapes", []):
                    if x["shape"] == "lookup" and (x.get("detail") or {}).get("role") == "successor":
                        act = name
        if not act:
            return None
        mfield = None
        for a in self.group.values():
            for e in a.get("effect", []):
                for x in self.shapes.get(e["label"], {}).get("shapes", []):
                    if x["shape"] == "member" and (x.get("detail") or {}).get("sets"):
                        mfield = x["detail"]["sets"]
        members = [m.strip() for m in re.split(r" — ", self.listed(mfield or ""))[0].split("|")] if mfield else []
        if not members or not all(re.fullmatch(r"[a-z]+", m) for m in members):
            return None
        return act, mfield, members

    def chain_forms(self, record: str, key: str, mfield: str, members: list[str]) -> list:
        """The forms over time of a record replaced by a successor, each for its wording on Credential's page
        (build_chain's docstring)."""
        R, K, F = re.escape(record), re.escape(key), re.escape(mfield)
        M = "|".join(re.escape(x) for x in members)
        return [
            ("seam", rf"The atom MUST assign the id material the seam supplies as the {K}\.$"),            # Identity 2
            ("seam", rf"The atom MUST NOT generate an? {K}\.$"),                                           # Identity 3
            ("key fixed", rf"The atom MUST NOT change an? {R}'s {K}\.$"),                                  # Identity 4
            ("share", rf"Two {R}s MUST NOT share an? {K}\.$"),                                             # Identity 5
            ("identify", rf"The atom MUST NOT identify an? {R} by the (\w+)\.$"),                          # Identity 6
            ("carry every", rf"EVERY {R} MUST carry (.+)\.$"),                                             # State 1
            ("member carries", rf"EVERY ({M}) {R} MUST carry (?!an? [\w ]+ that )(.+)\.$"),               # State 3, Invariant 9.3
            ("member carries not blank", rf"EVERY ({M}) {R} MUST carry an? (.+?) that DOES NOT EQUAL blank\.$"),  # Invariant 9.1, 9.2
            ("member carries no", rf"An? ({M}) {R} MUST NOT carry an? (\w[\w ]*)\.$"),                     # State 5
            ("no stored", rf"The atom MUST NOT store (\w+) as an? {F}\.$"),                                # State 6
            ("no reactivate", r"The atom MUST NOT offer a reactivate surface\.$"),                         # State 11
            ("remain", rf"The atom MUST NOT offer an? {R} removal surface\.$"),                            # State 13
            ("remain", rf"The atom MUST NOT remove an? {R} from the database\.$"),                         # Invariant 10.1
            ("write fixed", r"A transitioning write MUST NOT change an? (\w+)\.$"),                       # Invariant 1.1
            ("write fixed found", r"A transitioning write MUST NOT change an? (.+?) the write found\.$"),  # Invariant 1.2
            ("terminal kept", rf"An? {R} whose {F} IS IN the (.+?) MUST NOT leave the stored terminal\.$"),  # Invariant 5.1
            ("prior fixed", r"An admitted (\w+) MUST NOT change the prior \w+'s (\w[\w ]*)\.$"),           # Invariant 6.1
            ("prior fixed beside", r"An admitted (\w+) MUST NOT change a field of the prior \w+ beside (.+)\.$"),  # Invariant 6.2
            ("names one", rf"EVERY ({M}) {R}'s (.+?) MUST name an? {R}\.$"),                               # Invariant 7.1
            ("successor carries", rf"EVERY ({M}) {R}'s (\w+) MUST carry the \1 {R}'s (\w+)\.$"),           # Invariant 7.2
        ]

    def build_chain(self, plant: str | None, steps: int, scope: int, chain) -> str:
        """The time model of a record a call replaces by a successor (Credential: a credential active, rotated or
        revoked, [Rotate] recording its successor): the record by its Identity rule, each field the rules over time
        name a value (an instant too: no rule over time here orders two), the member field one of the members Term
        <field> lists, with a member a rule says the atom MUST NOT store beside them (State 6: expired); one step per
        action that writes, printed from its effect shapes:
            the recording step (an effect `record` of the pair, Credential's [Register]): one record under a key the
            seam supplies and has supplied to no call before (`MUST assign the id material the seam supplies`,
            Capability requirement 34, 35), carrying the call's pair, `stand ... in <member>`, a value for each field an
            effect records from the seam (the derived verifier, now), no terminal field (Term terminal field), and a
            field no effect gives left free (the expiry instant);
            the replacing step (the action whose rules name the prior and the successor, [Rotate]): the record the key
            addresses, under its member guard (`IF no effective-active <record> EXISTS for the <key> THEN ...`, read
            as its stored member: no clock is kept, so the window reading is left out and reported), stands in the
            member its rule names, records the instant and the successor's key on it, every other field kept, and
            records the successor under a key the seam supplies, carrying the prior's pair, in the member its rule
            names, with the fields the successor's rules record;
            the addressed step ([Revoke]): the record the key addresses, under the same guard, stands in the member,
            records the instant, and gives each field its input, an input a guard `IF <input> EQUALS blank THEN ...
            answer` refuses read as none where blank, carried on one Call each step, and the step writes only where it
            is carried; every other field kept.
        A call whose key addresses no record writes nothing; every other guard is left out and reported.
        The forms over time (chain_forms), each a temporal assertion:
            seam (`MUST assign the id material the seam supplies as the <key>`, `MUST NOT generate a <key>`): the key
              of a record that enters is one the seam supplies in that step;
            key fixed: a record held in two states one after the other carries one key in both;
            share (`Two <records> MUST NOT share a <key>`): in every state no two held records carry one key;
            identify (`MUST NOT identify a <record> by the <pair>`): a record that enters does not take the key of a
              record held before that carries its pair;
            carry every: in every state each held record carries each field the rule lists;
            member carries (`EVERY <member> <record> MUST carry <fields>`), and not blank (`... that DOES NOT EQUAL
              blank`, blank read as none): in every state each held record in the member carries each field;
            member carries no (`A <member> <record> MUST NOT carry a <term>`, Term <term> a list of fields): in every
              state no held record in the member carries one;
            no stored (`The atom MUST NOT store <member> as a <field>`): in every state no held record stands in it;
            no reactivate (`MUST NOT offer a reactivate surface`): a held record in another member than the recording
              step's never stands in that member again;
            remain: no held record leaves the store;
            write fixed (`A transitioning write MUST NOT change a <term>`), and found (`... a <term> the write found`):
              a record held in two states one after the other keeps each field of the Term, where it carried one;
            terminal kept (`... whose <field> IS IN the <set> MUST NOT leave the stored terminal`): a held record in
              a member of the set stands in the same member in the next state;
            prior fixed (`An admitted <action> MUST NOT change the prior <record>'s <field>`), and beside (`... a field
              of the prior <record> beside <fields>`): a held record the step takes from the recording member to the
              member the action stands its prior in keeps the field, or every field but those;
            names one (`EVERY <member> <record>'s <field> MUST name a <record>`): in every state the field of each
              held record in the member is the key of a held record;
            successor carries (`EVERY <member> <record>'s <successor> MUST carry the <member> <record>'s <pair>`): in
              every state each held record whose key the field names carries the pair's fields.
        Its plants (CHAIN_PLANTS_OF) are the page's own table, each named for a twin of the page whose fault it is."""
        act_rep, mfield, members = chain
        record, key, id_rule = self.record_and_key()
        R, K, kf, mf = sig(record), sig(key), ident(key), ident(mfield)
        RS = f"{R}s"
        self.report["record"] = f"{record}, keyed by {key} ({id_rule}); stands in {' or '.join(members)}"
        table = CHAIN_PLANTS_OF.get(self.page.stem, {})
        if plant and plant not in table:
            raise SystemExit(f"--plant {plant}: one of {', '.join(table)}")
        over_time = self.over_time(record, key, self.chain_forms(record, key, mfield, members))
        against = None
        if plant:
            against = next((x for x in over_time if x[0] in table[plant] and self.chain_hit(table[plant], x[1])), None)
            if against is None:
                raise SystemExit(f"--plant {plant}: the page has no rule of the form it breaks ({table[plant][0]})")
        planted = False
        no_stored = [arg for kind, _, arg, _ in over_time if kind == "no stored" and arg not in members]
        mems = members + no_stored

        def list_term(t: str) -> list[str]:
            return [x.strip() for x in re.split(r" — ", self.listed(t))[0].split("|")]

        props = list_term("property")
        terminals = list_term("terminal field")
        pair = [x.strip() for x in re.match(r"([\w ]+?) and ([\w ]+?) together", self.terms.get("pair", "") + " together").groups()] \
            if re.match(r"([\w ]+?) and ([\w ]+?) together", self.terms.get("pair", "")) else []
        fields: list[str] = []

        def add(f: str):
            if f != key and f != mfield and f not in fields and f in self.field_owners():
                fields.append(f)
        for kind, lab, arg, t in over_time:
            if kind in ("carry every", "member carries"):
                for f in self.words_list(arg if kind == "carry every" else arg[1]):
                    add(re.sub(r"^an? ", "", f))
            elif kind in ("member carries not blank", "names one"):
                add(arg[1])
            elif kind == "successor carries":
                for f in pair:
                    add(f)
                add(f"{arg[1]} {key}")
            elif kind == "write fixed":
                for f in list_term(arg):
                    add(f)
            elif kind in ("write fixed found", "member carries no"):
                for f in list_term(arg[1] if kind == "member carries no" else arg):
                    add(f)
        for f in pair + terminals:
            add(f)
        succ_f = next((f for f in fields if f.endswith(f" {key}") and f != key), None)
        F = {f: ident(f) for f in fields}
        L = [f"-- {self.page.stem.replace('-', '_')}_time.als: generated by tools/grace/alloy_time.py from {self.page}; do not edit.",
             f"-- The {record} records over time, the seam's supply of the {key}, one step per action that writes, and",
             "-- the page's rules over time as temporal assertions. Read the printer's docstring (build_chain) for each form."]
        if plant:
            L.append(f"-- PLANTED FAULT: {plant} (against {against[1]}); not the page.")
        L += [f"module {self.page.stem.replace('-', '_')}_time", "", f"sig {K} {{}}"]
        for f in fields:
            if f != succ_f:
                L.append(f"sig {sig(f)} {{}}")
        L.append(f"abstract sig {sig(mfield)} {{}}")
        L.append(f"one sig {', '.join(sig(m) for m in mems)} extends {sig(mfield)} {{}}")
        L += ["", f"-- the {record}s the store may hold (slots); which are held is {RS} below", f"sig {R} {{",
              f"  var {kf}: lone {K},", f"  var {mf}: lone {sig(mfield)},"]
        L += [f"  var {F[f]}: lone {K if f == succ_f else sig(f)}," for f in fields]
        L[-1] = L[-1].rstrip(",")
        L.append("}")
        L.append(f"var sig {RS} in {R} {{}}                 -- the {record}s the store holds")
        L.append(f"var sig Allocated in {K} {{}}          -- the {key}s the seam has supplied (Capability requirement 34, 35)")
        L += ["", f"fact init {{ no {RS} and no Allocated }}", ""]
        allf = [kf, mf] + [F[f] for f in fields]
        L.append(f"pred keep[t: {R}] {{ " + " and ".join(f"t.{x}' = t.{x}" for x in allf) + " }")
        L.append(f"pred stutter {{ {RS}' = {RS} and Allocated' = Allocated and all t: {R} | keep[t] }}")
        L.append("")

        # the steps, from the effect shapes
        def member_of(sh) -> str | None:
            return next(((x.get("detail") or {})["member"] for x in sh if x["shape"] == "member"
                         and (x.get("detail") or {}).get("sets") == mfield), None)

        def role_of(sh) -> str | None:
            for x in sh:
                d = x.get("detail") or {}
                if x["shape"] == "lookup" and d.get("role"):
                    return d["role"]
            for x in sh:
                d = x.get("detail") or {}
                if (d.get("on") or {}).get("role"):
                    return d["on"]["role"]
            return None

        def given(sh) -> list[str]:
            """The fields an effect gives a value from the seam or the clock (any value: the model's values are
            free), and the inputs it records."""
            out = []
            ks = [x["shape"] for x in sh]
            for x in sh[ks.index("effect") + 1:] if "effect" in ks else []:
                d = x.get("detail") or {}
                if x["shape"] == "constant" and d.get("constant") == "now" and d.get("as") in fields:
                    out.append(("some", d["as"]))
                elif x["shape"] == "derived" and d.get("by") == "derive" and d.get("field") in fields:
                    out.append(("some", d["field"]))
                elif x["shape"] == "input" and (d.get("as") or d.get("field") or d.get("input")) in fields \
                        and not d.get("supplied"):
                    # an input recorded as a field (a supplied optional one, the expiry instant, is left free: Operation
                    # 12, 13, 71 and 85 give it the input, a default or none by the call, and no rule over time reads it)
                    out.append(("input", d.get("as") or d.get("field") or d.get("input"), d["input"]))
            return out

        steps_txt, trans = [], ["stutter"]
        rec_act = None
        writers = []
        for name, a in self.group.items():
            effects = [(e["label"], self.shapes.get(e["label"], {}).get("shapes", []), self.shapes.get(e["label"], {}).get("cond"))
                       for e in a.get("effect", [])]
            verbs = [next(((x.get("detail") or {}).get("verb") for x in sh if x["shape"] == "effect"), None) for _, sh, _ in effects]
            if not any(v in ("record", "stand", "assign") for v in verbs):
                continue
            writers.append((name, effects, verbs))
        call_fields: list[tuple[str, str, str]] = []     # (step, field, input) read off the Call, blank read as none
        for name, effects, verbs in writers:
            guards = self.group.get(name, {}).get("guard", [])
            glabs = [g["label"] if isinstance(g, dict) else str(g) for g in guards]
            blank_inputs = set()
            for gl in glabs:
                c = self.shapes.get(gl, {}).get("cond") or {}
                if c.get("cmp") == "Equals" and (c.get("right", {}).get("detail") or {}).get("constant") == "blank" \
                        and c.get("left", {}).get("shape") == "input":
                    blank_inputs.add(c["left"]["detail"]["input"])
            if any(role_of(sh) for _, sh, _ in effects):
                kind_ = "replace"
            elif key in self.input_names(name):
                kind_ = "addressed"
            else:
                kind_ = "record"
            # the member each role stands in, and what it records
            stand: dict[str, str] = {}
            gives: dict[str, list] = {"prior": [], "successor": [], None: []}
            for lab, sh, cond in effects:
                r = role_of(sh)
                m = member_of(sh)
                if m:
                    stand[r] = m
                for g in given(sh):
                    gives[r].append(g)
                for x in sh:
                    d = x.get("detail") or {}
                    if x["shape"] == "field" and d.get("as") == succ_f and d.get("role") == "successor":
                        gives["prior"].append(("link", succ_f))
                    if x["shape"] == "fields" and d.get("role") == "prior" and d.get("fields") == pair:
                        gives["successor"].append(("pair", None))
            pdecl, pnames = [], {}
            not_blank = {arg[1] for kind, _, arg, _ in over_time if kind == "member carries not blank"}
            for g in gives[None] + gives["successor"]:
                if g[0] == "input" and g[2] not in pnames:
                    if g[2] in blank_inputs and g[1] in not_blank:
                        call_fields.append((name, g[1], g[2]))
                        pnames[g[2]] = f"Call.{ident(g[2])}"
                    else:
                        pnames[g[2]] = f"in_{ident(g[2])}"
                        pdecl.append(f"in_{ident(g[2])}: {sig(g[1])}")
            fn = ident(name)
            def assigns(var: str, gl: list, keep_rest: bool, src: str | None) -> list[str]:
                out, done = [], set()
                for g in gl:
                    if g[0] == "some":
                        out.append(f"some {var}.{F[g[1]]}'"); done.add(g[1])
                    elif g[0] == "input":
                        out.append(f"{var}.{F[g[1]]}' = {pnames[g[2]]}"); done.add(g[1])
                    elif g[0] == "pair":
                        for f in pair:
                            out.append(f"{var}.{F[f]}' = {src}.{F[f]}"); done.add(f)
                    elif g[0] == "link":
                        out.append(f"{var}.{F[succ_f]}' = n"); done.add(succ_f)
                for f in fields:
                    if f in done:
                        continue
                    if keep_rest:
                        out.append(f"{var}.{F[f]}' = {var}.{F[f]}")
                    elif f in terminals:
                        out.append(f"no {var}.{F[f]}'")
                    else:
                        self.report["fields left free"].append(f"{name}: {f}")
                return out
            if kind_ == "record":
                rec_act = name
                m = stand.get(None)
                body = [f"{RS}' = {RS} + r", f"Allocated' = Allocated + k", f"r.{kf}' = k", f"r.{mf}' = {sig(m)}"] + \
                    assigns("r", gives[None], False, None) + [f"(all t: {R} - r | keep[t])"]
                head = ", ".join(pdecl)
                steps_txt.append(f"pred {fn}[{head}] {{\n  some r: {R} - {RS}, k: {K} - Allocated |\n      "
                                 + " and\n      ".join(body) + "\n}")
                self.report["steps"].append(f"{name}: records one {record} under a {key} the seam supplies")
            else:
                mp = stand.get("prior") if kind_ == "replace" else stand.get(None)
                guard_m = sig(members[0])
                live_guard = next((gl for gl in glabs if re.search(r"no effective-active \w+ EXISTS for the", self.rules.get(gl, ""))), None)
                guard = f"p.{mf} = {guard_m}"
                if plant == "revoke-rotated" and kind_ == "addressed":
                    guard = "some p." + mf; planted = True
                need = [f"some {pnames[i]}" for st_, f_, i in call_fields if st_ == name and
                        not (plant == "blank-reason" and f_ == "revocation reason" or plant == "blank-revoker" and f_ == "revoked by reference")]
                if plant in ("blank-reason", "blank-revoker") and kind_ == "addressed":
                    planted = True
                g_all = " and ".join([f"p.{kf} = k", guard] + need)
                body = []
                if kind_ == "replace":
                    sgives = list(gives["successor"])
                    pgives = list(gives["prior"])
                    pm = mp
                    if plant == "rotation-unstamped":
                        pgives = [g for g in pgives if not (g[0] == "some" and g[1] == "rotation instant")]; planted = True
                    if plant == "buggy":
                        pgives = [g for g in pgives if g[0] != "link"]; planted = True
                    if plant == "successor-pair-unset":
                        sgives = [g for g in sgives if g[0] != "pair"]; planted = True
                    sk = "p." + kf if plant == "id-reused" else "n"
                    planted = planted or plant == "id-reused"
                    held = f"{RS}' = {RS}" if plant == "successor-unrecorded" else f"{RS}' = {RS} + s"
                    planted = planted or plant == "successor-unrecorded"
                    body = [held, "Allocated' = Allocated + n", f"p.{kf}' = p.{kf}", f"p.{mf}' = {sig(pm)}"] + \
                        assigns("p", pgives, True, None) + \
                        [f"s.{kf}' = {sk}", f"s.{mf}' = {sig(stand.get('successor'))}"] + \
                        assigns("s", sgives, False, "p") + [f"(all t: {R} - p - s | keep[t])"]
                    q = f"some p: {RS}, s: {R} - {RS}, n: {K} - Allocated | {g_all} and\n      "
                    self.report["steps"].append(f"{name}: the {record} the {key} addresses stands in {pm}, and a successor "
                                                f"is recorded under a {key} the seam supplies")
                else:
                    pm = mp
                    pgives = list(gives[None])
                    if plant == "revoke-unstamped":
                        pgives = [g for g in pgives if not (g[0] == "some")]; planted = True
                    if plant == "revoke-unstood":
                        pm = None; planted = True
                    body = [f"{RS}' = {RS}", "Allocated' = Allocated", f"p.{kf}' = p.{kf}",
                            f"p.{mf}' = {sig(pm)}" if pm else f"p.{mf}' = p.{mf}"] + \
                        assigns("p", pgives, True, None) + [f"(all t: {R} - p | keep[t])"]
                    q = f"some p: {RS} | {g_all} and\n      "
                    self.report["steps"].append(f"{name}: the {record} the {key} addresses stands in {mp}")
                if live_guard:
                    self.report["guards left out"].append(f"{name}: {live_guard}'s window reading (no clock is kept; its "
                                                          f"stored {mfield} is read)")
                head = ", ".join(["k: " + K] + pdecl)
                steps_txt.append(f"pred {fn}[{head}] {{\n  ({q}" + " and\n      ".join(body)
                                 + f")\n  or ((no p: {RS} | {g_all}) and stutter)\n}}")
            left = [gl for gl in glabs if not (kind_ != "record" and (gl == live_guard or re.search(
                r"no \w+ EXISTS for the", self.rules.get(gl, "")))) and not (self.shapes.get(gl, {}).get("cond") or {}).get("left", {}).get(
                "detail", {}).get("input") in {i for st_, _, i in call_fields if st_ == name}]
            if left:
                self.report["guards left out"].append(f"{name}: {', '.join(left)}")
            args = ", ".join(["k: " + K] * (kind_ != "record") + pdecl)
            call = ", ".join((["k"] if kind_ != "record" else []) + [p.split(":")[0] for p in pdecl])
            trans.append(f"(some {args} | {fn}[{call}])" if args else f"{fn}[]")
        if call_fields:
            L += [f"one sig Call {{ " + ", ".join(f"var {ident(i)}: lone {sig(f)}" for _, f, i in
                                                    dict.fromkeys(call_fields)) + " }",
                  "-- the inputs a blank guard refuses, read as none where blank, carried on one Call each step", ""]
        if plant == "stored-expiry":
            # a step of its own: a sweep that stores the member the page forbids on a record lapsed at now
            st = no_stored[0] if no_stored else None
            if not st:
                raise SystemExit("--plant stored-expiry: no member the page forbids storing")
            steps_txt.append(f"pred sweep {{\n  some p: {RS} | p.{mf} = {sig(members[0])} and p.{mf}' = {sig(st)} and "
                             f"{RS}' = {RS} and Allocated' = Allocated and\n      "
                             + " and ".join(f"p.{x}' = p.{x}" for x in [kf] + [F[f] for f in fields])
                             + f" and (all t: {R} - p | keep[t])\n}}")
            trans.append("sweep")
            planted = True
        L += steps_txt
        L.append("")
        L.append("fact transitions { always (" + "\n  or ".join(trans) + ") }")
        L.append("")
        checks = []
        for kind, lab, arg, t in over_time:
            L.append(f"-- {lab}: {t}")
            a = None
            if kind == "seam":
                L.append(f"-- The {key} of a {record} that enters the store is one the seam supplies in that step.")
                a = f"always all r: {RS}' - {RS} | r.{kf}' in Allocated' - Allocated"
            elif kind == "key fixed":
                L.append(f"-- A {record} the store holds in two states one after the other carries one {key} in both.")
                a = f"always all r: {RS} & {RS}' | r.{kf}' = r.{kf}"
            elif kind == "share":
                L.append(f"-- In every state, no two {record}s the store holds carry one {key}.")
                a = f"always all a, b: {RS} | a != b implies a.{kf} != b.{kf}"
            elif kind == "identify":
                fs = [x.strip() for x in re.match(r"([\w ]+?) and ([\w ]+?) together", self.terms.get(arg, "")).groups()] \
                    if re.match(r"([\w ]+?) and ([\w ]+?) together", self.terms.get(arg, "")) else [arg] if arg in fields else []
                if not fs or any(f not in fields for f in fs):
                    L.pop(); self.report["unstated"].append(f"{lab}: the {arg} is no field the model carries"); continue
                L.append(f"-- A {record} that enters the store takes no {key} a {record} held before carries with its {arg}.")
                a = (f"always all r: {RS}' - {RS} | no q: {RS} | q.{kf} = r.{kf}' and "
                     + " and ".join(f"q.{F[f]} = r.{F[f]}'" for f in fs))
            elif kind == "carry every":
                fs = [re.sub(r"^an? ", "", x) for x in self.words_list(arg)]
                fs = [mf if f == mfield else kf if f == key else F.get(f) for f in fs]
                if None in fs:
                    L.pop(); self.report["unstated"].append(f"{lab}: a field the model does not carry"); continue
                L.append(f"-- In every state, every {record} the store holds carries each of these fields.")
                a = f"always all r: {RS} | " + " and ".join(f"some r.{x}" for x in fs)
            elif kind in ("member carries", "member carries not blank"):
                m, fl = arg
                fs = [F.get(re.sub(r"^an? ", "", x)) for x in (self.words_list(fl) if kind == "member carries" else [fl])]
                if None in fs:
                    L.pop(); self.report["unstated"].append(f"{lab}: a field the model does not carry"); continue
                L.append(f"-- In every state, every {m} {record} the store holds carries each of these fields"
                         + (" (blank read as none)." if kind == "member carries not blank" else "."))
                a = f"always all r: {RS} | r.{mf} = {sig(m)} implies " + " and ".join(f"some r.{x}" for x in fs)
            elif kind == "member carries no":
                m, term = arg
                fs = [F.get(x) for x in list_term(term)]
                if None in fs:
                    L.pop(); self.report["unstated"].append(f"{lab}: Term {term} is no list of fields the model carries"); continue
                L.append(f"-- In every state, no {m} {record} the store holds carries a {term} (Term {term}).")
                a = f"always all r: {RS} | r.{mf} = {sig(m)} implies " + " and ".join(f"no r.{x}" for x in fs)
            elif kind == "no stored":
                if arg not in mems:
                    L.pop(); self.report["unstated"].append(f"{lab}: {arg} is no member"); continue
                L.append(f"-- In every state, no {record} the store holds stands in {arg}.")
                a = f"always no r: {RS} | r.{mf} = {sig(arg)}"
            elif kind == "no reactivate":
                first = sig(members[0])
                L.append(f"-- A held {record} in another {mfield} than {members[0]} never stands in {members[0]} again.")
                a = f"always all r: {RS} & {RS}' | r.{mf} != {first} implies r.{mf}' != {first}"
            elif kind == "remain":
                L.append(f"-- No {record} the store holds leaves it.")
                a = f"always {RS} in {RS}'"
            elif kind in ("write fixed", "write fixed found"):
                fs = [F.get(x) for x in list_term(arg)]
                if None in fs or not fs:
                    L.pop(); self.report["unstated"].append(f"{lab}: Term {arg} is no list of fields the model carries"); continue
                found = kind == "write fixed found"
                L.append(f"-- A {record} the store holds in two states one after the other keeps each {arg}"
                         + (" it carried." if found else "."))
                a = f"always all r: {RS} & {RS}' | " + " and ".join(
                    (f"(some r.{x} implies r.{x}' = r.{x})" if found else f"r.{x}' = r.{x}") for x in fs)
            elif kind == "terminal kept":
                ms = [sig(x) for x in list_term(re.sub(r"s$", "", arg)) if x in mems] or \
                     [sig(x) for x in list_term(arg) if x in mems]
                if not ms:
                    L.pop(); self.report["unstated"].append(f"{lab}: Term {arg} is no list of members"); continue
                L.append(f"-- A held {record} in a member of the {arg} stands in the same member in the next state.")
                a = f"always all r: {RS} & {RS}' | r.{mf} in {' + '.join(ms)} implies r.{mf}' = r.{mf}"
            elif kind in ("prior fixed", "prior fixed beside"):
                an, rest = arg
                pm = next((m for nm, effects, verbs in writers if nm.lower() == an for lab_, sh, _ in effects
                           if (m := member_of(sh)) and role_of(sh) == "prior"), None)
                if not pm:
                    L.pop(); self.report["unstated"].append(f"{lab}: no step stands a prior {record}"); continue
                if kind == "prior fixed":
                    fs = [F.get(rest)]
                else:
                    ex = [re.sub(r"^an? ", "", x) for x in self.words_list(rest)]
                    fs = [kf] + [F[f] for f in fields if f not in ex]
                if None in fs:
                    L.pop(); self.report["unstated"].append(f"{lab}: a field the model does not carry"); continue
                L.append(f"-- A held {record} a step takes from {members[0]} to {pm} keeps "
                         + (f"its {rest}." if kind == "prior fixed" else f"every field but {rest}."))
                a = (f"always all r: {RS} & {RS}' | (r.{mf} = {sig(members[0])} and r.{mf}' = {sig(pm)}) implies "
                     + " and ".join(f"r.{x}' = r.{x}" for x in fs))
            elif kind == "names one":
                m, f = arg
                if f not in F:
                    L.pop(); self.report["unstated"].append(f"{lab}: no field {f}"); continue
                L.append(f"-- In every state, the {f} of every {m} {record} the store holds is the {key} of one it holds.")
                a = f"always all r: {RS} | r.{mf} = {sig(m)} implies some q: {RS} | q.{kf} = r.{F[f]}"
            elif kind == "successor carries":
                m, role, pr_ = arg
                f = f"{role} {key}"
                if f not in F or not pair:
                    L.pop(); self.report["unstated"].append(f"{lab}: no field {f}"); continue
                L.append(f"-- In every state, every held {record} the {f} of a held {m} {record} names carries its {pr_}.")
                a = (f"always all r, q: {RS} | (r.{mf} = {sig(m)} and q.{kf} = r.{F[f]}) implies "
                     + " and ".join(f"q.{F[x]} = r.{F[x]}" for x in pair))
            if a is None:
                L.pop(); self.report["unstated"].append(f"{lab}: no form"); continue
            L.append(f"assert {sig(lab)} {{ {a} }}")
            checks.append(sig(lab))
            self.report["stated"].append(f"{lab}: {t}")
            L.append("")
        bound = f"for {scope} but {steps} steps"
        for c in checks:
            L.append(f"check {c} {bound}")
        L.append(f"run SomeReplaced {{ eventually some r: {RS} | r.{mf} != {sig(members[0])} }} {bound}")
        self.report["checks"] = checks
        if plant and not planted:
            raise SystemExit(f"--plant {plant}: no step of this page takes it")
        return "\n".join(L) + "\n"

    def input_names(self, action: str) -> list[str]:
        """The inputs of an action's signature line, as the page writes them (`rotate(credential_id, ...)`)."""
        m = re.search(rf"^{re.escape(ident(action))}\(([^)]*)\)", self.text, re.M)
        return [re.sub(r"^optional ", "", x.strip()).replace("_", " ") for x in m.group(1).split(",")] if m else []

    def chain_plants(self) -> list[tuple[str, str, list[str]]]:
        """The plants a page whose records are replaced by a successor takes (CHAIN_PLANTS_OF), each with the label of
        the first rule it breaks and the checks of the forms it breaks."""
        out = []
        act, mfield, members = self.read_chain()
        record, key, _ = self.record_and_key()
        for p, kinds in CHAIN_PLANTS_OF.get(self.page.stem, {}).items():
            saved = json.dumps(self.report)
            try:
                self.build(p, 8, 4)
            except SystemExit:
                continue
            finally:
                self.report = json.loads(saved)
            ot = self.over_time(record, key, self.chain_forms(record, key, mfield, members))
            self.report = json.loads(saved)
            labs = [lab for kind, lab, _, _ in ot if kind in kinds and self.chain_hit(kinds, lab)]
            out.append((p, labs[0], [sig(x) for x in labs]))
        return out

    @staticmethod
    def chain_hit(kinds: tuple, lab: str) -> bool:
        """A plant's entry names the rules it breaks by label where one form holds several (CREDENTIAL_PLANTS)."""
        labels = [k for k in kinds if re.match(r"[A-Z]\w* \d", k)]
        return not labels or lab in labels

    def run_plants(self) -> list[tuple[str, str, list[str]]]:
        """The plants a page that keeps its records in a run takes (RUN_PLANTS), each with the label of the rule it
        breaks and the check of that rule."""
        saved = json.dumps(self.report)
        self.build(None, 8, 4)
        stated = [x.split(":")[0] for x in self.report["stated"]]
        self.report = json.loads(saved)
        run = self.read_run()
        kinds = {"carry every": r"EVERY \w+ MUST carry ", "run": r"For each \w[\w ]*?, the atom MUST hold ONE ",
                 "share": r"Two \w+ one \w+ carries MUST NOT share ", "order kept": r"An? \w+ MUST NOT change the relative order",
                 "own group": r"IF an action given an? "}
        out = []
        for p, f in RUN_PLANTS.items():
            labs = [lab for lab in stated if re.match(kinds[f], self.rules.get(lab, ""))]
            if f == "order kept":
                # a plant breaks the order a move keeps (move-swaps) or a remove does (reverse-close)
                noun = "move" if p.startswith("move") else "remove"
                labs = [lab for lab in labs if re.match(rf"An? {noun} ", self.rules[lab])]
            if not labs or not run:
                continue
            try:
                saved = json.dumps(self.report)
                self.build(p, 8, 4)
            except SystemExit:
                continue
            finally:
                self.report = json.loads(saved)
            out.append((p, labs[0], [sig(x) for x in labs]))
        return out

    # ---- a record ended by one of several terminal transitions (added by `proof: generated checks for Notification`) --
    def read_terminal(self):
        """A page whose record starts in one member and ends in one of several by its terminal transitions (Notification:
        `Term terminal transition: a [Deliver], a [Fail] or an [Expire] call`, `Term terminal: delivered | failed |
        expired`, `Term terminal stamp: delivery instant | failure instant | lapse instant`): (the member field, every
        member, the terminal members, the stamp fields, the terminal actions), else None. No earlier page has these
        Terms, so they print as before."""
        tt, term, stamp = (self.terms.get(x, "") for x in ("terminal transition", "terminal", "terminal stamp"))
        acts = re.findall(r"\[([^\]]+)\]", re.split(r" — ", tt)[0])
        if not acts or not term or not stamp or any(a not in self.group for a in acts):
            return None
        mfield = None
        for a in self.group.values():
            for lab in a.get("effect", []):
                lab = lab["label"] if isinstance(lab, dict) else lab
                for x in self.shapes.get(lab, {}).get("shapes", []):
                    if x["shape"] == "member" and (x.get("detail") or {}).get("sets"):
                        mfield = x["detail"]["sets"]
        if not mfield:
            return None
        members = [m.strip() for m in re.split(r" — ", self.listed(mfield))[0].split("|")]
        terminals = [m.strip() for m in re.split(r" — ", term)[0].split("|")]
        stamps = [m.strip() for m in re.split(r" — ", stamp)[0].split("|")]
        if not all(re.fullmatch(r"[a-z]+", m) for m in members) or not set(terminals) < set(members):
            return None
        return mfield, members, terminals, stamps, acts

    def terminal_forms(self, record: str, key: str, mfield: str, members: list[str]) -> list:
        """The forms over time of a record ended by a terminal transition, each for its wording on Notification's page
        (build_terminal's docstring)."""
        R, K, F = re.escape(record), re.escape(key), re.escape(mfield)
        M = "|".join(re.escape(x) for x in members)
        return [
            ("caller", rf"\[([^\]]+)\] MUST NOT accept an? {K} from the business caller\.$"),               # Identity 4
            ("distinct keys", rf"Two {R}s carrying one (.+?) and one (.+?) MUST carry two {K}s\.$"),         # Identity 7
            ("stand one of", rf"EVERY {R} MUST stand in EXACTLY ONE OF (.+)\.$"),                            # State 1
            ("member carries", rf"An? ({M}) {R} MUST carry (?!an? )(.+?)\.$"),                               # State 3 to 5
            ("member carries no", rf"An? ({M}) {R} MUST NOT carry an? (.+?)\.$"),                            # State 6
            ("stamped now", rf"\[([^\]]+)\] MUST stamp (.+?) from the injected now\.$"),                     # State 7
            ("stamped now per", r"An? ([\w ]+) MUST stamp the transition's ([\w ]+) from the injected now\.$"),  # State 8
            ("terminal kept", r"The atom MUST NOT offer a transition out of an? (\w+) (\w+)\.$"),            # State 9
            ("one per call", rf"\[([^\]]+)\] MUST record EXACTLY ONE {R} per successful call\.$"),           # Operation 1
            ("enters in", rf"\[([^\]]+)\] MUST stand the {R} in ({M})\.$"),                                  # Operation 2
            ("recorded fixed", rf"An? recorded {R}'s (.+?) MUST NOT change\.$"),                             # Invariant 1.1
            ("landed fixed", r"An? landed ([\w ]+?) MUST NOT change\.$"),                                    # Invariant 1.2
            ("no move to", rf"An? {F} MUST NOT move to ({M}) from an? (\w+) {F}\.$"),                        # Invariant 2.2
            ("no move between", rf"An? {F} MUST NOT move between two (\w+) {F}(?:es|s)\.$"),                 # Invariant 2.3
            ("one of set", rf"An? {R} whose {F} DOES NOT EQUAL ({M}) MUST carry EXACTLY ONE (.+?)\.$"),      # Invariant 3.1
            ("carrying stands", rf"An? {R} carrying (.+?) MUST stand in ({M})\.$"),                          # Invariant 4.2 to 4.6
            ("seam", rf"An? recorded {R} MUST carry the {K} the host allocated at the atom's seam(?: \([^)]*\))?\.$"),  # 5.1
            ("precede", r"IF ([\w ]+) DOES NOT EQUAL blank THEN \1 MUST NOT PRECEDE ([\w ]+?)(?: \([^)]*\))?\.$"),  # 8.x
            ("remain", rf"The atom MUST NOT delete an? {R} record\.$"),                                      # Invariant 9.1
            ("set kept", r"The ([\w ]+) MUST NOT shrink\.$"),                                                # Invariant 9.2
            ("carry every", rf"An? created {R} MUST carry (.+) for the database's life\.$"),                 # Invariant 9.3
            ("reuse", rf"The deployment MUST supply at the seam an? {K} no {R} has carried\b.*\.$"),         # Capability requirement 9
            ("not in bulk", rf"The atom MUST NOT (\w+) {R}s in bulk\.$"),                                    # Non-goal 15
            ("kept for life", r"The atom MUST keep an? ([\w ]+?) for the database's life\.$"),               # Payload retention 1
        ]

    def build_terminal(self, plant: str | None, steps: int, scope: int, term) -> str:
        """The time model of a record that starts in one member and is ended by one of several terminal transitions
        (Notification: a notification pending, then delivered, failed or expired, each with its own stamp): the record
        by its Identity rule, its key from the seam, the member field one member, each field a rule stamps from the
        injected now an Int read off one clock that never goes back (Term now: its monotonicity is the deployment's,
        Execution Contract Logic confinement 7 and 18), every other field a value; one step per writing action:
            the recording step (an effect `record`, Notification's [Create]): one record under a key the seam allocates
              and has allocated to no call before (Identity 2, Capability requirement 9), standing in the member its
              rule names (`stand ... in <member>`), carrying each input of the call as the field it names (an input a
              guard `IF <input> EQUALS blank THEN ... answer` refuses read as none where refused, carried on one Call
              each step, and the step writes only where it is carried), the field its rule stamps from the injected
              now, and no stamp of Term terminal stamp;
            a terminal step (each action Term terminal transition names): the record the key addresses, under the
              guard `IF the <record>'s <member field> DOES NOT EQUAL <member> THEN ... answer` (it writes only where
              the record stands in that member), stands in the member its rule names and stamps the field the
              resolver names for it (`the transition's <term>`) from the injected now, every other field kept.
        A call whose key addresses no record writes nothing; every other guard is left out and reported. The reads
        write nothing and are no step.
        The forms over time (terminal_forms, beside build's seam, reuse, identify, share, carry every and remain):
            caller (`[A] MUST NOT accept a <key> from the business caller`), seam (`A recorded <record> MUST carry the
              <key> the host allocated at the atom's seam`): the key of a record that enters is one the seam allocates
              in that step;
            distinct keys (`Two <records> carrying one <a> and one <b> MUST carry two <key>s`): in every state two held
              records carrying one of each carry two keys;
            stand one of: in every state each held record stands in one member;
            member carries (`A <member> <record> MUST carry <field>`), and no (`... MUST NOT carry a <term>`, Term
              <term> a list of fields): in every state each held record in the member carries it, or none of them;
            stamped now (`[A] MUST stamp <field> from the injected now`): a record that enters carries the clock's
              reading in that step; and per (`A <term> MUST stamp the transition's <stamp> from the injected now`):
              a held record a step takes into a terminal member carries the clock's reading as that member's stamp;
            terminal kept (`MUST NOT offer a transition out of a terminal status`): a held record in a terminal
              member stands in it in the next state;
            one per call: a step records one record at most; enters in (`[A] MUST stand the <record> in <member>`, A
              the recording action): a record that enters stands in that member;
            recorded fixed (`A recorded <record>'s <fields> MUST NOT change`): a held record keeps each across a step;
            landed fixed (`A landed <term> MUST NOT change`): a held record carrying one of the Term's fields keeps it;
            no move to (`A <field> MUST NOT move to <member> from a <term> <field>`), between (`... between two <term>
              <field>es`): no held record goes from a member of Term <term> to that member, or to another of them;
            one of set (`A <record> whose <field> DOES NOT EQUAL <member> MUST carry EXACTLY ONE <term>`): in every
              state each held record in another member carries exactly one of the Term's fields;
            carrying stands (`A <record> carrying <field> MUST stand in <member>`): in every state;
            precede (`IF <a> DOES NOT EQUAL blank THEN <a> MUST NOT PRECEDE <b>`): in every state a held record
              carrying both carries an a at or after its b;
            remain (`MUST NOT delete a <record> record`), set kept (`The <set> MUST NOT shrink`, Term <set>: `the
              <records> the database holds`): no held record leaves the store;
            not in bulk (`The atom MUST NOT <verb> <records> in bulk`, <verb> a terminal action's name): a step takes
              one held record at most into that action's member;
            kept for life (`The atom MUST keep a <field> for the database's life`): in every state each held record
              carries it, and a held record keeps it across a step.
        Its plants (TERMINAL_PLANTS_OF) are the page's own table, each named for a twin of the page whose fault it is."""
        mfield, members, terminals, stamps, tacts = term
        record, key, id_rule = self.record_and_key()
        R, K, kf, mf = sig(record), sig(key), ident(key), ident(mfield)
        RS = f"{R}s"
        self.report["record"] = (f"{record}, keyed by {key} ({id_rule}); stands in {' or '.join(members)}, ended by "
                                 f"{', '.join(f'[{a}]' for a in tacts)} (Term terminal transition)")
        table = TERMINAL_PLANTS_OF.get(self.page.stem, {})
        if plant and plant not in table:
            raise SystemExit(f"--plant {plant}: one of {', '.join(table)}")
        over_time = self.over_time(record, key, self.terminal_forms(record, key, mfield, members))
        hits = [lab for lab in (table.get(plant) or ()) if any(lab == x[1] for x in over_time)]
        if plant and not hits:
            raise SystemExit(f"--plant {plant}: the page has none of the rules it breaks ({', '.join(table[plant])})")
        planted = False

        def eff(name: str) -> list[tuple[str, list, dict | None]]:
            out = []
            for lab in self.group.get(name, {}).get("effect", []):
                lab = lab["label"] if isinstance(lab, dict) else lab
                out.append((lab, self.shapes.get(lab, {}).get("shapes", []), self.shapes.get(lab, {}).get("cond")))
            return out

        def verb_of(sh) -> str | None:
            return next(((x.get("detail") or {}).get("verb") for x in sh if x["shape"] == "effect"), None)

        def member_of(sh) -> str | None:
            return next(((x.get("detail") or {})["member"] for x in sh if x["shape"] == "member"
                         and (x.get("detail") or {}).get("sets") == mfield), None)

        def stamped(name: str, sh) -> str | None:
            """The field an effect stamps from the injected now, for the action (State 7; State 8 per action)."""
            if verb_of(sh) != "stamp" or not any((x.get("detail") or {}).get("constant") == "injected now" for x in sh):
                return None
            f = next((x for x in sh if x["shape"] == "field"), None)
            d = (f or {}).get("detail") or {}
            return (d.get("per action") or {}).get(name) or d.get("field")

        # the recording action and the terminal ones, from their effects
        rec_act = next((a for a in self.group if any(verb_of(sh) == "record" for _, sh, _ in eff(a))), None)
        if not rec_act:
            raise SystemExit("no action records a record: nothing to print")
        rec_member = next((m for _, sh, _ in eff(rec_act) if (m := member_of(sh))), None)
        rec_stamp = next((f for _, sh, _ in eff(rec_act) if (f := stamped(rec_act, sh))), None)
        ends = {}
        for a in tacts:
            m = next((m for _, sh, _ in eff(a) if (m := member_of(sh))), None)
            s = next((f for _, sh, _ in eff(a) if (f := stamped(a, sh))), None)
            if not m or not s:
                raise SystemExit(f"[{a}]: no member it stands the {record} in, or no stamp")
            ends[a] = (m, s)
        if not rec_member or rec_member in terminals:
            raise SystemExit(f"[{rec_act}]: no member it stands the {record} in")
        # the guard every terminal step takes: the record stands in the member the refusal names it must not leave
        guard_m = None
        for a in tacts:
            for lab in self.group[a].get("guard", []):
                lab = lab["label"] if isinstance(lab, dict) else lab
                c = self.shapes.get(lab, {}).get("cond") or {}
                if c.get("cmp") == "NotEquals" and (c.get("left", {}).get("detail") or {}).get("field") == mfield \
                        and c.get("right", {}).get("shape") == "member":
                    guard_m = c["right"]["detail"]["member"]
        # the recording step's inputs, each the field it names (the resolver's input -> field), blank read as none
        sig_ = self.group[rec_act]["signature"]
        inputs = [x.strip() for x in sig_[sig_.index("(") + 1:sig_.rindex(")")].split(",") if x.strip()]
        in_field: dict[str, str] = {}

        def walk(x):
            if isinstance(x, dict):
                d = x.get("detail")
                if isinstance(d, dict) and d.get("input") in inputs and d.get("field"):
                    in_field.setdefault(d["input"], d["field"])
                for v in x.values():
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
        walk([r.get("shapes") for r in self.shapes.values()])
        owners = self.field_owners()
        for i in inputs:
            if i not in in_field and i in owners:
                in_field[i] = i
        blank_in = set()
        for lab in self.group[rec_act].get("guard", []):
            lab = lab["label"] if isinstance(lab, dict) else lab
            c = self.shapes.get(lab, {}).get("cond") or {}
            if c.get("cmp") == "Equals" and (c.get("right", {}).get("detail") or {}).get("constant") == "blank" \
                    and c.get("left", {}).get("shape") == "input":
                blank_in.add(c["left"]["detail"]["input"])
        instants = [f for f in [rec_stamp] + stamps if f]
        values = [in_field[i] for i in inputs if i in in_field]
        fields = [f for f in values + instants if f != key]
        F = {f: ident(f) for f in fields}
        allf = [kf, mf] + [F[f] for f in fields]

        L = [f"-- {self.page.stem.replace('-', '_')}_time.als: generated by tools/grace/alloy_time.py from {self.page}; do not edit.",
             f"-- The {record} records over time, the seam's allocation of the {key}, one step per action that writes, and",
             "-- the page's rules over time as temporal assertions. Read the printer's docstring (build_terminal) for each form."]
        if plant:
            L.append(f"-- PLANTED FAULT: {plant} (against {', '.join(hits)}); not the page.")
        L += [f"module {self.page.stem.replace('-', '_')}_time", "", f"sig {K} {{}}"]
        for f in values:
            L.append(f"sig {sig(f)} {{}}")
        L.append(f"abstract sig {sig(mfield)} {{}}")
        L.append(f"one sig {', '.join(sig(m) for m in members)} extends {sig(mfield)} {{}}")
        L.append("one sig Clock { var now: Int }   -- the injected now: one clock, never going back (Term now)")
        call = [i for i in inputs if i in blank_in]
        if call:
            L.append("one sig Call { " + ", ".join(f"var {ident(i)}: lone {sig(in_field[i])}" for i in call) + " }"
                     "   -- an input a blank guard refuses, none where refused")
        L += ["", f"-- the {record}s the store may hold (slots); which are held is {RS} below", f"sig {R} {{",
              f"  var {kf}: lone {K},", f"  var {mf}: lone {sig(mfield)},"]
        L += [f"  var {F[f]}: lone {'Int' if f in instants else sig(f)}," for f in fields]
        L[-1] = L[-1].rstrip(",")
        L.append("}")
        L.append(f"var sig {RS} in {R} {{}}                 -- the {record}s the store holds")
        L.append(f"var sig Allocated in {K} {{}}          -- the {key}s the seam has allocated (Identity 2; Logic confinement 16)")
        L += ["", f"fact init {{ no {RS} and no Allocated and Clock.now >= 0 }}",
              "fact clock { always Clock.now' >= Clock.now }", ""]
        L.append(f"pred keep[t: {R}] {{ " + " and ".join(f"t.{x}' = t.{x}" for x in allf) + " }")
        L.append(f"pred stutter {{ {RS}' = {RS} and Allocated' = Allocated and all t: {R} | keep[t] }}")
        L.append("")
        trans = ["stutter"]
        # the recording step
        fn = ident(rec_act)
        pdecl, body = [], []
        for i in inputs:
            f = in_field.get(i)
            if not f:
                self.report["unstated"].append(f"[{rec_act}]'s input {i}: no field it names")
                continue
            if i in call:
                v = f"Call.{ident(i)}"
                if not (plant == "create-accepts-blank"):
                    body.append(f"some {v}")
                else:
                    planted = True
            else:
                v = f"in_{ident(i)}"
                pdecl.append(f"{v}: {sig(f)}")
            body.append(f"r.{F[f]}' = {v}")
        kv = "k"
        if plant == "create-leaves-id-blank":
            body.append(f"no r.{kf}'"); planted = True
        elif plant == "id-from-content":
            # the key of a held record of the same recipient reference and payload, where there is one
            same = " and ".join(f"q.{F[in_field[i]]} = {('Call.' + ident(i)) if i in call else 'in_' + ident(i)}"
                                for i in inputs if i in in_field)
            body.append(f"((some q: {RS} | {same}) implies (some q: {RS} | {same} and r.{kf}' = q.{kf}) else r.{kf}' = k)")
            planted = True
        else:
            body.append(f"r.{kf}' = {kv}")
        body += [f"r.{mf}' = {sig(rec_member)}"]
        if rec_stamp:
            if plant == "create-stamps-caller-instant":
                body.append(f"some r.{F[rec_stamp]}'"); planted = True
            else:
                body.append(f"r.{F[rec_stamp]}' = Clock.now")
        body += [f"no r.{F[s]}'" for s in stamps]
        body += [f"{RS}' = {RS} + r", "Allocated' = Allocated + k", f"(all t: {R} - r | keep[t])"]
        L.append(f"pred {fn}[{', '.join(pdecl)}] {{\n  some r: {R} - {RS}, k: {K} - Allocated |\n      "
                 + " and\n      ".join(body) + "\n}")
        self.report["steps"].append(f"{rec_act}: records one {record} under a {key} the seam allocates, in {rec_member}")
        args = ", ".join(pdecl)
        trans.append(f"(some {args} | {fn}[{', '.join(p.split(':')[0] for p in pdecl)}])" if pdecl else f"{fn}[]")
        glabs = lambda a: [g["label"] if isinstance(g, dict) else g for g in self.group[a].get("guard", [])]  # noqa: E731
        left = [g for g in glabs(rec_act) if (self.shapes.get(g, {}).get("cond") or {}).get("cmp") != "Equals"]
        if left:
            self.report["guards left out"].append(f"{rec_act}: {', '.join(left)} (read with the blank guard: the Call's "
                                                  "input none where any refuses it)")
        if plant == "create-reopens":
            # a recording call over a failed record of the same inputs stands it in the recording member again
            same = " and ".join(f"p.{F[in_field[i]]} = {('Call.' + ident(i)) if i in call else 'in_' + ident(i)}"
                                for i in inputs if i in in_field)
            fm = sig(ends["Fail"][0]) if "Fail" in ends else sig(terminals[1])
            fs = F[ends["Fail"][1]] if "Fail" in ends else None
            L.append(f"pred reopen[{', '.join(pdecl)}] {{\n  some p: {RS} | p.{mf} = {fm} and {same} and p.{mf}' = "
                     f"{sig(rec_member)} and no p.{fs}' and {RS}' = {RS} and Allocated' = Allocated and\n      "
                     + " and ".join(f"p.{x}' = p.{x}" for x in allf if x not in (mf, fs)) + f" and (all t: {R} - p | keep[t])\n}}")
            trans.append(f"(some {args} | reopen[{', '.join(p.split(':')[0] for p in pdecl)}])" if pdecl else "reopen[]")
            planted = True
        # the terminal steps
        for a in tacts:
            m, s = ends[a]
            fn = ident(a)
            g = f"p.{kf} = k" + (f" and p.{mf} = {sig(guard_m)}" if guard_m else "")
            if plant == "no-pending-guard" or plant == "fail-after-delivered" and a == "Fail":
                g = f"p.{kf} = k" + (f" and p.{mf} in {sig(guard_m)} + {sig(ends['Deliver'][0])}"
                                     if plant == "fail-after-delivered" else "")
                planted = True
            mm = m
            if plant == "expire-stands-failed" and a == "Expire" or plant == "fail-reads-as-expired" and a == "Fail":
                mm = ends["Fail"][0] if a == "Expire" else ends["Expire"][0]; planted = True
            st = f"p.{mf}' = {sig(mm)}"
            if plant == "stray-timestamps" or plant == "deliver-status-lost" and a == "Deliver":
                st = f"p.{mf}' = p.{mf}"; planted = True
            sv = "Clock.now"
            if plant in ("deliver-stamps-transport-instant", "fail-stamps-transport-instant", "expire-stamps-window-instant") \
                    and plant.split("-")[0] == fn:
                sv = None; planted = True
            body = [st, f"some p.{F[s]}'" if sv is None else f"p.{F[s]}' = {sv}"]
            kept = [x for x in allf if x not in (mf, F[s])]
            if plant == "deliver-rewrites-creation" and a == "Deliver" and rec_stamp:
                kept.remove(F[rec_stamp]); body.append(f"p.{F[rec_stamp]}' = Clock.now"); planted = True
            if plant == "payload-rewritten" and a == "Deliver":
                pf = next((F[f] for f in values if f == "payload"), None)
                if pf:
                    kept.remove(pf); body.append(f"p.{pf}' != p.{pf}"); planted = True
            if plant == "buggy" and a in ("Fail", "Expire") and "Deliver" in ends:
                df = F[ends["Deliver"][1]]
                kept.remove(df); body.append(f"p.{df}' = Clock.now"); planted = True
            body += [f"p.{x}' = p.{x}" for x in kept]
            held = f"{RS}' = {RS}"
            if plant == "expire-deletes" and a == "Expire":
                held = f"{RS}' = {RS} - p"; planted = True
            body += [held, "Allocated' = Allocated", f"(all t: {R} - p | keep[t])"]
            L.append(f"pred {fn}[k: {K}] {{\n  (some p: {RS} | {g} and\n      " + " and\n      ".join(body)
                     + f")\n  or ((no p: {RS} | {g}) and stutter)\n}}")
            trans.append(f"(some k: {K} | {fn}[k])")
            self.report["steps"].append(f"{a}: the {record} the {key} addresses, in {guard_m}, stands in {m} with its {s}")
            gl = [x for x in glabs(a) if not ((self.shapes.get(x, {}).get("cond") or {}).get("cmp") == "NotEquals")
                  and not re.search(r"no \w+ EXISTS for the", self.rules.get(x, ""))]
            if gl and a == tacts[0]:
                self.report["guards left out"].append(f"{', '.join(tacts)}: {', '.join(gl)} (a malformed key addresses no record)")
        if plant == "deliver-refused-restamps" and "Deliver" in ends:
            # a refused deliver of a delivered record writes a new delivery instant, the status kept
            m, s = ends["Deliver"]
            L.append(f"pred deliver_refused[k: {K}] {{\n  some p: {RS} | p.{kf} = k and p.{mf} = {sig(m)} and p.{F[s]}' = Clock.now and "
                     f"p.{F[s]}' != p.{F[s]} and {RS}' = {RS} and Allocated' = Allocated and\n      "
                     + " and ".join(f"p.{x}' = p.{x}" for x in allf if x != F[s]) + f" and (all t: {R} - p | keep[t])\n}}")
            trans.append(f"(some k: {K} | deliver_refused[k])")
            planted = True
        if plant == "pending-for-sweeps" and "Expire" in ends:
            # a read of one recipient's pending records that writes each created before now back expired, stamped now
            m, s = ends["Expire"]
            rf = next((F[f] for f in values if f.startswith("recipient")), None)
            L.append(f"pred sweep[x: {sig(next(f for f in values if f.startswith('recipient')))}] {{\n  {RS}' = {RS} and "
                     f"Allocated' = Allocated and all t: {R} | (t in {RS} and t.{rf} = x and t.{mf} = {sig(rec_member)} and "
                     f"t.{F[rec_stamp]} < Clock.now)\n      implies (t.{mf}' = {sig(m)} and t.{F[s]}' = Clock.now and "
                     + " and ".join(f"t.{x}' = t.{x}" for x in allf if x not in (mf, F[s])) + ") else keep[t]\n}")
            trans.append(f"(some x: {sig(next(f for f in values if f.startswith('recipient')))} | sweep[x])")
            planted = True
        L.append("")
        L.append("fact transitions { always (" + "\n  or ".join(trans) + ") }")
        L.append("")
        checks = []
        term_of = lambda t: [x.strip() for x in re.split(r" — ", self.listed(t))[0].split("|")]  # noqa: E731
        for kind, lab, arg, t in over_time:
            L.append(f"-- {lab}: {t}")
            a = None
            if kind == "reuse":
                L.append(f"-- A {key} that enters the store was never carried by a {record} in it.")
                a = f"always all i: {K} | (some r: {RS}' - {RS} | r.{kf}' = i) implies not (once i in {RS}.{kf})"
            elif kind in ("seam", "caller"):
                L.append(f"-- A {record} that enters the store carries a {key}, the one the seam allocates in that step.")
                a = f"always all r: {RS}' - {RS} | one r.{kf}' and r.{kf}' in Allocated' - Allocated"
            elif kind == "identify":
                fs = [strip_the(x) for x in arg.split(" with ")]
                if any(f not in F for f in fs):
                    L.pop(); self.report["unstated"].append(f"{lab}: {arg} is no field the model carries"); continue
                L.append(f"-- A {record} that enters the store does not take the {key} of a {record} held before that "
                         f"carries its {' and '.join(fs)}.")
                a = (f"always all r: {RS}' - {RS} | no q: {RS} | q.{kf} = r.{kf}' and "
                     + " and ".join(f"q.{F[f]} = r.{F[f]}'" for f in fs))
            elif kind == "distinct keys":
                fs = list(arg)
                if any(f not in F for f in fs):
                    L.pop(); self.report["unstated"].append(f"{lab}: a field the model does not carry"); continue
                L.append(f"-- In every state, two {record}s the store holds carrying one {' and one '.join(fs)} carry two {key}s.")
                a = (f"always all a, b: {RS} | (a != b and " + " and ".join(f"a.{F[f]} = b.{F[f]}" for f in fs)
                     + f") implies a.{kf} != b.{kf}")
            elif kind == "share":
                if arg != key:
                    L.pop(); self.report["unstated"].append(f"{lab}: {arg} is no key"); continue
                L.append(f"-- In every state, no two {record}s the store holds carry one {key}.")
                a = f"always all a, b: {RS} | a != b implies a.{kf} != b.{kf}"
            elif kind == "stand one of":
                L.append(f"-- In every state, every {record} the store holds stands in one {mfield}.")
                a = f"always all r: {RS} | one r.{mf}"
            elif kind == "carry every":
                fs = [re.sub(r"^an? ", "", f) for f in self.words_list(arg)]
                xs = [mf if f == mfield else kf if f == key else F.get(f) for f in fs]
                if None in xs:
                    L.pop(); self.report["unstated"].append(f"{lab}: a field the model does not carry"); continue
                L.append(f"-- In every state, every {record} the store holds carries each of these fields.")
                a = f"always all r: {RS} | " + " and ".join(f"some r.{x}" for x in xs)
            elif kind == "member carries":
                m, f = arg
                if f not in F:
                    L.pop(); self.report["unstated"].append(f"{lab}: {f} is no field the model carries"); continue
                L.append(f"-- In every state, every {m} {record} the store holds carries its {f}.")
                a = f"always all r: {RS} | r.{mf} = {sig(m)} implies some r.{F[f]}"
            elif kind == "member carries no":
                m, tn = arg
                fs = [F.get(x) for x in term_of(tn)]
                if None in fs:
                    L.pop(); self.report["unstated"].append(f"{lab}: Term {tn} is no list of fields the model carries"); continue
                L.append(f"-- In every state, no {m} {record} the store holds carries a {tn} (Term {tn}).")
                a = f"always all r: {RS} | r.{mf} = {sig(m)} implies " + " and ".join(f"no r.{x}" for x in fs)
            elif kind == "stamped now":
                an, f = arg
                if an != rec_act or f not in F:
                    L.pop(); self.report["unstated"].append(f"{lab}: [{an}] records no {record}, or {f} no field"); continue
                L.append(f"-- A {record} that enters the store carries the clock's reading in that step as its {f}.")
                a = f"always all r: {RS}' - {RS} | r.{F[f]}' = Clock.now"
            elif kind == "stamped now per":
                L.append(f"-- A held {record} a step takes from {guard_m} into a terminal {mfield} carries the clock's "
                         f"reading in that step as that {mfield}'s stamp.")
                a = f"always all r: {RS} & {RS}' | r.{mf} = {sig(guard_m)} implies (" + " and ".join(
                    f"(r.{mf}' = {sig(m)} implies r.{F[s]}' = Clock.now)" for m, s in ends.values()) + ")"
            elif kind == "terminal kept":
                ms = [sig(x) for x in term_of(arg[0]) if x in members]
                if not ms:
                    L.pop(); self.report["unstated"].append(f"{lab}: Term {arg[0]} is no list of members"); continue
                L.append(f"-- A held {record} in a {arg[0]} {mfield} stands in the same {mfield} in the next state.")
                a = f"always all r: {RS} & {RS}' | r.{mf} in {' + '.join(ms)} implies r.{mf}' = r.{mf}"
            elif kind == "one per call":
                if arg != rec_act:
                    L.pop(); self.report["unstated"].append(f"{lab}: [{arg}] records no {record}"); continue
                L.append(f"-- A step records one {record} at most.")
                a = f"always lone {RS}' - {RS}"
            elif kind == "enters in":
                an, m = arg
                if an != rec_act:
                    L.pop(); continue      # a rule of one call of a terminal action, the one-call printer's: no step is named
                L.append(f"-- A {record} that enters the store stands in {m}.")
                a = f"always all r: {RS}' - {RS} | r.{mf}' = {sig(m)}"
            elif kind == "recorded fixed":
                fs = [re.sub(r"^an? ", "", f) for f in self.words_list(arg)]
                xs = [kf if f == key else F.get(f) for f in fs]
                if None in xs:
                    L.pop(); self.report["unstated"].append(f"{lab}: a field the model does not carry"); continue
                L.append(f"-- A {record} the store holds in two states one after the other keeps each of these.")
                a = f"always all r: {RS} & {RS}' | " + " and ".join(f"r.{x}' = r.{x}" for x in xs)
            elif kind == "landed fixed":
                fs = [F.get(x) for x in term_of(arg)]
                if None in fs:
                    L.pop(); self.report["unstated"].append(f"{lab}: Term {arg} is no list of fields the model carries"); continue
                L.append(f"-- A {record} the store holds in two states one after the other keeps each {arg} it carried (Term {arg}).")
                a = f"always all r: {RS} & {RS}' | " + " and ".join(f"(some r.{x} implies r.{x}' = r.{x})" for x in fs)
            elif kind == "no move to":
                m, tn = arg
                ms = [sig(x) for x in term_of(tn) if x in members]
                L.append(f"-- No held {record} goes from a {tn} {mfield} to {m}.")
                a = f"always all r: {RS} & {RS}' | r.{mf} in {' + '.join(ms)} implies r.{mf}' != {sig(m)}"
            elif kind == "no move between":
                ms = [sig(x) for x in term_of(arg) if x in members]
                L.append(f"-- No held {record} goes from one {arg} {mfield} to another.")
                a = f"always all r: {RS} & {RS}' | (r.{mf} in {' + '.join(ms)} and r.{mf}' in {' + '.join(ms)}) implies r.{mf}' = r.{mf}"
            elif kind == "one of set":
                m, tn = arg
                fs = [F.get(x) for x in term_of(tn)]
                if None in fs or len(fs) < 2:
                    L.pop(); self.report["unstated"].append(f"{lab}: Term {tn} is no list of fields the model carries"); continue
                L.append(f"-- In every state, every {record} the store holds in another {mfield} than {m} carries exactly one {tn}.")
                one = " or ".join("(" + " and ".join(("some" if y == x else "no") + f" r.{y}" for y in fs) + ")" for x in fs)
                a = f"always all r: {RS} | r.{mf} != {sig(m)} implies ({one})"
            elif kind == "carrying stands":
                f, m = arg
                if f not in F:
                    L.pop(); self.report["unstated"].append(f"{lab}: {f} is no field the model carries"); continue
                L.append(f"-- In every state, every {record} the store holds carrying a {f} stands in {m}.")
                a = f"always all r: {RS} | some r.{F[f]} implies r.{mf} = {sig(m)}"
            elif kind == "precede":
                x, y = arg
                if x not in instants or y not in instants:
                    L.pop(); self.report["unstated"].append(f"{lab}: {x} or {y} is no instant the model carries"); continue
                L.append(f"-- In every state, a {record} the store holds carrying a {x} carries one at or after its {y}.")
                a = f"always all r: {RS} | (some r.{F[x]} and some r.{F[y]}) implies r.{F[x]} >= r.{F[y]}"
            elif kind == "remain":
                L.append(f"-- No {record} the store holds leaves it.")
                a = f"always {RS} in {RS}'"
            elif kind == "set kept":
                if not re.fullmatch(rf"the {re.escape(record)}s the database holds\.?", self.terms.get(arg, "")):
                    L.pop(); self.report["unstated"].append(f"{lab}: Term {arg} is not the {record}s the store holds"); continue
                L.append(f"-- No {record} the store holds leaves it (Term {arg}: the {record}s the database holds).")
                a = f"always {RS} in {RS}'"
            elif kind == "not in bulk":
                m = next((ends[x][0] for x in ends if x.lower() == arg), None)
                if not m:
                    L.pop(); self.report["unstated"].append(f"{lab}: no terminal action {arg}"); continue
                L.append(f"-- A step takes one held {record} at most into {m}.")
                a = f"always lone r: {RS} & {RS}' | r.{mf} != {sig(m)} and r.{mf}' = {sig(m)}"
            elif kind == "kept for life":
                if arg not in F:
                    L.pop(); self.report["unstated"].append(f"{lab}: {arg} is no field the model carries"); continue
                L.append(f"-- In every state every {record} the store holds carries its {arg}, and keeps it across a step.")
                a = f"always (all r: {RS} | some r.{F[arg]}) and (all r: {RS} & {RS}' | r.{F[arg]}' = r.{F[arg]})"
            if a is None:
                L.pop(); self.report["unstated"].append(f"{lab}: no form"); continue
            L.append(f"assert {sig(lab)} {{ {a} }}")
            checks.append(sig(lab))
            self.report["stated"].append(f"{lab}: {t}")
            L.append("")
        bound = f"for {scope} but 5 Int, {steps} steps"
        for c in checks:
            L.append(f"check {c} {bound}")
        L.append(f"run SomeEnded {{ eventually some r: {RS} | r.{mf} in {' + '.join(sig(m) for m, _ in ends.values())} }} {bound}")
        self.report["checks"] = checks
        if plant and not planted:
            raise SystemExit(f"--plant {plant}: no step of this page takes it")
        return "\n".join(L) + "\n"

    def terminal_plants(self) -> list[tuple[str, str, list[str]]]:
        """The plants a page whose records end by a terminal transition takes (TERMINAL_PLANTS_OF), each with the label
        of the first rule it breaks and the checks of the rules it breaks that the page's model states."""
        out = []
        for p, labs in TERMINAL_PLANTS_OF.get(self.page.stem, {}).items():
            saved = json.dumps(self.report)
            try:
                self.build(p, 8, 4)
                stated = [x.split(":")[0] for x in self.report["stated"]]
            except SystemExit:
                continue
            finally:
                self.report = json.loads(saved)
            hit = [lab for lab in labs if lab in stated]
            if hit:
                out.append((p, hit[0], [sig(x) for x in hit]))
        return out

    # ---- a record ended by a recall or handed on (added by `proof: generated checks for Assignment`) ---------------
    def read_handoff(self):
        """A page one of whose actions writes the record it addresses as the old and records the new (the resolver's
        roles old and new: Assignment's [Reassign], Operation 18, 19, 30b, 38), and whose Term terminal <field> lists
        the members no action moves a record out of (`Term terminal status: recalled or transferred`): (the handing
        action, the member field, every member, the terminal members), else None. No earlier page names the roles old
        and new, so they print as before."""
        try:
            record, key, _ = self.record_and_key()
        except SystemExit:
            return None
        act, mfield = None, None
        for name, a in self.group.items():
            for e in a.get("effect", []):
                lab = e["label"] if isinstance(e, dict) else e
                for x in self.shapes.get(lab, {}).get("shapes", []):
                    d = x.get("detail") or {}
                    if x["shape"] == "lookup" and d.get("role") == "new" and d.get("new"):
                        act = name
                    if x["shape"] == "member" and d.get("sets"):
                        mfield = d["sets"]
        if not act or not mfield:
            return None
        # `Term status: active | recalled | transferred, in force, withdrawn ...`: the members, before the gloss
        members = [m.strip().split(",")[0].strip() for m in re.split(r" — ", self.listed(mfield))[0].split("|")]
        terminals = self.term_members(f"terminal {mfield}")
        if not all(re.fullmatch(r"[a-z]+", m) for m in members) or not terminals or not set(terminals) < set(members):
            return None
        return act, mfield, members, terminals

    def term_members(self, term: str) -> list[str]:
        """A Term listing members, `a | b` or `a or b`, before its gloss."""
        t = re.split(r" — ", self.listed(term))[0]
        return [x.strip() for x in re.split(r"\s*\|\s*|\s+or\s+", t) if x.strip()]

    def handoff_forms(self, record: str, key: str, mfield: str, members: list[str]) -> list:
        """The forms over time of a record ended by a recall or handed on, each for its wording on Assignment's page
        (build_handoff's docstring)."""
        R, K, F = re.escape(record), re.escape(key), re.escape(mfield)
        M = "|".join(re.escape(x) for x in members)
        return [
            ("stand one of", rf"EVERY {R} MUST stand in EXACTLY ONE OF (.+)\.$"),                             # State 1
            ("member carries", rf"An? ({M}) {R} MUST carry (?!an? )(.+?)\.$"),                                # State 3, 4
            ("stamped now", rf"\[([^\]]+)\] MUST stamp (.+?) from the injected now\.$"),                       # State 5 to 7, 30b
            ("stamped now if", rf"IF \[([^\]]+)\] stands an? {R} in ({M}) THEN \[\1\] MUST stamp the {R}'s (.+?) from "
                               r"the injected now\.$"),                                                         # Operation 50
            ("instants fixed", rf"The atom MUST NOT re-derive an instant an? {R} carries from a later reading\.$"),  # State 13
            ("instants fixed", rf"An instant an? {R} carries MUST NOT change\.$"),                           # Invariant 8.3
            ("carrying stands", rf"An? {R} carrying (.+?) MUST stand in ({M})\.$"),                          # State 14, 15
            ("one per call", rf"\[([^\]]+)\] MUST record EXACTLY ONE {R} per successful call\.$"),           # Operation 1
            ("enters in", rf"\[([^\]]+)\] MUST stand the {R} in ({M})\.$"),                                  # Operation 2
            ("member share", rf"Two ({M}) {R}s MUST NOT share an? (.+?)\.$"),                               # Invariant 1.1
            ("lands in", rf"The (\w+) {R} MUST stand in ({M}) once \[([^\]]+)\] lands\.$"),                 # Invariant 7.2
            ("precede", r"IF ([\w ]+) DOES NOT EQUAL blank THEN \1 MUST NOT PRECEDE ([\w ]+?)(?: \([^)]*\))?\.$"),  # 8.1, 8.2
            ("holders kept", rf"The {R}s carrying one (.+?) MUST record EVERY actor who held the task\.$"),    # Invariant 9.1
            ("holdings kept", rf"The {R}s carrying one (.+?) MUST record when each holding began\.$"),         # Invariant 9.2
            ("recorded fixed", rf"An? recorded {R}'s (.+?) MUST NOT change\.$"),                              # Invariant 2.1
            ("no move to", rf"An? {F} MUST NOT move to ({M}) from an? (\w+) {F}\.$"),                          # Invariant 3.2
            ("member kept", rf"An? ({M}) {R}'s {F} MUST NOT change\.$"),                                    # Invariant 4.1, 4.2
            ("remain", rf"The atom MUST NOT delete an? {R} record\.$"),                                       # Invariant 10.1
            ("reuse", rf"The deployment MUST supply at the seam, for each \[[^\]]+\] call(?: and each \[[^\]]+\] call)*, "
                      rf"an? {K} no {R} has carried\b.*\.$"),                                                  # Capability requirement 5
        ]

    def build_handoff(self, plant: str | None, steps: int, scope: int, hand) -> str:
        """The time model of a record that starts in one member and ends by a recall or by being handed on to a new
        record (Assignment: an assignment active, then recalled by [Recall] or [Recall For Task], or transferred by
        [Reassign], which records the new holder's assignment in the same step): the record by its Identity rule, its
        key from the seam, the member field a set of members (State 1 is a rule the model states, not a shape it is
        given), each field a rule stamps from the injected now an Int read off one clock that never goes back (Term
        now: its monotonicity is the deployment's, Execution Contract Logic confinement 7 and 18), every other field a
        value; and the call each step made (its action, the records it addressed, the task and the assignee a holding
        it began is for, and its now), which the rules over the calls made read. One step per action that writes:
            the recording step (an effect `record` naming no role, [Assign]): under its refusal `IF a(n) <member>
              <record> EXISTS for the <input> THEN ... answer` (Operation 6: it writes only where none does), one
              record under a key the seam allocates and has allocated to no call before (Identity 2, Capability
              requirement 5), carrying each input of the call as the field it names, standing in the member its rule
              names (`stand the <record> in <member>`), the field its rule stamps from the injected now, and none of
              the others it stamps;
            the addressed steps (an effect `stand the <record> in <member>` of an action whose call carries the key,
              [Recall]): the record the key addresses, under its refusals `IF the <record>'s <field> EQUALS <member>
              THEN ... answer` (it writes only where the record stands in none of those), stands in the member and
              stamps the field its rule stamps from the injected now, every other field kept;
            the steps by an input ([Recall For Task]: `IF a(n) <member> <record> EXISTS for the <input> THEN ... MUST
              stand the <record> in <member>`): every held record in that member carrying the input stands in the
              member its rule names, the field stamped; where none does the call writes nothing (Operation 52);
            the handing step ([Reassign]): the record the key addresses, under the same refusals, the old, stands in
              the member its rule names and stamps its field, every other field kept, and the new is recorded under a
              key the seam allocates, carrying the old's <field> the rule names (Operation 19), the input the rule
              sets (Operation 38), the member and the stamp its rules name (Operation 30b), and none of the others.
        A blank input the page refuses (Operation 4, 5, 17) is no value of the model; a call whose key addresses no
        record, or that a refusal answers, writes nothing. The reads write nothing and are no step.
        The forms over time (handoff_forms, beside build's seam, identify, carry every and share):
            seam (`The host MUST allocate a <key> at the atom's seam`), and `EVERY <record> MUST carry the <key> the host
              allocated for the call recording the <record>` (Invariant 5.1): the key of a record that enters is one the
              seam allocates in that step;
            reuse (`The deployment MUST supply at the seam, for each [A] call ..., a <key> no <record> has carried`): a
              key that enters the store was never carried by a record in it;
            identify, share, carry every: as build's;
            stand one of (State 1): in every state each held record stands in one member;
            member carries (`A <member> <record> MUST carry <field>`): in every state;
            stamped now (`[A] MUST stamp <field> from the injected now`), and if (`IF [A] stands a <record> in <member>
              THEN [A] MUST stamp the <record>'s <field> ...`): a record an [A] step records, or one it addresses (the
              old, for the handing step, where the rule names no new), carries the clock's reading in that step;
            instants fixed (`An instant a <record> carries MUST NOT change`, `MUST NOT re-derive an instant ... from a
              later reading`): a held record keeps each instant it carried across a step;
            carrying stands (`A <record> carrying <field> MUST stand in <member>`): in every state;
            one per call (`[A] MUST record EXACTLY ONE <record> per successful call`): an [A] step records exactly
              one; enters in (`[A] MUST stand the <record> in <member>`, A the recording action): a record it records
              stands in that member;
            member share (`Two <member> <records> MUST NOT share a <field>`): in every state;
            lands in (`The <x> <record> MUST stand in <member> once [A] lands`): a record an [A] step addresses stands
              in that member after it;
            precede: in every state a held record carrying both carries an a at or after its b;
            holders kept (`The <records> carrying one <field> MUST record EVERY actor who held the task`), holdings
              kept (`... MUST record when each holding began`): every task and assignee a step began a holding for,
              with its instant, is carried by a held record ever after;
            recorded fixed, member kept (`A <member> <record>'s <field> MUST NOT change`), no move to (`A <field> MUST
              NOT move to <member> from a <term> <field>`, Term <term> <field> its members), remain: across a step.
        Its plants (HANDOFF_PLANTS_OF) are the page's own table, each named for a twin of the page whose fault it is."""
        hand_act, mfield, members, terminals = hand
        record, key, id_rule = self.record_and_key()
        R, K, kf, mf = sig(record), sig(key), ident(key), ident(mfield)
        RS = f"{R}s"
        self.report["record"] = (f"{record}, keyed by {key} ({id_rule}); stands in {' or '.join(members)}, ended in "
                                 f"{' or '.join(terminals)} (Term terminal {mfield}), handed on by [{hand_act}]")
        table = HANDOFF_PLANTS_OF.get(self.page.stem, {})
        if plant and plant not in table:
            raise SystemExit(f"--plant {plant}: one of {', '.join(table)}")
        over_time = self.over_time(record, key, self.handoff_forms(record, key, mfield, members))
        hits = [lab for lab in (table.get(plant) or ()) if any(lab == x[1] for x in over_time)]
        if plant and not hits:
            raise SystemExit(f"--plant {plant}: the page has none of the rules it breaks ({', '.join(table[plant])})")
        planted = False

        def eff(name: str) -> list[tuple[str, list, dict | None]]:
            out = []
            for lab in self.group.get(name, {}).get("effect", []):
                lab = lab["label"] if isinstance(lab, dict) else lab
                out.append((lab, self.shapes.get(lab, {}).get("shapes", []), self.shapes.get(lab, {}).get("cond")))
            return out

        def verb_of(sh) -> str | None:
            return next(((x.get("detail") or {}).get("verb") for x in sh if x["shape"] == "effect"), None)

        def role_of(sh) -> str | None:
            return next(((x.get("detail") or {}).get("role") for x in sh if (x.get("detail") or {}).get("role")), None)

        def member_of(sh) -> str | None:
            return next(((x.get("detail") or {})["member"] for x in sh if x["shape"] == "member"
                         and (x.get("detail") or {}).get("sets") == mfield), None)

        def stamped(sh) -> str | None:
            if verb_of(sh) != "stamp" or not any((x.get("detail") or {}).get("constant") == "injected now" for x in sh):
                return None
            f = next((x for x in sh if x["shape"] == "field"), None)
            return ((f or {}).get("detail") or {}).get("field")

        def sig_inputs(name: str) -> list[str]:
            s_ = self.group[name]["signature"]
            return [x.strip() for x in s_[s_.index("(") + 1:s_.index(")")].split(",") if x.strip()]

        def glabs(a: str) -> list[str]:
            return [g["label"] if isinstance(g, dict) else g for g in self.group[a].get("guard", [])]

        # the input -> field the resolver names, page-wide
        in_field: dict[str, str] = {}

        def walk(x):
            if isinstance(x, dict):
                d = x.get("detail")
                if isinstance(d, dict) and d.get("input") and d.get("field"):
                    in_field.setdefault(d["input"], d["field"])
                for v in x.values():
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
        walk([r.get("shapes") for r in self.shapes.values()] + [r.get("cond") for r in self.shapes.values()])

        # which action does what, from its effects
        rec_act = next((a for a in self.group if a != hand_act and any(
            verb_of(sh) == "record" and not role_of(sh) for _, sh, _ in eff(a))), None)
        if not rec_act:
            raise SystemExit("no action records a record: nothing to print")
        rec_member = next((m for _, sh, _ in eff(rec_act) if (m := member_of(sh))), None)
        stamp_of: dict[str, str] = {}      # action -> the field it stamps on the record it addresses (or records)
        new_stamp = None                   # the field the handing step stamps on the new record
        for a in self.group:
            for lab, sh, c in eff(a):
                if (f := stamped(sh)):
                    if role_of(sh) == "new":
                        new_stamp = f
                    else:
                        stamp_of.setdefault(a, f)
        ends: dict[str, str] = {}          # action -> the member it stands the record it addresses in
        by_input: dict[str, tuple[str, str]] = {}   # action -> (the member its condition reads, the input's field)
        for a in self.group:
            if a in (rec_act,):
                continue
            for lab, sh, c in eff(a):
                m = member_of(sh)
                if not m or verb_of(sh) != "stand" or role_of(sh) == "new":
                    continue
                ends.setdefault(a, m)
                ex = (c or {}).get("exists") or []
                if len(ex) == 2 and ex[0].get("shape") == "lookup" and ex[1].get("shape") == "input":
                    by_input[a] = (((ex[0].get("detail") or {}).get("filter") or {}).get("state"),
                                   (ex[1].get("detail") or {}).get("field"))
        if hand_act not in ends:
            raise SystemExit(f"[{hand_act}]: no member it stands the old {record} in")
        carried_old = None                 # the old record's field the new carries (Operation 19)
        set_new = None                     # (the new record's field, the input it is set to) (Operation 38)
        new_member = None
        for lab, sh, c in eff(hand_act):
            for x in sh:
                d = x.get("detail") or {}
                if x["shape"] == "field" and d.get("role") == "old" and d.get("which") == "addressed" \
                        and verb_of(sh) == "record":
                    carried_old = d["field"]
                if x["shape"] == "member" and d.get("sets") == mfield and role_of(sh) == "new" and verb_of(sh) == "record":
                    new_member = d["member"]
            if verb_of(sh) == "set":
                fx = next((x for x in sh if x["shape"] == "field" and (x.get("detail") or {}).get("role") == "new"), None)
                ix = next((x for x in sh if x["shape"] == "input"), None)
                if fx and ix:
                    set_new = (fx["detail"]["field"], ix["detail"]["input"])
        # the guards each step takes: a recording step's `IF a(n) <member> <record> EXISTS for the <input>` refusal, an
        # addressed step's `IF the <record>'s <field> EQUALS <member>` refusals
        rec_guard = None
        for g in glabs(rec_act):
            c = self.shapes.get(g, {}).get("cond") or {}
            ex = c.get("exists") or []
            if len(ex) == 2 and ex[0].get("shape") == "lookup" and ex[1].get("shape") == "input" \
                    and ((ex[0].get("detail") or {}).get("quant") is None):
                rec_guard = (g, ((ex[0].get("detail") or {}).get("filter") or {}).get("state"),
                             (ex[1].get("detail") or {}).get("field"))
        refused: dict[str, list[str]] = {}
        for a in ends:
            for g in glabs(a):
                c = self.shapes.get(g, {}).get("cond") or {}
                if c.get("cmp") == "Equals" and (c.get("left", {}).get("detail") or {}).get("field") == mfield \
                        and c.get("right", {}).get("shape") == "member":
                    refused.setdefault(a, []).append(c["right"]["detail"]["member"])
        rec_inputs = sig_inputs(rec_act)
        values = list(dict.fromkeys(in_field[i] for i in rec_inputs if in_field.get(i) and in_field[i] != key))
        instants = list(dict.fromkeys([stamp_of[a] for a in [rec_act] + list(ends) if a in stamp_of]
                                      + ([new_stamp] if new_stamp else [])))
        fields = values + [f for f in instants if f not in values]
        Fd = {f: ident(f) for f in fields}
        allf = [kf, mf] + [Fd[f] for f in fields]
        acts = [rec_act] + [a for a in ends]
        AS = {a: f"{sig(a)}Step" for a in acts}
        # an action that writes and is no step (Release, Reassign For Task, the designs' moves of 2026-12-25): the rules
        # naming it that stop in resolve.py, which say what it writes; its rules over time stay owed, with that reason
        unstepped: dict[str, list[str]] = {}
        for a in self.group:
            if a in acts:
                continue
            stops = [lab for lab, t in self.rules.items() if f"[{a}]" in t
                     and self.shapes.get(lab, {}).get("verdict") == "stop"]
            if stops or any(verb_of(sh) in ("record", "stand", "stamp", "set") for _, sh, _ in eff(a)):
                unstepped[a] = stops
                why = "; ".join(dict.fromkeys(self.shapes[x].get("why", "") for x in stops))
                self.report["steps left"].append(
                    f"{a}: no step, " + (f"since {', '.join(stops)} stop in resolve.py ({why})" if stops
                                         else "no form of the step reads its effects"))

        def no_step_why(act_n: str) -> str:
            stops = unstepped.get(act_n)
            return f" ({', '.join(stops)} stop in resolve.py)" if stops else ""

        L = [f"-- {self.page.stem.replace('-', '_')}_time.als: generated by tools/grace/alloy_time.py from {self.page}; do not edit.",
             f"-- The {record} records over time, the seam's allocation of the {key}, the call each step made, one step per",
             "-- action that writes, and the page's rules over time as temporal assertions. Read the printer's docstring",
             "-- (build_handoff) for each form."]
        if plant:
            L.append(f"-- PLANTED FAULT: {plant} (against {', '.join(hits)}); not the page.")
        L += [f"module {self.page.stem.replace('-', '_')}_time", "", f"sig {K} {{}}"]
        for f in values:
            L.append(f"sig {sig(f)} {{}}")
        L.append(f"abstract sig {sig(mfield)} {{}}")
        L.append(f"one sig {', '.join(sig(m) for m in members)} extends {sig(mfield)} {{}}")
        L.append("abstract sig Act {}")
        L.append(f"one sig {', '.join(AS[a] for a in acts)} extends Act {{}}")
        L.append("one sig Clock { var now: Int }   -- the injected now: one clock, never going back (Term now)")
        tf = next((f for f in values if f == carried_old), values[0] if values else None)
        af = set_new[0] if set_new else (values[1] if len(values) > 1 else None)
        step_fields = ["var did: lone Act", f"var target: set {R}"]
        if tf:
            step_fields.append(f"var {Fd[tf]}_in: lone {sig(tf)}")
        if af:
            step_fields.append(f"var {Fd[af]}_in: lone {sig(af)}")
        step_fields.append("var at: lone Int")
        L.append("one sig Step { " + ", ".join(step_fields) + " }   -- the call the last step made: its action, the "
                 f"{record}s it addressed, the {tf} and {af} a holding it began is for, its now")
        L += ["", f"-- the {record}s the store may hold (slots); which are held is {RS} below", f"sig {R} {{",
              f"  var {kf}: lone {K},", f"  var {mf}: set {sig(mfield)},"]
        L += [f"  var {Fd[f]}: lone {'Int' if f in instants else sig(f)}," for f in fields]
        L[-1] = L[-1].rstrip(",")
        L.append("}")
        L.append(f"var sig {RS} in {R} {{}}                 -- the {record}s the store holds")
        L.append(f"var sig Allocated in {K} {{}}          -- the {key}s the seam has allocated (Identity 2; Logic confinement 16)")
        no_step = ("no Step.did and no Step.target and " + "".join(f"no Step.{Fd[x]}_in and " for x in (tf, af) if x)
                   + "no Step.at")
        L += ["", f"fact init {{ no {RS} and no Allocated and Clock.now >= 0 and {no_step} }}",
              "fact clock { always Clock.now' >= Clock.now }", ""]
        L.append(f"pred keep[t: {R}] {{ " + " and ".join(f"t.{x}' = t.{x}" for x in allf) + " }")
        L.append(f"pred stutter {{ {RS}' = {RS} and Allocated' = Allocated and (all t: {R} | keep[t]) and "
                 + no_step.replace("Step.", "Step.").replace(" and ", "' and ").replace("no Step.at", "no Step.at'")
                 + " }")
        L.append("")

        def did(a: str, target: str, t_in: str | None = None, a_in: str | None = None) -> list[str]:
            out = [f"Step.did' = {AS[a]}", f"Step.target' = {target}"]
            if tf:
                out.append(f"Step.{Fd[tf]}_in' = {t_in}" if t_in else f"no Step.{Fd[tf]}_in'")
            if af:
                out.append(f"Step.{Fd[af]}_in' = {a_in}" if a_in else f"no Step.{Fd[af]}_in'")
            out.append("Step.at' = Clock.now")
            return out

        trans = ["stutter"]
        # the recording step
        fn = ident(rec_act)
        pdecl, body, by_field = [], [], {}
        for i in rec_inputs:
            f = in_field.get(i)
            if not f or f == key:
                self.report["unstated"].append(f"[{rec_act}]'s input {i}: no field it names")
                continue
            v = f"in_{ident(i)}"
            pdecl.append(f"{v}: {sig(f)}")
            by_field[f] = v
            body.append(f"r.{Fd[f]}' = {v}")
        if rec_guard:
            g, gm, gf = rec_guard
            if gf in by_field:
                body.insert(0, f"(no q: {RS} | q.{mf} = {sig(gm)} and q.{Fd[gf]} = {by_field[gf]})")
        if plant == "id-minted":
            body.append(f"one r.{kf}'"); planted = True
            alloc = "Allocated' = Allocated"
        else:
            body.append(f"r.{kf}' = k")
            alloc = "Allocated' = Allocated + k"
        body.append(f"r.{mf}' = {sig(rec_member)}")
        rs = stamp_of.get(rec_act)
        for f in instants:
            body.append(f"r.{Fd[f]}' = Clock.now" if f == rs else f"no r.{Fd[f]}'")
        body += [f"{RS}' = {RS} + r", alloc, f"(all t: {R} - r | keep[t])"]
        body += did(rec_act, "r", by_field.get(tf), by_field.get(af))
        L.append(f"pred {fn}[{', '.join(pdecl)}] {{\n  some r: {R} - {RS}, k: {K} - Allocated |\n      "
                 + " and\n      ".join(body) + "\n}")
        trans.append(f"(some {', '.join(pdecl)} | {fn}[{', '.join(p.split(':')[0] for p in pdecl)}])")
        self.report["steps"].append(f"{rec_act}: records one {record} under {an(key)} the seam allocates, in {rec_member}"
                                    + (f", where no {rec_guard[1]} {record} carries its {rec_guard[2]} ({rec_guard[0]})"
                                       if rec_guard else ""))
        left = [g for g in glabs(rec_act) if not rec_guard or g != rec_guard[0]]
        if left:
            self.report["guards left out"].append(f"{rec_act}: {', '.join(left)} (a blank or malformed input is no "
                                                  "value of the model)")
        # the addressed steps, the steps by an input, and the handing step
        for a in ends:
            m = ends[a]
            fn = ident(a)
            s = stamp_of.get(a)
            ok = " and ".join(f"p.{mf} != {sig(x)}" for x in refused.get(a, [])) or "some p"
            st = f"p.{mf}' = {sig(m)}"
            if plant == "state-added" and a == "Recall":
                st = f"p.{mf}' = p.{mf} + {sig(m)}"; planted = True
            if plant == "old-left-active" and a == hand_act:
                st = f"p.{mf}' = p.{mf}"; planted = True
            sv = f"p.{Fd[s]}' = Clock.now" if s else None
            kept = [x for x in allf if x not in (mf, Fd.get(s))]
            if plant == "recall-backdated" and a == "Recall" and s:
                sv = f"some p.{Fd[s]}'"; planted = True
            if plant == "recall-misfiled" and a == "Recall" and s and hand_act in stamp_of:
                other = Fd[stamp_of[hand_act]]
                kept = [x for x in allf if x not in (mf, other)]
                sv = f"p.{other}' = Clock.now"; planted = True
            if plant == "transfer-backdated" and a == hand_act and s:
                sv = f"some p.{Fd[s]}'"; planted = True
            if plant == "transfer-unstamped" and a == hand_act and s:
                sv = f"p.{Fd[s]}' = p.{Fd[s]}"; planted = True
            old = [st] + ([sv] if sv else []) + [f"p.{x}' = p.{x}" for x in kept]
            if a in by_input:
                bm, bf = by_input[a]
                iv = f"in_{ident(bf)}"
                sel = f"p.{mf} = {sig(bm)} and p.{Fd[bf]} = {iv}"
                L.append(f"pred {fn}[{iv}: {sig(bf)}] {{\n  (some p: {RS} | {sel}) and {RS}' = {RS} and Allocated' = "
                         f"Allocated and\n  (all p: {R} | (p in {RS} and {sel}) implies (" + " and ".join(old) + ") else keep[p]) and\n      "
                         + " and ".join(did(a, f"{{p: {RS} | {sel}}}")) + "\n}")
                trans.append(f"(some {iv}: {sig(bf)} | {fn}[{iv}])")
                self.report["steps"].append(f"{a}: every {bm} {record} carrying the {bf} the call carries stands in {m}"
                                            + (f" with its {s}" if s else "") + "; where none does, it writes nothing")
                continue
            g = f"p.{kf} = k and {ok}"
            if a != hand_act:
                L.append(f"pred {fn}[k: {K}] {{\n  some p: {RS} | {g} and\n      " + " and\n      ".join(
                    old + [f"{RS}' = {RS}", "Allocated' = Allocated", f"(all t: {R} - p | keep[t])"] + did(a, "p")) + "\n}")
                trans.append(f"(some k: {K} | {fn}[k])")
                self.report["steps"].append(f"{a}: the {record} the {key} addresses, in none of "
                                            f"{', '.join(refused.get(a, [])) or 'no member'}, stands in {m}"
                                            + (f" with its {s}" if s else ""))
                continue
            # the handing step: the old as above, and the new
            if not set_new:
                raise SystemExit(f"[{a}]: no rule sets the new {record}'s field to an input")
            nf, ni = set_new
            av = f"in_{ident(ni)}"
            new = [f"r.{kf}' = n" if plant not in ("id-reused",) else f"r.{kf}' = p.{kf}",
                   f"r.{mf}' = {sig(new_member or rec_member)}"]
            if plant == "id-reused":
                planted = True
            if carried_old:
                new.append(f"r.{Fd[carried_old]}' = p.{Fd[carried_old]}" if plant != "task-not-carried"
                           else f"no r.{Fd[carried_old]}'")
                planted = planted or plant == "task-not-carried"
            new.append(f"r.{Fd[nf]}' = {av}" if plant != "assignee-copied" else f"r.{Fd[nf]}' = p.{Fd[nf]}")
            planted = planted or plant == "assignee-copied"
            for f in instants:
                if f == new_stamp:
                    new.append(f"r.{Fd[f]}' = Clock.now" if plant != "instant-copied" else f"r.{Fd[f]}' = p.{Fd[f]}")
                    planted = planted or plant == "instant-copied"
                else:
                    new.append(f"no r.{Fd[f]}'")
            alloc = "Allocated' = Allocated" if plant == "id-reused" else "Allocated' = Allocated + n"
            if plant == "buggy":
                # [Reassign] in two steps: the new active record first, the old stood transferred by a later step
                planted = True
                L.append(f"pred {fn}_add[k: {K}, {av}: {sig(nf)}] {{\n  some p: {RS}, r: {R} - {RS}, n: {K} - Allocated | {g} and\n      "
                         + " and\n      ".join(new + [f"{RS}' = {RS} + r", alloc, f"(all t: {R} - r | keep[t])"]
                                               + did(a, "p", f"p.{Fd[carried_old]}" if carried_old else None, av)) + "\n}")
                L.append(f"pred {fn}_retire[k: {K}] {{\n  some p: {RS} | {g} and\n      " + " and\n      ".join(
                    old + [f"{RS}' = {RS}", "Allocated' = Allocated", f"(all t: {R} - p | keep[t])"] + did(a, "p")) + "\n}")
                trans.append(f"(some k: {K}, {av}: {sig(nf)} | {fn}_add[k, {av}])")
                trans.append(f"(some k: {K} | {fn}_retire[k])")
            else:
                L.append(f"pred {fn}[k: {K}, {av}: {sig(nf)}] {{\n  some p: {RS}, r: {R} - {RS}, n: {K} - Allocated | {g} and\n      "
                         + " and\n      ".join(old + new + [f"{RS}' = {RS} + r", alloc, f"(all t: {R} - p - r | keep[t])"]
                                               + did(a, "p", f"p.{Fd[carried_old]}" if carried_old else None, av)) + "\n}")
                trans.append(f"(some k: {K}, {av}: {sig(nf)} | {fn}[k, {av}])")
            self.report["steps"].append(f"{a}: the {record} the {key} addresses, in none of {', '.join(refused.get(a, []))}, "
                                        f"stands in {m}" + (f" with its {s}" if s else "") + f"; the new {record} is recorded "
                                        f"under {an(key)} the seam allocates, in {new_member}, carrying the old's {carried_old}, "
                                        f"the {ni} as its {nf}" + (f" and its {new_stamp}" if new_stamp else ""))
        lo = []
        for a in ends:
            lo += [g for g in glabs(a) if g not in [x for x in glabs(a) if (self.shapes.get(x, {}).get("cond") or {}).get("cmp") == "Equals"
                                                    and ((self.shapes.get(x, {}).get("cond") or {}).get("left", {}).get("detail") or {}).get("field") == mfield]]
        if lo:
            self.report["guards left out"].append(f"{', '.join(ends)}: {', '.join(dict.fromkeys(lo))} (a key addressing no "
                                                  "record, or a blank or malformed input, is no step)")
        L.append("")
        L.append("fact transitions { always (" + "\n  or ".join(trans) + ") }")
        L.append("")
        checks = []
        for kind, lab, arg, t in over_time:
            L.append(f"-- {lab}: {t}")
            a = None
            if kind in ("seam", "caller"):
                L.append(f"-- {an(record).capitalize()} that enters the store carries {an(key)}, the one the seam allocates in that step.")
                a = f"always all r: {RS}' - {RS} | one r.{kf}' and r.{kf}' in Allocated' - Allocated"
            elif kind == "carry every" and re.fullmatch(rf"the {re.escape(key)} the host allocated for the call recording "
                                                        rf"the {re.escape(record)}", arg or ""):
                L.append(f"-- {an(record).capitalize()} that enters the store carries the {key} the seam allocates for the call in that step.")
                a = f"always all r: {RS}' - {RS} | one r.{kf}' and r.{kf}' in Allocated' - Allocated"
            elif kind == "reuse":
                L.append(f"-- A {key} that enters the store was never carried by {an(record)} in it.")
                a = f"always all i: {K} | (some r: {RS}' - {RS} | r.{kf}' = i) implies not (once i in {RS}.{kf})"
            elif kind == "identify":
                fs = [strip_the(x) for x in arg.split(" with ")]
                if any(f not in Fd for f in fs):
                    L.pop(); self.report["unstated"].append(f"{lab}: {arg} is no field the model carries"); continue
                L.append(f"-- {an(record).capitalize()} that enters the store does not take the {key} of {an(record)} held before that "
                         f"carries its {' and '.join(fs)}.")
                a = (f"always all r: {RS}' - {RS} | no q: {RS} | q.{kf} = r.{kf}' and "
                     + " and ".join(f"q.{Fd[f]} = r.{Fd[f]}'" for f in fs))
            elif kind == "share":
                if arg != key:
                    L.pop(); self.report["unstated"].append(f"{lab}: {arg} is no key"); continue
                L.append(f"-- In every state, no two {record}s the store holds carry one {key}.")
                a = f"always all a, b: {RS} | a != b implies a.{kf} != b.{kf}"
            elif kind == "stand one of":
                L.append(f"-- In every state, every {record} the store holds stands in one {mfield}.")
                a = f"always all r: {RS} | one r.{mf}"
            elif kind == "carry every":
                fs = [re.sub(r"^an? ", "", f) for f in self.words_list(arg)]
                xs = [mf if f == mfield else kf if f == key else Fd.get(f) for f in fs]
                if None in xs:
                    L.pop(); self.report["unstated"].append(f"{lab}: a field the model does not carry"); continue
                L.append(f"-- In every state, every {record} the store holds carries each of these fields.")
                a = f"always all r: {RS} | " + " and ".join(f"some r.{x}" for x in xs)
            elif kind == "member carries":
                m, f = arg
                if f not in Fd:
                    L.pop(); self.report["unstated"].append(f"{lab}: {f} is no field the model carries"); continue
                L.append(f"-- In every state, every {m} {record} the store holds carries its {f}.")
                a = f"always all r: {RS} | {sig(m)} in r.{mf} implies some r.{Fd[f]}"
            elif kind in ("stamped now", "stamped now if"):
                act_n, f = (arg[0], arg[2]) if kind == "stamped now if" else arg
                newf = re.fullmatch(rf"the new {re.escape(record)}'s (.+)", f)
                f = re.sub(rf"^the (?:old )?{re.escape(record)}'s ", "", f)
                if newf:
                    f = newf.group(1)
                if act_n not in AS or f not in Fd:
                    L.pop(); self.report["unstated"].append(f"{lab}: [{act_n}] is no step{no_step_why(act_n)}, or {f} "
                                                            "no field"); continue
                if act_n == rec_act or newf:
                    L.append(f"-- {an(record).capitalize()} an [{act_n}] step records carries the clock's reading in that step as its {f}.")
                    a = f"always (Step.did' = {AS[act_n]} implies (all r: {RS}' - {RS} | r.{Fd[f]}' = Clock.now))"
                else:
                    L.append(f"-- {an(record).capitalize()} an [{act_n}] step addresses carries the clock's reading in that step as its {f}.")
                    a = f"always (Step.did' = {AS[act_n]} implies (all p: Step.target' | p.{Fd[f]}' = Clock.now))"
            elif kind == "instants fixed":
                L.append(f"-- {an(record).capitalize()} the store holds in two states one after the other keeps each instant it carried.")
                a = f"always all r: {RS} & {RS}' | " + " and ".join(f"(some r.{Fd[x]} implies r.{Fd[x]}' = r.{Fd[x]})"
                                                                      for x in instants)
            elif kind == "carrying stands":
                f, m = arg
                if f not in Fd:
                    L.pop(); self.report["unstated"].append(f"{lab}: {f} is no field the model carries"); continue
                L.append(f"-- In every state, every {record} the store holds carrying a {f} stands in {m}.")
                a = f"always all r: {RS} | some r.{Fd[f]} implies r.{mf} = {sig(m)}"
            elif kind == "one per call":
                if arg not in AS:
                    L.pop(); self.report["unstated"].append(f"{lab}: [{arg}] is no step{no_step_why(arg)}"); continue
                L.append(f"-- An [{arg}] step records exactly one {record}.")
                a = f"always (Step.did' = {AS[arg]} implies one {RS}' - {RS})"
            elif kind == "enters in":
                act_n, m = arg
                if act_n != rec_act:
                    L.pop(); self.report["unstated"].append(f"{lab}: a one-call rule of [{act_n}], the one-call printer's"); continue
                L.append(f"-- {an(record).capitalize()} an [{act_n}] step records stands in {m}.")
                a = f"always (Step.did' = {AS[act_n]} implies (all r: {RS}' - {RS} | r.{mf}' = {sig(m)}))"
            elif kind == "member share":
                m, f = arg
                if f not in Fd:
                    L.pop(); self.report["unstated"].append(f"{lab}: {f} is no field the model carries"); continue
                L.append(f"-- In every state, no two {m} {record}s the store holds carry one {f}.")
                a = f"always all a, b: {RS} | (a != b and a.{mf} = {sig(m)} and b.{mf} = {sig(m)}) implies a.{Fd[f]} != b.{Fd[f]}"
            elif kind == "lands in":
                _, m, act_n = arg
                if act_n not in AS:
                    L.pop(); self.report["unstated"].append(f"{lab}: [{act_n}] is no step{no_step_why(act_n)}"); continue
                L.append(f"-- {an(record).capitalize()} an [{act_n}] step addresses stands in {m} after it.")
                a = f"always (Step.did' = {AS[act_n]} implies (all p: Step.target' | p.{mf}' = {sig(m)}))"
            elif kind == "precede":
                x, y = arg
                if x not in instants or y not in instants:
                    L.pop(); self.report["unstated"].append(f"{lab}: {x} or {y} is no instant the model carries"); continue
                L.append(f"-- In every state, {an(record)} the store holds carrying a {x} carries one at or after its {y}.")
                a = f"always all r: {RS} | (some r.{Fd[x]} and some r.{Fd[y]}) implies r.{Fd[x]} >= r.{Fd[y]}"
            elif kind in ("holders kept", "holdings kept"):
                if arg != tf or not af:
                    L.pop(); self.report["unstated"].append(f"{lab}: {arg} is not the field a holding is for"); continue
                beg = " + ".join(AS[x] for x in (rec_act, hand_act))
                T, A_ = Fd[tf], Fd[af]
                if kind == "holders kept":
                    L.append(f"-- Every {tf} and {af} a step began a holding for is carried by a held {record} ever after.")
                    a = (f"always all t: {sig(tf)}, x: {sig(af)} | (once (Step.did in {beg} and Step.{T}_in = t and "
                         f"Step.{A_}_in = x)) implies some r: {RS} | r.{T} = t and r.{A_} = x")
                else:
                    sf = stamp_of.get(rec_act)
                    if sf not in Fd:
                        L.pop(); self.report["unstated"].append(f"{lab}: no instant a holding begins at"); continue
                    L.append(f"-- Every {tf} and {af} a step began a holding for, at the instant it began, is carried by a "
                             f"held {record} ever after.")
                    a = (f"always all t: {sig(tf)}, x: {sig(af)}, c: Int | (once (Step.did in {beg} and Step.{T}_in = t "
                         f"and Step.{A_}_in = x and Step.at = c)) implies some r: {RS} | r.{T} = t and r.{A_} = x and "
                         f"r.{Fd[sf]} = c")
            elif kind == "recorded fixed":
                fs = [re.sub(r"^an? ", "", f) for f in self.words_list(arg)]
                xs = [kf if f == key else Fd.get(f) for f in fs]
                if None in xs:
                    L.pop(); self.report["unstated"].append(f"{lab}: a field the model does not carry"); continue
                L.append(f"-- {an(record).capitalize()} the store holds in two states one after the other keeps each of these.")
                a = f"always all r: {RS} & {RS}' | " + " and ".join(f"r.{x}' = r.{x}" for x in xs)
            elif kind == "no move to":
                m, tn = arg
                ms = [sig(x) for x in self.term_members(f"{tn} {mfield}") if x in members]
                if not ms:
                    L.pop(); self.report["unstated"].append(f"{lab}: Term {tn} {mfield} lists no members"); continue
                L.append(f"-- No held {record} goes from a {tn} {mfield} to {m}.")
                a = f"always all r: {RS} & {RS}' | r.{mf} in {' + '.join(ms)} implies {sig(m)} not in r.{mf}'"
            elif kind == "member kept":
                L.append(f"-- A held {arg} {record} keeps its {mfield} across a step.")
                a = f"always all r: {RS} & {RS}' | r.{mf} = {sig(arg)} implies r.{mf}' = r.{mf}"
            elif kind == "remain":
                L.append(f"-- No {record} the store holds leaves it.")
                a = f"always {RS} in {RS}'"
            if a is None:
                L.pop(); self.report["unstated"].append(f"{lab}: no form"); continue
            L.append(f"assert {sig(lab)} {{ {a} }}")
            checks.append(sig(lab))
            self.report["stated"].append(f"{lab}: {t}")
            L.append("")
        bound = f"for {scope} but 5 Int, {steps} steps"
        for c in checks:
            L.append(f"check {c} {bound}")
        L.append(f"run SomeHandedOn {{ eventually Step.did = {AS[hand_act]} }} {bound}")
        self.report["checks"] = checks
        if plant and not planted:
            raise SystemExit(f"--plant {plant}: no step of this page takes it")
        return "\n".join(L) + "\n"

    def handoff_plants(self) -> list[tuple[str, str, list[str]]]:
        """The plants a page whose records are handed on takes (HANDOFF_PLANTS_OF), each with the label of the first
        rule it breaks and the checks of the rules it breaks that the page's model states."""
        out = []
        for p, labs in HANDOFF_PLANTS_OF.get(self.page.stem, {}).items():
            saved = json.dumps(self.report)
            try:
                self.build(p, 8, 4)
                stated = [x.split(":")[0] for x in self.report["stated"]]
            except SystemExit:
                continue
            finally:
                self.report = json.loads(saved)
            hit = [lab for lab in labs if lab in stated]
            if hit:
                out.append((p, hit[0], [sig(x) for x in hit]))
        return out

    # ---- a record resolved at most once by a resolving write (added by `proof: generated checks for Invitation`) -----
    def read_resolution(self):
        """A page whose record starts in one member and is resolved at most once, by one of the actions Term resolving
        write lists, to a member Term stored terminal lists (Invitation: `Term resolving write: [Accept] | [Decline] |
        [Revoke]`, `Term stored terminal: accepted | declined | revoked`, `Term resolution field: ...`): (the member
        field, every member, the stored terminals, the resolving actions, the resolution fields), else None. No
        earlier page has Term resolving write, so they print as before."""
        rw, st, rf = (self.listed(x) for x in ("resolving write", "stored terminal", "resolution field"))
        acts = re.findall(r"\[([^\]]+)\]", re.split(r" — ", rw)[0])
        if not acts or not st or not rf or any(a not in self.group for a in acts):
            return None
        mfield = None
        for a in acts:
            for e in self.group[a].get("effect", []):
                lab = e["label"] if isinstance(e, dict) else e
                for x in self.shapes.get(lab, {}).get("shapes", []):
                    if x["shape"] == "member" and (x.get("detail") or {}).get("sets"):
                        mfield = x["detail"]["sets"]
        if not mfield:
            return None
        members = self.res_terms(mfield)
        terminals = self.res_terms("stored terminal")
        fields = self.res_terms("resolution field")
        if not all(re.fullmatch(r"[a-z]+", m) for m in members) or not set(terminals) < set(members):
            return None
        return mfield, members, terminals, acts, fields

    def res_terms(self, term: str) -> list[str]:
        """A Term listing members or fields, `a | b`, before its gloss, the period that ends it dropped (`Term stored
        terminal: accepted | declined | revoked.`)."""
        return [x.rstrip(".") for x in self.term_members(term)]

    def resolution_forms(self, record: str, key: str, mfield: str, members: list[str]) -> list:
        """The forms over time of a record resolved at most once, each for its wording on Invitation's page
        (build_resolution's docstring)."""
        R, K, F = re.escape(record), re.escape(key), re.escape(mfield)
        M = "|".join(re.escape(x) for x in members)
        return [
            ("field fixed", rf"The atom MUST NOT change an? {R}'s (.+?)\.$"),                               # Identity 4, 17, 7.1
            ("seam", rf"The atom MUST assign the [\w ]+ the seam supplies as the ([\w ]+), unchanged\.$"),   # Identity 2
            ("seam", rf"The atom MUST NOT generate an? ([\w ]+)\.$"),                                         # Identity 3
            ("allocated id", rf"The host MUST allocate an? ([\w ]+) for \[([^\]]+)\] at the atom's seam\.$"),  # Identity 15
            ("allocated id", rf"\[([^\]]+)\] MUST give the {R} the ([\w ]+) the host allocated for the call"
                             r"(?: \([^)]*\))?\.$"),                                                           # Operation 65
            ("reuse id", rf"The deployment MUST supply at the seam, for each \[([^\]]+)\] call, an? ([\w ]+) no {R} has "
                         r"carried\b.*\.$"),                                                                   # Capability requirement 18
            ("fresh key", rf"An admitted (\w+) MUST assign a fresh [\w ]+, one whose {K} no {R} of the database "
                          r"instance holds(?: \([^)]*\))?\.$"),                                                # Operation 8
            ("enters in", rf"An admitted (\w+) MUST stand the {R} in ({M})\.$"),                             # Operation 13
            ("stamped now", r"An admitted (\w+) MUST record now as ([\w ]+)\.$"),                             # Operation 11
            ("member carries", rf"EVERY ({M}) {R} MUST carry an? ([\w ]+?) that DOES NOT EQUAL blank\.$"),   # Invariant 3.1
            ("member carries", rf"EVERY ({M}) {R} MUST carry (?:an? )?(.+?)\.$"),                             # State 3, 4; 8.3
            ("stood carries", rf"EVERY {R} an admitted (\w+) stood in ({M}) MUST carry an? ([\w ]+?) that DOES NOT "
                              r"EQUAL blank\.$"),                                                              # Invariant 8.1, 8.2
            ("stood carries", rf"EVERY {R} an admitted (\w+) stood in ({M}) MUST carry (?:an? )?(.+?)\.$"),   # State 5
            ("stood one field", rf"EVERY {R} \[([^\]]+)\] stood in ({M}) MUST carry ([\w ]+?) as the {R}'s one "
                                r"([\w ]+)\.$"),                                                               # State 15
            ("member carries no", rf"An? ({M}) {R} MUST NOT carry an? (.+?)\.$"),                            # State 6
            ("no stored", rf"The atom MUST NOT store (\w+) as an? {F}\.$"),                                   # State 7
            ("no two terminals", rf"An? {R} MUST NOT reach two ([\w ]+?)s\.$"),                               # Invariant 2.1
            ("no two of", rf"An? {R} MUST NOT carry two ([\w ]+?)s\.$"),                                      # Invariant 2.2
            ("patterns differ", rf"Two {R}s standing in two different ([\w ]+?)s MUST NOT carry one ([\w ]+)\.$"),  # 5.1
            ("resolves to one", rf"An? {K} MUST resolve to EXACTLY ONE {R}\.$"),                              # Invariant 11.1
            ("no lapse write", rf"The atom MUST NOT write a field when an? {R} lapses\.$"),                   # Invariant 12.1
            ("properties fixed", r"An (admitted [\w ]+) MUST NOT change an? ([\w ]+)\.$"),                    # Invariant 1.1
            ("properties fixed", r"\[([^\]]+)\] MUST NOT change an? ([\w ]+)\.$"),                            # Invariant 1.3
            ("remain", rf"The atom MUST NOT remove an? {R} from the database\.$"),                           # Invariant 10.1
        ]

    def build_resolution(self, plant: str | None, steps: int, scope: int, res) -> str:
        """The time model of a record that starts in one member and is resolved at most once, by a resolving write, to
        a stored terminal (Invitation: an invitation pending, then accepted, declined or revoked, each with its own
        resolution instant, or revoked in bulk with its list): the record by its Identity rule, its key the digest of
        the token material the seam supplies (Identity 1, 2; Term token digest) and never one a record held before
        (Operation 8), a second field the host allocates for the recording action (`The host MUST allocate an <field>
        for [A] at the atom's seam`: Identity 15) likewise, the member field a set of members with the member a rule
        says is never stored (State 7: expired, a member of Term effective status) among them, so a plant can store it;
        each instant an Int read off one clock that never goes back (Term now: its monotonicity is the deployment's,
        Execution Contract Logic confinement 7 and 18); every other field a value; which action stood a record in its
        member (stood), which the rules naming the action read; and the call each step made (its action, the token
        digest it carries, each input), which the rules over the calls made read. One step per writing action:
            the recording step (the action with an effect `assign a fresh <token>`, Operation 8: [Initiate]): where
              every input a guard `IF <input> EQUALS blank THEN ... answer` refuses is carried, and the lifespan is
              none or IS IN the lifespan bounds (Operation 3), one record under a fresh key and a fresh allocated
              field, carrying each input as the field the resolver names (an optional input, Operation 10, none where
              the call carries none), now as the field `record now as <field>` names (Operation 11), now plus the
              lifespan, the default lifespan where the call carries none (Operation 4; Term expiry bound), as the
              field Term expiry bound records, in the member `stand the <record> in <member>` names (Operation 13),
              carrying no resolution field; otherwise it writes nothing (a refusal);
            a resolving step (each action Term resolving write names): the record the call's key addresses (Operation
              15: none, and it writes nothing), where its member IS NOT IN the stored terminals (Operation 16), it
              reads live (Term live, lapsed: now before the instant the Term names; Operation 20) and the call carries
              each input a blank guard refuses, stands in the member its `stand` rule names, carrying each input its
              `record` rule names as its field and now as the instant it names (Operation 28 to 33), stood by the
              action, every other field kept; otherwise it writes nothing;
            the bulk step (`[A] MUST stand in <member> EVERY <state> <record> that carries the <input> AND reads
              <window>`, Operation 53, with `record now as <field> on EVERY <record> the call stands in <member>`,
              Operation 54: [Revoke List Invitations]): every such held record stands in the member with now as that
              instant, stood by the action, and every other record is kept.
        The reads write nothing and are no step; a step that is no action's call writes nothing (stutter).
        The forms over time (resolution_forms, beside build's share, identify and carry every):
            field fixed (`The atom MUST NOT change a <record>'s <field>`): a held record keeps it across a step;
            seam (`The atom MUST assign the <material> the seam supplies as the <token>, unchanged`, `... MUST NOT
              generate a <token>`): a record that enters carries a key the seam allocates in that step;
            allocated id (`The host MUST allocate an <field> for [A] at the atom's seam`, `[A] MUST give the <record>
              the <field> the host allocated for the call`): a record that enters carries one allocated in that step;
            reuse id (`The deployment MUST supply at the seam, for each [A] call, an <field> no <record> has
              carried`), fresh key (`An admitted <a> MUST assign a fresh <token>, one whose <key> no <record> of the
              database instance holds`): the one a record that enters carries was carried by no record held before;
            enters in, stamped now (`An admitted <a> MUST stand the <record> in <member>`, `... MUST record now as
              <field>`): a record that enters stands in the member, or carries the clock's reading as the field;
            member carries (`EVERY <member> <record> MUST carry <fields>`, with `that DOES NOT EQUAL blank` read as
              carried, blank being no value of the model): in every state;
            stood carries (`EVERY <record> an admitted <a> stood in <member> MUST carry <fields>`), stood one field
              (`EVERY <record> [A] stood in <member> MUST carry <field> as the <record>'s one <term>`, Term <term> a
              list of fields): in every state, each held record that action stood in the member carries each, or
              carries that one of the Term's fields and no other;
            member carries no (`A <member> <record> MUST NOT carry a <term>`): in every state;
            no stored (`The atom MUST NOT store <member> as a <field>`): in every state no held record stands in it;
            no two terminals (`A <record> MUST NOT reach two <term>s`): no held record stands in one member of the
              Term and, at any earlier state, in another;
            no two of (`A <record> MUST NOT carry two <term>s`, Term <term> a list of fields): in every state a held
              record carries one of them at most;
            patterns differ (`Two <records> standing in two different <term>s MUST NOT carry one <pattern>`, Term
              <pattern> the <fields> one record carries, taken as one set): in every state;
            resolves to one (`A <key> MUST resolve to EXACTLY ONE <record>`): in every state no two held records
              carry one key, and a step of a resolving write writes no held record but the one carrying its call's key;
            no lapse write (`The atom MUST NOT write a field when a <record> lapses`): every step that writes is an
              action's call;
            properties fixed (`An admitted <term> MUST NOT change a <term>`, `[A] MUST NOT change a <term>`): a step
              of those actions keeps each field Term <term> lists on every held record;
            remain (`The atom MUST NOT remove a <record> from the database`): no held record leaves the store.
        Its plants (RESOLUTION_PLANTS_OF) are the page's own table, each named for a twin of the page whose fault it
        is."""
        mfield, members, terminals, racts, res_fields = res
        record, key, id_rule = self.record_and_key()
        R, K, kf, mf = sig(record), sig(key), ident(key), ident(mfield)
        RS = f"{R}s"
        table = RESOLUTION_PLANTS_OF.get(self.page.stem, {})
        if plant and plant not in table:
            raise SystemExit(f"--plant {plant}: one of {', '.join(table)}")
        over_time = self.over_time(record, key, self.resolution_forms(record, key, mfield, members))
        hits = [lab for lab in (table.get(plant) or ()) if any(lab == x[1] for x in over_time)]
        if plant and not hits:
            raise SystemExit(f"--plant {plant}: the page has none of the rules it breaks ({', '.join(table[plant])})")
        planted = False

        def eff(name: str) -> list[tuple[str, list, dict | None]]:
            out = []
            for lab in self.group.get(name, {}).get("effect", []):
                lab = lab["label"] if isinstance(lab, dict) else lab
                out.append((lab, self.shapes.get(lab, {}).get("shapes", []), self.shapes.get(lab, {}).get("cond")))
            return out

        def verb_of(sh) -> str | None:
            return next(((x.get("detail") or {}).get("verb") for x in sh if x["shape"] == "effect"), None)

        def member_of(sh) -> str | None:
            return next(((x.get("detail") or {})["member"] for x in sh if x["shape"] == "member"
                         and (x.get("detail") or {}).get("sets") == mfield), None)

        def glabs(a: str) -> list[str]:
            return [g["label"] if isinstance(g, dict) else g for g in self.group[a].get("guard", [])]

        def sig_inputs(name: str) -> list[str]:
            s_ = self.group[name]["signature"]
            return [x.strip() for x in s_[s_.index("(") + 1:s_.index(")")].split(",") if x.strip()]

        owners = self.field_owners()

        def field_of_input(sh_list, i: str) -> str | None:
            """The field an input is recorded as: the resolver's `field` or `as`, else the field of its name."""
            for x in sh_list:
                d = x.get("detail") or {}
                if x["shape"] == "input" and d.get("input") == i and (d.get("as") or d.get("field")) in owners:
                    return d.get("as") or d.get("field")
            return i if i in owners else None

        # the recording action: `assign a fresh <token>, one whose <key> ...` (Operation 8)
        rec_act = next((a for a in self.group if a not in racts and any(
            verb_of(sh) == "assign" and any((x.get("detail") or {}).get("fresh") and (x.get("detail") or {}).get("as") == key
                                           for x in sh) for _, sh, _ in eff(a))), None)
        if not rec_act:
            raise SystemExit("no action assigns a fresh key: nothing to print")
        rec_member = next((m for _, sh, _ in eff(rec_act) if (m := member_of(sh)) and verb_of(sh) == "stand"), None)
        if not rec_member or rec_member in terminals:
            raise SystemExit(f"[{rec_act}]: no member it stands the {record} in")
        # a second field the host allocates for the recording action (Identity 15: the invitation id)
        alloc = next((m.group(1) for t in self.rules.values()
                      if (m := re.match(rf"The host MUST allocate an? ([\w ]+) for \[{re.escape(rec_act)}\] at the atom's "
                                        r"seam\.$", t)) and m.group(1) in owners and m.group(1) != key), None)
        # the recording step's fields: its inputs (Operation 9, 10), now as <field> (Operation 11), the expiry bound
        rec_inputs = sig_inputs(rec_act)
        rec_sh = [x for _, sh, _ in eff(rec_act) for x in sh]
        rec_fields: dict[str, str] = {}     # input -> field
        opt_inputs: set[str] = set()        # recorded only where not blank (Operation 10)
        now_field, bound = None, None
        for lab, sh, c in eff(rec_act):
            if verb_of(sh) != "record":
                continue
            for x in sh:
                d = x.get("detail") or {}
                if x["shape"] == "input" and (f := field_of_input([x], d.get("input", ""))):
                    rec_fields[d["input"]] = f
                    if c and c.get("cmp") == "NotEquals" and (c.get("right", {}).get("detail") or {}).get("constant") == "blank":
                        opt_inputs.add(d["input"])
                elif x["shape"] == "field" and d.get("which") == "addressed" and d.get("field") in rec_inputs:
                    rec_fields[d["field"]] = d["field"]       # `record ... context ...` (Operation 9): the input of its name
                elif x["shape"] == "constant" and d.get("constant") == "now" and d.get("as") in owners:
                    now_field = d["as"]
                elif x["shape"] == "constant" and d.get("bound") and d.get("as") in owners:
                    bound = (d["bound"], d["as"])
        for i in rec_inputs:
            if i not in rec_fields and i in owners:
                rec_fields[i] = i
        # the expiry bound: `Term expiry bound: (<instant> + <input>)`, the input's default and its bounds
        span = None
        if bound and (m := re.match(r"\(([a-z ]+) \+ ([a-z ]+)\)", self.terms.get(bound[0], ""))) and m.group(1) == now_field \
                and m.group(2) in rec_inputs:
            span = m.group(2)
        dflt = next((m.group(1) for t in self.rules.values()
                     if span and (m := re.match(rf"IF {re.escape(span)} EQUALS blank THEN \[{re.escape(rec_act)}\] MUST read "
                                                rf"the ([\w ]+) as the {re.escape(span)}\.$", t))), None)
        bounds = None
        for lab in glabs(rec_act):
            c = self.shapes.get(lab, {}).get("cond") or {}
            for part in c.get("and") or []:
                if part.get("cmp") == "NotIn" and (part.get("left", {}).get("detail") or {}).get("input") == span:
                    bounds = (part["right"].get("detail") or {}).get("bound")
        if span and not (bounds and re.search(r"every admitted value exceeds zero", self.terms.get(bounds, ""))):
            self.report["unstated"].append(f"[{rec_act}]'s {span}: no bounds whose every admitted value exceeds zero")
            span = None
        if span and not dflt:
            self.report["unstated"].append(f"[{rec_act}]'s {span}: no default read where the call carries none")
            span = None
        dflt_in = span and dflt and any(re.match(rf"The deployment MUST NOT leave the {re.escape(dflt)} outside the "
                                                 rf"{re.escape(bounds)}\.$", t) for t in self.rules.values())
        if span:
            rec_inputs = [i for i in rec_inputs if i != span]
        # the resolving steps: the member each stands the record in, and what it records (input -> field, now -> field)
        ends: dict[str, tuple[str, dict, str | None]] = {}
        for a in racts:
            m = next((m for _, sh, _ in eff(a) if verb_of(sh) == "stand" and (m := member_of(sh))), None)
            ins, nf = {}, None
            for _, sh, _ in eff(a):
                if verb_of(sh) != "record":
                    continue
                for x in sh:
                    d = x.get("detail") or {}
                    if x["shape"] == "input" and (f := field_of_input([x], d.get("input", ""))):
                        ins[d["input"]] = f
                    elif x["shape"] == "constant" and d.get("constant") == "now" and d.get("as") in owners:
                        nf = d["as"]
            if not m:
                raise SystemExit(f"[{a}]: no member it stands the {record} in")
            ends[a] = (m, ins, nf)
        # the bulk step: `[A] MUST stand in <member> EVERY <state> <record> that carries the <input> AND reads <window>`
        bulk = None
        for a in self.group:
            if a in racts or a == rec_act:
                continue
            for lab, sh, c in eff(a):
                if verb_of(sh) == "stand" and len(sh) == 3 and sh[1]["shape"] == "lookup" \
                        and (sh[1].get("detail") or {}).get("quant") == "every" and not c:
                    f = (sh[1]["detail"].get("filter") or {})
                    cd = ((f.get("carrying") or {}).get("detail") or {})
                    nf = next(((x.get("detail") or {})["as"] for _, s2, _ in eff(a) for x in s2
                               if (x.get("detail") or {}).get("constant") == "now"
                               and (x.get("detail") or {}).get("on stood") == member_of(sh)), None)
                    bulk = (a, member_of(sh), f.get("state"), f.get("window"), cd.get("input"), cd.get("field"), nf)
        # the window a resolving write and the bulk step read: `Term lapsed: the window reading of a pending <record>
        # where now DOES NOT PRECEDE the <record>'s <instant>`
        window = None
        for t in ("lapsed", "live"):
            d = re.split(r";| — ", self.terms.get(t, ""))[0].strip()
            if m := re.fullmatch(rf"the window reading of an? (\w+) {re.escape(record)} where now (DOES NOT PRECEDE|PRECEDES) "
                                 rf"the {re.escape(record)}'s ([\w ]+)", d):
                window = (t, m.group(1), m.group(2) == "PRECEDES", m.group(3))
                break
        live = None
        if window:
            wt, wm, prec, inst = window
            live = (wm, inst)     # live: in the member, and now before the instant (the other reading of the two)
        reads_window = set()
        for a in racts:
            for g in glabs(a):
                d = ((self.shapes.get(g, {}).get("cond") or {}).get("pred") or {}).get("detail") or {}
                if d.get("predicate") == "window" and d.get("which") == "addressed":
                    reads_window.add(a)
        terminal_guard = set()
        for a in racts:
            for g in glabs(a):
                c = self.shapes.get(g, {}).get("cond") or {}
                if c.get("cmp") == "IsIn" and (c.get("left", {}).get("detail") or {}).get("field") == mfield \
                        and (c.get("right", {}).get("detail") or {}).get("term") == "stored terminal":
                    terminal_guard.add(a)
        # the blank guards: `IF <input> EQUALS blank THEN [A] MUST answer <refusal>`
        blank: dict[str, set[str]] = {}
        for a in [rec_act] + racts:
            for g in glabs(a):
                c = self.shapes.get(g, {}).get("cond") or {}
                if c.get("cmp") == "Equals" and (c.get("right", {}).get("detail") or {}).get("constant") == "blank":
                    ld = c.get("left", {}).get("detail") or {}
                    i = ld.get("input") or (ld.get("member") if ld.get("member") in rec_inputs else None)
                    if i:
                        blank.setdefault(a, set()).add(i)
        # `IF context EQUALS blank` (Operation 2): the resolver reads a field of Term property as a member
        for g in glabs(rec_act):
            t = self.rules.get(g, "")
            if m := re.match(rf"IF ([\w ]+) EQUALS blank THEN \[{re.escape(rec_act)}\] MUST answer ", t):
                if m.group(1) in rec_fields.values():
                    blank.setdefault(rec_act, set()).add(next(i for i, f in rec_fields.items() if f == m.group(1)))

        # the model's fields
        instants = list(dict.fromkeys([f for f in [now_field, bound[1] if bound and span else None]
                                       + [ends[a][2] for a in racts] + ([bulk[6]] if bulk else []) if f]))
        values = list(dict.fromkeys([f for f in rec_fields.values() if f != key and f not in instants]
                                    + [f for a in racts for f in ends[a][1].values()]))
        idf = [alloc] if alloc else []
        Fd = {f: ident(f) for f in idf + values + instants}
        allf = [kf, mf] + [Fd[f] for f in idf + values + instants] + ["stood"]
        acts = [rec_act] + racts + ([bulk[0]] if bulk else [])
        AS = {a: f"{sig(a)}Step" for a in acts}
        # the Call's inputs: every input of a step, each as the field it is recorded as (a value) or an Int (the span)
        call_in: dict[str, str] = {}
        for i, f in rec_fields.items():
            if i in rec_inputs:
                call_in[f] = sig(f)
        for a in racts:
            for i, f in ends[a][1].items():
                call_in[f] = sig(f)
        if bulk and bulk[5]:
            call_in.setdefault(bulk[5], sig(bulk[5]))
        never = [m.group(1) for t in self.rules.values()
                 if (m := re.match(rf"The atom MUST NOT store (\w+) as an? {re.escape(mfield)}\.$", t))]
        never_lab = next((lab for lab, t in self.rules.items() if never and t.startswith(f"The atom MUST NOT store {never[0]} ")), "")
        enum = members + [x for x in never if x not in members]
        self.report["record"] = (f"{record}, keyed by {key} ({id_rule}); stands in {' or '.join(members)}, resolved at "
                                 f"most once by {', '.join(f'[{a}]' for a in racts)} (Term resolving write)"
                                 + (f" or in bulk by [{bulk[0]}]" if bulk else ""))

        L = [f"-- {self.page.stem.replace('-', '_')}_time.als: generated by tools/grace/alloy_time.py from {self.page}; do not edit.",
             f"-- The {record} records over time, the seam's allocation of the {key}"
             + (f" and the {alloc}" if alloc else "") + ", the call each step made, one step",
             "-- per action that writes, and the page's rules over time as temporal assertions. Read the printer's",
             "-- docstring (build_resolution) for each form."]
        if plant:
            L.append(f"-- PLANTED FAULT: {plant} (against {', '.join(hits)}); not the page.")
        L += [f"module {self.page.stem.replace('-', '_')}_time", "", f"sig {K} {{}}"]
        if alloc:
            L.append(f"sig {sig(alloc)} {{}}")
        for f in values:
            L.append(f"sig {sig(f)} {{}}")
        L.append(f"abstract sig {sig(mfield)} {{}}")
        L.append(f"one sig {', '.join(sig(m) for m in enum)} extends {sig(mfield)} {{}}"
                 + (f"   -- {', '.join(never)}: a member no rule lets {an(record)} store ({never_lab})" if never else ""))
        L.append("abstract sig Act {}")
        L.append(f"one sig {', '.join(AS[a] for a in acts)} extends Act {{}}")
        L.append("one sig Clock { var now: Int }   -- the injected now: one clock, never going back (Term now)")
        if span:
            L.append(f"one sig Deployment {{ lo, hi, {ident(dflt)}: Int }}   -- Term {bounds}, Term {dflt}")
        cf = ["var did: lone Act", f"var {kf}: lone {K}"] + [f"var {ident(f)}: lone {s}" for f, s in call_in.items()]
        if span:
            cf.append(f"var {ident(span)}: lone Int")
        L.append("one sig Call {   -- the call each step made: its action and what it carries (none: blank, or not carried)")
        L += [f"  {x}," for x in cf]
        L[-1] = L[-1].rstrip(",")
        L.append("}")
        if plant == "token-folded":
            L.append(f"one sig Fold {{ f: {K} -> one {K} }}   -- PLANTED: a normalizer of the {key}")
            planted = True
        L += ["", f"-- the {record}s the store may hold (slots); which are held is {RS} below", f"sig {R} {{",
              f"  var {kf}: lone {K},", f"  var {mf}: lone {sig(mfield)},"]
        if alloc:
            L.append(f"  var {Fd[alloc]}: lone {sig(alloc)},")
        L += [f"  var {Fd[f]}: lone {sig(f)}," for f in values]
        L += [f"  var {Fd[f]}: lone Int," for f in instants]
        L += ["  var stood: lone Act   -- the action that stood it in its member", "}"]
        L.append(f"var sig {RS} in {R} {{}}                 -- the {record}s the store holds")
        L.append(f"var sig Allocated in {K} {{}}          -- the {key}s the seam has allocated (Operation 8)")
        if alloc:
            L.append(f"var sig Allocated{sig(alloc)} in {sig(alloc)} {{}}   -- the {alloc}s the host has allocated ({next(lab for lab, t in self.rules.items() if t.startswith(f'The host MUST allocate an {alloc}') or t.startswith(f'The host MUST allocate a {alloc}'))})")
        L += ["", f"fact init {{ no {RS} and no Allocated" + (f" and no Allocated{sig(alloc)}" if alloc else "")
              + " and Clock.now >= 0 }", "fact clock { always Clock.now' >= Clock.now }"]
        if span:
            dl = ident(dflt)
            L.append(f"fact deployment {{ 0 < Deployment.lo and Deployment.lo <= Deployment.hi"
                     + (f" and Deployment.lo <= Deployment.{dl} and Deployment.{dl} <= Deployment.hi" if dflt_in else
                        f" and 0 < Deployment.{dl}") + " }")
        L.append("")
        allocs = ["Allocated"] + ([f"Allocated{sig(alloc)}"] if alloc else [])
        L.append(f"pred keep[t: {R}] {{ " + " and ".join(f"t.{x}' = t.{x}" for x in allf) + " }")
        L.append(f"pred unchanged {{ {RS}' = {RS} and " + " and ".join(f"{x}' = {x}" for x in allocs)
                 + f" and all t: {R} | keep[t] }}")
        L.append("pred stutter { no Call.did and unchanged }")
        L.append("")
        trans = ["stutter"]
        res_set = " + ".join(sig(x) for x in terminals)
        lv = (lambda r: f"Clock.now < {r}.{Fd[live[1]]}") if live and live[1] in Fd else None

        # the recording step
        need = [f"some Call.{ident(rec_fields[i])}" for i in rec_inputs if i in blank.get(rec_act, set())]
        if span:
            sp = f"Call.{ident(span)}"
            need.append(f"(no {sp} or ({sp} >= Deployment.lo and {sp} <= Deployment.hi))")
        body = [f"r.{kf}' = k"]
        if alloc:
            body.append(f"r.{Fd[alloc]}' = i")
        for i in rec_inputs:
            f = rec_fields.get(i)
            if not f or f == key:
                continue
            body.append(f"r.{Fd[f]}' = Call.{ident(f)}")
        if now_field:
            body.append(f"r.{Fd[now_field]}' = Clock.now")
        if span:
            ef = Fd[bound[1]]
            if plant == "no-default-admitted":
                # a call carrying no lifespan records no expiry instant (a deployment declaring no default)
                body.append(f"r.{ef}' = (some {sp} => plus[Clock.now, {sp}] else none)")
                planted = True
            else:
                body.append(f"r.{ef}' = (some {sp} => plus[Clock.now, {sp}] else plus[Clock.now, Deployment.{ident(dflt)}])")
        body.append(f"r.{mf}' = {sig(rec_member)}")
        body += [f"no r.{Fd[f]}'" for f in res_fields if f in Fd]
        body.append("no r.stood'")
        body += [f"{RS}' = {RS} + r", "Allocated' = Allocated + k"] + ([f"Allocated{sig(alloc)}' = Allocated{sig(alloc)} + i"]
                                                                       if alloc else [])
        body.append(f"(all t: {R} - r | keep[t])")
        fresh = f"some r: {R} - {RS}, k: {K} - Allocated" + (f", i: {sig(alloc)} - Allocated{sig(alloc)}" if alloc else "")
        L.append(f"pred {ident(rec_act)} {{\n  Call.did = {AS[rec_act]} and\n  (({' and '.join(need) or 'true'}) implies\n"
                 f"    ({fresh} |\n      " + " and\n      ".join(body) + ")\n   else unchanged)\n}")
        trans.append(ident(rec_act))
        self.report["steps"].append(f"{rec_act}: records one {record} under a {key} the seam allocates"
                                    + (f" and an {alloc} the host allocates" if alloc else "") + f", in {rec_member}")
        left = [g for g in glabs(rec_act) if g not in {x for x in glabs(rec_act)
                                                         if (self.shapes.get(x, {}).get("cond") or {}).get("cmp") == "Equals"}]
        left = [g for g in left if not re.match(rf"IF {re.escape(span or '-')} DOES NOT EQUAL blank AND ", self.rules.get(g, ""))]
        if left:
            self.report["guards left out"].append(f"{rec_act}: {', '.join(left)} (a malformed or over-long input is no "
                                                  "value of the model)")
        # the resolving steps
        for a in racts:
            m, ins, nf = ends[a]
            fn = ident(a)
            if plant == "token-folded":
                g = [f"Fold.f[p.{kf}] = Fold.f[Call.{kf}]"]
            else:
                g = [f"p.{kf} = Call.{kf}"]
            if a in terminal_guard and not (plant == "re-resolved" or plant == "buggy" and a == racts[0]):
                g.append(f"p.{mf} not in {res_set}")
            elif a in terminal_guard:
                planted = True
            if a in reads_window and lv:
                g.append(lv("p"))
            for i in sorted(blank.get(a, set())):
                f = ins.get(i) or field_of_input([], i)
                if f and not (plant == "blank-identity" and f.startswith("accepting")
                              or plant == "blank-revoker" and f.startswith("revoked by")
                              or plant == "blank-reason" and f == "revocation reason"):
                    g.append(f"some Call.{ident(f)}")
                elif f:
                    planted = True
            st = f"p.{mf}' = {sig(m)}"
            if plant == "accept-unstood" and a == racts[0]:
                st = f"p.{mf}' = p.{mf}"
                planted = True
            body = [st]
            for i, f in ins.items():
                body.append(f"p.{Fd[f]}' = Call.{ident(f)}")
            if nf:
                if plant == f"{a.lower()}-unstamped":
                    body.append(f"no p.{Fd[nf]}'")
                    planted = True
                else:
                    body.append(f"p.{Fd[nf]}' = Clock.now")
            body.append(f"p.stood' = {AS[a]}")
            kept = [x for x in allf if x not in [mf, "stood"] + [Fd[f] for f in ins.values()] + ([Fd[nf]] if nf else [])]
            body += [f"p.{x}' = p.{x}" for x in kept]
            body += [f"{RS}' = {RS}"] + [f"{x}' = {x}" for x in allocs] + [f"(all t: {R} - p | keep[t])"]
            gs = " and ".join(g)
            L.append(f"pred {fn} {{\n  Call.did = {AS[a]} and some Call.{kf} and\n  ((some p: {RS} | {gs} and\n      "
                     + " and\n      ".join(body) + f")\n   or ((no p: {RS} | {gs}) and unchanged))\n}}")
            trans.append(fn)
            self.report["steps"].append(f"{a}: the {record} the call's {key} addresses, in {rec_member} and live, stands in "
                                        f"{m}" + (f" with its {nf}" if nf else ""))
            gl = [x for x in glabs(a) if not (self.shapes.get(x, {}).get("cond") or {}).get("cmp") in ("Equals", "IsIn")
                  and not ((self.shapes.get(x, {}).get("cond") or {}).get("pred") or {}).get("detail", {}).get("predicate") == "window"
                  and not re.search(r"no \w+ EXISTS for the", self.rules.get(x, ""))]
            if gl:
                self.report["guards left out"].append(f"{a}: {', '.join(gl)} (a malformed or over-long input is no "
                                                      "value of the model)")
        # the bulk step
        if bulk:
            a, m, sm, wnd, inp, fld, nf = bulk
            fn = ident(a)
            cond = [f"t in {RS}", f"t.{Fd[fld]} = Call.{ident(fld)}", f"t.{mf} = {sig(sm)}"]
            if wnd == "live" and lv:
                cond.append(lv("t"))
            elif wnd:
                raise SystemExit(f"[{a}]: a window {wnd} the printer does not read")
            ch = [f"t.{mf}' = {sig(m)}"] + ([f"t.{Fd[nf]}' = Clock.now"] if nf else []) + [f"t.stood' = {AS[a]}"]
            ch += [f"t.{x}' = t.{x}" for x in allf if x not in (mf, "stood") + ((Fd[nf],) if nf else ())]
            L.append(f"pred {fn} {{\n  Call.did = {AS[a]} and some Call.{ident(fld)} and {RS}' = {RS} and "
                     + " and ".join(f"{x}' = {x}" for x in allocs) + f" and\n  all t: {R} | ({' and '.join(cond)})\n"
                     f"    implies ({' and '.join(ch)})\n    else keep[t]\n}}")
            trans.append(fn)
            self.report["steps"].append(f"{a}: every {sm} {record} carrying the call's {fld} and reading {wnd} stands in {m}"
                                        + (f" with its {nf}" if nf else ""))
        if plant == "stored-expiry" and never and live:
            # a sweep, no action's call, stores the never-stored member on a held record whose window has closed
            L.append(f"pred sweep {{\n  no Call.did and {RS}' = {RS} and " + " and ".join(f"{x}' = {x}" for x in allocs)
                     + f" and\n  all t: {R} | (t in {RS} and t.{mf} = {sig(live[0])} and Clock.now >= t.{Fd[live[1]]})\n"
                     f"    implies (t.{mf}' = {sig(never[0])} and "
                     + " and ".join(f"t.{x}' = t.{x}" for x in allf if x != mf) + ")\n    else keep[t]\n}")
            trans.append("sweep")
            planted = True
        L.append("")
        L.append("fact transitions { always (" + "\n  or ".join(trans) + ") }")
        L.append("")

        # the rules over time
        checks = []
        term_of = self.res_terms
        word_act = {}       # `an admitted revoke` -> Revoke (Term admitted revoke: `a [Revoke] call the action admits`)
        for t, d in self.terms.items():
            if (mm := re.fullmatch(r"admitted (\w+)", t)) and (aa := re.findall(r"\[([^\]]+)\]", d)):
                word_act[mm.group(1)] = aa[0]
        for kind, lab, arg, t in over_time:
            L.append(f"-- {lab}: {t}")
            a = None
            if kind == "share":
                f = arg if isinstance(arg, str) else arg[-1]
                x = kf if f == key else Fd.get(f)
                if not x:
                    L.pop(); self.report["unstated"].append(f"{lab}: {f} is no field the model carries"); continue
                L.append(f"-- In every state, no two {record}s the store holds carry one {f}.")
                a = f"always all a, b: {RS} | a != b implies a.{x} != b.{x}"
            elif kind == "identify":
                tn = re.sub(r"^an? ", "", arg if isinstance(arg, str) else "")
                fs = [Fd.get(x) for x in term_of(tn)] if tn in self.terms else [None]
                if None in fs:
                    L.pop(); self.report["unstated"].append(f"{lab}: {tn} is no Term listing fields the model carries"); continue
                L.append(f"-- A {record} that enters the store does not take the {key} of a {record} held before that carries "
                         f"its {tn}s (Term {tn}).")
                a = (f"always all r: {RS}' - {RS} | no q: {RS} | q.{kf} = r.{kf}' and "
                     + " and ".join(f"q.{x} = r.{x}'" for x in fs))
            elif kind == "carry every":
                fs = [re.sub(r"^an? ", "", f) for f in self.words_list(arg)]
                xs = [mf if f == mfield else kf if f == key else Fd.get(f) for f in fs]
                if None in xs:
                    L.pop(); self.report["unstated"].append(f"{lab}: a field the model does not carry"); continue
                L.append(f"-- In every state, every {record} the store holds carries each of these fields.")
                a = f"always all r: {RS} | " + " and ".join(f"some r.{x}" for x in xs)
            elif kind == "field fixed":
                x = kf if arg == key else Fd.get(arg)
                if not x:
                    L.pop(); self.report["unstated"].append(f"{lab}: {arg} is no field the model carries"); continue
                L.append(f"-- A {record} the store holds in two states one after the other keeps its {arg}.")
                a = f"always all r: {RS} & {RS}' | r.{x}' = r.{x}"
            elif kind == "seam":
                tok = arg
                if not re.match(rf"the digest of an? {re.escape(tok)}, computed at the seam\b", self.terms.get(key, "")):
                    L.pop(); self.report["unstated"].append(f"{lab}: Term {key} is not the digest of the {tok}"); continue
                L.append(f"-- A {record} that enters the store carries a {key} (Term {key}: the digest of the {tok}), the one "
                         "the seam allocates in that step.")
                a = f"always all r: {RS}' - {RS} | one r.{kf}' and r.{kf}' in Allocated' - Allocated"
            elif kind == "allocated id":
                an_, f = (arg[0], arg[1]) if arg[0] in self.group else (arg[1], arg[0])
                if f != alloc or an_ != rec_act:
                    L.pop(); self.report["unstated"].append(f"{lab}: {f} is not the field the host allocates for [{an_}]"); continue
                L.append(f"-- A {record} that enters the store carries an {f}, the one the host allocates in that step.")
                a = (f"always all r: {RS}' - {RS} | one r.{Fd[f]}' and r.{Fd[f]}' in Allocated{sig(f)}' - "
                     f"Allocated{sig(f)}")
            elif kind == "reuse id":
                an_, f = arg
                if f != alloc or an_ != rec_act:
                    L.pop(); self.report["unstated"].append(f"{lab}: {f} is not the field the host allocates for [{an_}]"); continue
                L.append(f"-- An {f} a {record} that enters the store carries was carried by no {record} held before.")
                a = f"always all i: {sig(f)} | (some r: {RS}' - {RS} | r.{Fd[f]}' = i) implies not (once i in {RS}.{Fd[f]})"
            elif kind == "fresh key":
                if word_act.get(arg) != rec_act:
                    L.pop(); self.report["unstated"].append(f"{lab}: an admitted {arg} records no {record}"); continue
                L.append(f"-- A {key} a {record} that enters the store carries was carried by no {record} held before.")
                a = f"always all i: {K} | (some r: {RS}' - {RS} | r.{kf}' = i) implies not (once i in {RS}.{kf})"
            elif kind == "enters in":
                w, m = arg
                if word_act.get(w) != rec_act:
                    L.pop(); continue      # a rule of one call of a resolving write, the one-call printer's
                L.append(f"-- A {record} that enters the store stands in {m}.")
                a = f"always all r: {RS}' - {RS} | r.{mf}' = {sig(m)}"
            elif kind == "stamped now":
                w, f = arg
                if word_act.get(w) != rec_act or f not in Fd or f not in instants:
                    L.pop(); continue      # a rule of one call of a resolving write, the one-call printer's
                L.append(f"-- A {record} that enters the store carries the clock's reading in that step as its {f}.")
                a = f"always all r: {RS}' - {RS} | r.{Fd[f]}' = Clock.now"
            elif kind == "member carries":
                m, fl = arg
                fs = [re.sub(r"^an? ", "", f) for f in self.words_list(fl)]
                xs = [Fd.get(f) for f in fs]
                if None in xs:
                    L.pop(); self.report["unstated"].append(f"{lab}: a field the model does not carry"); continue
                L.append(f"-- In every state, every {m} {record} the store holds carries its {' and '.join(fs)}"
                         + (" (blank is no value of the model: a blank one is none)" if "blank" in t else "") + ".")
                a = f"always all r: {RS} | r.{mf} = {sig(m)} implies " + " and ".join(f"some r.{x}" for x in xs)
            elif kind == "stood carries":
                w, m, fl = arg
                an_ = word_act.get(w)
                fs = [re.sub(r"^an? ", "", f) for f in self.words_list(fl)]
                xs = [Fd.get(f) for f in fs]
                if an_ not in AS or None in xs:
                    L.pop(); self.report["unstated"].append(f"{lab}: no step of an admitted {w}, or a field the model "
                                                            "does not carry"); continue
                L.append(f"-- In every state, every {record} the store holds that [{an_}] stood in {m} carries its "
                         f"{' and '.join(fs)}" + (" (blank is no value of the model)" if "blank" in t else "") + ".")
                a = f"always all r: {RS} | (r.{mf} = {sig(m)} and r.stood = {AS[an_]}) implies " + " and ".join(
                    f"some r.{x}" for x in xs)
            elif kind == "stood one field":
                an_, m, f, tn = arg
                fs = [Fd.get(x) for x in term_of(tn)]
                if an_ not in AS or f not in Fd or None in fs:
                    L.pop(); self.report["unstated"].append(f"{lab}: no step of [{an_}], or Term {tn} no list of fields"); continue
                L.append(f"-- In every state, every {record} the store holds that [{an_}] stood in {m} carries its {f} and no "
                         f"other {tn} (Term {tn}).")
                a = (f"always all r: {RS} | (r.{mf} = {sig(m)} and r.stood = {AS[an_]}) implies (some r.{Fd[f]} and "
                     + " and ".join(f"no r.{x}" for x in fs if x != Fd[f]) + ")")
            elif kind == "member carries no":
                m, tn = arg
                fs = [Fd.get(x) for x in term_of(tn)]
                if None in fs or not fs:
                    L.pop(); self.report["unstated"].append(f"{lab}: Term {tn} is no list of fields the model carries"); continue
                L.append(f"-- In every state, no {m} {record} the store holds carries a {tn} (Term {tn}).")
                a = f"always all r: {RS} | r.{mf} = {sig(m)} implies " + " and ".join(f"no r.{x}" for x in fs)
            elif kind == "no stored":
                if arg not in enum:
                    L.pop(); self.report["unstated"].append(f"{lab}: {arg} is no member"); continue
                L.append(f"-- In every state, no {record} the store holds stands in {arg}.")
                a = f"always all r: {RS} | r.{mf} != {sig(arg)}"
            elif kind == "no two terminals":
                ms = [sig(x) for x in term_of(arg) if x in members]
                if len(ms) < 2:
                    L.pop(); self.report["unstated"].append(f"{lab}: Term {arg} is no list of members"); continue
                L.append(f"-- No {record} the store holds stands in one {arg} and, at an earlier state, in another.")
                a = (f"always all r: {RS}, s: r.{mf} | s in {' + '.join(ms)} implies not (once (r in {RS} and r.{mf} in "
                     f"{' + '.join(ms)} - s))")
            elif kind == "no two of":
                fs = [Fd.get(x) for x in term_of(arg)]
                if None in fs or len(fs) < 2:
                    L.pop(); self.report["unstated"].append(f"{lab}: Term {arg} is no list of fields the model carries"); continue
                L.append(f"-- In every state, a {record} the store holds carries one {arg} at most (Term {arg}).")
                a = f"always all r: {RS} | " + " and ".join(
                    f"(some r.{x} implies " + " and ".join(f"no r.{y}" for y in fs if y != x) + ")" for x in fs)
            elif kind == "patterns differ":
                tn, pn = arg
                ms = [sig(x) for x in term_of(tn) if x in members]
                pd = self.terms.get(pn, "")
                pm = re.match(r"the ([\w ]+?)s one [\w ]+ carries, taken as one set", pd)
                fs = [Fd.get(x) for x in term_of(pm.group(1))] if pm and pm.group(1) in self.terms else [None]
                if len(ms) < 2 or None in fs:
                    L.pop(); self.report["unstated"].append(f"{lab}: Term {tn} or Term {pn} in no form the model reads"); continue
                L.append(f"-- In every state, two {record}s the store holds standing in two different {tn}s differ in which "
                         f"{pm.group(1)}s they carry (Term {pn}).")
                a = (f"always all a, b: {RS} | (a.{mf} in {' + '.join(ms)} and b.{mf} in {' + '.join(ms)} and a.{mf} != "
                     f"b.{mf}) implies not (" + " and ".join(f"(some a.{x} iff some b.{x})" for x in fs) + ")")
            elif kind == "resolves to one":
                L.append(f"-- In every state no two {record}s the store holds carry one {key}, and a step of an action that "
                         f"takes one ({', '.join(f'[{x}]' for x in racts)}) writes no held {record} but the one carrying it.")
                a = (f"always ((all a, b: {RS} | a != b implies a.{kf} != b.{kf}) and (Call.did in "
                     f"{' + '.join(AS[x] for x in racts)} implies all r: {RS} & {RS}' | not keep[r] implies r.{kf} = "
                     f"Call.{kf}))")
            elif kind == "no lapse write":
                L.append("-- Every step that writes is an action's call: no write comes of the clock alone.")
                a = "always (no Call.did implies unchanged)"
            elif kind == "properties fixed":
                who, tn = arg
                fs = [Fd.get(x) for x in term_of(tn)] if tn in self.terms else [None]
                if who.startswith("admitted "):
                    an_ = [x for x in re.findall(r"\[([^\]]+)\]", self.terms.get(who[len("admitted "):], ""))]
                else:
                    an_ = [who]
                if None in fs or not an_ or any(x not in AS for x in an_):
                    L.pop(); self.report["unstated"].append(f"{lab}: {who} or Term {tn} in no form the model reads"); continue
                L.append(f"-- A step of {', '.join(f'[{x}]' for x in an_)} keeps each {tn} of every {record} the store "
                         f"holds (Term {tn}).")
                a = (f"always (Call.did in {' + '.join(AS[x] for x in an_)} implies all r: {RS} & {RS}' | "
                     + " and ".join(f"r.{x}' = r.{x}" for x in fs) + ")")
            elif kind == "remain":
                L.append(f"-- No {record} the store holds leaves it.")
                a = f"always {RS} in {RS}'"
            if a is None:
                L.pop(); self.report["unstated"].append(f"{lab}: no form"); continue
            L.append(f"assert {sig(lab)} {{ {a} }}")
            checks.append(sig(lab))
            self.report["stated"].append(f"{lab}: {t}")
            L.append("")
        bound_ = f"for {scope} but 5 Int, {steps} steps"
        for c in checks:
            L.append(f"check {c} {bound_}")
        L.append(f"run SomeResolved {{ eventually some r: {RS} | r.{mf} in {res_set} }} {bound_}")
        self.report["checks"] = checks
        if plant and not planted:
            raise SystemExit(f"--plant {plant}: no step of this page takes it")
        return "\n".join(L) + "\n"

    def resolution_plants(self) -> list[tuple[str, str, list[str]]]:
        """The plants a page whose records are resolved at most once takes (RESOLUTION_PLANTS_OF), each with the label
        of the first rule it breaks and the checks of the rules it breaks that the page's model states."""
        out = []
        for p, labs in RESOLUTION_PLANTS_OF.get(self.page.stem, {}).items():
            saved = json.dumps(self.report)
            try:
                self.build(p, 8, 4)
                stated = [x.split(":")[0] for x in self.report["stated"]]
            except SystemExit:
                continue
            finally:
                self.report = json.loads(saved)
            hit = [lab for lab in labs if lab in stated]
            if hit:
                out.append((p, hit[0], [sig(x) for x in hit]))
        return out

    # ---- a record marked and let go by the pair its key names (added by `proof: generated checks for Favorite`) -------
    def read_toggle(self):
        """A page whose record is identified by a Term naming two of its fields (`The atom MUST identify a favorite by
        the favorite's pair`, `Term pair: the person reference and the item reference a favorite carries, or a call
        names`), that stands in EXACTLY ONE OF its members (State 2), and whose every writing action's effect is under
        `no <record> EXISTS for the <term>` or under the record's member (Favorite Operation 3 to 6, 9): (record, term,
        the two fields, the member field, the members, each writing action's effects by branch), else None. No earlier
        page names its key so, so they print as before."""
        idm = next((m for lab, t in self.rules.items() if lab.startswith("Identity")
                    and (m := re.match(r"The atom MUST identify an? (.+?) by the \1's (.+?)\.$", t))), None)
        if not idm:
            return None
        record, term = idm.groups()
        tm = re.match(rf"the ([a-z ]+?) and the ([a-z ]+?) an? {re.escape(record)} carries, or a call names\b",
                      self.terms.get(term, ""))
        mem = next((m for t in self.rules.values()
                    if (m := re.match(rf"EVERY {re.escape(record)} MUST stand in EXACTLY ONE OF (.+)\.$", t))), None)
        if not tm or not mem:
            return None
        keys = list(tm.groups())
        members = [x.strip() for x in mem.group(1).split(",")]
        mfield, acts = None, {}
        for a, g in self.group.items():
            if not isinstance(g, dict) or not g.get("effect"):
                continue
            br: dict[str, list[str]] = {}
            for e in g["effect"]:
                lab = e["label"] if isinstance(e, dict) else e
                c = self.shapes.get(lab, {}).get("cond") or {}
                ex = c.get("exists") or []
                parts = ((ex[1].get("detail") or {}).get("parts") or {}) if len(ex) == 2 else {}
                ld, rd = (c.get("left") or {}).get("detail") or {}, (c.get("right") or {}).get("detail") or {}
                if len(ex) == 2 and ex[0].get("text") == f"no {record}" and sorted(parts) == sorted(keys) \
                        and all((v.get("detail") or {}).get("input") == k for k, v in parts.items()):
                    br.setdefault("absent", []).append(lab)
                elif c.get("cmp") == "Equals" and ld.get("which") == "addressed" and ld.get("record") == record \
                        and rd.get("member") in members:
                    mfield = mfield or ld.get("field")
                    if ld.get("field") != mfield:
                        return None
                    br.setdefault(rd["member"], []).append(lab)
                else:
                    return None
            acts[a] = br
        if not acts or not mfield:
            return None
        return record, term, keys, mfield, members, acts

    def build_toggle(self, plant: str | None, steps: int, scope: int, tog) -> str:
        """The time model of a record a person marks and lets go, found by the two fields a Term names (Favorite: a
        favorite by its pair, the person reference and the item reference the call carries): the record by its Identity
        rule, its member field a set of members (State 2 a rule the model states, so a plant can break it), the
        instant a step stamps from the injected now an Int off one clock that never goes back (Term now; Execution
        Contract Logic confinement 7), every other field a value, and the call each step made (its action and the two
        fields it carries). One step per writing action, printed from its effects by branch (toggle_of in
        lower_actions.py reads them the same way):
            where no held record carries the call's two fields (`IF no <record> EXISTS for the <term> THEN ...`): the
              record its effects record (`record EXACTLY ONE <record> carrying the <a> AND the <b> of the call`, `stamp
              <field> from the injected now`, `stand the <record> in <member>`), else nothing;
            where the held record carrying them stands in a member (`IF the <record>'s <field> EQUALS <member> THEN
              ...`): the member its `stand` names, every other field kept, else nothing.
        A refused call writes nothing: a blank, over-long or malformed reference is no value of the model, so the
        refusals are left out (reported). The reads write nothing and are no step; a step that is no action's call
        writes nothing (stutter).
        The forms over time (beside build's carry every, share and remain):
            stand one of (`EVERY <record> MUST stand in EXACTLY ONE OF <a>, <b>`): in every state each held record stands
              in exactly one of them;
            share (`Two <records> MUST NOT share a <term>`, the Term naming two fields): in every state no two held
              records carry both;
            field fixed (`The atom MUST NOT change a <record>'s <field>`): a held record keeps it across a step;
            as carried (`The atom MUST NOT normalize a <field>`): a record that enters carries the call's <field> as the
              call carries it;
            compared as carried (`The atom MUST compare two <field>s code point for code point`): every record a step
              records or changes carries the call's <field> itself, no other spelling of it.
        Its plants (TOGGLE_PLANTS_OF) are the page's own table, each named for a twin of the page whose fault it is."""
        record, term, keys, mfield, members, acts = tog
        R, RS, mf = sig(record), f"{sig(record)}s", ident(mfield)
        table = TOGGLE_PLANTS_OF.get(self.page.stem, {})
        if plant and plant not in table:
            raise SystemExit(f"--plant {plant}: one of {', '.join(table)}")
        forms = [
            ("stand one of", rf"EVERY {re.escape(record)} MUST stand in EXACTLY ONE OF (.+)\.$"),            # State 2
            ("field fixed", rf"The atom MUST NOT change an? {re.escape(record)}'s (.+?)\.$"),                 # Invariant 2.1 to 2.3
            ("as carried", r"The atom MUST NOT normalize an? ([\w ]+)\.$"),                                # Identity 2, 4
            ("compared as carried", r"The atom MUST compare two ([\w ]+?)s code point for code point\.$"),  # Identity 3, 5
        ]
        over_time = self.over_time(record, term, forms)
        hits = [lab for lab in (table.get(plant) or ()) if any(lab == x[1] for x in over_time)]
        if plant and not hits:
            raise SystemExit(f"--plant {plant}: the page has none of the rules it breaks ({', '.join(table[plant])})")
        planted = False

        def shapes(lab: str) -> tuple[str | None, list]:
            sh = self.shapes.get(lab, {}).get("shapes", [])
            i = next((k for k, x in enumerate(sh) if x["shape"] == "effect"), None)
            return (sh[i]["detail"].get("verb") if i is not None else None), (sh[i + 1:] if i is not None else [])

        # the fields: the key's two, the member field, an instant a step stamps from now (an Int), every other a value
        owners = self.field_owners()
        instants, values = [], list(keys)
        for a, br in acts.items():
            for lab in br.get("absent", []):
                verb, objs = shapes(lab)
                if verb == "stamp" and objs and objs[0]["shape"] == "field" \
                        and (objs[-1].get("detail") or {}).get("constant") in ("injected now", "now"):
                    instants.append(objs[0]["detail"]["field"])
        for f in owners:
            if f not in instants and f not in values and f != mfield:
                values.append(f)
        Fd = {f: ident(f) for f in values + instants}
        allf = [Fd[f] for f in values + instants] + [mf]
        AS = {a: f"{sig(a)}Step" for a in acts}
        self.report["record"] = (f"{record}, keyed by {term}, its {' and '.join(keys)} (Identity 1, Term {term}); stands in "
                                 f"{' or '.join(members)} (State 2)")
        fold = plant in ("mark-normalizes-item", "unmark-case-folded", "unmark-upsert-case-folded")

        L = [f"-- {self.page.stem.replace('-', '_')}_time.als: generated by tools/grace/alloy_time.py from {self.page}; do not edit.",
             f"-- The {record} records over time, each found by its {term} ({' and '.join(keys)}), the call each step made,",
             "-- one step per action that writes, and the page's rules over time as temporal assertions. Read the printer's",
             "-- docstring (build_toggle) for each form."]
        if plant:
            L.append(f"-- PLANTED FAULT: {plant} (against {', '.join(hits)}); not the page.")
        L += [f"module {self.page.stem.replace('-', '_')}_time", ""]
        L += [f"sig {sig(f)} {{}}" for f in values]
        L.append(f"abstract sig {sig(mfield)} {{}}")
        L.append(f"one sig {', '.join(sig(m) for m in members)} extends {sig(mfield)} {{}}")
        L.append("abstract sig Act {}")
        L.append(f"one sig {', '.join(AS.values())} extends Act {{}}")
        if instants:
            L.append("one sig Clock { var now: Int }   -- the injected now: one clock, never going back (Term now)")
        L.append("one sig Call {   -- the call each step made: its action and the fields it carries")
        L.append("  var did: lone Act,")
        L += [f"  var {Fd[k]}: lone {sig(k)}," for k in keys]
        L[-1] = L[-1].rstrip(",")
        L.append("}")
        if fold:
            L.append("one sig Fold {   -- PLANTED: a normalizer of each reference, folding two spellings to one")
            L += [f"  {Fd[k]}: {sig(k)} -> one {sig(k)}," for k in keys]
            L[-1] = L[-1].rstrip(",")
            L.append("}")
        L += ["", f"-- the {record}s the store may hold (slots); which are held is {RS} below", f"sig {R} {{"]
        L += [f"  var {Fd[f]}: lone {sig(f)}," for f in values]
        L += [f"  var {Fd[f]}: lone Int," for f in instants]
        L += [f"  var {mf}: set {sig(mfield)}", "}"]
        L.append(f"var sig {RS} in {R} {{}}                 -- the {record}s the store holds")
        L += ["", f"fact init {{ no {RS}" + (" and Clock.now >= 0" if instants else "") + " }"]
        if instants:
            L.append("fact clock { always Clock.now' >= Clock.now }")
        L.append("")
        L.append(f"pred keep[t: {R}] {{ " + " and ".join(f"t.{x}' = t.{x}" for x in allf) + " }")
        L.append(f"pred unchanged {{ {RS}' = {RS} and all t: {R} | keep[t] }}")
        L.append("pred stutter { no Call.did and unchanged }")
        L.append("")
        trans = ["stutter"]
        same = lambda p: " and ".join(f"{p}.{Fd[k]} = Call.{Fd[k]}" for k in keys)                       # noqa: E731
        folded = lambda p: " and ".join(f"Fold.{Fd[k]}[{p}.{Fd[k]}] = Fold.{Fd[k]}[Call.{Fd[k]}]" for k in keys)  # noqa: E731
        for a, br in acts.items():
            fn = ident(a)
            find = folded if (plant in ("unmark-case-folded", "unmark-upsert-case-folded") and "absent" not in br) else same
            if find is folded:
                planted = True
            # where no held record carries the call's two fields: what the absence's effects record
            rec = []
            for lab in br.get("absent", []):
                verb, objs = shapes(lab)
                for o in objs:
                    d = o.get("detail") or {}
                    if verb == "record" and o["shape"] == "input" and d.get("input") in Fd:
                        v = f"Call.{Fd[d['input']]}"
                        if plant == "mark-normalizes-item" and d["input"] == keys[-1]:
                            v, planted = f"Fold.{Fd[d['input']]}[{v}]", True
                        rec.append(f"r.{Fd[d['input']]}' = {v}")
                    elif verb == "stamp" and o["shape"] == "field" and d.get("field") in instants:
                        rec.append(f"r.{Fd[d['field']]}' = Clock.now")
                    elif verb == "stand" and o["shape"] == "member" and d.get("sets") == mfield:
                        rec.append(f"r.{mf}' = {sig(d['member'])}")
            absent_cond = f"no p: {RS} | {same('p')}"
            if plant == "remark-records-anew" and rec:
                absent_cond = f"no p: {RS} | {same('p')} and p.{mf} = {sig(members[0])}"
                planted = True
            if plant == "unmark-upsert-case-folded" and not rec:
                # the upsert: where none is found, one recorded in the member the call stands it in
                to_ = next((d["member"] for m in members for lab in br.get(m, []) for o in shapes(lab)[1]
                            if o["shape"] == "member" and (d := o.get("detail") or {}).get("sets") == mfield), None)
                rec = [f"r.{Fd[k]}' = Call.{Fd[k]}" for k in keys] + \
                      [f"r.{Fd[f]}' = Clock.now" for f in instants] + [f"r.{mf}' = {sig(to_)}"]
                absent_cond = f"no p: {RS} | {folded('p')}"
            if rec:
                given = {x.split("'")[0].split(".")[1] for x in rec}
                rec += [f"no r.{x}'" for x in allf if x not in given]
                absent = (f"(some r: {R} - {RS} |\n        " + " and\n        ".join(rec)
                          + f" and\n        {RS}' = {RS} + r and (all t: {R} - r | keep[t]))")
            else:
                absent = "unchanged"
            # where the held record carrying them stands in a member: the member its `stand` names
            arms, arm_members = [], []
            for m in members:
                to = None
                for lab in br.get(m, []):
                    verb, objs = shapes(lab)
                    if verb != "stand" or not objs or objs[-1]["shape"] != "member":
                        raise SystemExit(f"[{a}]: an effect on a {record} in {m} other than a stand ({lab})")
                    to = objs[-1]["detail"]["member"]
                if not to:
                    continue
                ch = [f"p.{mf}' = {sig(to)}"]
                kept = [x for x in allf if x != mf]
                if plant == "remark-fields-dropped" and "absent" in br:
                    ch.append(f"no p.{Fd[instants[0]]}'")
                    kept.remove(Fd[instants[0]])
                    planted = True
                if plant == "remark-restamps" and "absent" in br:
                    ch.append(f"p.{Fd[instants[0]]}' = Clock.now")
                    kept.remove(Fd[instants[0]])
                    planted = True
                if plant == "unmark-adds-status" and "absent" not in br:
                    ch[0] = f"p.{mf}' = p.{mf} + {sig(to)}"
                    planted = True
                if plant == "unmark-upsert-case-folded" and "absent" not in br:
                    ch += [f"p.{Fd[k]}' = Call.{Fd[k]}" for k in keys]
                    kept = [x for x in kept if x not in [Fd[k] for k in keys]]
                    planted = True
                ch += [f"p.{x}' = p.{x}" for x in kept]
                ch += [f"{RS}' = {RS}", f"(all t: {R} - p | keep[t])"]
                if plant == "unmark-removes" and "absent" not in br:
                    ch = [f"{RS}' = {RS} - p", f"(all t: {R} | keep[t])"]
                    planted = True
                arms.append(f"(p.{mf} = {sig(m)} and\n          " + " and\n          ".join(ch) + ")")
                arm_members.append(m)
                self.report["steps"].append(f"{a}: the {record} the call's {term} addresses, in {m}, stands in {to}")
            found = " or\n         ".join(arms) if arms else "unchanged"
            others = " and ".join(f"p.{mf} != {sig(m)}" for m in arm_members)
            body = (f"pred {fn} {{\n  Call.did = {AS[a]} and " + " and ".join(f"some Call.{Fd[k]}" for k in keys)
                    + f" and\n  (({absent_cond}) implies\n      {absent}\n   else (some p: {RS} | {find('p')} and\n        "
                    + (f"(({found})\n         or (({others}) and unchanged)))" if arms else "unchanged)") + ")\n}")
            L.append(body)
            trans.append(fn)
            if rec:
                self.report["steps"].append(f"{a}: where no {record} carries the call's {term}, records one")
            gl = [g["label"] if isinstance(g, dict) else g for g in self.group[a].get("guard", [])]
            if gl:
                self.report["guards left out"].append(f"{a}: {', '.join(gl)} (a blank, over-long or malformed reference "
                                                      "is no value of the model)")
        L.append("")
        L.append("fact transitions { always (" + "\n  or ".join(trans) + ") }")
        L.append("")

        # the rules over time
        checks = []
        for kind, lab, arg, t in over_time:
            L.append(f"-- {lab}: {t}")
            a = None
            if kind == "carry every":
                fs = [re.sub(r"^an? ", "", f) for f in self.words_list(arg)]
                xs = [mf if f == mfield else Fd.get(f) for f in fs]
                if None in xs:
                    L.pop(); self.report["unstated"].append(f"{lab}: a field the model does not carry"); continue
                L.append(f"-- In every state, every {record} the store holds carries each of these fields.")
                a = f"always all r: {RS} | " + " and ".join(f"some r.{x}" for x in xs)
            elif kind == "stand one of":
                ms = [x.strip() for x in arg.split(",")]
                if sorted(ms) != sorted(members):
                    L.pop(); self.report["unstated"].append(f"{lab}: not the members of the {mfield}"); continue
                L.append(f"-- In every state, every {record} the store holds stands in exactly one of {', '.join(ms)}.")
                a = f"always all r: {RS} | one r.{mf} and r.{mf} in {' + '.join(sig(m) for m in ms)}"
            elif kind == "share":
                f = arg if isinstance(arg, str) else arg[-1]
                xs = [Fd[k] for k in keys] if f == term else [Fd.get(f)]
                if None in xs:
                    L.pop(); self.report["unstated"].append(f"{lab}: {f} is no field the model carries"); continue
                L.append(f"-- In every state, no two {record}s the store holds carry one {f}"
                         + (f" (Term {term}: its {' and '.join(keys)})." if f == term else "."))
                a = f"always all a, b: {RS} | a != b implies not (" + " and ".join(f"a.{x} = b.{x}" for x in xs) + ")"
            elif kind == "field fixed":
                x = Fd.get(arg)
                if not x:
                    L.pop(); self.report["unstated"].append(f"{lab}: {arg} is no field the model carries"); continue
                L.append(f"-- A {record} the store holds in two states one after the other keeps its {arg}.")
                a = f"always all r: {RS} & {RS}' | r.{x}' = r.{x}"
            elif kind == "as carried":
                if arg not in keys:
                    L.pop(); self.report["unstated"].append(f"{lab}: {arg} is no field a call carries"); continue
                L.append(f"-- A {record} that enters the store carries the call's {arg} as the call carries it.")
                a = f"always all r: {RS}' - {RS} | r.{Fd[arg]}' = Call.{Fd[arg]}"
            elif kind == "compared as carried":
                if arg not in keys:
                    L.pop(); self.report["unstated"].append(f"{lab}: {arg} is no field a call carries"); continue
                L.append(f"-- Every {record} a step records or changes carries the call's {arg} itself, no other spelling "
                         "of it.")
                a = f"always all r: {RS}' | not (r in {RS} and keep[r]) implies r.{Fd[arg]}' = Call.{Fd[arg]}"
            elif kind == "remain":
                L.append(f"-- No {record} the store holds leaves it.")
                a = f"always {RS} in {RS}'"
            if a is None:
                L.pop(); self.report["unstated"].append(f"{lab}: no form"); continue
            L.append(f"assert {sig(lab)} {{ {a} }}")
            checks.append(sig(lab))
            self.report["stated"].append(f"{lab}: {t}")
            L.append("")
        bound_ = f"for {scope} but 5 Int, {steps} steps"
        for c in checks:
            L.append(f"check {c} {bound_}")
        first, other = sig(members[0]), sig(members[-1])
        L.append(f"run SomeTakenBack {{ eventually some r: {RS} | r.{mf} = {first} and once (r in {RS} and r.{mf} = "
                 f"{other}) }} {bound_}")
        self.report["checks"] = checks
        if plant and not planted:
            raise SystemExit(f"--plant {plant}: no step of this page takes it")
        return "\n".join(L) + "\n"

    def toggle_plants(self) -> list[tuple[str, str, list[str]]]:
        """The plants a page of build_toggle takes (TOGGLE_PLANTS_OF), each with the label of the first rule it breaks
        and the checks of the rules it breaks that the page's model states."""
        out = []
        for p, labs in TOGGLE_PLANTS_OF.get(self.page.stem, {}).items():
            saved = json.dumps(self.report)
            try:
                self.build(p, 8, 4)
                stated = [x.split(":")[0] for x in self.report["stated"]]
            except SystemExit:
                continue
            finally:
                self.report = json.loads(saved)
            hit = [lab for lab in labs if lab in stated]
            if hit:
                out.append((p, hit[0], [sig(x) for x in hit]))
        return out


    # ---- a record set and moved, or taken out, by its key of one field (added by `proof: generated checks for Due Date`) --
    def read_upsert(self):
        """A page whose record is identified by one of its own fields (`The atom MUST identify a due date by the item
        reference`), which no host allocates, and whose every writing action's effect is one of (Due Date Operation 5, 6,
        9): `IF no <record> EXISTS for the <key> THEN [A] MUST record EXACTLY ONE <record> carrying the <key> AND the
        <field> the call carries`; `IF a <record> EXISTS for the <key> AND the <record>'s <field> DOES NOT EQUAL the
        <field> the call carries THEN [A] MUST replace the <record>'s <field> with the <field> the call carries`; `[A] MUST
        take out the <record> carrying the <key>`. Answers (record, key, field, each writing action's effects by kind, the
        refusal of a value not in a set of the page's: (input, bound, rule) or None), else None. No earlier page writes
        so, so they print as before."""
        idm = next((m for lab, t in self.rules.items() if lab.startswith("Identity")
                    and (m := re.match(r"The atom MUST identify an? (.+?) by the (.+?)\.$", t))), None)
        if not idm or "'s " in idm.group(2) or any(re.match(r"The host MUST allocate", t) for t in self.rules.values()):
            return None
        record, key = idm.groups()
        if key not in self.field_owners():
            return None

        def exists(c: dict) -> bool | None:   # (no) <record> EXISTS for the <key>, the call's own; whether negated
            ex = c.get("exists") or []
            if len(ex) != 2 or ex[1].get("shape") != "input" or (ex[1].get("detail") or {}).get("input") != key:
                return None
            m = re.fullmatch(rf"(no|an?) {re.escape(record)}", ex[0].get("text", ""))
            return (m.group(1) == "no") if m else None
        field, acts = None, {}
        for a, g in self.group.items():
            if not isinstance(g, dict) or not g.get("effect"):
                continue
            br: dict[str, list[str]] = {}
            for e in g["effect"]:
                lab = e["label"] if isinstance(e, dict) else e
                r = self.shapes.get(lab, {})
                c = r.get("cond") or {}
                sh = r.get("shapes") or []
                i = next((k for k, x in enumerate(sh) if x["shape"] == "effect"), None)
                if i is None:
                    return None
                verb, objs = sh[i]["detail"].get("verb"), sh[i + 1:]
                xs = c.get("and") or []
                if exists(c) is True and verb == "record" and objs and objs[0]["shape"] == "lookup" \
                        and (objs[0].get("detail") or {}).get("new") and len(objs) == 3 \
                        and [(o["shape"], (o.get("detail") or {}).get("input")) for o in objs[1:2]] == [("input", key)] \
                        and objs[2]["shape"] == "input":
                    f = objs[2]["detail"]["input"]
                    if field not in (None, f):
                        return None
                    field = f
                    br.setdefault("absent", []).append(lab)
                elif len(xs) == 2 and exists(xs[0]) is False and xs[1].get("cmp") == "NotEquals" and verb == "replace" \
                        and len(objs) == 2 and objs[0]["shape"] == "field" \
                        and (objs[0].get("detail") or {}).get("which") == "addressed" \
                        and objs[1]["shape"] == "input" and objs[1]["detail"].get("input") == objs[0]["detail"].get("field"):
                    f = objs[0]["detail"]["field"]
                    if field not in (None, f):
                        return None
                    field = f
                    br.setdefault("replace", []).append(lab)
                elif not c and verb == "take out" and len(objs) == 1 and objs[0]["shape"] == "lookup" \
                        and set((objs[0].get("detail") or {}).get("filter") or {}) == {"carrying"} \
                        and ((objs[0]["detail"]["filter"]["carrying"].get("detail") or {}).get("input") == key):
                    br.setdefault("take", []).append(lab)
                else:
                    return None
            acts[a] = br
        if not acts or not field:
            return None
        # `IF the <field> ... IS NOT IN the <bound> THEN [A] MUST answer <refusal>` (Due Date Operation 3): the one
        # refusal the model's values can carry, a set of them (Term date range: the due days that are dates of it)
        within = None
        for a in acts:
            for g in self.group[a].get("guard", []):
                lab = g["label"] if isinstance(g, dict) else g
                c = self.shapes.get(lab, {}).get("cond") or {}
                for arm in (c.get("or") or [c]):
                    if arm.get("cmp") == "NotIn" and (arm.get("left") or {}).get("shape") == "input" \
                            and arm["left"]["detail"].get("input") == field \
                            and (arm.get("right") or {}).get("shape") == "constant" and arm["right"]["detail"].get("bound"):
                        within = (field, arm["right"]["detail"]["bound"], lab)
        return record, key, field, acts, within

    def build_upsert(self, plant: str | None, steps: int, scope: int, ups) -> str:
        """The time model of a record set, moved and taken out by its key of one field (Due Date: a due date by its item
        reference, its due day set and moved by [Set], the due date taken out by [Clear]): the record by its Identity
        rule, each field a value, the call each step made (its action and the values it carries), and where a refusal
        reads a set of the page's (`the due day IS NOT IN the date range`, Operation 3), that set as the values of the
        field it holds (a subset signature). One step per writing action, printed from its effects (upsert_of in
        lower_actions.py reads them the same way):
            where no held record carries the call's key (`IF no <record> EXISTS for the <key> THEN ... record`): one
              recorded carrying the call's key and field;
            where the held record carrying it holds another value of the field (`... DOES NOT EQUAL ... THEN ... replace
              the <record>'s <field> with the <field> the call carries`): the call's, every other field kept; where it
              holds the call's: nothing (the page's frame, Operation 7);
            `take out the <record> carrying the <key>`: the held record carrying the call's key leaves the store; where
              none does, nothing;
            a call whose field is not in the set its refusal reads writes nothing (Operation 3).
        Every other refusal is left out (reported): a blank, over-long or malformed value is no value of the model. The
        reads write nothing and are no step; a step that is no action's call writes nothing (stutter).
        The forms over time (beside build's carry every and share): field fixed, as carried and compared as carried
        (build_toggle's), and held in (`The atom MUST NOT hold a <field> that IS NOT IN the <bound>`): in every state
        every held record's field is in the set. Its plants (UPSERT_PLANTS_OF) are the page's own table, each named for
        the rule it breaks."""
        record, key, field, acts, within = ups
        R, RS = sig(record), f"{sig(record)}s"
        table = UPSERT_PLANTS_OF.get(self.page.stem, {})
        if plant and plant not in table:
            raise SystemExit(f"--plant {plant}: one of {', '.join(table)}")
        forms = [
            ("field fixed", rf"The atom MUST NOT change an? {re.escape(record)}'s (.+?)\.$"),                 # Invariant 2.1
            ("as carried", r"The atom MUST NOT normalize an? ([\w ]+)\.$"),                                # Identity 2
            ("compared as carried", r"The atom MUST compare two ([\w ]+?)s code point for code point\.$"),  # Identity 3
            ("held in", r"The atom MUST NOT hold an? ([\w ]+?) that IS NOT IN the ([\w ]+?)\.$"),          # Invariant 3.1
        ]
        over_time = self.over_time(record, key, forms)
        hits = [lab for lab in (table.get(plant) or ()) if any(lab == x[1] for x in over_time)]
        if plant and not hits:
            raise SystemExit(f"--plant {plant}: the page has none of the rules it breaks ({', '.join(table[plant])})")
        planted = False
        values = [key, field] + [f for f in self.field_owners() if f not in (key, field)]
        Fd = {f: ident(f) for f in values}
        allf = [Fd[f] for f in values]
        AS = {a: f"{sig(a)}Step" for a in acts}
        WS = sig(within[1]) if within else None
        self.report["record"] = f"{record}, keyed by {key} (Identity 1); {field} set and moved by the call"
        fold = plant in ("set-normalizes-reference", "set-compares-normalized", "set-rekeys")

        L = [f"-- {self.page.stem.replace('-', '_')}_time.als: generated by tools/grace/alloy_time.py from {self.page}; do not edit.",
             f"-- The {record} records over time, each found by its {key}, the call each step made, one step per action",
             "-- that writes, and the page's rules over time as temporal assertions. Read the printer's docstring",
             "-- (build_upsert) for each form."]
        if plant:
            L.append(f"-- PLANTED FAULT: {plant} (against {', '.join(hits)}); not the page.")
        L += [f"module {self.page.stem.replace('-', '_')}_time", ""]
        L += [f"sig {sig(f)} {{}}" for f in values]
        if within:
            L.append(f"sig {WS} in {sig(field)} {{}}   -- Term {within[1]}: the {field}s that are in it ({within[2]})")
        L.append("abstract sig Act {}")
        L.append(f"one sig {', '.join(AS.values())} extends Act {{}}")
        L.append("one sig Call {   -- the call each step made: its action and the values it carries")
        L.append("  var did: lone Act,")
        L += [f"  var {Fd[f]}: lone {sig(f)}," for f in (key, field)]
        L[-1] = L[-1].rstrip(",")
        L.append("}")
        if fold:
            L.append(f"one sig Fold {{   -- PLANTED: a normalizer of the {key}, folding two spellings to one")
            L.append(f"  {Fd[key]}: {sig(key)} -> one {sig(key)}")
            L.append("}")
        L += ["", f"-- the {record}s the store may hold (slots); which are held is {RS} below", f"sig {R} {{"]
        L += [f"  var {Fd[f]}: lone {sig(f)}," for f in values]
        L[-1] = L[-1].rstrip(",")
        L += ["}", f"var sig {RS} in {R} {{}}                 -- the {record}s the store holds", "", f"fact init {{ no {RS} }}", ""]
        L.append(f"pred keep[t: {R}] {{ " + " and ".join(f"t.{x}' = t.{x}" for x in allf) + " }")
        L.append(f"pred unchanged {{ {RS}' = {RS} and all t: {R} | keep[t] }}")
        L.append("pred stutter { no Call.did and unchanged }")
        L.append("")
        trans = ["stutter"]
        same = f"p.{Fd[key]} = Call.{Fd[key]}"
        folded = f"Fold.{Fd[key]}[p.{Fd[key]}] = Fold.{Fd[key]}[Call.{Fd[key]}]"
        for a, br in acts.items():
            fn = f"{ident(a)}_call"   # (`set` is Alloy's own word)
            find = same
            if plant == "set-compares-normalized" and "absent" in br:
                find, planted = folded, True
            carries = [f"some Call.{Fd[key]}"] + ([f"some Call.{Fd[field]}"] if "absent" in br or "replace" in br else [])
            if "take" in br:
                body = (f"pred {fn} {{\n  Call.did = {AS[a]} and " + " and ".join(carries)
                        + f" and\n  ((no p: {RS} | {find}) implies unchanged\n"
                        + f"   else (some p: {RS} | {find} and {RS}' = {RS} - p and (all t: {R} | keep[t])))\n}}")
                self.report["steps"].append(f"{a}: the {record} the call's {key} addresses leaves the store "
                                            f"({', '.join(br['take'])})")
            else:
                kv = f"Call.{Fd[key]}"
                if plant == "set-normalizes-reference":
                    kv, planted = f"Fold.{Fd[key]}[{kv}]", True
                rec = [f"r.{Fd[key]}' = {kv}", f"r.{Fd[field]}' = Call.{Fd[field]}"] + \
                      [f"no r.{Fd[f]}'" for f in values if f not in (key, field)]
                absent_cond = f"no p: {RS} | {find}"
                if plant == "set-records-anew":
                    absent_cond, planted = "some Call.did", True
                ch = [f"p.{Fd[field]}' = Call.{Fd[field]}"]
                kept = [x for x in allf if x != Fd[field]]
                if plant == "set-moves-to-no-day":
                    ch, planted = [f"no p.{Fd[field]}'"], True
                if plant == "set-rekeys":
                    ch.append(f"p.{Fd[key]}' = Fold.{Fd[key]}[Call.{Fd[key]}]")
                    kept.remove(Fd[key])
                    planted = True
                ch += [f"p.{x}' = p.{x}" for x in kept] + [f"{RS}' = {RS}", f"(all t: {R} - p | keep[t])"]
                moved = f"(p.{Fd[field]} != Call.{Fd[field]} and\n          " + " and\n          ".join(ch) + ")"
                inner = (f"(({absent_cond}) implies\n      (some r: {R} - {RS} |\n        " + " and\n        ".join(rec)
                         + f" and\n        {RS}' = {RS} + r and (all t: {R} - r | keep[t]))\n"
                         + f"   else (some p: {RS} | {find} and\n        ((p.{Fd[field]} = Call.{Fd[field]} and unchanged) or\n         "
                         + moved + ")))")
                if within and plant != "set-range-unchecked":
                    inner = f"((Call.{Fd[field]} not in {WS}) implies unchanged\n   else {inner})"
                elif within:
                    planted = True
                body = f"pred {fn} {{\n  Call.did = {AS[a]} and " + " and ".join(carries) + f" and\n  {inner}\n}}"
                self.report["steps"].append(f"{a}: where no {record} carries the call's {key}, records one carrying the "
                                            f"call's {key} and {field} ({', '.join(br.get('absent', []))})")
                self.report["steps"].append(f"{a}: where the {record} carrying it holds another {field}, the call's "
                                            f"({', '.join(br.get('replace', []))}); where it holds the call's, nothing")
                if within:
                    self.report["steps"].append(f"{a}: a call whose {field} is not in the {within[1]} writes nothing "
                                                f"({within[2]})")
            L.append(body)
            trans.append(fn)
            gl = [g["label"] if isinstance(g, dict) else g for g in self.group[a].get("guard", [])]
            gl = [x for x in gl if not within or x != within[2]]
            if gl:
                self.report["guards left out"].append(f"{a}: {', '.join(gl)} (a blank, over-long or malformed value "
                                                      "is no value of the model)")
        L.append("")
        L.append("fact transitions { always (" + "\n  or ".join(trans) + ") }")
        L.append("")

        # the rules over time
        checks = []
        for kind, lab, arg, t in over_time:
            L.append(f"-- {lab}: {t}")
            a = None
            if kind == "carry every":
                fs = [re.sub(r"^an? ", "", f) for f in self.words_list(arg)]
                xs = [Fd.get(f) for f in fs]
                if None in xs:
                    L.pop(); self.report["unstated"].append(f"{lab}: a field the model does not carry"); continue
                L.append(f"-- In every state, every {record} the store holds carries each of these fields.")
                a = f"always all r: {RS} | " + " and ".join(f"some r.{x}" for x in xs)
            elif kind == "share":
                f = arg if isinstance(arg, str) else arg[-1]
                if f not in Fd:
                    L.pop(); self.report["unstated"].append(f"{lab}: {f} is no field the model carries"); continue
                L.append(f"-- In every state, no two {record}s the store holds carry one {f}.")
                a = f"always all a, b: {RS} | a != b implies a.{Fd[f]} != b.{Fd[f]}"
            elif kind == "field fixed":
                if arg not in Fd:
                    L.pop(); self.report["unstated"].append(f"{lab}: {arg} is no field the model carries"); continue
                L.append(f"-- A {record} the store holds in two states one after the other keeps its {arg}.")
                a = f"always all r: {RS} & {RS}' | r.{Fd[arg]}' = r.{Fd[arg]}"
            elif kind == "as carried":
                if arg != key:
                    L.pop(); self.report["unstated"].append(f"{lab}: {arg} is no field a call carries"); continue
                L.append(f"-- A {record} that enters the store carries the call's {arg} as the call carries it.")
                a = f"always all r: {RS}' - {RS} | r.{Fd[arg]}' = Call.{Fd[arg]}"
            elif kind == "compared as carried":
                if arg != key:
                    L.pop(); self.report["unstated"].append(f"{lab}: {arg} is no field a call carries"); continue
                L.append(f"-- Every {record} a step records or changes carries the call's {arg} itself, no other spelling "
                         "of it.")
                a = f"always all r: {RS}' | not (r in {RS} and keep[r]) implies r.{Fd[arg]}' = Call.{Fd[arg]}"
            elif kind == "held in":
                f, b = arg
                if not within or (f, b) != within[:2]:
                    L.pop(); self.report["unstated"].append(f"{lab}: {b} is no set the model carries"); continue
                L.append(f"-- In every state, every {record} the store holds carries a {f} in the {b}.")
                a = f"always all r: {RS} | r.{Fd[f]} in {WS}"
            if a is None:
                L.pop(); self.report["unstated"].append(f"{lab}: no form"); continue
            L.append(f"assert {sig(lab)} {{ {a} }}")
            checks.append(sig(lab))
            self.report["stated"].append(f"{lab}: {t}")
            L.append("")
        bound_ = f"for {scope} but 5 Int, {steps} steps"
        for c in checks:
            L.append(f"check {c} {bound_}")
        L.append(f"run SomeMovedThenTakenOut {{ eventually (some r: {RS} & {RS}' | r.{Fd[field]}' != r.{Fd[field]} and "
                 f"eventually r not in {RS}) }} {bound_}")
        self.report["checks"] = checks
        if plant and not planted:
            raise SystemExit(f"--plant {plant}: no step of this page takes it")
        return "\n".join(L) + "\n"

    def upsert_plants(self) -> list[tuple[str, str, list[str]]]:
        """The plants a page of build_upsert takes (UPSERT_PLANTS_OF), each with the label of the first rule it breaks
        and the checks of the rules it breaks that the page's model states."""
        out = []
        for p, labs in UPSERT_PLANTS_OF.get(self.page.stem, {}).items():
            saved = json.dumps(self.report)
            try:
                self.build(p, 8, 4)
                stated = [x.split(":")[0] for x in self.report["stated"]]
            except SystemExit:
                continue
            finally:
                self.report = json.loads(saved)
            hit = [lab for lab in labs if lab in stated]
            if hit:
                out.append((p, hit[0], [sig(x) for x in hit]))
        return out

    # ---- Deletion Record's form (unit `proof: generated checks for Deletion Record`) ---------------------------------
    def read_once(self):
        """A page whose record is identified by two of its own fields named one by one (`The atom MUST identify a
        deletion record by the destroyed pattern and the destroyed id`), which no host allocates, and whose one writing
        action records it once (`[A] MUST record EXACTLY ONE <record> per successful call, carrying the call's <f>, ...
        and <f>`, beside `[A] MUST stamp <field> from the injected now`) and refuses a call for a key a record already
        carries (`IF a <record> EXISTS for the <f1> and the <f2> THEN [A] MUST answer <refusal>`). Answers (record, the
        key's two fields, the writing action, the carried fields as (field, input), the stamped field, the labels of its
        record, stamp and duplicate rules, and the refusal of a value not in a set of the page's: (field, set, rule) or
        None), else None. No earlier page writes so, so they print as before."""
        idm = next((m for lab, t in self.rules.items() if lab.startswith("Identity")
                    and (m := re.match(r"The atom MUST identify an? (.+?) by the ([\w ]+?) and the ([\w ]+?)\.$", t))), None)
        if not idm or any(re.match(r"The host MUST allocate", t) for t in self.rules.values()):
            return None
        record, k1, k2 = idm.groups()
        owners = self.field_owners()
        if k1 not in owners or k2 not in owners:
            return None
        def verbs(g) -> set:
            out = set()
            for e in g.get("effect") or []:
                sh = self.shapes.get(e["label"] if isinstance(e, dict) else e, {}).get("shapes") or []
                out |= {x["detail"].get("verb") for x in sh if x["shape"] == "effect"}
            return out
        # (a read's `order` of its answer, List Destroyed's Operation 16, writes nothing)
        writers = [(a, g) for a, g in self.group.items() if isinstance(g, dict) and verbs(g) - {"order"}]
        if len(writers) != 1:
            return None
        act, g = writers[0]
        carried, stamped, rec_lab, stamp_lab = None, None, None, None
        for e in g["effect"]:
            lab = e["label"] if isinstance(e, dict) else e
            r = self.shapes.get(lab, {})
            sh = r.get("shapes") or []
            i = next((k for k, x in enumerate(sh) if x["shape"] == "effect"), None)
            if i is None or r.get("cond"):
                return None
            verb, objs = sh[i]["detail"].get("verb"), sh[i + 1:]
            if verb == "record" and objs and objs[0]["shape"] == "lookup" and (objs[0].get("detail") or {}).get("new") \
                    and (objs[0]["detail"].get("quant") == "one") and len(objs) > 2 \
                    and all(o["shape"] == "input" for o in objs[1:]):
                carried = [((o["detail"].get("field") or o["detail"]["input"]), o["detail"]["input"]) for o in objs[1:]]
                rec_lab = lab
            elif verb == "stamp" and len(objs) == 2 and objs[0]["shape"] == "field" \
                    and (objs[1].get("detail") or {}).get("constant") == "injected now":
                stamped, stamp_lab = objs[0]["detail"]["field"], lab
            else:
                return None
        if not carried or not stamped or any(f not in owners for f, _ in carried) or {k1, k2} - {f for f, _ in carried}:
            return None
        dup = None
        for x in g.get("guard", []):
            lab = x["label"] if isinstance(x, dict) else x
            ex = (self.shapes.get(lab, {}).get("cond") or {}).get("exists") or []
            parts = ((ex[1].get("detail") or {}).get("parts") or {}) if len(ex) == 2 and ex[1].get("shape") == "key" else {}
            if ex and re.fullmatch(rf"an? {re.escape(record)}", ex[0].get("text", "")) and sorted(parts) == sorted([k1, k2]):
                dup = lab
        if not dup:
            return None
        # `IF authority kind IS NOT IN the recognized kinds THEN [A] MUST answer invalid-request` (Operation 7): the one
        # refusal the model's values can carry, a set of them
        within = None
        for x in g.get("guard", []):
            lab = x["label"] if isinstance(x, dict) else x
            c = self.shapes.get(lab, {}).get("cond") or {}
            for arm in (c.get("or") or [c]):
                if arm.get("cmp") == "NotIn" and (arm.get("left") or {}).get("shape") == "input" \
                        and (arm.get("right") or {}).get("shape") == "derived" and (arm["right"].get("detail") or {}).get("term"):
                    f = next((f for f, i in carried if i == arm["left"]["detail"].get("input")), None)
                    if f:
                        within = (f, arm["right"]["detail"]["term"], lab)
        return record, (k1, k2), act, carried, stamped, (rec_lab, stamp_lab, dup), within

    def build_once(self, plant: str | None, steps: int, scope: int, once) -> str:
        """The time model of a record recorded once and kept forever, by its key of two fields (Deletion Record: a
        deletion record by its destroyed pattern and destroyed id, recorded by [Record Destruction], changed and taken
        out by nothing): the record by its Identity rule, each field a value and the stamped one an Int off one clock
        that never goes back (Term now), the call each step made (its action, the values it carries, an instant a caller
        may supply beside them, and the inputs it supplies beside the ones its signature names: Invariant 3.2's words),
        and whether the database refuses the step's write (Operation 10's words, Execution Contract Read 4). One step for
        the writing action, printed from its rules:
            where a held record carries the call's two key fields (`IF a <record> EXISTS for the <f1> and the <f2> THEN
              ... answer duplicate`): nothing;
            where the call's value is not in the set its refusal reads (`IF <field> IS NOT IN the <set>`): nothing;
            where the call supplies an input beside the ones Invariant 3.2 names (`IF a [A] call supplies an input beside
              ... THEN [A] MUST answer invalid-request`): nothing;
            where the database refuses the write (`IF the database refuses the write THEN [A] MUST answer
              storage-failure`): nothing;
            else one record enters carrying each value the call carries in its field (`record EXACTLY ONE <record> ...,
              carrying the call's ...`), the clock's reading in the stamped one (`stamp <field> from the injected now`),
              and nothing beside them.
        Every other refusal is left out (reported): a blank, over-long or malformed value is no value of the model, and a
        call carrying none of a field writes nothing. The reads write nothing and are no step.
        The forms over time: carry every (build's); fields fixed (`A recorded <record>'s fields MUST NOT change`, `The
        atom MUST NOT offer a change action`): a record held in two states one after the other keeps every field;
        remain (`The atom MUST NOT remove [a recorded] <record> [from the database]`, `... purge ...`, `The atom MUST NOT
        offer a removal action`): no held record leaves the store; share two (`Two <records> MUST NOT share a <f1> and a
        <f2>`): no two held records carry both; second (`The database MUST NOT commit a write recording a second <record>
        for one <f1> and one <f2>`): a record that enters carries a pair no held record carries; as carried (`The atom
        MUST NOT interpret a <field>`, `The atom MUST NOT trim | normalize | case-fold a string input`): a record that
        enters carries the call's value itself; compared as carried (`The atom MUST compare a string input byte for
        byte`): a record that enters carries the call's key fields themselves; held in (`The atom MUST NOT record a
        <record> whose <field> IS NOT IN the <set>`); carries a value (`EVERY <record>'s <field> MUST stand as a value
        that DOES NOT EQUAL blank`); the clock's (`[A] MUST NOT accept a caller-supplied <stamped field>`): a record that
        enters carries the clock's reading; nothing beside (`A <record> MUST NOT carry a field beside ...`, `A <record>
        MUST NOT carry a payload of the destroyed record`): no held record carries a value beside its fields; refused
        beside (Invariant 3.2) and refused write (Operation 10): such a step leaves the store as it was. Its plants
        (ONCE_PLANTS_OF) are the page's own table, each named for its twin and the rules it breaks."""
        record, keys, act, carried, stamped, (rec_lab, stamp_lab, dup), within = once
        R, RS = sig(record), f"{sig(record)}s"
        table = ONCE_PLANTS_OF.get(self.page.stem, {})
        if plant and plant not in table:
            raise SystemExit(f"--plant {plant}: one of {', '.join(table)}")
        Rr = re.escape(record)
        forms = [
            ("fields fixed", rf"A recorded {Rr}'s fields MUST NOT change\.$"),                               # Invariant 1.1
            ("fields fixed", r"The atom MUST NOT offer a change action\.$"),                                  # Operation 22
            ("remain", rf"The atom MUST NOT (?:remove|purge) an? (?:recorded )?{Rr}(?: from the database)?\.$"),  # Inv 1.2, State 3
            ("remain", r"The atom MUST NOT offer a removal action\.$"),                                       # Operation 23
            ("share two", rf"Two {Rr}s MUST NOT share an? ([\w ]+?) and an? ([\w ]+?)\.$"),                    # Invariant 2.1
            ("second", rf"The database MUST NOT commit a write recording a second {Rr} for one ([\w ]+?) and one ([\w ]+?)\.$"),
            ("as carried", r"The atom MUST NOT interpret an? ([\w ]+)\.$"),                                   # Identity 2 to 5
            ("as carried", r"The atom MUST NOT (trim|normalize|case-fold) a string input\.$"),                  # String 2 to 4
            ("compared as carried", r"The atom MUST compare a string input byte for byte\.$"),                 # String 1
            ("held in", rf"The atom MUST NOT record an? {Rr} whose ([\w ]+?) IS NOT IN the ([\w ]+?)\.$"),      # Invariant 4.1
            ("carries a value", rf"EVERY {Rr}'s ([\w ]+?) MUST stand as a value that DOES NOT EQUAL blank\.$"),  # Inv 4.2, 4.3
            ("clock", rf"\[{re.escape(act)}\] MUST NOT accept a caller-supplied ([\w ]+?)\.$"),                # Clock dependence 2
            ("nothing beside", rf"An? {Rr} MUST NOT carry a field beside (.+?)\.$"),                           # State 4
            ("nothing beside", rf"An? {Rr} MUST NOT carry a payload of the destroyed record\.$"),              # Invariant 3.1
            ("refused beside", rf"IF an? \[{re.escape(act)}\] call supplies an input beside (.+?) THEN \[{re.escape(act)}\] "
                               r"MUST answer [\w-]+\.$"),                                                       # Invariant 3.2
            ("refused write", rf"IF the database refuses the write THEN \[{re.escape(act)}\] MUST answer [\w-]+\.$"),  # Operation 10
        ]
        over_time = self.over_time(record, keys[0], forms)
        # (the record's key is its two fields, named one by one, so the key forms of build, which read one key word, do
        # not apply: `share` is the two fields' `share two`)
        share2 = rf"Two {Rr}s MUST NOT share an? ([\w ]+?) and an? ([\w ]+?)\.$"
        over_time = [("share two", lab, re.match(share2, t).groups(), t) if kind == "share" and re.match(share2, t)
                     else (kind, lab, arg, t) for kind, lab, arg, t in over_time if kind != "share" or re.match(share2, t)]
        hits = [lab for lab in (table.get(plant) or ()) if any(lab == x[1] for x in over_time)]
        if plant and not hits:
            raise SystemExit(f"--plant {plant}: the page has none of the rules it breaks ({', '.join(table[plant])})")
        planted = False
        values = [f for f, _ in carried]
        allfields = [f for f in self.field_owners() if self.field_owners()[f].lower() == record]
        Fd = {f: ident(f) for f in allfields}
        if stamped not in Fd or any(f not in Fd for f in values):
            raise SystemExit("build_once: a carried or stamped field is no field of the record")
        WS = sig(within[1]) if within else None
        AS = f"{sig(act)}Step"
        k1, k2 = keys
        self.report["record"] = (f"{record}, keyed by the {k1} and the {k2} (Identity 1); recorded once by {act}, "
                                 f"never changed or taken out")
        fold_of = {"id-normalized": "destroyed id", "authority-ref-trimmed": "authority reference",
                   "actor-ref-case-folded": "actor reference", "pattern-case-folded": "destroyed pattern"}
        fold = fold_of.get(plant) if plant else None

        L = [f"-- {self.page.stem.replace('-', '_')}_time.als: generated by tools/grace/alloy_time.py from {self.page}; do not edit.",
             f"-- The {record} records over time, each found by its {k1} and {k2}, the call each step made, one step for",
             "-- the action that writes, and the page's rules over time as temporal assertions. Read the printer's docstring",
             "-- (build_once) for each form."]
        if plant:
            L.append(f"-- PLANTED FAULT: {plant} (against {', '.join(hits)}); not the page.")
        L += [f"module {self.page.stem.replace('-', '_')}_time", ""]
        L += [f"sig {sig(f)} {{}}" for f in values]
        if within:
            L.append(f"sig {WS} in {sig(within[0])} {{}}   -- Term {within[1]}: the {within[0]}s that are in it ({within[2]})")
        L.append("sig Beside {}   -- a value of an input or a field beside the ones the page names (Invariant 3.2, State 4)")
        L.append("abstract sig Act {}")
        L.append(f"one sig {AS}" + (", PurgeStep" if plant == "purge-tombstone" else "") + " extends Act {}")
        L.append("one sig Call {   -- the call each step made: its action, the values it carries, an instant a caller may")
        L.append("                 -- supply beside them, and the inputs it supplies beside the ones its signature names")
        L.append("  var did: lone Act,")
        L += [f"  var {Fd[f]}: lone {sig(f)}," for f in values]
        L.append(f"  var {Fd[stamped]}: lone Int,")
        L.append("  var beside: set Beside")
        L.append("}")
        L.append("var lone sig Refused {}   -- the database refuses the step's write (Execution Contract Read 4)")
        L.append("one sig Clock { var now: Int }   -- the injected now: one clock, never going back")
        if fold:
            L.append(f"one sig Fold {{   -- PLANTED: a normalizer of the {fold}, folding two spellings to one")
            L.append(f"  {Fd[fold]}: {sig(fold)} -> one {sig(fold)}")
            L.append("}")
        L += ["", f"-- the {record}s the store may hold (slots); which are held is {RS} below", f"sig {R} {{"]
        L += [f"  var {Fd[f]}: lone {sig(f)}," for f in values]
        L.append(f"  var {Fd[stamped]}: lone Int,")
        L.append("  var beside: set Beside")
        L += ["}", f"var sig {RS} in {R} {{}}                 -- the {record}s the store holds", "",
              f"fact init {{ no {RS} and Clock.now >= 0 }}", "fact clock { always Clock.now' >= Clock.now }", ""]
        allf = [Fd[f] for f in values] + [Fd[stamped], "beside"]
        L.append(f"pred keep[t: {R}] {{ " + " and ".join(f"t.{x}' = t.{x}" for x in allf) + " }")
        L.append(f"pred unchanged {{ {RS}' = {RS} and all t: {R} | keep[t] }}")
        L.append("pred stutter { no Call.did and unchanged }")
        L.append("")
        pair = f"p.{Fd[k1]} = Call.{Fd[k1]} and p.{Fd[k2]} = Call.{Fd[k2]}"
        carries = [f"some Call.{Fd[f]}" for f in values]
        if plant == "actor-unguarded" and "actor reference" in Fd:
            carries.remove(f"some Call.{Fd['actor reference']}"); planted = True
        if plant == "authority-whitespace" and "authority reference" in Fd:
            carries.remove(f"some Call.{Fd['authority reference']}"); planted = True
        if plant == "id-blank-unguarded":
            carries.remove(f"some Call.{Fd[k2]}"); planted = True
        rec = []
        for f in values:
            v = f"Call.{Fd[f]}"
            if f == fold:
                v, planted = f"Fold.{Fd[f]}[{v}]", True
            if plant == "actor-unwritten" and f == "actor reference":
                rec.append(f"no r.{Fd[f]}'"); planted = True
                continue
            rec.append(f"r.{Fd[f]}' = {v}")
        if plant == "caller-instant":
            rec.append(f"r.{Fd[stamped]}' = Call.{Fd[stamped]}"); planted = True
        else:
            rec.append(f"r.{Fd[stamped]}' = Clock.now")
        if plant == "payload-kept":
            rec.append("r.beside' = Call.beside"); planted = True
        else:
            rec.append("no r.beside'")
        refuse = [f"(some p: {RS} | {pair})"]
        if plant in ("duplicate-unguarded", "record-twice"):
            refuse, planted = [], True
        if within and plant != "kind-unchecked":
            refuse.append(f"Call.{Fd[within[0]]} not in {WS}")
        elif within:
            planted = True
        if plant not in ("payload-accepted", "payload-kept"):
            refuse.append("some Call.beside")
        else:
            planted = True
        if plant != "storage-failure-writes":
            refuse.append("some Refused")
        else:
            planted = True
        enter = (f"(some r: {R} - {RS} |\n        " + " and\n        ".join(rec)
                 + f" and\n        {RS}' = {RS} + r and (all t: {R} - r | keep[t]))")
        if plant == "duplicate-overwrites":
            # PLANTED: where a held record carries the call's pair, the call's values written over it
            over = [f"p.{Fd[f]}' = Call.{Fd[f]}" for f in values] + [f"p.{Fd[stamped]}' = Clock.now", "p.beside' = p.beside"]
            inner = (f"((some p: {RS} | {pair}) implies\n      (some p: {RS} | {pair} and " + " and ".join(over)
                     + f" and {RS}' = {RS} and (all t: {R} - p | keep[t]))\n   else "
                     + (f"({' or '.join(refuse[1:])}) implies unchanged\n   else " if refuse[1:] else "") + enter + ")")
            planted = True
        else:
            inner = (f"(({' or '.join(refuse)}) implies unchanged\n   else {enter})" if refuse else enter)
        fn = f"{ident(act)}_call"
        L.append(f"pred {fn} {{\n  Call.did = {AS} and " + " and ".join(carries) + f" and\n  {inner}\n}}")
        trans = ["stutter", fn]
        self.report["steps"].append(f"{act}: where a held {record} carries the call's {k1} and {k2}, nothing ({dup})")
        if within:
            self.report["steps"].append(f"{act}: a call whose {within[0]} is not in the {within[1]} writes nothing ({within[2]})")
        self.report["steps"].append(f"{act}: a call supplying an input beside the ones the page names writes nothing "
                                    "(Invariant 3.2)")
        self.report["steps"].append(f"{act}: where the database refuses the write, nothing (Operation 10)")
        self.report["steps"].append(f"{act}: else one {record} enters carrying the call's {', '.join(values)} "
                                    f"({rec_lab}), the clock's reading as its {stamped} ({stamp_lab}), and nothing beside")
        if plant == "purge-tombstone":
            L.append(f"pred purge_call {{   -- PLANTED: a purge of a held {record}\n  Call.did = PurgeStep and "
                     f"(some p: {RS} | {RS}' = {RS} - p and (all t: {R} | keep[t]))\n}}")
            trans.append("purge_call")
            planted = True
        gl = [x["label"] if isinstance(x, dict) else x for x in self.group[act].get("guard", [])]
        gl = [x for x in gl if x != dup and (not within or x != within[2])]
        if gl:
            self.report["guards left out"].append(f"{act}: {', '.join(gl)} (a blank, over-long or malformed value is no "
                                                  "value of the model, and a call carrying none writes nothing)")
        L.append("")
        L.append("fact transitions { always (" + "\n  or ".join(trans) + ") }")
        L.append("")

        checks = []
        # the string inputs (Term string input: `a destroyed pattern, ..., a key word OR a key value's value — every
        # caller-supplied string ...`): the carried fields it names, the list whose pairs' word and value it names among
        # them (Term key values)
        si = (re.search(r"^Term string input: (.+?)(?: — |$)", self.text, re.M) or [None, ""])[1]
        strings = [f for f in values if re.search(rf"\b{re.escape(f)}\b", si)
                   or f.endswith("s") and re.search(rf"\b{re.escape(f[:-1])}'s value\b", si)]
        art = lambda w: "an" if w[:1] in "aeiou" else "a"  # noqa: E731
        for kind, lab, arg, t in over_time:
            L.append(f"-- {lab}: {t}")
            a = None
            if kind == "carry every":
                fs = [re.sub(r"^an? ", "", f) for f in self.words_list(arg)]
                xs = [Fd.get(f) for f in fs]
                if None in xs:
                    L.pop(); self.report["unstated"].append(f"{lab}: a field the model does not carry"); continue
                L.append(f"-- In every state, every {record} the store holds carries each of these fields.")
                a = f"always all r: {RS} | " + " and ".join(f"some r.{x}" for x in xs)
            elif kind == "fields fixed":
                L.append(f"-- A {record} the store holds in two states one after the other keeps every field.")
                a = f"always all r: {RS} & {RS}' | keep[r]"
            elif kind == "remain":
                L.append(f"-- No {record} the store holds leaves it.")
                a = f"always {RS} in {RS}'"
            elif kind == "share two":
                if sorted(arg) != sorted(keys):
                    L.pop(); self.report["unstated"].append(f"{lab}: not the key's two fields"); continue
                L.append(f"-- In every state, no two {record}s the store holds carry one {k1} and one {k2}.")
                a = f"always all a, b: {RS} | a != b implies (a.{Fd[k1]} != b.{Fd[k1]} or a.{Fd[k2]} != b.{Fd[k2]})"
            elif kind == "second":
                if sorted(arg) != sorted(keys):
                    L.pop(); self.report["unstated"].append(f"{lab}: not the key's two fields"); continue
                L.append(f"-- A {record} that enters the store carries a {k1} and {k2} no {record} it held carries.")
                a = (f"always all r: {RS}' - {RS} | no p: {RS} | p.{Fd[k1]} = r.{Fd[k1]}' and p.{Fd[k2]} = r.{Fd[k2]}'")
            elif kind == "as carried":
                fs = [f for f in strings] if arg in ("trim", "normalize", "case-fold") else \
                    [f for f in values if f == arg or f == arg + "s"]
                if not fs:
                    L.pop(); self.report["unstated"].append(f"{lab}: {arg} is no field a call carries"); continue
                L.append(f"-- A {record} that enters the store carries the call's {', '.join(fs)} as the call carries it.")
                a = f"always all r: {RS}' - {RS} | " + " and ".join(f"r.{Fd[f]}' = Call.{Fd[f]}" for f in fs)
            elif kind == "compared as carried":
                L.append(f"-- Every {record} a step records carries the call's {k1} and {k2} themselves, no other spelling.")
                a = (f"always all r: {RS}' | not (r in {RS} and keep[r]) implies "
                     f"(r.{Fd[k1]}' = Call.{Fd[k1]} and r.{Fd[k2]}' = Call.{Fd[k2]})")
            elif kind == "held in":
                f, b = arg
                if not within or (f, b) != within[:2]:
                    L.pop(); self.report["unstated"].append(f"{lab}: {b} is no set the model carries"); continue
                L.append(f"-- In every state, every {record} the store holds carries {art(f)} {f} in the {b}.")
                a = f"always all r: {RS} | r.{Fd[f]} in {WS}"
            elif kind == "carries a value":
                if arg not in Fd:
                    L.pop(); self.report["unstated"].append(f"{lab}: {arg} is no field the model carries"); continue
                L.append(f"-- In every state, every {record} the store holds carries {art(arg)} {arg} (a blank one is no value).")
                a = f"always all r: {RS} | some r.{Fd[arg]}"
            elif kind == "clock":
                if arg != stamped:
                    L.pop(); self.report["unstated"].append(f"{lab}: {arg} is not the stamped field"); continue
                L.append(f"-- A {record} that enters the store carries the clock's reading as its {stamped}, whatever the "
                         "call carries.")
                a = f"always all r: {RS}' - {RS} | r.{Fd[stamped]}' = Clock.now"
            elif kind == "nothing beside":
                L.append(f"-- In every state, no {record} the store holds carries a value beside its fields.")
                a = f"always all r: {RS} | no r.beside"
            elif kind == "refused beside":
                L.append(f"-- A call of [{act}] that supplies an input beside the ones its signature names writes nothing.")
                a = f"always ((Call.did = {AS} and some Call.beside) implies unchanged)"
            elif kind == "refused write":
                L.append(f"-- A step whose write the database refuses leaves the store as it was.")
                a = f"always ((Call.did = {AS} and some Refused) implies unchanged)"
            if a is None:
                L.pop(); self.report["unstated"].append(f"{lab}: no form"); continue
            L.append(f"assert {sig(lab)} {{ {a} }}")
            checks.append(sig(lab))
            self.report["stated"].append(f"{lab}: {t}")
            L.append("")
        bound_ = f"for {scope} but 5 Int, {steps} steps"
        for c in checks:
            L.append(f"check {c} {bound_}")
        L.append(f"run TwoRecorded {{ eventually (some disj a, b: {RS} | a.{Fd[k2]} = b.{Fd[k2]}) }} {bound_}")
        self.report["checks"] = checks
        if plant and not planted:
            raise SystemExit(f"--plant {plant}: no step of this page takes it")
        return "\n".join(L) + "\n"

    def once_plants(self) -> list[tuple[str, str, list[str]]]:
        """The plants a page of build_once takes (ONCE_PLANTS_OF), each with the label of the first rule it breaks and
        the checks of the rules it breaks that the page's model states."""
        out = []
        for p, labs in ONCE_PLANTS_OF.get(self.page.stem, {}).items():
            saved = json.dumps(self.report)
            try:
                self.build(p, 8, 4)
                stated = [x.split(":")[0] for x in self.report["stated"]]
            except SystemExit:
                continue
            finally:
                self.report = json.loads(saved)
            hit = [lab for lab in labs if lab in stated]
            if hit:
                out.append((p, hit[0], [sig(x) for x in hit]))
        return out


def main(argv: list[str]) -> int:
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    page = Path(argv[1])
    out = None
    plant = None
    steps, scope = 8, 4
    if "apps" in page.parts:
        return app_main(argv, page)
    as_json = "--json" in argv
    if "--out" in argv:
        out = Path(argv[argv.index("--out") + 1])
    if "--plant" in argv:
        plant = argv[argv.index("--plant") + 1]
        lifes = list(dict.fromkeys(list(LIFE_PLANTS) + [x for t in LIFE_PLANTS_OF.values() for x in t]))
        pages = [x for t in list(PLANTS_OF.values()) + list(CHAIN_PLANTS_OF.values()) + list(TERMINAL_PLANTS_OF.values())
                 + list(HANDOFF_PLANTS_OF.values()) + list(RESOLUTION_PLANTS_OF.values())
                 + list(TOGGLE_PLANTS_OF.values()) + list(UPSERT_PLANTS_OF.values())
                 + list(ONCE_PLANTS_OF.values()) for x in t]
        if plant not in PLANTS and plant not in RUN_PLANTS and plant not in lifes and plant not in pages:
            raise SystemExit(f"--plant: one of {', '.join(list(PLANTS) + list(RUN_PLANTS) + lifes + pages)}")
    if "--steps" in argv:
        steps = int(argv[argv.index("--steps") + 1])
    if "--scope" in argv:
        scope = int(argv[argv.index("--scope") + 1])
    p = Printer(page if page.is_absolute() else ROOT / page)
    if "--plants" in argv:
        for name, lab, checks in p.plants():
            print(f"{name}\t{lab}\t{' '.join(checks)}")
        return 0
    model = p.build(plant, steps, scope)
    if out:
        out.write_text(model)
    else:
        sys.stdout.write(model)
    if as_json:
        print(json.dumps(p.report, indent=2), file=sys.stderr)
    return 0


def app_main(argv: list[str], page: Path) -> int:
    """An app page: the app as joined, printed by alloy_app.py (unit `proof: generated checks for Shared Todo's own
    rules`); the same options as an atom page's."""
    import alloy_app
    plant = argv[argv.index("--plant") + 1] if "--plant" in argv else None
    if plant and plant not in alloy_app.APP_PLANTS:
        raise SystemExit(f"--plant: one of {', '.join(alloy_app.APP_PLANTS)}")
    steps = int(argv[argv.index("--steps") + 1]) if "--steps" in argv else 6
    scope = int(argv[argv.index("--scope") + 1]) if "--scope" in argv else 3
    p = alloy_app.AppPrinter(page if page.is_absolute() else ROOT / page)
    if "--plants" in argv:
        for name, lab, checks in p.plants():
            print(f"{name}\t{lab}\t{' '.join(checks)}")
        return 0
    model = p.build(plant, steps, scope)
    if "--out" in argv:
        Path(argv[argv.index("--out") + 1]).write_text(model)
    else:
        sys.stdout.write(model)
    if "--json" in argv:
        print(json.dumps(p.report, indent=2), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
