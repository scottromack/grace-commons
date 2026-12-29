(* What the host owes: the laws about the runtime's pieces a proof may lean on, each one named statement with the rule
   it comes from beside it (unit `proof: what the host owes is stated; Read's rules; Task with Reopen`). A law is
   written once for every atom, over the pieces it constrains, and names no atom unless its rule is that atom's.

   A statement that uses a law takes it as a hypothesis by name, about the one runtime the call runs on
   (tools/grace/rocq_statements.py prints it, and only where the page carries the rule the law cites). A law is
   never an Axiom: the seam's Runtime is a record any host can fill, so a law over every runtime is false (Event
   Log's report of 2026-12-02 built one that breaks the first three), and an Axiom that is false proves anything.
   So `Print Assumptions` names no law: the statement itself names each, and tools/grace/rocq-check.sh lists them.

   A proof that needs a law no rule states does not assume it: the rule stands stated and not proved, and the law is
   reported with where it would have to be said. *)

Require Import Stdlib.Strings.String Stdlib.ZArith.ZArith.

(* 1. A blank input is not malformed: the input's own malformed test answers false where the blank test answers
   true. Shared vocabulary Term malformed: "a blank input is not malformed" (Execution Contract Input 1: "An input
   the call leaves blank carries no value of another type"). Taken where the page cites Term malformed from the
   Shared vocabulary. Task's window: Term window, "a blank window is omitted ... and takes the default window". *)
Definition blank_not_malformed (isBlank isMalformed : string -> bool) : Prop :=
  forall s, isBlank s = true -> isMalformed s = false.

(* 2. An empty sequence of bytes is not omitted: a sequence the byte count measures at 0 is one the call carries.
   The input's Term: "the opaque sequence of bytes, empty or not, a composing pattern supplies" (Event Log's Term
   data); Shared vocabulary Term omitted: "of an input of a call, absent from the call". *)
Definition empty_bytes_not_omitted (byteLength : string -> Z) (isOmittedBytes : string -> bool) : Prop :=
  forall d, byteLength d = 0%Z -> isOmittedBytes d = false.

(* 3. An empty sequence of bytes is not malformed: it is a value of the type the input declares. The input's Term:
   "the opaque sequence of bytes, empty or not" (Event Log's Term data); Shared vocabulary Term malformed: "holding
   a value of a type other than the one its specification declares for it". *)
Definition empty_bytes_well_formed (byteLength : string -> Z) (isMalformedBytes : string -> bool) : Prop :=
  forall d, byteLength d = 0%Z -> isMalformedBytes d = false.

(* 4. A cap on bytes is a whole number no less than 0. The bound's Term: "a whole number no less than 0" (Event
   Log's Term payload cap). *)
Definition cap_whole (cap : Z) : Prop := (0 <= cap)%Z.

(* 5. The clock never goes back: a call's reading is no earlier than any instant the read holds that a call of the instance
   stamped as its own reading. Execution Contract Logic confinement 24: "a reading taken after a call's database read is no
   earlier than every instant the read holds that a call of the instance stamped as its own reading". Taken where the page's
   Term now cites it, over the instants a rule of the page stamps from now, and over no instant a caller supplies. *)
Definition clock_never_back (before : string -> string -> bool) (now : string) (stamped : string -> Prop) : Prop :=
  forall i, stamped i -> before now i = false.
