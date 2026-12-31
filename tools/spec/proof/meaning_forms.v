(* meaning_forms.v: beside each form of meaning.v, one small build that keeps it and one that breaks it, each decided by computing
   (unit `spec-first: what each rule form means, the two theorems, and List checked, in Rocq`, step 3). List's term is the spec; the
   host is the one the unit's tests use (blank is the empty string, malformed starts with `!`, the one bound is 3); the keeping build is
   the interpreter, the breaking builds are one line each. A form is read of one rule: the rule is List's n-th, counting from 0
   (tools/spec/planted.py lists them). *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp grace.spec_data meaning.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

Definition host3 : Host := Build_Host (fun s => String.eqb s "") (fun s => String.prefix "!" s) (fun s => hydra.core.lib.strings.length s) [3].
Definition lst : Spec := grace.spec_data.List.
Definition L1 : Stored := Build_Stored "rec_1" [Build_Cell "fld_1_1" "L1"; Build_Cell "fld_1_2" "a"; Build_Cell "fld_1_3" "u"].
Definition store1 : list Stored := [L1].
Definition rule (n : nat) : Rule := nth n (spec_rules lst) (Rule_PRun (Run_RDo (Build_RDoArgs "" (Cnd_CNone tt) (Eff_ENoWrite tt)))).
Definition txt (s : string) : Input := Input_Text s.
Definition call (a : string) (ins : list string) : Call := Build_Call a (List.map txt ins) "N1".
Definition call_i (a : string) (ins : list Input) : Call := Build_Call a ins "N1".
Definition MAKE := "act_1". Definition RENAME := "act_2". Definition DELETE := "act_3". Definition READ := "act_4".

(* the keeping build: the interpreter. The breaking builds answer as it does, but for the one thing a form says. *)
Definition interp : Build := fun h st c => interpret lst h c st.
Definition at_call (b : Build) (c : Call) : Outcome := b host3 store1 c.
Definition form (n : nat) (b : Build) (c : Call) : bool :=
  match read_call lst host3 store1 c with Some cx => keeps_rule cx (rule n) (at_call b c) | None => false end.
Definition line (f : Ctx -> Outcome -> bool) (b : Build) (c : Call) : bool :=
  match read_call lst host3 store1 c with Some cx => f cx (at_call b c) | None => false end.
Definition after (b : Build) (f : Outcome -> Outcome) : Build := fun h st c => f (b h st c).
Definition with_writes (ws : list Write) (o : Outcome) : Outcome :=
  match o with Outcome_Answered a => Outcome_Answered (Build_Answered (answered_answer a) ws) | o => o end.
Definition add_write (w : Write) (o : Outcome) : Outcome := match o with Outcome_Answered a => with_writes (w :: answered_writes a) o | o => o end.
Definition say (ans : Answer) (o : Outcome) : Outcome := match o with Outcome_Answered a => Outcome_Answered (Build_Answered ans (answered_writes a)) | o => o end.

(* the whole: the interpreter's outcome keeps every rule and every line, on the calls below *)
Definition calls : list Call :=
  [call RENAME ["L1"; "b"]; call RENAME ["L2"; "b"]; call RENAME ["L2"; ""]; call RENAME ["L1"; ""]; call RENAME ["!x"; "b"];
   call MAKE ["x"; "y"]; call MAKE ["x"]; call DELETE ["L1"]; call DELETE ["L2"]; call READ ["L1"]; call READ ["L2"];
   call "act_9" []; call_i READ [Input_NotText tt]; call_i READ [txt "!x"]; call_i RENAME [Input_NotText tt; txt "b"]; call_i DELETE []].
Example interpreter_keeps_every_rule_on_these_calls : forallb (fun c => kept lst host3 store1 c (at_call interp c)) calls = true.
Proof. vm_compute. reflexivity. Qed.

(* IF <condition> THEN <action> MUST answer <refusal>: rule 15, Rename: unknown-list where no list EXISTS for the id *)
Example refuse_kept : form 15 interp (call RENAME ["L2"; "b"]) = true.
Proof. vm_compute. reflexivity. Qed.
Example refuse_broken_by_admitting : form 15 (after interp (fun _ => Outcome_Answered (Build_Answered (Answer_Member "ok") []))) (call RENAME ["L2"; "b"]) = false.
Proof. vm_compute. reflexivity. Qed.
(* the refusal a rule gives is the refusal answered, or one listed before it: invalid-name stands before unknown-list on Rename's line *)
Example refuse_kept_by_an_earlier_refusal : form 15 interp (call RENAME ["L2"; ""]) = true.
Proof. vm_compute. reflexivity. Qed.
Example refuse_broken_by_a_later_refusal : form 12 (after interp (fun _ => Outcome_Refused "storage-failure")) (call RENAME ["L1"; ""]) = false.
Proof. vm_compute. reflexivity. Qed.
(* where the condition holds on a record by an input that is no string, no refusal is decided (Refusal 2): the form says nothing then *)
Example refuse_says_nothing_where_the_id_is_bad : form 15 (after interp (fun _ => Outcome_Answered (Build_Answered (Answer_Member "ok") []))) (call RENAME ["!x"; "b"]) = true.
Proof. vm_compute. reflexivity. Qed.

(* Refusal 1: the refusal listed first among those that hold. L2 with a blank name: invalid-name and unknown-list both hold *)
Example line_kept : line keeps_refusal_line interp (call RENAME ["L2"; ""]) = true.
Proof. vm_compute. reflexivity. Qed.
Example line_broken_by_the_one_listed_after : line keeps_refusal_line (after interp (fun _ => Outcome_Refused "unknown-list")) (call RENAME ["L2"; ""]) = false.
Proof. vm_compute. reflexivity. Qed.
Example line_broken_by_a_refusal_that_does_not_hold : line keeps_refusal_line (after interp (fun _ => Outcome_Refused "invalid-author")) (call RENAME ["L1"; "b"]) = false.
Proof. vm_compute. reflexivity. Qed.

(* and where a refusal holds the call is refused: a malformed id holds invalid-request (the contract's), and admitting the call breaks the line *)
Example line_kept_by_the_contract_refusal : line keeps_refusal_line interp (call RENAME ["!x"; "b"]) = true.
Proof. vm_compute. reflexivity. Qed.
Example line_broken_by_admitting_what_the_contract_refuses :
  line keeps_refusal_line (after interp (fun _ => Outcome_Answered (Build_Answered (Answer_Member "ok") []))) (call RENAME ["!x"; "b"]) = false.
Proof. vm_compute. reflexivity. Qed.

(* MUST give the new record a value: rule 5, Make *)
Example give_kept : form 5 interp (call MAKE ["x"; "y"]) = true.
Proof. vm_compute. reflexivity. Qed.
Example give_broken_by_writing_nothing : form 5 (after interp (with_writes [])) (call MAKE ["x"; "y"]) = false.
Proof. vm_compute. reflexivity. Qed.

(* MUST replace a field with a value IF ...: rule 6, Rename's name *)
Example replace_kept : form 6 interp (call RENAME ["L1"; "b"]) = true.
Proof. vm_compute. reflexivity. Qed.
Example replace_broken_by_putting_the_old_name : form 6 (after interp (with_writes [Write_Put L1])) (call RENAME ["L1"; "b"]) = false.
Proof. vm_compute. reflexivity. Qed.

(* MUST take out the record: rule 8, Delete *)
Example takeout_kept : form 8 interp (call DELETE ["L1"]) = true.
Proof. vm_compute. reflexivity. Qed.
Example takeout_broken_by_leaving_it : form 8 (after interp (with_writes [])) (call DELETE ["L1"]) = false.
Proof. vm_compute. reflexivity. Qed.

(* MUST NOT write: rule 22, Read *)
Example nowrite_kept : form 22 interp (call READ ["L1"]) = true.
Proof. vm_compute. reflexivity. Qed.
Example nowrite_broken_by_a_put : form 22 (after interp (add_write (Write_Put L1))) (call READ ["L1"]) = false.
Proof. vm_compute. reflexivity. Qed.

(* IF <condition> THEN <action> MUST answer <answer>: rule 20, Read answers its name and author where the list exists *)
Example answer_kept : form 20 interp (call READ ["L1"]) = true.
Proof. vm_compute. reflexivity. Qed.
Example answer_broken_by_another_answer : form 20 (after interp (say (Answer_Member "none"))) (call READ ["L1"]) = false.
Proof. vm_compute. reflexivity. Qed.
Example answer_broken_by_no_outcome : form 20 (fun _ _ _ => Outcome_Unreadable tt) (call READ ["L1"]) = false.
Proof. vm_compute. reflexivity. Qed.

(* Read 8: an admitted call writes only what a rule of its action names. Every form below is kept and the line is not *)
Example writes_named_kept : line keeps_writes_named interp (call RENAME ["L1"; "b"]) = true.
Proof. vm_compute. reflexivity. Qed.
Example writes_named_broken_by_a_stray_write_the_forms_do_not_see :
  forallb (fun ru => match read_call lst host3 store1 (call RENAME ["L1"; "b"]) with Some cx => keeps_rule cx ru (at_call (after interp (add_write (Write_Remove (Build_Removal "rec_1" "L9")))) (call RENAME ["L1"; "b"])) | None => false end) (spec_rules lst) = true /\
  line keeps_writes_named (after interp (add_write (Write_Remove (Build_Removal "rec_1" "L9")))) (call RENAME ["L1"; "b"]) = false.
Proof. split; vm_compute; reflexivity. Qed.
(* the order of writes, and a record put twice, say nothing: the same writes are the same records left *)
Example writes_in_another_order_are_the_same : line keeps_writes_named (after interp (fun o => with_writes (rev (writes_of o) ++ writes_of o) o)) (call RENAME ["L1"; "b"]) = true.
Proof. vm_compute. reflexivity. Qed.

(* an answer is an answer some rule that holds gives: a call no answer rule answers, or whose arm reads a field the record lacks, has no outcome *)
Example answers_only_kept : line keeps_answers_only interp (call READ ["L1"]) = true.
Proof. vm_compute. reflexivity. Qed.
Example answers_only_broken_by_an_answer_no_rule_gives : line keeps_answers_only (after interp (say (Answer_Value "x"))) (call READ ["L1"]) = false.
Proof. vm_compute. reflexivity. Qed.

(* a call that names no action of the spec has no outcome *)
Example no_action_kept : kept lst host3 store1 (call "act_9" []) (at_call interp (call "act_9" [])) = true.
Proof. vm_compute. reflexivity. Qed.
Example no_action_broken_by_an_answer : kept lst host3 store1 (call "act_9" []) (Outcome_Answered (Build_Answered (Answer_Member "ok") [])) = false.
Proof. vm_compute. reflexivity. Qed.
