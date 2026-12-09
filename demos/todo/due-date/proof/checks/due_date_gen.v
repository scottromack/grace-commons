(* What derivation cannot give Due Date's tests, written by hand (unit `proof: generated checks for Due Date`): the
   strings the tests draw, and the runtime. Everything else is derived (tools/grace/rocq_quickchick.py). It is
   Favorite's (demos/todo/favorite/proof/checks/favorite_gen.v) grown by the due days a call carries and the runtime's
   reading of one, and says why the same way.

   Strings. QuickChick ships no generator for string or ascii, and one drawing random characters would make two item
   references almost never the same, so a hypothesis like "the due date the call addresses" would almost never be met.
   The tests draw from Favorite's pool cut to the references Due Date needs: blank and not (Shared vocabulary Term
   blank: white space alone), malformed and not (a "#" stands for a value that is not a string, Execution Contract
   Input 3, as Operation 2, 4, 11 and 15 read it), lengths 0 to 2 against a string cap of 0 to 3 (Term string cap), and
   references that differ only by a trailing space or by letter case (Identity 2, 3: compared code point for code
   point, never normalized). To them it adds due days written as ISO 8601 writes a calendar date, YYYY-MM-DD: days of
   the date range and its two ends (2026-12-09, 2028-02-29 of a leap year, 2000-02-29 of a year divisible by 400,
   0001-01-01, 9999-12-31), and values naming no day of it (2026-02-29 and 1900-02-29, of years no leap year; 2026-04-31;
   2026-13-01; 0000-12-31, before the range). A string of the pool is an item reference or a due day as the test draws
   it, so a due day may be "a" and an item reference "2026-12-09".

   The runtime. Its pieces are functions, which derivation cannot draw. Due Date's runtime is five: blank, malformed,
   normalize (no Due Date function calls it; a plant that folds a reference does), the string cap (a whole number) and
   the reading of a due day's year, month and day (Term calendar date). It is drawn as a derived record of two choices,
   the string cap and what the reading gives a value it cannot read, and built the way a lawful host would be: blank is
   white space alone, malformed is a "#", normalizing trims both ends, the string cap is 0 to 3 (a reference of the pool
   is within it or over it), and the reading takes a value of ten characters whose fifth and eighth are "-" and whose
   others are digits as year, month and day. A value it cannot read (a blank one, a malformed one, "a") it reads as year
   0, month 0, day 0, no calendar date, or, the other choice, as 2026-12-09: no rule of the page says what the runtime
   reads from such a value, and where it reads no date of the range Operation 3's range test refuses it whatever the
   blank test (Operation 3) and the malformed test (Operation 4) say, so a fault dropping either would show only on the
   other choice. Whether the year, month and day make a date of the range is the generated code's
   (grace.due_date_service.inDateRange), which the tests read as the statements do; date-table.sh tests it against a
   reference table of every month's length. *)

From QuickChick Require Import QuickChick.
Require Import Stdlib.Strings.String Stdlib.Strings.Ascii Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import Stdlib.Arith.PeanoNat.
Require Import grace.due_date grace.due_date_seam.
Import ListNotations.
Local Open Scope string_scope.

Definition qc_pool : list string :=
  [""; " "; "a"; "a "; "A"; "b"; "#";
   "2026-12-09"; "2028-02-29"; "2000-02-29"; "0001-01-01"; "9999-12-31";
   "2026-02-29"; "1900-02-29"; "2026-04-31"; "2026-13-01"; "0000-12-31"].

#[global] Instance qc_gen_string : Gen string | 0 := {| arbitrary := elems_ "" qc_pool |}.
#[global] Instance qc_shrink_string : Shrink string | 0 := {| shrink := fun _ => [] |}.

Fixpoint qc_chars (s : string) : list ascii := match s with EmptyString => [] | String c r => c :: qc_chars r end.
Fixpoint qc_of_chars (l : list ascii) : string := match l with [] => EmptyString | c :: r => String c (qc_of_chars r) end.
Definition qc_space (c : ascii) : bool := Ascii.eqb c " "%char.
Definition qc_blank (s : string) : bool := List.forallb qc_space (qc_chars s).
Definition qc_malformed (s : string) : bool := List.existsb (fun c => Ascii.eqb c "#"%char) (qc_chars s).
Fixpoint qc_drop_spaces (l : list ascii) : list ascii :=
  match l with c :: r => if qc_space c then qc_drop_spaces r else l | [] => [] end.
Definition qc_trim (s : string) : string :=
  qc_of_chars (List.rev (qc_drop_spaces (List.rev (qc_drop_spaces (qc_chars s))))).

(* A digit's value, or none. *)
Definition qc_digit (c : ascii) : option Z :=
  let n := Ascii.nat_of_ascii c in
  if andb (Nat.leb 48 n) (Nat.leb n 57) then Some (Z.of_nat (n - 48)) else None.
Fixpoint qc_number (l : list ascii) : option Z :=
  match l with
  | [] => Some 0%Z
  | c :: r => match qc_digit c, qc_number r with
              | Some d, Some v => Some (d * 10 ^ Z.of_nat (List.length r) + v)%Z
              | _, _ => None
              end
  end.
Definition qc_read_date (unread : grace.due_date_seam.CalendarDate) (s : string) : grace.due_date_seam.CalendarDate :=
  match qc_chars s with
  | [y1; y2; y3; y4; d1; m1; m2; d2; a1; a2] =>
      if andb (Ascii.eqb d1 "-"%char) (Ascii.eqb d2 "-"%char) then
        match qc_number [y1; y2; y3; y4], qc_number [m1; m2], qc_number [a1; a2] with
        | Some y, Some m, Some d => grace.due_date_seam.Build_CalendarDate y m d
        | _, _, _ => unread
        end
      else unread
  | _ => unread
  end.

Record qc_runtime_spec := Qc_runtime_spec {
  spec_stringCap : nat ;             (* taken modulo 4 *)
  spec_readsUnread : bool            (* a value the reading cannot read: 2026-12-09 where true, no date where false *)
}.
QCDerive (Arbitrary, Show) for qc_runtime_spec.
Definition qc_gen_runtime : G qc_runtime_spec := arbitrary.

Definition qc_runtime (s : qc_runtime_spec) : grace.due_date_seam.Runtime :=
  grace.due_date_seam.Build_Runtime qc_blank qc_malformed qc_trim
    (Z.of_nat (Nat.modulo (spec_stringCap s) 4))
    (qc_read_date (if spec_readsUnread s then grace.due_date_seam.Build_CalendarDate 2026 12 9
                   else grace.due_date_seam.Build_CalendarDate 0 0 0)).

(* Law 1 (host_laws.blank_not_malformed) on every string the pool holds. *)
Definition host_law_blank_not_malformed : bool :=
  List.forallb (fun s => implb (qc_blank s) (negb (qc_malformed s))) qc_pool.
