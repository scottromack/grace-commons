(* What derivation cannot give Event Log's tests, written by hand (unit `proof: generated checks for Event Log`): the
   strings the tests draw, and the runtime. Everything else is derived (tools/grace/rocq_quickchick.py). It is List's
   (demos/todo/list/proof/checks/list_gen.v) grown to Event Log's runtime, and says why the same way.

   Strings. QuickChick ships no generator for string or ascii, and one drawing random characters would make two event
   ids or two streams almost never the same, so a hypothesis like "a landed event of the supplied stream carries the
   event id the call carries" would almost never be met. The tests draw from Task's pool, with one more string, "~":
   empty and not (Term supplied stream: malformed where it is empty; Term data: empty or not), malformed and not (a
   "#" stands for a value of another type, Execution Contract Input 3), lengths 0 to 2 against a max payload size of 0 to
   3 (Term max payload size), and instants that order ("0" to "3"). "~" stands for data the call does not carry (Shared
   vocabulary Term omitted): the printed call takes its data as a string, so omission is the host's to encode, and a
   lawful host encodes it as no empty sequence (host law 2).

   The runtime. Its pieces are functions, which derivation cannot draw. Event Log's runtime is ten: blank, malformed
   and normalize (no Event Log function calls them), the max payload size, the query's malformed test and its match, the
   supplied stream's malformed test, data's omitted and malformed tests, and data's byte count. It is drawn as a
   derived record of a few choices and built the way a lawful host would be: a supplied stream is malformed where it
   is empty or holds a "#" (Term supplied stream); data is omitted where it is "~" and malformed where it holds a "#",
   and its byte count is its length, so laws 2 and 3 hold (an empty sequence is neither); the cap is a whole number
   (law 4). The query lowers to no fields (seam: `Definition Query : Type := string`, whose value the code never reads): its ranges are the host's, so a
   query is drawn as the runtime's choice of whether it is malformed and of the sequence number range it matches
   (a lower end of 1 to 4, an upper end of that or more, or none: a range carrying no upper end holds everything
   from its lower end up, Term query). host_law_blank_not_malformed checks law 1 on every string the pool holds,
   though no Event Log statement takes it. *)

From QuickChick Require Import QuickChick.
Require Import Stdlib.Strings.String Stdlib.Strings.Ascii Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import grace.event_log grace.event_log_seam.
Import ListNotations.
Local Open Scope string_scope.

Definition qc_pool : list string := [""; " "; "a"; " a"; "a "; "A"; "b"; "#"; "0"; "1"; "2"; "3"; "~"].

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
Definition qc_stream_malformed (s : string) : bool := String.eqb s "" || qc_malformed s.
Definition qc_omitted (s : string) : bool := String.eqb s "~".

Record qc_runtime_spec := Qc_runtime_spec {
  spec_maxPayloadSize : nat ;        (* taken modulo 4 *)
  spec_queryMalformed : bool ;
  spec_queryLower : nat ;        (* the range's lower end, 1 + this modulo 4 *)
  spec_queryUpper : option nat   (* its upper end, the lower end + this modulo 4; none: no upper end *)
}.
QCDerive (Arbitrary, Show) for qc_runtime_spec.
Definition qc_gen_runtime : G qc_runtime_spec := arbitrary.

Definition qc_lower (s : qc_runtime_spec) : Z := Z.of_nat (1 + Nat.modulo (spec_queryLower s) 4).
Definition qc_matches (s : qc_runtime_spec) (e : grace.event_log.Event) : bool :=
  let n := grace.event_log.event_sequenceNumber e in
  Z.leb (qc_lower s) n && match spec_queryUpper s with
                          | Some u => Z.leb n (qc_lower s + Z.of_nat (Nat.modulo u 4))
                          | None => true end.

Definition qc_runtime (s : qc_runtime_spec) : grace.event_log_seam.Runtime :=
  grace.event_log_seam.Build_Runtime qc_blank qc_malformed qc_trim (Z.of_nat (Nat.modulo (spec_maxPayloadSize s) 4))
    (fun _ => spec_queryMalformed s) (fun _ e => qc_matches s e) qc_stream_malformed qc_omitted qc_malformed
    (fun d => Z.of_nat (String.length d)).

(* Law 1 (host_laws.blank_not_malformed) on every string the pool holds. *)
Definition host_law_blank_not_malformed : bool :=
  List.forallb (fun s => implb (qc_blank s) (negb (qc_malformed s))) qc_pool.
