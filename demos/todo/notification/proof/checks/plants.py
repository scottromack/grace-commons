#!/usr/bin/env python3
"""Notification's buggy twins, each planted in the code Hydra printed (unit `proof: generated checks for Notification`).
library/atoms/models holds 35 twins of the old models: notification-buggy-*.tla (30, TLA+, each with its TLC .cfg) and
notification-buggy*.als (5, Alloy, the plain notification-buggy.als among them), each one planted fault the models
were shown to catch, named in its header (INJECTED DEFECT and BREAKS in an .als, the `\\* BUG` line in a .tla).
Credential's plants.py (demos/todo/credential/proof/checks/plants.py) for Notification: each fault is planted in a copy
of printed/grace/notification_service.v, the one module the statements are about, as the smallest edit that does what
the twin does; one twin at a time, never in the proof folder.

A twin whose fault the printed code cannot carry is listed with no edits and why: a failure of the commit (the
runner's answer, Execution Contract Read 4, after the printed call answers), a write on a refusal (the left side of a
printed answer carries no writes), or a delivery attempt (no field holds one: Term delivery outcome, the atom keeps
none). A stamp taken from an instant other than the injected now (the caller's, the transport's, the window's) is
planted as Permissions planted its grant instant: the injected now with a digit appended, an instant after it, since
no printed call takes an instant. Each twin not planted here is planted in the generated time model instead, where it
can be (tools/grace/alloy_time.py --plant; run-alloy-time.sh).

    python3 plants.py list
    python3 plants.py plant <twin> <notification_service.v in> <notification_service.v out>

An edit names the action's Definition it lands in, the text, and how often it occurs there; a plant whose text is
not found that often stops.
"""
from __future__ import annotations

import re
import sys

N = "grace.notification.Notification"
NOW = "((fun r_ => (read_now) (r_)) (reads))"
LATER = f'((String.append {NOW} "1"%string))'
ALLOC = "((fun r_ => (read_allocatedNotificationId) (r_)) (reads))"
BLANK = "(((fun r_ => (runtime_isBlank) (r_)) (rt)) ({}))"
CAP = ("(((hydra.core.lib.ordering.gt) ((hydra.core.lib.strings.length) (recipientRef))) "
       "((fun r_ => (runtime_stringCap) (r_)) (rt)))")
OF = "((fun r_ => (notification_{}) (r_)) ({}))"
STATE = "((grace.notification.NotificationState_{}) (tt))"
IS = "((hydra.core.lib.equality.equal) {}) {}"
NOT_PENDING = f"((hydra.core.lib.logic.not) ({IS.format(OF.format('status', 'notification'), STATE.format('Pending'))}))"
WRITE_CHANGED = "((cons) ((grace.notification_seam.Write_Record) (changedNotification)) (nil))"
TERMINAL = ("deliver", "fail", "expire")
NONE_ARM = "(((match_) (lookupNotification)) ((inl) ((grace.notification_seam.{}Rejection_NotKnown) (tt))))"
CREATE_OUT = ("(inr) ((grace.notification_seam.Build_CreateOutcome) ((fun r_ => (notification_notificationId) (r_)) "
              "(newNotification)) ((cons) ((grace.notification_seam.Write_Record) (newNotification)) (nil)))")
SAME_CONTENT = (f"(((hydra.core.lib.lists.find) (fun (o : {N}) => ((hydra.core.lib.logic.and) "
                f"({IS.format(OF.format('recipientRef', 'o'), '(recipientRef)')})) ({IS.format(OF.format('payload', 'o'), '(payload)')}))) "
                "((fun r_ => (read_notifications) (r_)) (reads)))")
PENDING_OF_RCP = (f"((hydra.core.lib.logic.and) (({IS.format(OF.format('status', 't'), STATE.format('Pending'))}))) "
                  f"(({IS.format(OF.format('recipientRef', 't'), '(recipientRef)')}))")
SAME_FAILED = SAME_CONTENT.replace(
    "(fun (o : grace.notification.Notification) => ((hydra.core.lib.logic.and) (",
    "(fun (o : grace.notification.Notification) => ((hydra.core.lib.logic.and) "
    f"(({IS.format(OF.format('status', 'o'), STATE.format('Failed'))}))) (((hydra.core.lib.logic.and) (", 1).replace(
    "))) ((fun r_ => (read_notifications)", ")))) ((fun r_ => (read_notifications)", 1)
SWEEP = (f"List.map (fun (o : {N}) => grace.notification_seam.Write_Record ((grace.notification.Build_Notification) "
         f"{OF.format('notificationId', 'o')} {OF.format('recipientRef', 'o')} {OF.format('payload', 'o')} "
         f"{OF.format('createdAt', 'o')} {STATE.format('Expired')} {OF.format('deliveredAt', 'o')} "
         f"{OF.format('failedAt', 'o')} ((Some) {NOW}))) (List.filter (fun (t : {N}) => ((hydra.core.lib.logic.and) "
         f"({PENDING_OF_RCP})) (((hydra.core.lib.ordering.lt) ((((fun r_ => (runtime_instantKey) (r_)) (rt)) "
         f"{OF.format('createdAt', 't')}))) ((((fun r_ => (runtime_instantKey) (r_)) (rt)) {NOW})))) "
         "((fun r_ => (read_notifications) (r_)) (reads)))")
STORE = ("not plantable: storage-failure is the runner's answer where the commit fails (Execution Contract Read 4), "
         "after the printed call answers; the printed function has no such answer to plant in")


def changed(action: str, state: str, stamp: str) -> str:
    """The record a terminal transition writes, as printed: the addressed notification with the state and one stamp."""
    fs = [OF.format(f, "notification") for f in ("notificationId", "recipientRef", "payload", "createdAt")]
    stamps = {f: OF.format(f, "notification") for f in ("deliveredAt", "failedAt", "expiredAt")}
    stamps[stamp] = f"((Some) {NOW})"
    return (f"(grace.notification.Build_Notification) {' '.join(fs)} {STATE.format(state)} "
            + " ".join(stamps.values()))


STAMP_OF = {"deliver": ("Delivered", "deliveredAt"), "fail": ("Failed", "failedAt"), "expire": ("Expired", "expiredAt")}

# twin: (its fault, how it is planted or why it is not, [(action, old, new, times)])
PLANTS: dict[str, tuple[str, str, list]] = {
    "create-accepts-blank": (
        "[Create] admits a blank recipient reference (Operation 4 dropped)",
        "Create's blank test reads false",
        [("create", BLANK.format("recipientRef"), "(false)", 1)]),
    "create-dedups": (
        "[Create] answers the id of a notification already carrying the recipient reference and payload, and records "
        "none (Identity 6, 7; Non-goal 12)",
        "Create answers the first held notification of the same recipient reference and payload, writing nothing",
        [("create", CREATE_OUT,
          f"((((match_) ({SAME_CONTENT})) ({CREATE_OUT})) (fun (o : {N}) => (inr) "
          f"((grace.notification_seam.Build_CreateOutcome) ({OF.format('notificationId', 'o')}) (nil))))", 1)]),
    "create-ignores-cap": (
        "[Create] does not read the string cap (String 6 dropped)",
        "Create's cap test reads false",
        [("create", CAP, "(false)", 1)]),
    "create-leaves-id-blank": (
        "[Create] writes no notification id onto the record (Identity 2, Invariant 5.1)",
        "Create's new notification carries the empty string as its notification id",
        [("create", ALLOC, '(""%string)', 1)]),
    "create-refuses-empty-payload": (
        "[Create] evaluates the payload and refuses an empty one (Operation 5, 6)",
        "Create's blank test also answers invalid-request for an empty payload",
        [("create", BLANK.format("recipientRef"),
          f"(((hydra.core.lib.logic.or) ({BLANK.format('recipientRef')})) (({IS.format('(payload)', '(\"\"%string)')})))", 1)]),
    "create-reopens": (
        "[Create] of a failed notification's recipient reference and payload stands that notification pending again, "
        "its failure instant cleared, and answers its id (Non-goal 4, Invariant 2.2)",
        "Create answers the first held failed notification of the same recipient reference and payload, written back "
        "pending with no failure instant",
        [("create", CREATE_OUT,
          f"((((match_) ({SAME_FAILED})) "
          f"({CREATE_OUT})) (fun (o : {N}) => (inr) ((grace.notification_seam.Build_CreateOutcome) "
          f"({OF.format('notificationId', 'o')}) ((cons) ((grace.notification_seam.Write_Record) "
          f"((grace.notification.Build_Notification) {OF.format('notificationId', 'o')} {OF.format('recipientRef', 'o')} "
          f"{OF.format('payload', 'o')} {OF.format('createdAt', 'o')} {STATE.format('Pending')} "
          f"{OF.format('deliveredAt', 'o')} (None) {OF.format('expiredAt', 'o')})) (nil)))))", 1)]),
    "create-stamps-caller-instant": (
        "[Create] stamps the creation instant from an instant the caller supplies, not the injected now (State 7)",
        "Create's new notification carries the injected now with a digit appended, an instant after it",
        [("create", f"{ALLOC} (recipientRef) (payload) {NOW}", f"{ALLOC} (recipientRef) (payload) {LATER}", 1)]),
    "create-storage-failure-answers-id": (
        "[Create] whose write the database refuses answers a notification id (Operation 7)", STORE, []),
    "create-withholds-id": (
        "[Create] answers no notification id (Operation 3)",
        "Create answers the empty string",
        [("create", "((grace.notification_seam.Build_CreateOutcome) ((fun r_ => (notification_notificationId) (r_)) "
                    "(newNotification))", '((grace.notification_seam.Build_CreateOutcome) (""%string)', 1)]),
    "deliver-refused-restamps": (
        "[Deliver] of a delivered notification answers not-pending and writes a new delivery instant (Operation 16, "
        "Invariant 1.2)",
        "not plantable: the left side of the printed answer, a refusal, carries no writes (Operation 16 kept by "
        "construction); planted in the time model, a refused deliver that restamps", []),
    "deliver-rewrites-creation": (
        "[Deliver] stamps the creation instant again from now (Invariant 1.1)",
        "Deliver's changed notification carries the injected now as its creation instant",
        [("deliver", f"{OF.format('payload', 'notification')} {OF.format('createdAt', 'notification')}",
          f"{OF.format('payload', 'notification')} {NOW}", 1)]),
    "deliver-stamps-transport-instant": (
        "[Deliver] stamps the delivery instant from the transport's instant, not the injected now (State 8)",
        "Deliver's delivery instant is the injected now with a digit appended, an instant after it",
        [("deliver", f"((Some) {NOW})", f"((Some) {LATER})", 1)]),
    "deliver-status-lost": (
        "[Deliver] stamps the delivery instant and leaves the status pending (Operation 10)",
        "Deliver's changed notification keeps the status it had",
        [("deliver", STATE.format("Delivered"), OF.format("status", "notification"), 1)]),
    "deliver-storage-failure-answers-ok": (
        "[Deliver] whose write the database refuses answers ok (Operation 15, Deliver persistence 1)", STORE, []),
    "expire-deletes": (
        "[Expire] takes the notification out (State 10, Invariant 9.1, 9.2)",
        "Expire writes a take out of the notification's id in place of the changed record",
        [("expire", WRITE_CHANGED, "((cons) ((grace.notification_seam.Write_TakeOut) "
                                   f"({OF.format('notificationId', 'notification')})) (nil))", 1)]),
    "expire-requires-attempt": (
        "[Expire] refuses a pending notification no delivery attempt found (Operation 13)",
        "not plantable: no field holds a delivery attempt (Term delivery outcome: the atom keeps none, State 2), in the "
        "printed code or the time model; Operation 13 is kept by construction", []),
    "expire-stamps-window-instant": (
        "[Expire] stamps the lapse instant from the delivery window's instant, not the injected now (State 8)",
        "Expire's lapse instant is the injected now with a digit appended, an instant after it",
        [("expire", f"((Some) {NOW})", f"((Some) {LATER})", 1)]),
    "expire-stands-failed": (
        "[Expire] of a notification a delivery attempt found stands it failed (Operation 12, 14)",
        "Expire stands the notification failed (no field holds the attempt the twin's condition reads, so every "
        "expire does)",
        [("expire", STATE.format("Expired"), STATE.format("Failed"), 1)]),
    "fail-after-delivered": (
        "[Fail] admits a delivered notification (Operation 9, Invariant 2.3)",
        "Fail's not-pending test passes a delivered notification",
        [("fail", NOT_PENDING, f"(((hydra.core.lib.logic.and) ({NOT_PENDING})) ((hydra.core.lib.logic.not) "
                               f"({IS.format(OF.format('status', 'notification'), STATE.format('Delivered'))})))", 1)]),
    "fail-reads-as-expired": (
        "[Fail] of a notification no delivery attempt found stands it expired (Operation 11, 14)",
        "Fail stands the notification expired (no field holds the attempt the twin's condition reads, so every fail "
        "does)",
        [("fail", STATE.format("Failed"), STATE.format("Expired"), 1)]),
    "fail-stamps-transport-instant": (
        "[Fail] stamps the failure instant from the transport's instant, not the injected now (State 8)",
        "Fail's failure instant is the injected now with a digit appended, an instant after it",
        [("fail", f"((Some) {NOW})", f"((Some) {LATER})", 1)]),
    "id-from-content": (
        "[Create] takes the id of a notification already carrying the recipient reference and payload (Identity 6, 7)",
        "Create's new notification carries the id of the first held notification of the same recipient reference and "
        "payload, where there is one",
        [("create", f"(grace.notification.Build_Notification) {ALLOC}",
          f"(grace.notification.Build_Notification) ((((match_) ({SAME_CONTENT})) {ALLOC}) (fun (o : {N}) => "
          f"{OF.format('notificationId', 'o')}))", 1)]),
    "pending-for-first-only": (
        "[Pending For] answers the id of one pending notification of the recipient alone (Operation 19)",
        "Pending For's answer is cut to its first id",
        [("pendingFor", "((grace.notification_seam.Build_PendingForOutcome) (((hydra.core.lib.lists.map)",
          "((grace.notification_seam.Build_PendingForOutcome) ((fun (l_ : list string) => match l_ with nil => nil "
          "| x_ :: _ => x_ :: nil end) (((hydra.core.lib.lists.map)", 1),
         ("pendingFor", "(reads)))))) (nil))))).", "(reads))))))) (nil))))).", 1)]),
    "pending-for-includes-terminal": (
        "[Pending For] does not read the status, so it answers a terminal notification's id (Operation 20)",
        "Pending For's status test reads true",
        [("pendingFor", f"((hydra.core.lib.logic.and) ({IS.format(OF.format('status', 't'), STATE.format('Pending'))}))",
          "((hydra.core.lib.logic.and) (true))", 1)]),
    "pending-for-sweeps": (
        "[Pending For] expires the recipient's pending notifications created before now (Operation 23, Non-goal 15)",
        "Pending For writes each pending notification of the recipient created before now back expired, stamped now",
        [("pendingFor", "(reads)))))) (nil))))).", f"(reads)))))) ({SWEEP}))))).", 1)]),
    "status-of-drops-stamp": (
        "[Status Of] answers the record with no delivery instant (Operation 17)",
        "Status Of answers the notification with its delivery instant taken off",
        [("statusOf", "(grace.notification_seam.Build_StatusOfOutcome) (notification) (nil)",
          "(grace.notification_seam.Build_StatusOfOutcome) ((grace.notification.Build_Notification) "
          + " ".join(OF.format(f, "notification") for f in ("notificationId", "recipientRef", "payload", "createdAt", "status"))
          + f" (None) {OF.format('failedAt', 'notification')} {OF.format('expiredAt', 'notification')}) (nil)", 1)]),
    "status-of-pending-only": (
        "[Status Of] finds a pending notification alone and answers not-known for a terminal one (Operation 17, 18)",
        "Status Of's lookup also tests that the notification is pending",
        [("statusOf", f"(fun (r : {N}) => ((hydra.core.lib.equality.equal) ((fun r_ => (notification_notificationId) "
                      "(r_)) (r))) (notificationId))",
          f"(fun (r : {N}) => ((hydra.core.lib.logic.and) (((hydra.core.lib.equality.equal) ((fun r_ => "
          f"(notification_notificationId) (r_)) (r))) (notificationId))) "
          f"(({IS.format(OF.format('status', 'r'), STATE.format('Pending'))})))", 1)]),
    "status-of-unknown-blank": (
        "[Status Of] of an id naming nothing answers a pending record in place of not-known (Operation 18)",
        "Status Of's not-found arm answers a blank pending notification carrying the id",
        [("statusOf", NONE_ARM.format("StatusOf"),
          "(((match_) (lookupNotification)) ((inr) ((grace.notification_seam.Build_StatusOfOutcome) "
          f"((grace.notification.Build_Notification) (notificationId) (\"\"%string) (\"\"%string) (\"\"%string) "
          f"{STATE.format('Pending')} (None) (None) (None)) (nil))))", 1)]),
    "status-of-writes": (
        "[Status Of] writes the notification back (Operation 22)",
        "Status Of writes the record it answers",
        [("statusOf", "(grace.notification_seam.Build_StatusOfOutcome) (notification) (nil)",
          "(grace.notification_seam.Build_StatusOfOutcome) (notification) ((cons) "
          "((grace.notification_seam.Write_Record) (notification)) (nil))", 1)]),
    "unknown-reads-not-pending": (
        "a terminal transition of an id naming nothing answers not-pending (Operation 8)",
        "each terminal transition's not-found arm answers not-pending",
        [(a, NONE_ARM.format(c), NONE_ARM.format(c).replace("NotKnown", "NotPending"), 1)
         for a, c in (("deliver", "Deliver"), ("fail", "Fail"), ("expire", "Expire"))]),
    "no-pending-guard": (
        "the terminal transitions do not read the status, so a terminal notification is written again (Operation 9, "
        "Invariant 2.2, 2.3)",
        "each terminal transition's not-pending test reads false",
        [(a, NOT_PENDING, "(false)", 1) for a in TERMINAL]),
    "payload-rewritten": (
        "[Deliver] does not carry the payload through: it stores what the transport rendered (Invariant 1.1)",
        "Deliver's changed notification carries the empty string as its payload",
        [("deliver", f"{OF.format('recipientRef', 'notification')} {OF.format('payload', 'notification')}",
          f'{OF.format("recipientRef", "notification")} (""%string)', 1)]),
    "stray-timestamps": (
        "a terminal transition stamps its timestamp and loses the status write, leaving a timestamp on a record of "
        "another status (Invariant 3.1, 4.2, 4.4, 4.6)",
        "each terminal transition's changed notification keeps the status it had",
        [(a, STATE.format(STAMP_OF[a][0]), OF.format("status", "notification"), 1) for a in TERMINAL]),
    "write-lost": (
        "the terminal transitions pass their guard and answer ok, but write nothing (Operation 10, 11, 12)",
        "each terminal transition writes nothing",
        [(a, WRITE_CHANGED, "(nil)", 1) for a in TERMINAL]),
    "buggy": (
        "a delivery instant no longer implies delivered: a record of another status carries one (notification-buggy.als, "
        "the delivered_at arm of the coherence fact; breaks Invariant 4.2)",
        "Fail and Expire also stamp a delivery instant on the notification they end",
        [(a, f"{OF.format('createdAt', 'notification')} {STATE.format(STAMP_OF[a][0])} {OF.format('deliveredAt', 'notification')}",
          f"{OF.format('createdAt', 'notification')} {STATE.format(STAMP_OF[a][0])} ((Some) {NOW})", 1)
         for a in ("fail", "expire")]),
}

ALS = {"no-pending-guard", "payload-rewritten", "stray-timestamps", "write-lost", "buggy"}
TLA = set(PLANTS) - ALS


def definitions(text: str) -> dict[str, str]:
    return {m.group(1): m.group(0) for m in re.finditer(r"^Definition (\w+) :.*$", text, re.M)}


def plant(twin: str, text: str) -> str:
    _, _, edits = PLANTS[twin]
    for action, old, new, times in edits:
        body = definitions(text)[action]
        n = body.count(old)
        if n != times:
            raise SystemExit(f"plants: {twin}: the text to replace occurs {n} times in {action}, not {times}: {old[:80]}")
        text = text.replace(body, body.replace(old, new))
    return text


def main(argv: list[str]) -> int:
    if argv[:1] == ["list"]:
        for t, (fault, how, edits) in PLANTS.items():
            kind = "tla" if t in TLA else "als"
            print(f"{t}\t{kind}\t{'planted' if edits else 'not planted'}\t{how}")
        return 0
    if argv[:1] == ["plant"] and len(argv) == 4:
        twin, src, dst = argv[1:]
        text = open(src).read()
        out = plant(twin, text)
        if out == text:
            raise SystemExit(f"plants: {twin}: nothing changed")
        open(dst, "w").write(out)
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
