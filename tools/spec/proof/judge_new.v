(* judge_new.v: two judgments said again, in the contract's words (unit `spec-first: what each rule form means, the two theorems, and List
   checked, in Rocq`, step 4a, bullet 2): the fields of a new record (Input 4) and what an answer's arm says (Closed vocabulary 37 and the
   execution pipeline's Step 4). Each is said here WITHOUT the interpreter's own function, and followed by a lemma that it is equal to the
   interpreter's on every call (`new_record_eq`, `arm_says_eq`): a second reading that disagrees is a lemma that does not close.

   What NAMES a thing is shared with the interpreter and is not said again: which declaration a constant names (recDecl, memWord), the input a
   field's words are the words of (inputByWords), the record a call names (addressed), the value of a record's cell (cellOf). Written by hand, once. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp reading.
Require Import judge_inputs.
From Stdlib Require Import micromega.Lia.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* ------------------------------------------------------------------------------------------------ the fields of a new record (Input 4) *)
(* Input 4: "IF the signature does not mark a kept input optional OR the kept input DOES NOT EQUAL blank THEN the action MUST record the kept input
   as the field the kept input is tied to." A kept input is an input of the call spelled as a field of the record (Term kept input: the input and
   the field sharing a name). A kept input is recorded as the text it carries; an input that is no string carries none (Input 3), and an input left
   out carries none either: no field is recorded of it. A kept input the signature marks optional, and that is blank, is not recorded (Input 4's
   own condition: the signature does not mark it optional OR it DOES NOT EQUAL blank). The record's own key is the id the host allocated (Identity 2),
   under the field the atom identifies the record by. *)

(* the signature marks optional the first input whose words these are (the mark MkSnakeOpt, kept in the action's declaration beside the words) *)
Fixpoint optional_spelled (ins : list (list string)) (opts : list bool) (w : list string) : bool :=
  match ins with
  | [] => false
  | i :: rest => if eqWords i w then match opts with o :: _ => o | [] => false end else optional_spelled rest (List.tl opts) w
  end.

Definition kept_text (cx : Ctx) (g : FldDecl) : option string :=
  match inputByWords cx (fldDecl_words g) with
  | Some (Input_Text t) =>
      if optional_spelled (actDecl_ins (ctx_act cx)) (actDecl_opts (ctx_act cx)) (fldDecl_words g) && host_isBlank (ctx_host cx) t then None else Some t
  | Some (Input_NotText _) => None
  | Some (Input_LeftOut _) => None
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
Lemma atNat_nth_j : forall {A} (xs : list A) (n : nat), hydra.core.lib.lists.atNat n xs = nth_error xs n.
Proof. intros A xs. induction xs as [|h t IH]; intros [|n]; simpl; try reflexivity. apply IH. Qed.

Lemma at_nth_j : forall {A} (xs : list A) (k : Z), 1 <= k -> hydra.core.lib.lists.at_ (k - 1) xs = nth_error xs (Z.to_nat (k - 1)).
Proof.
  intros A xs k Hk. unfold hydra.core.lib.lists.at_. destruct (Z.ltb (k - 1) 0) eqn:E; [apply Z.ltb_lt in E; lia|]. apply atNat_nth_j.
Qed.

Lemma optional_spelled_nil : forall ins w, optional_spelled ins [] w = false.
Proof. induction ins as [|i rest IH]; intros w; simpl; [reflexivity|]. destruct (eqWords i w); [reflexivity|]. exact (IH w). Qed.

Lemma count_from_ge : forall n k j, In j (count_from k n) -> k <= j.
Proof. induction n as [|n IH]; intros k j H; simpl in H; [contradiction|]. destruct H as [<-|H]; [lia|]. apply IH in H. lia. Qed.

(* the interpreter finds the place of the input by counting from k over the whole signature; the second reading walks the signature's tail, the
   places before k being `pre` of the signature and `prefo` of its marks *)
Lemma optional_find : forall w ins pre ins0 prefo opts opts0 k,
  ins0 = (pre ++ ins)%list -> opts0 = (prefo ++ opts)%list -> List.length pre = Z.to_nat (k - 1) -> List.length prefo = Z.to_nat (k - 1) -> 1 <= k ->
  match List.find (fun j => match hydra.core.lib.lists.at_ (j - 1) ins0 with Some x => eqWords x w | None => false end) (count_from k (List.length ins)) with
  | Some j => match hydra.core.lib.lists.at_ (j - 1) opts0 with Some o => o | None => false end
  | None => false
  end = optional_spelled ins opts w.
Proof.
  intros w ins. induction ins as [|i rest IH]; intros pre ins0 prefo opts opts0 k H0 Ho0 Hp Hq Hk; [reflexivity|].
  assert (Hat : hydra.core.lib.lists.at_ (k - 1) ins0 = Some i).
  { rewrite (at_nth_j ins0 k Hk), H0, nth_error_app2 by lia. replace (Z.to_nat (k - 1) - List.length pre)%nat with 0%nat by lia. reflexivity. }
  cbn [List.length count_from List.find optional_spelled]. rewrite Hat. destruct (eqWords i w) eqn:Ew.
  - rewrite (at_nth_j opts0 k Hk), Ho0, nth_error_app2 by lia. replace (Z.to_nat (k - 1) - List.length prefo)%nat with 0%nat by lia.
    destruct opts as [|o os]; reflexivity.
  - destruct opts as [|o os]; cbn [List.tl].
    + rewrite optional_spelled_nil.
      destruct (List.find _ (count_from (k + 1) (List.length rest))) as [j|] eqn:Ef; [|reflexivity].
      apply List.find_some in Ef. destruct Ef as [Hin _]. apply count_from_ge in Hin.
      rewrite (at_nth_j opts0 j ltac:(lia)), Ho0. rewrite List.app_nil_r. rewrite (proj2 (nth_error_None prefo (Z.to_nat (j - 1)))) by lia. reflexivity.
    + apply (IH (pre ++ [i])%list ins0 (prefo ++ [o])%list os opts0 (k + 1)).
      * rewrite H0, <- List.app_assoc. reflexivity.
      * rewrite Ho0, <- List.app_assoc. reflexivity.
      * rewrite List.length_app. simpl. lia.
      * rewrite List.length_app. simpl. lia.
      * lia.
Qed.

Lemma optionalByWords_eq : forall cx w, optionalByWords cx w = optional_spelled (actDecl_ins (ctx_act cx)) (actDecl_opts (ctx_act cx)) w.
Proof.
  intros cx w. unfold optionalByWords. rewrite <- (optional_find w (actDecl_ins (ctx_act cx)) [] (actDecl_ins (ctx_act cx)) [] (actDecl_opts (ctx_act cx)) (actDecl_opts (ctx_act cx)) 1)
    by (simpl; reflexivity || lia).
  unfold hydra.core.lib.optionals.match_, hydra.core.lib.lists.length. rewrite indices_count, lists_find. reflexivity.
Qed.

Lemma recorded_eq : forall cx kf fs,
  recorded cx kf fs = hydra.core.lib.optionals.givens
    (List.map (fun g => match inputByWords cx (fldDecl_words g) with
                        | Some i => match i with
                                    | Input_Text t => hydra.core.lib.logic.ifElse (hydra.core.lib.logic.and (optionalByWords cx (fldDecl_words g)) (host_isBlank (ctx_host cx) t))
                                                        None (Some (Build_Cell (fldDecl_name g) t))
                                    | Input_NotText _ => None
                                    | Input_LeftOut _ => None end
                        | None => None end)
              (List.filter (fun g => negb (eqStr (fldDecl_name g) kf)) fs)).
Proof.
  intros cx kf. induction fs as [|g rest IH]; [reflexivity|]. simpl. rewrite eqStr_spec.
  destruct (String.eqb (fldDecl_name g) kf); simpl; [exact IH|].
  unfold kept_text. destruct (inputByWords cx (fldDecl_words g)) as [i|]; [|exact IH].
  destruct i as [t|u|u]; simpl; [|exact IH|exact IH].
  unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and. rewrite optionalByWords_eq.
  destruct (optional_spelled (actDecl_ins (ctx_act cx)) (actDecl_opts (ctx_act cx)) (fldDecl_words g) && host_isBlank (ctx_host cx) t); simpl; [exact IH|].
  f_equal. exact IH.
Qed.

(* what Input 4 and Input 18 say of a kept input, in the second reading: no field is recorded of an input left out, nor of an optional input that is blank; a
   required input, or an optional one that is not blank, is recorded as the text it carries *)
Lemma kept_left_out_records_nothing : forall cx g u, inputByWords cx (fldDecl_words g) = Some (Input_LeftOut u) -> kept_text cx g = None.
Proof. intros cx g u H. unfold kept_text. rewrite H. reflexivity. Qed.

Lemma kept_optional_blank_records_nothing : forall cx g t, inputByWords cx (fldDecl_words g) = Some (Input_Text t) ->
  optional_spelled (actDecl_ins (ctx_act cx)) (actDecl_opts (ctx_act cx)) (fldDecl_words g) = true -> host_isBlank (ctx_host cx) t = true -> kept_text cx g = None.
Proof. intros cx g t H Ho Hb. unfold kept_text. rewrite H, Ho, Hb. reflexivity. Qed.

Lemma kept_required_is_recorded : forall cx g t, inputByWords cx (fldDecl_words g) = Some (Input_Text t) ->
  optional_spelled (actDecl_ins (ctx_act cx)) (actDecl_opts (ctx_act cx)) (fldDecl_words g) = false -> kept_text cx g = Some t.
Proof. intros cx g t H Ho. unfold kept_text. rewrite H, Ho. reflexivity. Qed.

Lemma kept_text_not_blank_is_recorded : forall cx g t, inputByWords cx (fldDecl_words g) = Some (Input_Text t) -> host_isBlank (ctx_host cx) t = false -> kept_text cx g = Some t.
Proof. intros cx g t H Hb. unfold kept_text. rewrite H, Hb. rewrite andb_false_r. reflexivity. Qed.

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
