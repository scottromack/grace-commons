(* meaning_forms.v: beside each form of meaning.v, one small build that keeps it and one that breaks it, each decided by computing
   (unit `spec-first: what each rule form means, the two theorems, and List checked, in Rocq`, step 3). List's term is the spec; the
   host is the one the unit's tests use (blank is the empty string, malformed starts with `!`, the one bound is 3); the keeping build is
   the interpreter, the breaking builds are one line each. A form is read of one rule: the rule is List's n-th, counting from 0
   (tools/spec/planted.py lists them). *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp grace.spec_data meaning.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

Definition host3 : Host := Build_Host (fun s => String.eqb s "") (fun s => String.prefix "!" s) (fun s => hydra.core.lib.strings.length s) [3] (fun _ => None).
Definition lst : Spec := grace.spec_data.List.
Definition L1 : Stored := Build_Stored "rec_1" [Build_Cell "fld_1_1" "L1"; Build_Cell "fld_1_2" "a"; Build_Cell "fld_1_3" "u"].
Definition store1 : list Stored := [L1].
Definition rule (n : nat) : Rule := nth n (spec_rules lst) (Rule_PRun (Run_RDo (Build_RDoArgs "" (Cnd_CNone tt) (Eff_ENoWrite tt)))).
Definition txt (s : string) : Input := Input_Text s.
Definition call (a : string) (ins : list string) : Call := Build_Call a (List.map txt ins) "N1" None.
Definition call_i (a : string) (ins : list Input) : Call := Build_Call a ins "N1" None.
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
   call "act_9" []; call_i READ [Input_NotText tt]; call_i READ [txt "!x"]; call_i RENAME [Input_NotText tt; txt "b"]; call_i DELETE [];
   call_i MAKE [Input_LeftOut tt; txt "y"]; call_i MAKE [txt "x"; Input_LeftOut tt]; call MAKE []; call_i RENAME [Input_LeftOut tt; txt "b"];
   call_i RENAME [txt "L1"; Input_LeftOut tt]; call_i READ [Input_LeftOut tt]; call_i DELETE [Input_LeftOut tt]].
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

(* An input the call leaves out is blank (GRACE-lang Term blank), and is neither no string nor malformed: [Make List] with no name is answered invalid-name
   (Operation 2, rule 11) and not invalid-request. The refusal line is kept by the interpreter and by a build that answers invalid-name; it is broken by one
   that answers invalid-request, which holds of no call that carries a string or leaves one out where a rule names the blank (Refusal 1). *)
Definition no_name := call_i MAKE [Input_LeftOut tt; txt "y"].
Example left_out_name_is_invalid_name : at_call interp no_name = Outcome_Refused "invalid-name".
Proof. vm_compute. reflexivity. Qed.
Example left_out_name_kept : form 11 interp no_name = true /\ line keeps_refusal_line interp no_name = true.
Proof. split; vm_compute; reflexivity. Qed.
Example left_out_name_kept_by_invalid_name : line keeps_refusal_line (after interp (fun _ => Outcome_Refused "invalid-name")) no_name = true.
Proof. vm_compute. reflexivity. Qed.
Example left_out_name_broken_by_invalid_request : line keeps_refusal_line (after interp (fun _ => Outcome_Refused "invalid-request")) no_name = false.
Proof. vm_compute. reflexivity. Qed.
Example left_out_id_is_invalid_id : at_call interp (call_i RENAME [Input_LeftOut tt; txt "b"]) = Outcome_Refused "invalid-id" /\
  at_call interp (call_i DELETE [Input_LeftOut tt]) = Outcome_Refused "invalid-id" /\ at_call interp (call MAKE []) = Outcome_Refused "invalid-name".
Proof. repeat split; vm_compute; reflexivity. Qed.
Example left_out_id_broken_by_invalid_request : line keeps_refusal_line (after interp (fun _ => Outcome_Refused "invalid-request")) (call_i RENAME [Input_LeftOut tt; txt "b"]) = false.
Proof. vm_compute. reflexivity. Qed.
(* what no rule names is refused as the contract says: Read List has no rule on a blank id and no refusal but the contract's, so an id left out is read as none *)
Example left_out_read_id_is_none : at_call interp (call_i READ [Input_LeftOut tt]) = Outcome_Answered (Build_Answered (Answer_Member "none") []).
Proof. vm_compute. reflexivity. Qed.
Example no_string_is_still_invalid_request : at_call interp (call_i MAKE [Input_NotText tt; txt "y"]) = Outcome_Refused "invalid-request".
Proof. vm_compute. reflexivity. Qed.

(* A field a record lacks is blank where the record stands: a stored list that has no author EQUALS blank; where no record stands the operand is absent *)
Definition L0 : Stored := Build_Stored "rec_1" [Build_Cell "fld_1_1" "L1"; Build_Cell "fld_1_2" "a"].
Definition cx0 : option Ctx := read_call lst host3 [L0] (call RENAME ["L1"; "b"]).
Example lacking_field_is_blank : match cx0 with Some cx => operandOf cx (Val_VStored (Build_VStoredArgs "rec_1" "fld_1_3")) | None => Operand_Absent tt end = Operand_Blank tt.
Proof. vm_compute. reflexivity. Qed.
Example no_record_reads_nothing : match read_call lst host3 store1 (call RENAME ["L2"; "b"]) with Some cx => operandOf cx (Val_VStored (Build_VStoredArgs "rec_1" "fld_1_3")) | None => Operand_Blank tt end = Operand_Absent tt.
Proof. vm_compute. reflexivity. Qed.

(* The `optional` mark is kept in the action's declaration: [Make List] with its author optional and no rule on a blank author records no field of an author
   left out or blank, and is not refused for it (Input 8, Input 4, Input 18). The build that records the blank author breaks the writes' line (Read 8). *)
Fixpoint opt_second (sn : list Snake) : list Snake :=
  match sn with [a; Snake_MkSnake w] => [a; Snake_MkSnakeOpt w] | [a; Snake_MkSnakeOpt w] => [a; Snake_MkSnakeOpt w] | x :: r => x :: opt_second r | [] => [] end.
Definition opt_sig (g : Sig) : Sig :=
  match g with
  | Sig_SigOf x => match sigOfArgs_sigc x with
                   | SigC_SigCall y => Sig_SigOf (Build_SigOfArgs (SigC_SigCall (Build_SigCallArgs (sigCallArgs_snake y) (opt_second (sigCallArgs_snake2 y)))) (sigOfArgs_siga x) (sigOfArgs_sigr x))
                   | _ => g end
  | _ => g end.
Fixpoint opt_first_op (es : list Entry) : list Entry :=
  match es with
  | [] => []
  | Entry_EntryOp x :: rest => Entry_EntryOp (Build_EntryOpArgs (entryOpArgs_hd x) (opt_sig (entryOpArgs_sig x))) :: rest
  | e :: rest => e :: opt_first_op rest
  end.
(* List with Make's author optional, and the rule Operation 3 gives Make (rule 13, invalid-author) taken out: no page says this, it is a plant of the unit's *)
Definition lst_opt : Spec := Build_Spec (spec_lines lst) (opt_first_op (spec_entries lst)) (firstn 13 (spec_rules lst) ++ skipn 14 (spec_rules lst)).
Definition interp_o : Build := fun h st c => interpret lst_opt h c st.
Definition line_o (f : Ctx -> Outcome -> bool) (b : Build) (c : Call) : bool :=
  match read_call lst_opt host3 store1 c with Some cx => f cx (b host3 store1 c) | None => false end.
Definition made (cells : list Cell) : Outcome := Outcome_Answered (Build_Answered (Answer_Value "N1") [Write_Put (Build_Stored "rec_1" cells)]).
Example optional_mark_is_kept : match read_call lst_opt host3 store1 (call MAKE ["x"; "y"]) with Some cx => actDecl_opts (ctx_act cx) | None => [] end = [false; true].
Proof. vm_compute. reflexivity. Qed.
Example optional_left_out_is_not_refused_nor_recorded :
  at_call interp_o (call_i MAKE [txt "x"; Input_LeftOut tt]) = made [Build_Cell "fld_1_1" "N1"; Build_Cell "fld_1_2" "x"] /\
  at_call interp_o (call MAKE ["x"; ""]) = made [Build_Cell "fld_1_1" "N1"; Build_Cell "fld_1_2" "x"] /\
  at_call interp_o (call MAKE ["x"; "y"]) = made [Build_Cell "fld_1_1" "N1"; Build_Cell "fld_1_2" "x"; Build_Cell "fld_1_3" "y"] /\
  at_call interp_o (call MAKE ["x"]) = made [Build_Cell "fld_1_1" "N1"; Build_Cell "fld_1_2" "x"] /\
  at_call interp_o (call_i MAKE [txt "x"; Input_NotText tt]) = Outcome_Refused "invalid-request" /\
  at_call interp_o (call MAKE ["x"; "!y"]) = Outcome_Refused "invalid-request" /\
  at_call interp_o (call_i MAKE [Input_LeftOut tt; txt "y"]) = Outcome_Refused "invalid-name".
Proof. repeat split; vm_compute; reflexivity. Qed.
Example optional_left_out_writes_line_kept : line_o keeps_writes_named interp_o (call_i MAKE [txt "x"; Input_LeftOut tt]) = true.
Proof. vm_compute. reflexivity. Qed.
Example optional_left_out_writes_line_broken_by_recording_it :
  line_o keeps_writes_named (after interp_o (with_writes [Write_Put (Build_Stored "rec_1" [Build_Cell "fld_1_1" "N1"; Build_Cell "fld_1_2" "x"; Build_Cell "fld_1_3" ""])])) (call_i MAKE [txt "x"; Input_LeftOut tt]) = false.
Proof. vm_compute. reflexivity. Qed.
Example optional_blank_writes_line_broken_by_recording_it :
  line_o keeps_writes_named (after interp_o (with_writes [Write_Put (Build_Stored "rec_1" [Build_Cell "fld_1_1" "N1"; Build_Cell "fld_1_2" "x"; Build_Cell "fld_1_3" ""])])) (call MAKE ["x"; ""]) = false.
Proof. vm_compute. reflexivity. Qed.

(* A replace with what is blank (unit `spec-first: every rule that sets a field is read as a list of fields set`, step 5): in List's Rename, whose name input here is marked optional and whose
   refusal of a blank name (rule 12) is taken out: no page says this, it is a plant of the unit's. A name left out or blank replaces the list's name with nothing: the one put has no name. *)
Fixpoint opt_op (n : nat) (es : list Entry) : list Entry :=
  match es with
  | [] => []
  | Entry_EntryOp x :: rest => match n with
                               | O => Entry_EntryOp (Build_EntryOpArgs (entryOpArgs_hd x) (opt_sig (entryOpArgs_sig x))) :: rest
                               | S m => Entry_EntryOp x :: opt_op m rest end
  | e :: rest => e :: opt_op n rest
  end.
Definition lst_rn : Spec := Build_Spec (spec_lines lst) (opt_op 1 (spec_entries lst)) (firstn 12 (spec_rules lst) ++ skipn 13 (spec_rules lst)).
Definition interp_rn : Build := fun h st c => interpret lst_rn h c st.
Definition form_rn (n : nat) (b : Build) (c : Call) : bool :=
  match read_call lst_rn host3 store1 c with Some cx => keeps_rule cx (rule n) (b host3 store1 c) | None => false end.
Definition renamed (cells : list Cell) : Outcome := Outcome_Answered (Build_Answered (Answer_Member "ok") [Write_Put (Build_Stored "rec_1" cells)]).
Definition rn_no_name : list Cell := [Build_Cell "fld_1_1" "L1"; Build_Cell "fld_1_3" "u"].
Definition old_name : list Cell := [Build_Cell "fld_1_1" "L1"; Build_Cell "fld_1_2" "a"; Build_Cell "fld_1_3" "u"].
Definition blank_name : list Cell := [Build_Cell "fld_1_1" "L1"; Build_Cell "fld_1_2" ""; Build_Cell "fld_1_3" "u"].
Definition left_out : Call := call_i RENAME [txt "L1"; Input_LeftOut tt].
Definition blank_in : Call := call RENAME ["L1"; ""].

Example rename_mark_is_kept : match read_call lst_rn host3 store1 (call RENAME ["L1"; "b"]) with Some cx => actDecl_opts (ctx_act cx) | None => [] end = [false; true].
Proof. vm_compute. reflexivity. Qed.
(* a name left out or blank: the put has the list's id and author and no name; a name: the name replaced in its place *)
Example blank_name_leaves_the_name_with_nothing :
  at_call interp_rn left_out = renamed rn_no_name /\ at_call interp_rn blank_in = renamed rn_no_name /\
  at_call interp_rn (call RENAME ["L1"; "b"]) = renamed [Build_Cell "fld_1_1" "L1"; Build_Cell "fld_1_2" "b"; Build_Cell "fld_1_3" "u"].
Proof. repeat split; vm_compute; reflexivity. Qed.
Example replace_with_nothing_kept : form_rn 6 interp_rn left_out = true /\ form_rn 6 interp_rn blank_in = true.
Proof. split; vm_compute; reflexivity. Qed.
(* a build that keeps the old name, and one that writes the blank text as the name, break the rule *)
Example replace_with_nothing_broken_by_keeping_the_old_name :
  form_rn 6 (fun _ _ _ => renamed old_name) left_out = false /\ form_rn 6 (fun _ _ _ => renamed old_name) blank_in = false.
Proof. split; vm_compute; reflexivity. Qed.
Example replace_with_nothing_broken_by_writing_the_blank :
  form_rn 6 (fun _ _ _ => renamed blank_name) left_out = false /\ form_rn 6 (fun _ _ _ => renamed blank_name) blank_in = false.
Proof. split; vm_compute; reflexivity. Qed.
(* a put of no list at all is not the rule kept either: the record the name is taken from stands in the store *)
Example replace_with_nothing_broken_by_no_write : form_rn 6 (fun _ _ _ => Outcome_Answered (Build_Answered (Answer_Member "ok") [])) left_out = false.
Proof. vm_compute. reflexivity. Qed.

(* A give of a value (unit `spec-first: every rule that sets a field is read as a list of fields set`, step 4; credential-meanings.md, 1): in List's Make, which makes the record, a rule
   gives the new list its author the name. No page says this: it is a plant of the unit's. The new record's one put has the key, each field a rule of the action gives whose condition holds,
   with its value, and each field no rule names, from the input of its name. *)
Definition gives_author (cnd : Cnd) : Rule :=
  Rule_PRun (Run_RDo (Build_RDoArgs "act_1" cnd (Eff_ESet (Build_ESetArgs (Verb_VGive tt) "rec_1" "fld_1_3" (Src_SVal (Val_VRef (Ref_RCarried "inp_1_1"))))))).
Definition name_is_author : Cnd :=
  Cnd_CIf (Cond_COne (Prt_PCmp (Cmp_CmpOf (Build_CmpOfArgs (Val_VRef (Ref_RCarried "inp_1_1")) (Op_OEq tt) (Val_VRef (Ref_RCarried "inp_1_2")))))).
Definition lst_gv (cnd : Cnd) : Spec := Build_Spec (spec_lines lst) (spec_entries lst) (spec_rules lst ++ [gives_author cnd]).
Definition interp_gv (cnd : Cnd) : Build := fun h st c => interpret (lst_gv cnd) h c st.
Definition form_gv (cnd : Cnd) (b : Build) (c : Call) : bool :=
  match read_call (lst_gv cnd) host3 store1 c with Some cx => keeps_rule cx (gives_author cnd) (b host3 store1 c) | None => false end.
Definition line_gv (cnd : Cnd) (f : Ctx -> Outcome -> bool) (b : Build) (c : Call) : bool :=
  match read_call (lst_gv cnd) host3 store1 c with Some cx => f cx (b host3 store1 c) | None => false end.
Definition nm (cells : list Cell) : Build := fun _ _ _ => made cells.
Definition cell3 (a : string) : list Cell := [Build_Cell "fld_1_1" "N1"; Build_Cell "fld_1_2" "x"; Build_Cell "fld_1_3" a].

(* the interpreter puts the new list with the author the rule gives (the name), not the author the call carries *)
Example giveval_puts_the_value_not_the_input : at_call (interp_gv (Cnd_CNone tt)) (call MAKE ["x"; "y"]) = made (cell3 "x").
Proof. vm_compute. reflexivity. Qed.
Example giveval_kept : form_gv (Cnd_CNone tt) (interp_gv (Cnd_CNone tt)) (call MAKE ["x"; "y"]) = true.
Proof. vm_compute. reflexivity. Qed.
(* a build that leaves the field out, and one that writes the input where the rule gives another value, break the rule *)
Example giveval_broken_by_leaving_the_field_out :
  form_gv (Cnd_CNone tt) (nm [Build_Cell "fld_1_1" "N1"; Build_Cell "fld_1_2" "x"]) (call MAKE ["x"; "y"]) = false.
Proof. vm_compute. reflexivity. Qed.
Example giveval_broken_by_writing_the_input : form_gv (Cnd_CNone tt) (nm (cell3 "y")) (call MAKE ["x"; "y"]) = false.
Proof. vm_compute. reflexivity. Qed.
(* where the condition holds the field is given; where it fails the rule says nothing, and the writes line says the record has no such field *)
Example giveval_if_kept_where_it_holds : form_gv name_is_author (interp_gv name_is_author) (call MAKE ["x"; "x"]) = true.
Proof. vm_compute. reflexivity. Qed.
Example giveval_if_leaves_the_field_out_where_it_fails : at_call (interp_gv name_is_author) (call MAKE ["x"; "y"]) = made [Build_Cell "fld_1_1" "N1"; Build_Cell "fld_1_2" "x"].
Proof. vm_compute. reflexivity. Qed.
Example giveval_if_kept_where_it_fails : form_gv name_is_author (interp_gv name_is_author) (call MAKE ["x"; "y"]) = true.
Proof. vm_compute. reflexivity. Qed.
Example giveval_if_writes_line_kept : line_gv name_is_author keeps_writes_named (interp_gv name_is_author) (call MAKE ["x"; "y"]) = true.
Proof. vm_compute. reflexivity. Qed.
Example giveval_if_broken_by_writing_the_field_where_it_fails : line_gv name_is_author keeps_writes_named (nm (cell3 "y")) (call MAKE ["x"; "y"]) = false.
Proof. vm_compute. reflexivity. Qed.
Example giveval_if_broken_by_leaving_the_field_out_where_it_holds : form_gv name_is_author (nm [Build_Cell "fld_1_1" "N1"; Build_Cell "fld_1_2" "x"]) (call MAKE ["x"; "x"]) = false.
Proof. vm_compute. reflexivity. Qed.
