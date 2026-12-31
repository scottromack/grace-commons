(* judge_new.v: two judgments said again, in the contract's words (unit `spec-first: what each rule form means, the two theorems, and List
   checked, in Rocq`, step 4a, bullet 2): the fields of a new record (Input 4) and what an answer's arm says (Closed vocabulary 37 and the
   execution pipeline's Step 4). Each is said here WITHOUT the interpreter's own function, and followed by a lemma that it is equal to the
   interpreter's on every call (`new_record_eq`, `arm_says_eq`): a second reading that disagrees is a lemma that does not close.

   What NAMES a thing is shared with the interpreter and is not said again: which declaration a constant names (recDecl, memWord), the input a
   field's words are the words of (inputByWords), the record a call names (addressed), the value of a record's cell (cellOf). Written by hand, once. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp reading.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* ------------------------------------------------------------------------------------------------ the fields of a new record (Input 4) *)
(* Input 4: "IF the signature does not mark a kept input optional OR the kept input DOES NOT EQUAL blank THEN the action MUST record the kept input
   as the field the kept input is tied to." A kept input is an input of the call spelled as a field of the record (Term kept input: the input and
   the field sharing a name). A kept input is recorded as the text it carries; an input that is no string carries none (Input 3), so no field is
   recorded of it. The record's own key is the id the host allocated (Identity 2), under the field the atom identifies the record by. *)
Definition kept_text (cx : Ctx) (g : FldDecl) : option string :=
  match inputByWords cx (fldDecl_words g) with
  | Some (Input_Text t) => Some t
  | Some (Input_NotText _) => None
  | None => None
  end.

(* the fields of the record, the key's apart, each recorded from the input it is tied to, in the order the record declares them *)
Fixpoint recorded (cx : Ctx) (kf : string) (fs : list FldDecl) : list Cell :=
  match fs with
  | [] => []
  | g :: rest =>
      if String.eqb (fldDecl_name g) kf then recorded cx kf rest
      else match kept_text cx g with
           | Some t => Build_Cell (fldDecl_name g) t :: recorded cx kf rest
           | None => recorded cx kf rest
           end
  end.

(* the cells of the new record r, whose key is field kf and whose key's value is k *)
Definition new_record_m (cx : Ctx) (r kf k : string) : list Cell :=
  match recDecl cx r with
  | Some d => Build_Cell kf k :: recorded cx kf (recDecl_fields d)
  | None => []
  end.

(* ------------------------------------------------------------------------------------------------ what an answer's arm says (Step 4) *)
(* Execution pipeline, Step 4: "output = R(state_{t+1}, event)": an answer is read of the records as the call leaves them. A record the call
   put is as it was put (the first put of it, the call's writes being each of one record once); a record it did not put is as the call found it. *)
Fixpoint first_put (r : string) (ws : list Write) : option Stored :=
  match ws with
  | [] => None
  | Write_Put s :: rest => if String.eqb (stored_rec s) r then Some s else first_put r rest
  | Write_Remove _ :: rest => first_put r rest
  end.
Definition left_m (cx : Ctx) (ws : list Write) (r : string) : option Stored :=
  match first_put r ws with Some s => Some s | None => addressed cx r end.

(* a field of a record as the call leaves it: nothing where the record has no such field *)
Definition field_left (cx : Ctx) (ws : list Write) (r f : string) : option string :=
  match left_m cx ws r with Some s => cellOf s f | None => None end.

(* the values of fields of one record, all or none: an answer that carries a field the record does not have is no answer *)
Fixpoint values_left (cx : Ctx) (ws : list Write) (r : string) (fs : list FlE) : option (list string) :=
  match fs with
  | [] => Some []
  | FlE_FlOf y :: rest =>
      match field_left cx ws r (flOfArgs_fld y), values_left cx ws r rest with
      | Some v, Some vs => Some (v :: vs)
      | _, _ => None
      end
  end.

(* Closed vocabulary 37: an answer is a member's word, a field's value, or a member with the values of its fields *)
Definition arm_says_m (cx : Ctx) (ws : list Write) (arm : Arm) : option Answer :=
  match arm with
  | Arm_ArmMem m => match memWord cx m with Some w => Some (Answer_Member w) | None => None end
  | Arm_ArmFld x => match field_left cx ws (armFldArgs_r x) (armFldArgs_fld x) with Some v => Some (Answer_Value v) | None => None end
  | Arm_ArmCall x =>
      match values_left cx ws (armCallArgs_r x) (armCallArgs_fle x), memWord cx (armCallArgs_mem x) with
      | Some vs, Some w => Some (Answer_Found (Build_Found w vs))
      | _, _ => None
      end
  | Arm_ArmSet _ | Arm_ArmRec _ | Arm_ArmRecCall _ | Arm_ArmEveryRec _ | Arm_ArmEveryFld _ | Arm_ArmEveryCall _ | Arm_ArmCite _ | Arm_ArmCiteCall _ | Arm_ArmTrm _ => None
  end.

(* ------------------------------------------------------------------------------------------------ equal to the interpreter's, on every call *)
Lemma recorded_eq : forall cx kf fs,
  recorded cx kf fs = hydra.core.lib.optionals.givens
    (List.map (fun g => match inputByWords cx (fldDecl_words g) with
                        | Some i => match i with Input_Text t => Some (Build_Cell (fldDecl_name g) t) | Input_NotText _ => None end
                        | None => None end)
              (List.filter (fun g => negb (eqStr (fldDecl_name g) kf)) fs)).
Proof.
  intros cx kf. induction fs as [|g rest IH]; [reflexivity|]. simpl. rewrite eqStr_spec.
  destruct (String.eqb (fldDecl_name g) kf); simpl; [exact IH|].
  unfold kept_text. destruct (inputByWords cx (fldDecl_words g)) as [i|]; [|exact IH].
  destruct i as [t|u]; simpl; [f_equal; exact IH|exact IH].
Qed.

Lemma new_record_eq : forall cx r kf k, new_record_m cx r kf k = givenCells cx r kf k.
Proof.
  intros cx r kf k. unfold new_record_m, givenCells. destruct (recDecl cx r) as [d|]; [|reflexivity].
  cbn [hydra.core.lib.optionals.match_ hydra.core.lib.lists.concat2 hydra.core.lib.lists.map hydra.core.lib.lists.filter hydra.core.lib.logic.not].
  simpl. f_equal. rewrite recorded_eq. reflexivity.
Qed.

Lemma first_put_spec : forall r ws,
  hydra.core.lib.lists.head (hydra.core.lib.lists.bind ws (fun w => match w with
      | Write_Put s => hydra.core.lib.logic.ifElse (eqStr (stored_rec s) r) [s] []
      | _ => [] end)) = first_put r ws.
Proof.
  intros r. induction ws as [|w ws IH]; [reflexivity|]. destruct w as [s|u]; simpl.
  - unfold hydra.core.lib.logic.ifElse. rewrite eqStr_spec. destruct (String.eqb (stored_rec s) r); simpl; [reflexivity|].
    exact IH.
  - exact IH.
Qed.

Lemma left_eq : forall cx ws r, left_m cx ws r = leftRecord cx ws r.
Proof.
  intros cx ws r. unfold left_m, leftRecord. rewrite first_put_spec.
  destruct (first_put r ws); reflexivity.
Qed.

Lemma values_eq : forall cx ws r fs,
  values_left cx ws r fs =
  (match hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false
           (hydra.core.lib.lists.map (fun o => hydra.core.lib.optionals.isNone o)
             (hydra.core.lib.lists.map (fun e => match e with FlE_FlOf y =>
                 match leftRecord cx ws r with None => None | Some s => cellOf s (flOfArgs_fld y) end end) fs)) with
   | true => None
   | false => Some (hydra.core.lib.optionals.givens
        (hydra.core.lib.lists.map (fun e => match e with FlE_FlOf y =>
                 match leftRecord cx ws r with None => None | Some s => cellOf s (flOfArgs_fld y) end end) fs))
   end).
Proof.
  intros cx ws r. induction fs as [|[y] rest IH].
  - reflexivity.
  - simpl. unfold field_left. rewrite left_eq.
    unfold hydra.core.lib.lists.foldl, hydra.core.lib.lists.map in *. simpl.
    unfold hydra.core.lib.logic.or. simpl.
    rewrite fold_or. rewrite fold_or in IH.
    destruct (match leftRecord cx ws r with Some s => cellOf s (flOfArgs_fld y) | None => None end) as [v|] eqn:Ev; simpl.
    + rewrite IH. destruct (existsb (fun x => x) (List.map (fun o => hydra.core.lib.optionals.isNone o) (List.map _ rest))); reflexivity.
    + reflexivity.
Qed.

Lemma arm_says_eq : forall cx ws arm, arm_says_m cx ws arm = payAnswer cx ws arm.
Proof.
  intros cx ws arm. destruct arm as [m|x|x|?|?|?|?|?|?|?|?|?]; unfold arm_says_m, payAnswer.
  (* the nine arms no run gives a meaning: the interpreter has no answer for them, and neither has this one *)
  4-12: reflexivity.
  - simpl. destruct (memWord cx m); reflexivity.
  - simpl. unfold field_left. rewrite left_eq.
    destruct (leftRecord cx ws (armFldArgs_r x)) as [s|]; simpl; [|reflexivity].
    destruct (cellOf s (armFldArgs_fld x)); reflexivity.
  - rewrite values_eq. simpl.
    destruct (hydra.core.lib.lists.foldl _ false _) eqn:E.
    + destruct (memWord cx (armCallArgs_mem x)); reflexivity.
    + destruct (memWord cx (armCallArgs_mem x)); reflexivity.
Qed.
Print Assumptions new_record_eq.
Print Assumptions left_eq.
Print Assumptions values_eq.
Print Assumptions arm_says_eq.
