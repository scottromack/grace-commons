(* list_total.v: a call that names an action of List is refused or answered, never unreadable, on every store whose lists each carry
   list id, name and author (State 1) (unit `spec-first: what each rule form means, the two theorems, and List checked, in Rocq`, step 6).
   Without it both theorems hold of a spec that answers nothing: `Outcome_Unreadable` keeps no rule. Nothing is assumed of the host.
   Since unit `spec-first: every call of a spec the check passes is refused or answered` the statement is answered_total.v's, of every spec the check passes,
   and List is its case: State 1 is the store that file says (`Stores`), and List passes the check. Its own proof of List's four actions is gone; git keeps it. *)
From Stdlib Require Import micromega.Lia.
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp grace.spec_data meaning_i reading writes answers theorems list_history wf_link writes_link answered_total stores_kept.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* State 1: every list in the store carries list id, name and author. *)
Definition state_1 (st : list Stored) : Prop := forall s, In s st -> stored_rec s = "rec_1" -> has3 s.

Definition list_actions : list string := ["act_1"; "act_2"; "act_3"; "act_4"].

(* ------------------------------------------------------------------------------------------------ State 1 is the store the general statement is said of *)
Lemma carry_rules_lst : forall x, In (Rule_PChk (Chk_BCarry x)) rules -> bCarryArgs_r x = "rec_1" /\
  List.map (fun e => match e with FaE_FaOf y => faOfArgs_fld y end) (bCarryArgs_fae x) = ["fld_1_1"; "fld_1_2"; "fld_1_3"].
Proof.
  intros x Hx.
  assert (Hcr : List.flat_map (fun r => match r with Rule_PChk (Chk_BCarry x) => [(bCarryArgs_r x, List.map (fun e => match e with FaE_FaOf y => faOfArgs_fld y end) (bCarryArgs_fae x))] | _ => [] end) rules
                = [("rec_1", ["fld_1_1"; "fld_1_2"; "fld_1_3"])]) by (vm_compute; reflexivity).
  assert (H : In (bCarryArgs_r x, List.map (fun e => match e with FaE_FaOf y => faOfArgs_fld y end) (bCarryArgs_fae x))
               (List.flat_map (fun r => match r with Rule_PChk (Chk_BCarry x) => [(bCarryArgs_r x, List.map (fun e => match e with FaE_FaOf y => faOfArgs_fld y end) (bCarryArgs_fae x))] | _ => [] end) rules)).
  { apply in_flat_map. exists (Rule_PChk (Chk_BCarry x)). split; [exact Hx|]. simpl. left. reflexivity. }
  rewrite Hcr in H. destruct H as [E|[]]. injection E as E1 E2. auto.
Qed.

Lemma state_1_stores : forall st, state_1 st -> Stores lst st.
Proof.
  intros st S1 s f Hs [x [Hx [Hr [y [Hy Hf]]]]]. destruct (carry_rules_lst x Hx) as [Hrec Hm]. rewrite Hrec in Hr. symmetry in Hr.
  destruct (S1 s Hs Hr) as [_ [[i Hi] [[n Hn] [a Ha]]]].
  assert (Hin : In f ["fld_1_1"; "fld_1_2"; "fld_1_3"]).
  { rewrite <- Hm. apply in_map_iff. exists (FaE_FaOf y). split; [simpl; exact Hf|exact Hy]. }
  simpl in Hin. destruct Hin as [<-|[<-|[<-|[]]]]; eexists; eassumption.
Qed.

(* the read call exists for each action of List *)
Lemma read_exists : forall h st c, In (call_action c) list_actions -> exists cx, read_call lst h st c = Some cx.
Proof.
  intros h st c H. unfold read_call.
  destruct A_facts as [[F0n _] [[F1n _] [[F2n _] [F3n _]]]].
  assert (Hf : exists a, List.find (fun a => String.eqb (actDecl_name a) (call_action c)) (decls_acts (declsOf lst)) = Some a).
  { rewrite acts_four. unfold list_actions in H. destruct H as [E|[E|[E|[E|[]]]]]; rewrite <- E; cbn [List.find]; rewrite ?F0n, ?F1n, ?F2n, ?F3n; simpl; eexists; reflexivity. }
  destruct Hf as [a Ha]. rewrite Ha. eexists. reflexivity.
Qed.

(* a call that names no action of List is unreadable *)
Theorem list_no_action_unreadable : forall h c st, ~ In (call_action c) list_actions -> interpret lst h c st = Outcome_Unreadable tt.
Proof.
  intros h c st Hn. apply interpret_none. unfold read_call.
  destruct (List.find (fun a => String.eqb (actDecl_name a) (call_action c)) (decls_acts (declsOf lst))) as [a|] eqn:E; [|reflexivity].
  exfalso. apply Hn. apply find_some in E. destruct E as [Hin Hq]. apply String.eqb_eq in Hq.
  destruct A_facts as [[F0n _] [[F1n _] [[F2n _] [F3n _]]]]. rewrite acts_four in Hin. simpl in Hin.
  unfold list_actions. destruct Hin as [<-|[<-|[<-|[<-|[]]]]]; rewrite <- Hq; [rewrite F0n|rewrite F1n|rewrite F2n|rewrite F3n]; simpl; tauto.
Qed.



(* ================================================================================================ the statements *)
(* a call of a spec the check passes, on a store that carries what its rules say: refused or answered (answered_total.v), of List *)
Theorem list_total : forall h c st, state_1 st -> In (call_action c) list_actions ->
  (exists w, interpret lst h c st = Outcome_Refused w) \/ (exists ans ws, interpret lst h c st = Outcome_Answered (Build_Answered ans ws)).
Proof.
  intros h c st S1 Hn. destruct (read_exists h st c Hn) as [cx Er]. rewrite (interpret_some lst h c st cx Er).
  destruct (answered_or_refused lst h st c cx (clear_of_read lst h st c cx list_passes_the_check Er) Er (state_1_stores st S1)) as [[w E]|[ans E]].
  - left. exists w. exact E.
  - right. exists ans, (writesOf cx). exact E.
Qed.

Theorem list_never_unreadable : forall h c st, state_1 st -> In (call_action c) list_actions -> interpret lst h c st <> Outcome_Unreadable tt.
Proof. intros h c st S1 Hn H. destruct (list_total h c st S1 Hn) as [[w E]|[ans [ws E]]]; rewrite H in E; discriminate. Qed.

(* the statement holds after any history of any build that keeps List's rules: stores_kept.v's, of List *)
Theorem list_total_on_histories : forall st lg, Hist st lg -> forall h c, In (call_action c) list_actions ->
  (exists w, interpret lst h c st = Outcome_Refused w) \/ (exists ans ws, interpret lst h c st = Outcome_Answered (Build_Answered ans ws)).
Proof.
  intros st lg H h c Hn. destruct (read_exists h st c Hn) as [cx Er]. rewrite (interpret_some lst h c st cx Er).
  destruct (answered_or_refused_after_history lst list_passes_the_check st (hist_is_hists st lg H) h c cx Er) as [[w E]|[ans E]].
  - left. exists w. exact E.
  - right. exists ans, (writesOf cx). exact E.
Qed.

Print Assumptions list_total.
Print Assumptions list_total_on_histories.
Print Assumptions list_no_action_unreadable.
