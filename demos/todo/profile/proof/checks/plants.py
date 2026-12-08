#!/usr/bin/env python3
"""Profile's planted faults, each planted in the code Hydra printed (unit `proof: generated checks for Profile`).
Profile has no buggy twin (library/atoms/models holds no profile-buggy file, and the Ledger's formal line says no
model), so parity is 0 of 0 before anything runs; these plants stand in for twins, to show what the generated checks
catch, as Ordering's did. Each is one fault a hand-drawn model of the page would be built to catch, named for the rule it
breaks, and the time printer plants the same fault in the generated time model where it can (tools/grace/alloy_time.py,
PROFILE_PLANTS; run-alloy-time.sh). Ordering's plants.py (demos/todo/ordering/proof/checks/plants.py) for Profile: each
fault is planted in a copy of printed/grace/profile_service.v, the one module the statements are about, as the smallest
edit that does what the fault says; one at a time, never in the proof folder.

A fault the printed code cannot carry is listed with no edits and why.

    python3 plants.py list
    python3 plants.py plant <fault> <profile_service.v in> <profile_service.v out>

An edit names the action's Definition it lands in, the text, and how often it occurs there; a plant whose text is
not found that often stops.
"""
from __future__ import annotations

import re
import sys

S = "grace.profile_seam"
BLANK = "((fun r_ => (runtime_isBlank) (r_)) (rt))"
NOW = "((fun r_ => (read_now) (r_)) (reads))"
NORM = "((fun r_ => (runtime_normalizeEmail) (r_)) (rt)) (email)"
VALID = "(hydra.core.lib.logic.not) (((fun r_ => (runtime_inValidEmails) (r_)) (rt)) (normalizedEmail))"
EMAIL_CAP = ("(((hydra.core.lib.ordering.gt) ((hydra.core.lib.strings.length) (normalizedEmail))) "
             "((fun r_ => (runtime_emailCap) (r_)) (rt)))")
NAME_CAP = ("(((hydra.core.lib.ordering.gt) ((hydra.core.lib.strings.length) (trimmedUserName))) "
            "((fun r_ => (runtime_userNameCap) (r_)) (rt)))")
FIND = "(fun (r : grace.profile.Profile) => ((hydra.core.lib.equality.equal) ((fun r_ => (profile_{}) (r_)) (r))) ({})))"
SHOWN = ("((((match_) ((fun r_ => (profile_userName) (r_)) (profile))) ((fun r_ => (profile_email) (r_)) (profile))) "
         "(fun (x : string) => x))")
EMAIL_OF = "((fun r_ => (profile_email) (r_)) (profile))"
SAME_TEST = ("((hydra.core.lib.logic.not) (((hydra.core.lib.equality.equal) ((Some) (trimmedUserName))) "
             "((fun r_ => (profile_userName) (r_)) (profile))))")
CLEAR = (f"(((hydra.core.lib.logic.and) ({BLANK} (trimmedUserName))) ((hydra.core.lib.optionals.isGiven) "
         "((fun r_ => (profile_userName) (r_)) (profile))))")

# fault: (what it does, how it is planted or why it is not, [(action, old, new, times)])
PLANTS: dict[str, tuple[str, str, list]] = {
    "create-keeps-case": (
        "[Create] gives the profile the email as the call carries it, not the normalized email (Profile 1, Invariant 2.1)",
        "Create's new profile carries the email input",
        [("create", "(grace.profile.Build_Profile) (actorId) (normalizedEmail)",
          "(grace.profile.Build_Profile) (actorId) (email)", 1)]),
    "create-twice": (
        "[Create] makes a second profile for an owner who has one (Operation 4, Invariant 1.1)",
        "Create's profile-exists test reads false",
        [("create", "((hydra.core.lib.optionals.isGiven) (((hydra.core.lib.lists.find) " + FIND.format("actorId", "actorId")
          + " ((fun r_ => (read_profiles) (r_)) (reads))))", "(false)", 1)]),
    "create-email-taken-unchecked": (
        "[Create] makes a profile for an email another profile carries (Operation 5, Invariant 1.2)",
        "Create's email-taken test reads false",
        [("create", "((hydra.core.lib.optionals.isGiven) (((hydra.core.lib.lists.find) " + FIND.format("email", "normalizedEmail")
          + " ((fun r_ => (read_profiles) (r_)) (reads))))", "(false)", 1)]),
    "create-invalid-email-admitted": (
        "[Create] admits a normalized email that is no valid email (Operation 2, Invariant 3.1)",
        "Create's valid-email test reads false",
        [("create", f"({VALID})", "(false)", 1)]),
    "create-email-cap-unchecked": (
        "[Create] admits a normalized email over the email cap (Operation 2, Invariant 3.2)",
        "Create's email-cap test reads false",
        [("create", EMAIL_CAP, "(false)", 1)]),
    "create-name-cap-unchecked": (
        "[Create] admits a trimmed user name over the user name cap (Operation 3, Invariant 3.3)",
        "Create's user-name-cap test reads false",
        [("create", NAME_CAP, "(false)", 1)]),
    "create-untrimmed-user-name": (
        "[Create] gives the profile the user name as the call carries it, not trimmed (Operation 7)",
        "Create's new profile carries the user name input",
        [("create", "((Some) (trimmedUserName))) (None))", "((Some) (userName))) (None))", 1)]),
    "create-blank-user-name-kept": (
        "[Create] records a blank user name as a user name (Operation 8)",
        "Create's new profile carries the trimmed user name, blank or not",
        [("create", f"((hydra.core.lib.logic.not) ({BLANK} (trimmedUserName)))) ((Some) (trimmedUserName)))",
          "(true)) ((Some) (trimmedUserName)))", 1)]),
    "create-unstamped": (
        "[Create] stamps the creation instant from the call's actor id, not the injected now (Profile 2)",
        "Create's new profile carries the actor id as its creation instant",
        [("create", f"(None)) {NOW} in", "(None)) (actorId) in", 1)]),
    "name-changes-email": (
        "[Set User Name] writes the profile with the trimmed user name as its email (Profile 3)",
        "Set User Name's changed profile carries the trimmed user name as its email",
        [("setUserName", f"((fun r_ => (profile_actorId) (r_)) (profile)) {EMAIL_OF}",
          "((fun r_ => (profile_actorId) (r_)) (profile)) (trimmedUserName)", 1)]),
    "name-restamps": (
        "[Set User Name] stamps the creation instant again from the injected now (Profile 5)",
        "Set User Name's changed profile carries now as its creation instant",
        [("setUserName", "((fun r_ => (profile_creationInstant) (r_)) (profile)) in",
          f"{NOW} in", 1)]),
    "name-rekeys": (
        "[Set User Name] writes the profile under another owner, the trimmed user name (Profile 4)",
        "Set User Name's changed profile carries the trimmed user name as its owner",
        [("setUserName", "let changedProfile := (grace.profile.Build_Profile) ((fun r_ => (profile_actorId) (r_)) (profile))",
          "let changedProfile := (grace.profile.Build_Profile) (trimmedUserName)", 1)]),
    "name-untrimmed": (
        "[Set User Name] gives the profile the user name as the call carries it, not trimmed (Operation 11)",
        "Set User Name's changed profile carries the user name input",
        [("setUserName", f"{SAME_TEST})) ((Some) (trimmedUserName)))", f"{SAME_TEST})) ((Some) (userName)))", 1)]),
    "name-never-cleared": (
        "[Set User Name] keeps the user name when the trimmed user name is blank (Operation 12)",
        "Set User Name's clear test reads false where it builds the changed profile",
        [("setUserName", f"{CLEAR}) (None))", "(false)) (None))", 1)]),
    "name-writes-unchanged": (
        "[Set User Name] writes the profile though the user name it is given is the profile's own (Operation 13, 23)",
        "Set User Name's write test reads true",
        [("setUserName", f"(((hydra.core.lib.logic.or) (((hydra.core.lib.logic.and) ((hydra.core.lib.logic.not) ({BLANK} "
          f"(trimmedUserName)))) {SAME_TEST})) {CLEAR}))", "(true))", 1)]),
    "read-shows-email": (
        "[Read Profile] answers the email as the display name, the user name ignored (Operation 15)",
        "Read Profile's display name is the profile's email",
        [("readProfile", SHOWN, EMAIL_OF, 1)]),
    "find-raw-email": (
        "[Find By Email] looks the profile up by the email as the call carries it, not normalized (Operation 18)",
        "Find By Email's lookup takes the email input as its normalized email",
        [("findByEmail", f"let normalizedEmail := {NORM} in", "let normalizedEmail := email in", 1)]),
    "destroy-keeps": (
        "[Destroy] answers destroyed and erases nothing (Profile 6)",
        "Destroy's found arm writes nothing",
        [("destroy", f"((cons) (({S}.Write_Erase) (profile)) (nil))", "(nil)", 1)]),
    "destroy-erases-other": (
        "[Destroy] erases the first profile the read holds, not the one the actor id addresses (Profile 6, Operation 22)",
        "Destroy's lookup finds any profile",
        [("destroy", FIND.format("actorId", "actorId"),
          "(fun (r : grace.profile.Profile) => (true)))", 1)]),
}


def definitions(text: str) -> dict[str, str]:
    return {m.group(1): m.group(0) for m in re.finditer(r"^Definition (\w+) :.*$", text, re.M)}


def plant(fault: str, text: str) -> str:
    _, _, edits = PLANTS[fault]
    for action, old, new, times in edits:
        body = definitions(text)[action]
        n = body.count(old)
        if n != times:
            raise SystemExit(f"plants: {fault}: the text to replace occurs {n} times in {action}, not {times}: {old[:80]}")
        text = text.replace(body, body.replace(old, new))
    return text


def main(argv: list[str]) -> int:
    if argv[:1] == ["list"]:
        for t, (fault, how, edits) in PLANTS.items():
            print(f"{t}\tfault\t{'planted' if edits else 'not planted'}\t{how}")
        return 0
    if argv[:1] == ["plant"] and len(argv) == 4:
        fault, src, dst = argv[1:]
        text = open(src).read()
        out = plant(fault, text)
        if out == text:
            raise SystemExit(f"plants: {fault}: nothing changed")
        open(dst, "w").write(out)
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
