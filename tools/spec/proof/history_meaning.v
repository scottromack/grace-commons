(* history_meaning.v: what a rule over a history says, read from its tree, for every spec; List's ten proved of it (unit `spec-first: what a rule over a history
   says is read from its tree, List's ten first`, steps 2 to 6).
   meaning.v's `keeps_rule` gives each form of a rule of one call its meaning once, for every spec, and passes `Rule_PHist` over. This file is the other half: one
   definition, `mean_hist`, from a spec, a rule over a history (a `grace.spec_tree.Hist`) and a history to what the rule says of that history, with one clause for
   each constructor of the tree's type and no `_` at the end (a new constructor does not compile until it has a clause). It names no action, field or record of List:
   the record, the fields and the actor come from the rule's own places, and what a record is the place of (its table and the cell of the field the atom identifies
   it by) from the spec's declarations (`keyFld`).
   A history here is `HistL sp st steps`: the store, and the steps that led to it, newest first, each step the store the call found, the action called, and what the
   call committed (`commit_writes_sp` of stores_kept.v, Generation acceptance 1: of the writes to one record the last). The store after a step is what the step's commits make of the
   store before it (`apply_write_sp`: a put takes the place of the record at its place, a removal takes out the record it names). A step is ANY outcome that keeps every rule
   of the spec on that call (`meaning.kept`); the host's one law is `host_law` (Identity 4, read from the spec's own HAllocate rules). List's `Hist` (list_history.v) is
   the case at `lst` (`hist_histl`, `histl_hist`).
   Which action makes a record is read from the spec's own rules that give the record the field the atom identifies it by (`gives_kind`), as `host_law` reads the HAllocate
   rules; no rule needs a place for it. An invariant (Invariant 1.1, List 5) says more of the id for it (`make_fresh`, `no_new_place`): a put takes the place of the record
   with its id, so no store holds two of one id whatever a build does, and the clause of the store alone says nothing of a program. An auditor (`An auditor MUST find`) reads
   the committed versions and nothing else, so no clause under it reads the action of a step. A removal names no list (`names_id`). Each of the ten clauses has a short list of steps, any writes
   at all, of which it is false (`broken_*`, at the foot).
   Written by hand, once. *)
From Stdlib Require Import micromega.Lia.
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp grace.spec_check grace.spec_data meaning_i reading writes answers theorems.
Require meaning bridge the_two_theorems.
Require Import wf_link stores_kept answered_total list_history.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* ================================================================================================ a history of any spec, with its steps *)
(* what a record is the place of: its table and the cell of the field the atom identifies its kind by *)
Definition key_cell (ds : Decls) (s : Stored) : option string :=
  match keyFld ds (stored_rec s) with Some kf => cellOf s kf | None => None end.
Definition same_place_sp (ds : Decls) (s t : Stored) : bool :=
  String.eqb (stored_rec s) (stored_rec t) && opt_eqb String.eqb (key_cell ds s) (key_cell ds t).
Definition hits_sp (ds : Decls) (r : Removal) (t : Stored) : bool :=
  String.eqb (stored_rec t) (removal_rec r) && opt_eqb String.eqb (key_cell ds t) (Some (removal_key r)).
Definition apply_write_sp (ds : Decls) (st : list Stored) (w : Write) : list Stored :=
  match w with
  | Write_Put s => s :: List.filter (fun t => negb (same_place_sp ds t s)) st
  | Write_Remove r => List.filter (fun t => negb (hits_sp ds r t)) st
  end.

(* one step: the store the call found, the action it named, and what it committed *)
Record Step := mk_step { sbefore : list Stored; sact : string; swrites : list Write }.
Definition step_commits (s : Step) : list Commit := List.map (mk_commit (sact s)) (swrites s).
Definition log_of (steps : list Step) : list Commit := List.flat_map step_commits steps.
Definition step_after (ds : Decls) (s : Step) : list Stored := List.fold_left (apply_write_sp ds) (swrites s) (sbefore s).

(* the key a commit names *)
Definition key_name (ds : Decls) (cm : Commit) : option string :=
  match wrote cm with Write_Put s => key_cell ds s | Write_Remove r => Some (removal_key r) end.

(* the host's law, Identity 4: the id the host allocates for a call of an action a rule of the spec says the host allocates for is the key of no commit already in the log *)
Definition host_law (sp : Spec) (lg : list Commit) (c : Call) : Prop :=
  forall a, In (Rule_PHst (Hst_HAllocate a)) (spec_rules sp) -> hAllocateArgs_act a = call_action c ->
    ~ In (Some (call_allocated c)) (List.map (key_name (declsOf sp)) lg).

Inductive HistL (sp : Spec) : list Stored -> list Step -> Prop :=
  | HistL0 : HistL sp [] []
  | HistLStep : forall st steps h c ans ws, HistL sp st steps ->
      meaning.kept sp h st c (Outcome_Answered (Build_Answered ans ws)) = true ->
      host_law sp (log_of steps) c ->
      HistL sp (List.fold_left (apply_write_sp (declsOf sp)) (commit_writes_sp sp h st c ws) st)
               (mk_step st (call_action c) (commit_writes_sp sp h st c ws) :: steps).

(* ================================================================================================ what a rule over a history says *)
(* the words of each clause, in the rule's own places *)

(* no two records of the kind r carry one value of f: two places of the store, i and j, that hold records of the kind carrying one value of f are one place. Two rows are two
   records whatever they hold, so a store that holds one row twice fails it. *)
Definition no_two_share (st : list Stored) (r f : string) : Prop :=
  forall i j s t, nth_error st i = Some s -> nth_error st j = Some t -> stored_rec s = r -> stored_rec t = r ->
    (exists v, cellOf s f = Some v /\ cellOf t f = Some v) -> i = j.
(* every record of the kind r carries each of the fields *)
Definition carries_every (st : list Stored) (r : string) (fs : list string) : Prop :=
  forall s, In s st -> stored_rec s = r -> forall f, In f fs -> exists v, cellOf s f = Some v.
(* a commit names the id k of a record of the kind r: it puts one carrying k in f. A removal names no list: `name` is Invariant 1.1's word, where an id names a
   record that carries it (the unit's answer, item 14) *)
Definition names_id (r f k : string) (cm : Commit) : Prop :=
  match wrote cm with
  | Write_Put s => stored_rec s = r /\ cellOf s f = Some k
  | Write_Remove _ => False
  end.
(* two committed versions of one record: puts of the kind r carrying one key *)
Definition versions_agree (ds : Decls) (lg : list Commit) (r f : string) : Prop :=
  forall p q, In (Write_Put p) (List.map wrote lg) -> In (Write_Put q) (List.map wrote lg) -> stored_rec p = r -> stored_rec q = r ->
    (exists k, key_cell ds p = Some k /\ key_cell ds q = Some k) -> cellOf p f = cellOf q f.
(* a step's put of the kind r and the record of the store the step found that it takes the place of: the version before and the version after *)
Definition of_one_record (ds : Decls) (steps : list Step) (r : string) (P : Stored -> Stored -> Prop) : Prop :=
  forall stp q s, In stp steps -> In (Write_Put q) (swrites stp) -> In s (sbefore stp) -> stored_rec q = r -> same_place_sp ds s q = true -> P s q.

(* the action a makes a record of the kind r: a rule of the spec gives the record the field the atom identifies it by (`keyFld`), and not any other field. A rule that gives
   a record another field (a `[Complete]` that gives the task the completer) makes no record. As `host_law` reads the HAllocate rules; no rule needs a place for it *)
Definition gives_kind (sp : Spec) (a r : string) : Prop :=
  exists x y, In (Rule_PRun (Run_RDo x)) (spec_rules sp) /\ rDoArgs_a x = a /\ rDoArgs_eff x = Eff_ESet y /\ eSetArgs_verb y = Verb_VGive tt /\ eSetArgs_r y = r /\
    keyFld (declsOf sp) r = Some (eSetArgs_fld y).
(* where f is the field the atom identifies the kind r by (its id): no step of an action that makes a record of the kind puts one whose id a record of the store the step
   found carries. The id named two records then, and the second took the first's place *)
Definition make_fresh (sp : Spec) (steps : list Step) (r f : string) : Prop :=
  keyFld (declsOf sp) r = Some f ->
  forall stp q s k, In stp steps -> gives_kind sp (sact stp) r -> In (Write_Put q) (swrites stp) -> In s (sbefore stp) ->
    stored_rec q = r -> stored_rec s = r -> cellOf q f = Some k -> cellOf s f <> Some k.
(* where f is the id: each record of the kind that a step of any other action puts stands at a place the store the step found held. A changed id shows as a new place *)
Definition no_new_place (sp : Spec) (steps : list Step) (r f : string) : Prop :=
  keyFld (declsOf sp) r = Some f ->
  forall stp q, In stp steps -> ~ gives_kind sp (sact stp) r -> In (Write_Put q) (swrites stp) -> stored_rec q = r ->
    exists s, In s (sbefore stp) /\ same_place_sp (declsOf sp) s q = true.
(* no commit after one that takes out a record of the kind r with the id k names a record with it, and no record of the store carries k *)
Definition not_revived (lg : list Commit) (st : list Stored) (r f : string) : Prop :=
  (forall l1 cm l2 rm, lg = (l1 ++ cm :: l2)%list -> wrote cm = Write_Remove rm -> removal_rec rm = r ->
     forall cm', In cm' l1 -> ~ names_id r f (removal_key rm) cm') /\
  (forall cm rm s, In cm lg -> wrote cm = Write_Remove rm -> removal_rec rm = r -> In s st ->
     ~ (stored_rec s = r /\ cellOf s f = Some (removal_key rm))).

(* what a statement says of a history. A statement is under a rule (`Hist_HRule`: the atom's own rule, an invariant) or under `An auditor MUST find` (`Hist_HFind`): the
   auditor reads the committed versions and nothing else (a check is a read query over the records: Execution Contract, *Regulated atoms*; Generation acceptance 1), what the
   database keeps being each version and its place in the one order (Database 5, Order 1), never which action wrote it. So no clause under an auditor reads the action of a
   step (`make_fresh`, `no_new_place`); an invariant keeps both halves. One clause for each constructor of the tree's type and no `_` at the end. *)
Definition mean_stm (sp : Spec) (auditor : bool) (st : list Stored) (steps : list Step) (m : Stm) : Prop :=
  let ds := declsOf sp in
  let lg := log_of steps in
  let states := st :: List.map sbefore steps in
  match m with
  (* Invariant 1.1, `A list id MUST NOT name two list records.` Execution Contract Database 8: a check that no two records share an id holds at every commit; the rule says it of
     the state, and every state of a history is the state of a history (each prefix of one is one), so the head state is the clause. A put takes the place of the record with its
     id, so no store holds two of one id whatever a build does: the clause alone says nothing of a program. With it goes what the id is: where the field is the id, no step of an
     action that makes a record of the kind (read from the spec's own rules, `gives_kind`) puts one whose id a record of the store it found carries (`make_fresh`).
     Check 1.2, `An auditor MUST find no two list records sharing a list id across the committed versions.` Database 8 at every commit's state, and none revived (`not_revived`):
     the sentence says *across the committed versions*, and an auditor reads the versions alone. *)
  | Stm_SNoTwo x =>
      if auditor
      then (forall stt, In stt states -> no_two_share stt (sNoTwoArgs_r x) (sNoTwoArgs_fld x)) /\ not_revived lg st (sNoTwoArgs_r x) (sNoTwoArgs_fld x)
      else no_two_share st (sNoTwoArgs_r x) (sNoTwoArgs_fld x) /\ make_fresh sp steps (sNoTwoArgs_r x) (sNoTwoArgs_fld x)
  (* Invariant 2.1, `A list's author MUST NOT change between two versions of the list.` Execution Contract Database 5 and Generation acceptance 1: a check comparing a record
     with an earlier state reads its committed versions, each the record as it stood at the commit that wrote it. Two versions of one list are two commits that put a record of
     the kind with one key; the field is the same in both. Check 1.3, `An auditor MUST find every list's author the same in every version of the list.`, is the same. *)
  | Stm_SSame x => versions_agree ds lg (sSameArgs_r x) (sSameArgs_fld x)
  (* List 5, `An action MUST NOT change a list's list id.` Of one step: the record the call put in place of the record the store held has the field as that record had it.
     There is no line of the contract that says it; the clause is the sentence's. And where the field is the id, a step of an action that makes no record puts a record only at
     a place the store it found held: a changed id shows as a new place and as nothing else (`no_new_place`). The sentence stays: a Make changes no id, it gives one. Under an
     auditor, the first half alone. *)
  | Stm_SNoChange x =>
      of_one_record ds steps (sNoChangeArgs_r x) (fun s q => cellOf q (sNoChangeArgs_fld x) = cellOf s (sNoChangeArgs_fld x)) /\
      (if auditor then True else no_new_place sp steps (sNoChangeArgs_r x) (sNoChangeArgs_fld x))
  (* Invariant 1.2, `A list id a deleted list carried MUST NOT name a list again.` No commit after one that takes out a list with the id names a list with it, and no list of the
     store carries it. A removal names no list: `name` is Invariant 1.1's word, where an id names a record that carries it, so a later commit names an id by a put. Execution
     Contract Database 4: no committed record disappears except by an action the spec declares; no line of the contract says that a deleted id stays deleted, but Shared
     vocabulary's `Term list id` does, in the word *never reused*, and this is the rule's statement of it. *)
  | Stm_SStays x => not_revived lg st (sStaysArgs_r x) (sStaysArgs_fld x)
  (* Check 1.4, `An auditor MUST find, across two successive versions of a list whose names differ, the list id and the author unchanged.` Two successive versions: the
     record a step found and the record the step put in its place; where the field (fld, the name) differs, the other two are as they were. *)
  | Stm_SKeep x =>
      of_one_record ds steps (sKeepArgs_r x) (fun s q =>
        cellOf q (sKeepArgs_fld x) <> cellOf s (sKeepArgs_fld x) ->
        cellOf q (sKeepArgs_fld2 x) = cellOf s (sKeepArgs_fld2 x) /\ cellOf q (sKeepArgs_fld3 x) = cellOf s (sKeepArgs_fld3 x))
  (* Check 1.5, `An auditor MUST find no list record in a version that follows a version that deleted the list.` Database 4 and 5: a version that deleted a record is a commit
     that took it out; a put of the kind after it that carries its key is a record in a later version. *)
  | Stm_SAfter r =>
      forall l1 cm l2 rm, lg = (l1 ++ cm :: l2)%list -> wrote cm = Write_Remove rm -> removal_rec rm = r ->
        forall cm' s, In cm' l1 -> wrote cm' = Write_Put s -> stored_rec s = r -> key_cell ds s <> Some (removal_key rm)
  (* Check 1.6, `An auditor MUST find no two successive versions of a list that carry one name, neither of which deleted the list.` Two successive versions, neither a
     deletion: the record a step found and the record the step put in its place do not carry one value of the field. *)
  | Stm_SRepeat x =>
      of_one_record ds steps (sRepeatArgs_r x) (fun s q => ~ (exists v, cellOf s (sRepeatArgs_fld x) = Some v /\ cellOf q (sRepeatArgs_fld x) = Some v))
  (* Check 1.1, `An auditor MUST find EVERY list carrying list id, name AND author.` At every commit (Database 8): in the state each commit left, and in the state before the first. *)
  | Stm_SCarries x =>
      forall stt, In stt states ->
        carries_every stt (sCarriesArgs_r x) (List.map (fun e => match e with FaaE_FaaOf y => faaOfArgs_fld y end) (sCarriesArgs_faae x))
  end.

Definition mean_hist (sp : Spec) (h : grace.spec_tree.Hist) (st : list Stored) (steps : list Step) : Prop :=
  match h with
  | Hist_HRule m => mean_stm sp false st steps m
  | Hist_HFind y => mean_stm sp true st steps (hFindArgs_stm y)
  end.

(* ================================================================================================ List's `Hist` is the case at `lst` *)
Definition dl : Decls := declsOf lst.
Lemma keyFld_lst : keyFld dl "rec_1" = Some "fld_1_1".
Proof. vm_compute. reflexivity. Qed.
Lemma hallocs_lst : List.flat_map (fun r => match r with Rule_PHst (Hst_HAllocate a) => [hAllocateArgs_act a] | _ => [] end) rules = ["act_1"].
Proof. vm_compute. reflexivity. Qed.

Lemma key_cell_lst : forall s, stored_rec s = "rec_1" -> key_cell dl s = id_of s.
Proof. intros s H. unfold key_cell, id_of. rewrite H, keyFld_lst. reflexivity. Qed.
Lemma same_place_lst : forall s t, stored_rec s = "rec_1" -> stored_rec t = "rec_1" -> same_place_sp dl s t = same_place s t.
Proof. intros s t Hs Ht. unfold same_place_sp, same_place. rewrite (key_cell_lst s Hs), (key_cell_lst t Ht). reflexivity. Qed.
Lemma hits_lst : forall r t, stored_rec t = "rec_1" -> hits_sp dl r t = hits r t.
Proof. intros r t Ht. unfold hits_sp, hits. rewrite (key_cell_lst t Ht). reflexivity. Qed.

Definition all_rec1 (st : list Stored) : Prop := forall s, In s st -> stored_rec s = "rec_1".
Definition ws_rec1 (ws : list Write) : Prop := forall p, In (Write_Put p) ws -> stored_rec p = "rec_1".

Lemma apply_lst : forall st w, all_rec1 st -> (forall p, w = Write_Put p -> stored_rec p = "rec_1") -> apply_write_sp dl st w = apply_write st w.
Proof.
  intros st w Hs Hw. destruct w as [p|r]; simpl.
  - f_equal. apply filter_ext_in. intros t Ht. rewrite same_place_lst; [reflexivity|exact (Hs t Ht)|exact (Hw p eq_refl)].
  - apply filter_ext_in. intros t Ht. rewrite hits_lst; [reflexivity|exact (Hs t Ht)].
Qed.
Lemma apply_rec1 : forall st w, all_rec1 st -> (forall p, w = Write_Put p -> stored_rec p = "rec_1") -> all_rec1 (apply_write st w).
Proof.
  intros st w Hs Hw s Hin. destruct w as [p|r]; simpl in Hin.
  - destruct Hin as [<-|Hin]; [exact (Hw p eq_refl)|]. apply filter_In in Hin. exact (Hs s (proj1 Hin)).
  - apply filter_In in Hin. exact (Hs s (proj1 Hin)).
Qed.
Lemma fold_lst : forall ws st, all_rec1 st -> ws_rec1 ws -> List.fold_left (apply_write_sp dl) ws st = List.fold_left apply_write ws st.
Proof.
  induction ws as [|w ws IH]; intros st Hs Hw; simpl; [reflexivity|].
  assert (Hw1 : forall p, w = Write_Put p -> stored_rec p = "rec_1") by (intros p ->; apply Hw; left; reflexivity).
  rewrite (apply_lst st w Hs Hw1). apply IH; [apply apply_rec1; assumption|]. intros p Hp. apply Hw. right. exact Hp.
Qed.
Lemma fold_rec1 : forall ws st, all_rec1 st -> ws_rec1 ws -> all_rec1 (List.fold_left apply_write ws st).
Proof.
  induction ws as [|w ws IH]; intros st Hs Hw; simpl; [exact Hs|].
  assert (Hw1 : forall p, w = Write_Put p -> stored_rec p = "rec_1") by (intros p ->; apply Hw; left; reflexivity).
  apply IH; [apply apply_rec1; assumption|]. intros p Hp. apply Hw. right. exact Hp.
Qed.

(* what a kept call of List commits puts only list records *)
Lemma kshape_rec1 : forall c st fw, kshape c st fw -> ws_rec1 fw.
Proof.
  intros c st fw H p Hp. destruct H as [[_ [q [t1 [t2 [Hfw [Hr _]]]]]]|[[_ Hb]|[[_ Hb]|[_ Hfw]]]].
  - rewrite Hfw in Hp. destruct Hp as [E|[]]. inversion E. subst q. exact Hr.
  - destruct Hb as [Hfw|[s0 [q [t [k [_ [_ [_ [_ [Hfw [Hr _]]]]]]]]]]]; rewrite Hfw in Hp; [destruct Hp|]. destruct Hp as [E|[]]. inversion E. subst q. exact Hr.
  - destruct Hb as [Hfw|[s0 [k [_ [_ [_ Hfw]]]]]]; rewrite Hfw in Hp; [destruct Hp|]. destruct Hp as [E|[]]; discriminate.
  - rewrite Hfw in Hp. destruct Hp.
Qed.

(* the log of a history of List names only list records *)
Definition lg_rec1 (lg : list Commit) : Prop := forall p, put_in lg p -> stored_rec p = "rec_1".
Lemma key_name_lst : forall lg, lg_rec1 lg -> List.map (key_name dl) lg = List.map key_of lg.
Proof.
  intros lg H. apply map_ext_in. intros cm Hcm. unfold key_name, key_of. destruct (wrote cm) as [p|r] eqn:E; [|reflexivity].
  apply key_cell_lst. apply H. unfold put_in. apply in_map_iff. exists cm. split; [exact E|exact Hcm].
Qed.
Lemma host_law_lst : forall lg c, lg_rec1 lg -> host_law lst lg c <-> identity_4 lg c.
Proof.
  intros lg c H. unfold host_law, identity_4. change (declsOf lst) with dl. rewrite (key_name_lst lg H). split.
  - intros Hl Ha. assert (Hm : In "act_1" (List.flat_map (fun r => match r with Rule_PHst (Hst_HAllocate a) => [hAllocateArgs_act a] | _ => [] end) rules)) by (rewrite hallocs_lst; left; reflexivity).
    apply in_flat_map in Hm. destruct Hm as [ru [Hru Hin]]. destruct ru as [u|u|u|u|u]; try (destruct Hin; fail). destruct u; try (destruct Hin; fail). destruct Hin as [E|[]].
    apply (Hl h); [exact Hru|]. rewrite E. symmetry. exact Ha.
  - intros Hi a Ha Hact. assert (Hm : In (hAllocateArgs_act a) (List.flat_map (fun r => match r with Rule_PHst (Hst_HAllocate a) => [hAllocateArgs_act a] | _ => [] end) rules)).
    { apply in_flat_map. exists (Rule_PHst (Hst_HAllocate a)). split; [exact Ha|left; reflexivity]. }
    rewrite hallocs_lst in Hm. destruct Hm as [E|[]]. apply Hi. rewrite <- Hact. symmetry. exact E.
Qed.

Lemma hist_rec1 : forall st lg, Hist st lg -> all_rec1 st /\ lg_rec1 lg.
Proof.
  intros st lg H. pose proof (hist_inv st lg H) as Hi. split.
  - intros s Hs. exact (proj1 (inv_has3 _ _ Hi s Hs)).
  - intros p Hp. exact (proj1 (inv_puts3 _ _ Hi p Hp)).
Qed.

(* a history of List is a history of any spec, at `lst` *)
Theorem histl_hist : forall st steps, HistL lst st steps -> Hist st (log_of steps).
Proof.
  intros st steps H. induction H as [|st steps h c ans ws Hh IH Hk Hl]; [exact Hist0|].
  destruct (hist_rec1 _ _ IH) as [Hs Hlg].
  pose proof (kshape_rec1 c st _ (kshape_of_kept h st c ans ws Hk)) as Hw.
  pose proof (proj1 (host_law_lst _ c Hlg) Hl) as Hid.
  change (commit_writes_sp lst h st c ws) with (commit_writes h st c ws) in *. change (declsOf lst) with dl.
  rewrite (fold_lst _ st Hs Hw). exact (HistStep st (log_of steps) h c ans ws IH Hk Hid).
Qed.

(* and List's own history is one, with the steps it took *)
Theorem hist_histl : forall st lg, Hist st lg -> exists steps, HistL lst st steps /\ log_of steps = lg.
Proof.
  intros st lg H. induction H as [|st lg h c ans ws Hh IH Hk Hid]; [exists []; split; [exact (HistL0 lst)|reflexivity]|].
  destruct IH as [steps [Hl El]]. subst lg. destruct (hist_rec1 _ _ Hh) as [Hs Hlg].
  pose proof (kshape_rec1 c st _ (kshape_of_kept h st c ans ws Hk)) as Hw.
  exists (mk_step st (call_action c) (commit_writes h st c ws) :: steps). split; [|reflexivity].
  change (commit_writes h st c ws) with (commit_writes_sp lst h st c ws) in *. change (declsOf lst) with dl.
  rewrite <- (fold_lst _ st Hs Hw). exact (HistLStep lst st steps h c ans ws Hl Hk (proj2 (host_law_lst _ c Hlg) Hid)).
Qed.

(* ================================================================================================ the latest version of a record the store holds, for every spec *)
(* a write names the place of a record of the store: a put takes the place of the record at its place, a removal names the record it takes out *)
Definition names_w (ds : Decls) (s : Stored) (w : Write) : bool :=
  match w with Write_Put p => same_place_sp ds s p | Write_Remove r => hits_sp ds r s end.

Lemma fold_names : forall ds ws st s, In s (List.fold_left (apply_write_sp ds) ws st) ->
  In (Write_Put s) ws \/ (In s st /\ forall w, In w ws -> names_w ds s w = false).
Proof.
  intros ds. induction ws as [|w ws IH]; intros st s H; simpl in H.
  - right. split; [exact H|]. intros w [].
  - destruct (IH _ _ H) as [Hp|[Hin Hn]]; [left; right; exact Hp|].
    destruct w as [p|r]; simpl in Hin.
    + destruct Hin as [<-|Hin]; [left; left; reflexivity|]. apply filter_In in Hin. destruct Hin as [Hin Hf]. apply negb_true_iff in Hf. right. split; [exact Hin|].
      intros w' [<-|Hw']; [exact Hf|exact (Hn w' Hw')].
    + apply filter_In in Hin. destruct Hin as [Hin Hf]. apply negb_true_iff in Hf. right. split; [exact Hin|].
      intros w' [<-|Hw']; [exact Hf|exact (Hn w' Hw')].
Qed.

(* Of a record a store of a history holds, no later commit names its id: the step that committed it, and no commit of a step after it names its place, a put at it or a removal
   of it. It ties two successive versions, which the history's meaning reads from the store (`of_one_record`: the record a step found and the record it put in its place), to
   the versions an auditor reads (the commits of the log): the record a step found is the latest version of its id. *)
Theorem store_latest : forall sp st steps, HistL sp st steps -> forall s, In s st ->
  exists pre stp0 post, steps = (pre ++ stp0 :: post)%list /\ In (Write_Put s) (swrites stp0) /\
    forall stp cm, In stp pre -> In cm (step_commits stp) -> names_w (declsOf sp) s (wrote cm) = false.
Proof.
  intros sp st steps H. induction H as [|st steps h c ans ws Hh IH Hk Hl]; intros s Hs; [destruct Hs|].
  destruct (fold_names _ _ _ _ Hs) as [Hp|[Hin Hn]].
  - exists [], (mk_step st (call_action c) (commit_writes_sp sp h st c ws)), steps. split; [reflexivity|]. split; [exact Hp|]. intros stp cm [].
  - destruct (IH s Hin) as [pre [stp0 [post [E [Hw Hpre]]]]]. exists (mk_step st (call_action c) (commit_writes_sp sp h st c ws) :: pre), stp0, post.
    split; [rewrite E; reflexivity|]. split; [exact Hw|].
    intros stp cm [<-|Hstp] Hcm.
    + unfold step_commits in Hcm. simpl in Hcm. apply in_map_iff in Hcm. destruct Hcm as [w [<- Hw']]. simpl. exact (Hn w Hw').
    + exact (Hpre stp cm Hstp Hcm).
Qed.
Print Assumptions store_latest.

(* ================================================================================================ what each step of a history of List is *)
(* every step of a history was taken on a store of its own history, is a call of one of List's four actions with the shape a kept call of it commits, and the host
   gave its call an id no commit held *)
Definition step_fact (stp : Step) : Prop :=
  exists lg0 c, Hist (sbefore stp) lg0 /\ kshape c (sbefore stp) (swrites stp) /\ sact stp = call_action c /\ identity_4 lg0 c.

Lemma steps_facts : forall st steps, HistL lst st steps -> forall stp, In stp steps -> step_fact stp.
Proof.
  intros st steps H. induction H as [|st steps h c ans ws Hh IH Hk Hl]; intros stp Hstp; [destruct Hstp|].
  destruct Hstp as [<-|Hstp]; [|exact (IH stp Hstp)].
  pose proof (histl_hist st steps Hh) as Hs. destruct (hist_rec1 _ _ Hs) as [_ Hlg].
  exists (log_of steps), c. simpl. split; [exact Hs|]. split; [exact (kshape_of_kept h st c ans ws Hk)|]. split; [reflexivity|].
  exact (proj1 (host_law_lst _ c Hlg) Hl).
Qed.

Lemma states_hist : forall st steps, HistL lst st steps -> forall stt, In stt (st :: List.map sbefore steps) -> exists lg0, Hist stt lg0.
Proof.
  intros st steps H stt Hin. destruct Hin as [<-|Hin]; [exists (log_of steps); exact (histl_hist _ _ H)|].
  apply in_map_iff in Hin. destruct Hin as [stp [<- Hstp]]. destruct (steps_facts _ _ H stp Hstp) as [lg0 [c [Hh _]]]. exists lg0. exact Hh.
Qed.

(* the version a step found and the version it put in its place: the list id and the author are the same, and where the name is the same the call changed nothing *)
Lemma step_pair : forall st steps, HistL lst st steps -> forall stp q s, In stp steps -> In (Write_Put q) (swrites stp) -> In s (sbefore stp) ->
  stored_rec q = "rec_1" -> same_place_sp dl s q = true ->
  cellOf s "fld_1_1" = cellOf q "fld_1_1" /\ cellOf s "fld_1_3" = cellOf q "fld_1_3" /\ (forall v, cellOf s "fld_1_2" = Some v -> cellOf q "fld_1_2" <> Some v).
Proof.
  intros st steps H stp q s Hstp Hq Hs Hqr Hsp. destruct (steps_facts _ _ H stp Hstp) as [lg0 [c [Hh [Hks [Hact Hid]]]]].
  destruct (hist_rec1 _ _ Hh) as [Hall Hlg]. pose proof (Hall s Hs) as Hsr.
  unfold same_place_sp in Hsp. apply andb_prop in Hsp. destruct Hsp as [_ Hsp]. apply opt_eqb_str in Hsp.
  rewrite (key_cell_lst s Hsr), (key_cell_lst q Hqr) in Hsp. unfold id_of in Hsp.
  destruct Hks as [[Ha [p [t1 [t2 [Hfw [Hr [H1 [H2 H3]]]]]]]]|[[Ha Hb]|[[Ha Hb]|[Ha Hfw]]]].
  - (* Make: the id is the one the host allocated, which no commit held, and a record of the store was committed *)
    exfalso. rewrite Hfw in Hq. destruct Hq as [E|[]]. inversion E. subst q.
    apply (Hid Ha). rewrite <- H1. rewrite <- Hsp. apply put_in_key. exact (inv_logged _ _ (hist_inv _ _ Hh) s Hs).
  - destruct Hb as [Hfw|[s0 [p [t [k [Hs0 [Hr0 [Hk0 [Hne [Hfw [Hr [H1 [H2 H3]]]]]]]]]]]]]; rewrite Hfw in Hq; [destruct Hq|].
    destruct Hq as [E|[]]. inversion E. subst q.
    assert (Hss : s = s0).
    { apply (inv_uniq _ _ (hist_inv _ _ Hh)); [exact Hs|exact Hs0|]. unfold id_of. rewrite Hk0. rewrite Hsp. exact H1. }
    subst s. split; [rewrite Hk0; symmetry; exact H1|]. split; [symmetry; exact H3|].
    intros v Hv. rewrite H2. intros E2. inversion E2. subst v. apply Hne. exact Hv.
  - destruct Hb as [Hfw|[s0 [k [_ [_ [_ Hfw]]]]]]; rewrite Hfw in Hq; [destruct Hq|]. destruct Hq as [E|[]]; discriminate.
  - rewrite Hfw in Hq. destruct Hq.
Qed.

(* the one action of List that makes a list is Make: read from the spec's rules that give a record a field *)
Definition gives_of (ru : Rule) : list (string * string * string) :=
  match ru with
  | Rule_PRun (Run_RDo x) => match rDoArgs_eff x with
                             | Eff_ESet y => match eSetArgs_verb y with Verb_VGive _ => [(rDoArgs_a x, eSetArgs_r y, eSetArgs_fld y)] | _ => [] end
                             | _ => []
                             end
  | _ => []
  end.
Lemma gives_lst_rules : List.flat_map gives_of rules = [("act_1", "rec_1", "fld_1_1")].
Proof. vm_compute. reflexivity. Qed.
Lemma gives_lst : forall a, gives_kind lst a "rec_1" <-> a = "act_1".
Proof.
  intros a. unfold gives_kind. split.
  - intros [x [y [Hin [Ha [He [Hv [Hr _]]]]]]].
    assert (Hm : In (a, "rec_1", eSetArgs_fld y) (List.flat_map gives_of rules)).
    { apply in_flat_map. exists (Rule_PRun (Run_RDo x)). split; [exact Hin|]. unfold gives_of. rewrite He, Hv. left. rewrite Ha, Hr. reflexivity. }
    rewrite gives_lst_rules in Hm. destruct Hm as [E|[]]. injection E as E1 E2. symmetry. exact E1.
  - intros ->. exists x_give, (Build_ESetArgs (Verb_VGive tt) "rec_1" "fld_1_1" (Src_SHost tt)).
    assert (Hin : In (Rule_PRun (Run_RDo x_give)) (List.filter keep_eff rules)) by (rewrite eff_rules; left; reflexivity).
    apply filter_In in Hin. destruct Hin as [Hin _]. split; [exact Hin|]. split; [reflexivity|]. split; [reflexivity|]. split; [reflexivity|]. split; [reflexivity|]. exact keyFld_lst.
Qed.

(* Invariant 1.1's second clause: Make takes the host's id, which no commit held, and every record of the store was committed *)
Lemma make_fresh_lst : forall st steps, HistL lst st steps -> make_fresh lst steps "rec_1" "fld_1_1".
Proof.
  intros st steps H Hk stp q s k Hstp Hg Hq Hs Hqr Hsr Hqk Hsk. apply gives_lst in Hg.
  destruct (steps_facts _ _ H stp Hstp) as [lg0 [c [Hh [Hks [Hact Hid]]]]]. destruct (hist_rec1 _ _ Hh) as [Hall Hlg].
  destruct Hks as [[Ha [p [t1 [t2 [Hfw [Hr [H1 [H2 H3]]]]]]]]|[[Ha _]|[[Ha _]|[Ha _]]]]; [|rewrite Hact in Hg; rewrite Ha in Hg; discriminate..].
  rewrite Hfw in Hq. destruct Hq as [E|[]]. inversion E. subst q. apply (Hid Ha). rewrite <- H1. rewrite Hqk in *.
  assert (Hid_s : id_of s = Some k) by (unfold id_of; exact Hsk). rewrite <- Hid_s. apply put_in_key. exact (inv_logged _ _ (hist_inv _ _ Hh) s Hs).
Qed.

(* List 5's second clause: a step of an action other than Make puts only at a place the store it found held *)
Lemma no_new_place_lst : forall st steps, HistL lst st steps -> no_new_place lst steps "rec_1" "fld_1_1".
Proof.
  intros st steps H Hk stp q Hstp Hg Hq Hqr. change (declsOf lst) with dl in *.
  destruct (steps_facts _ _ H stp Hstp) as [lg0 [c [Hh [Hks [Hact Hid]]]]].
  destruct Hks as [[Ha _]|[[Ha Hb]|[[Ha Hb]|[Ha Hfw]]]].
  - exfalso. apply Hg. apply gives_lst. rewrite Hact. exact Ha.
  - destruct Hb as [Hfw|[s0 [p [t [k [Hs0 [Hr0 [Hk0 [Hne [Hfw [Hr [H1 [H2 H3]]]]]]]]]]]]]; rewrite Hfw in Hq; [destruct Hq|].
    destruct Hq as [E|[]]. inversion E. subst q. exists s0. split; [exact Hs0|].
    unfold same_place_sp. apply andb_true_intro. split.
    + apply String.eqb_eq. rewrite Hr0. symmetry. exact Hqr.
    + change (declsOf lst) with dl. rewrite (key_cell_lst s0 Hr0), (key_cell_lst p Hqr). unfold id_of. rewrite Hk0, H1. apply opt_eqb_str. reflexivity.
  - destruct Hb as [Hfw|[s0 [k [_ [_ [_ Hfw]]]]]]; rewrite Hfw in Hq; [destruct Hq|]. destruct Hq as [E|[]]; discriminate.
  - rewrite Hfw in Hq. destruct Hq.
Qed.

(* ================================================================================================ List's ten, proved of the meaning *)
Definition hist_rules (rs : list Rule) : list grace.spec_tree.Hist := List.flat_map (fun r => match r with Rule_PHist h => [h] | _ => [] end) rs.
Lemma hist_rules_lst : hist_rules rules =
  [Hist_HRule (Stm_SNoChange (Build_SNoChangeArgs "rec_1" "fld_1_1")); Hist_HRule (Stm_SNoTwo (Build_SNoTwoArgs "rec_1" "fld_1_1"));
   Hist_HRule (Stm_SStays (Build_SStaysArgs "rec_1" "fld_1_1")); Hist_HRule (Stm_SSame (Build_SSameArgs "rec_1" "fld_1_3"));
   Hist_HFind (Build_HFindArgs "actor_7" (Stm_SCarries (Build_SCarriesArgs "rec_1" [FaaE_FaaOf (Build_FaaOfArgs "rec_1" "fld_1_1"); FaaE_FaaOf (Build_FaaOfArgs "rec_1" "fld_1_2"); FaaE_FaaOf (Build_FaaOfArgs "rec_1" "fld_1_3")])));
   Hist_HFind (Build_HFindArgs "actor_7" (Stm_SNoTwo (Build_SNoTwoArgs "rec_1" "fld_1_1"))); Hist_HFind (Build_HFindArgs "actor_7" (Stm_SSame (Build_SSameArgs "rec_1" "fld_1_3")));
   Hist_HFind (Build_HFindArgs "actor_7" (Stm_SKeep (Build_SKeepArgs "rec_1" "fld_1_2" "fld_1_1" "fld_1_3"))); Hist_HFind (Build_HFindArgs "actor_7" (Stm_SAfter "rec_1"));
   Hist_HFind (Build_HFindArgs "actor_7" (Stm_SRepeat (Build_SRepeatArgs "rec_1" "fld_1_2")))].
Proof. vm_compute. reflexivity. Qed.

Lemma same_place_refl : forall s, same_place s s = true.
Proof. intros s. unfold same_place. rewrite eqb_reflx_str. simpl. apply opt_eqb_str. reflexivity. Qed.
Lemma apply_write_nodup : forall st w, NoDup st -> NoDup (apply_write st w).
Proof.
  intros st w H. destruct w as [p|r]; simpl; [|apply NoDup_filter; exact H]. constructor; [|apply NoDup_filter; exact H].
  intros Hin. apply filter_In in Hin. destruct Hin as [_ Hn]. rewrite same_place_refl in Hn. discriminate.
Qed.
Lemma fold_nodup : forall ws st, NoDup st -> NoDup (List.fold_left apply_write ws st).
Proof. induction ws as [|w ws IH]; intros st H; simpl; [exact H|]. apply IH. apply apply_write_nodup. exact H. Qed.
Lemma hist_nodup : forall st lg, Hist st lg -> NoDup st.
Proof.
  intros st lg H. induction H as [|st lg h c ans ws Hh IH Hk Hid]; [constructor|]. apply fold_nodup. exact IH.
Qed.

(* Invariant 1.1's first clause, of two places of the store *)
Lemma no_two_lst : forall stt lg0, Hist stt lg0 -> no_two_share stt "rec_1" "fld_1_1".
Proof.
  intros stt lg0 H i j s t Hi Hj _ _ [v [E1 E2]].
  assert (Hst : s = t) by (apply (inv_uniq _ _ (hist_inv _ _ H) s t (nth_error_In _ _ Hi) (nth_error_In _ _ Hj)); unfold id_of; rewrite E1, E2; reflexivity).
  subst t. pose proof (hist_nodup _ _ H) as Hnd. apply (proj1 (NoDup_nth_error stt) Hnd i j); [apply nth_error_Some; rewrite Hi; discriminate|].
  rewrite Hi, Hj. reflexivity.
Qed.

Lemma versions_lst : forall st steps, HistL lst st steps -> forall f, f = "fld_1_3" -> versions_agree dl (log_of steps) "rec_1" f.
Proof.
  intros st steps H f ->. pose proof (histl_hist _ _ H) as Hh. intros p q Hp Hq Hpr Hqr [k [Kp Kq]].
  rewrite (key_cell_lst p Hpr) in Kp. rewrite (key_cell_lst q Hqr) in Kq. apply (inv_author _ _ (hist_inv _ _ Hh) p q Hp Hq). unfold id_of in *. rewrite Kp, Kq. reflexivity.
Qed.

Lemma keep_lst : forall st steps, HistL lst st steps ->
  of_one_record dl steps "rec_1" (fun s q => cellOf q "fld_1_2" <> cellOf s "fld_1_2" -> cellOf q "fld_1_1" = cellOf s "fld_1_1" /\ cellOf q "fld_1_3" = cellOf s "fld_1_3").
Proof.
  intros st steps H stp q s Hstp Hq Hs Hqr Hsp. destruct (step_pair _ _ H stp q s Hstp Hq Hs Hqr Hsp) as [H1 [H3 _]]. intros _. split; symmetry; assumption.
Qed.

Lemma no_two_same_lst : forall st steps, HistL lst st steps ->
  of_one_record dl steps "rec_1" (fun s q => ~ (exists v, cellOf s "fld_1_2" = Some v /\ cellOf q "fld_1_2" = Some v)).
Proof.
  intros st steps H stp q s Hstp Hq Hs Hqr Hsp [v [E1 E2]]. destruct (step_pair _ _ H stp q s Hstp Hq Hs Hqr Hsp) as [_ [_ H2]]. exact (H2 v E1 E2).
Qed.

Lemma no_change_lst : forall st steps, HistL lst st steps -> of_one_record dl steps "rec_1" (fun s q => cellOf q "fld_1_1" = cellOf s "fld_1_1").
Proof.
  intros st steps H stp q s Hstp Hq Hs Hqr Hsp. destruct (step_pair _ _ H stp q s Hstp Hq Hs Hqr Hsp) as [H1 _]. symmetry. exact H1.
Qed.

Lemma no_revive_lst : forall st steps, HistL lst st steps -> not_revived (log_of steps) st "rec_1" "fld_1_1".
Proof.
  intros st steps H. pose proof (histl_hist _ _ H) as Hh. split.
  - intros l1 cm l2 rm E Hw _ cm' Hc Hn. apply (list_invariant_1_2_log _ _ Hh l1 cm l2 rm E Hw cm' Hc).
    unfold names_id in Hn. unfold key_of. destruct (wrote cm') as [p|r'] eqn:Ec; [|destruct Hn].
    destruct Hn as [_ Hn]. unfold id_of. rewrite Hn. reflexivity.
  - intros cm rm s Hcm Hw _ Hs [_ Hn]. apply (inv_live _ _ (hist_inv _ _ Hh) s cm rm Hs Hcm Hw). unfold id_of. exact Hn.
Qed.

Lemma no_after_lst : forall st steps, HistL lst st steps ->
  forall l1 cm l2 rm, log_of steps = (l1 ++ cm :: l2)%list -> wrote cm = Write_Remove rm -> removal_rec rm = "rec_1" ->
    forall cm' s, In cm' l1 -> wrote cm' = Write_Put s -> stored_rec s = "rec_1" -> key_cell dl s <> Some (removal_key rm).
Proof.
  intros st steps H l1 cm l2 rm E Hw _ cm' s Hc Hp Hsr. rewrite (key_cell_lst s Hsr).
  pose proof (list_invariant_1_2_log _ _ (histl_hist _ _ H) l1 cm l2 rm E Hw cm' Hc) as Hk. unfold key_of in Hk. rewrite Hp in Hk. exact Hk.
Qed.

(* the statement: for every history of any build that keeps List's rules, every rule of List's of this kind holds, as the tree says it *)
Theorem list_hist_rules : forall st steps, HistL lst st steps -> forall h, In (Rule_PHist h) (spec_rules lst) -> mean_hist lst h st steps.
Proof.
  intros st steps H h Hin. assert (Hh : In h (hist_rules rules)).
  { unfold hist_rules. apply in_flat_map. exists (Rule_PHist h). split; [exact Hin|left; reflexivity]. }
  rewrite hist_rules_lst in Hh. simpl in Hh.
  destruct Hh as [<-|[<-|[<-|[<-|[<-|[<-|[<-|[<-|[<-|[<-|[]]]]]]]]]]]; cbv beta iota zeta delta [mean_hist mean_stm]; change (declsOf lst) with dl.
  - exact (conj (no_change_lst st steps H) (no_new_place_lst st steps H)).
  - exact (conj (no_two_lst st _ (histl_hist _ _ H)) (make_fresh_lst st steps H)).
  - exact (no_revive_lst st steps H).
  - exact (versions_lst st steps H _ eq_refl).
  - intros stt Hstt. destruct (states_hist _ _ H stt Hstt) as [lg0 Hs]. intros s Hs0 Hr f Hf.
    pose proof (list_state_1 _ _ Hs s Hs0) as [_ [[i Hi] [[n Hn] [a Ha]]]]. simpl in Hf. destruct Hf as [<-|[<-|[<-|[]]]]; eauto.
  - split; [|exact (no_revive_lst st steps H)].
    intros stt Hstt. destruct (states_hist _ _ H stt Hstt) as [lg0 Hs]. exact (no_two_lst stt lg0 Hs).
  - exact (versions_lst st steps H _ eq_refl).
  - exact (keep_lst st steps H).
  - exact (no_after_lst st steps H).
  - exact (no_two_same_lst st steps H).
Qed.
Print Assumptions list_hist_rules.

(* ================================================================================================ the sentence decides: three plants *)
(* Each plant is List's own rule with one place changed. Each is false of a history of a build that keeps every rule of List, an example decided by computing; the rule itself
   is true of it (`list_hist_rules`). The histories are the interpreter's own steps: a Make, then a Rename (hist2), and two Makes of one author (hist3). *)
Definition pc1 : Call := Build_Call "act_1" [Input_Text "x"; Input_Text "y"] "N1".
Definition pc2 : Call := Build_Call "act_2" [Input_Text "N1"; Input_Text "z"] "N2".
Definition pc3 : Call := Build_Call "act_1" [Input_Text "a"; Input_Text "y"] "N3".
Definition pv1 : Stored := mk3 "N1" "x" "y".
Definition pv2 : Stored := mk3 "N1" "z" "y".
Definition pv3 : Stored := mk3 "N3" "a" "y".
Definition steps1 : list Step := [mk_step [] "act_1" [Write_Put pv1]].
Definition steps2 : list Step := mk_step [pv1] "act_2" [Write_Put pv2] :: steps1.
Definition steps3 : list Step := mk_step [pv1] "act_1" [Write_Put pv3] :: steps1.

Lemma lg_rec1_steps : forall steps, (forall stp, In stp steps -> forall p, In (Write_Put p) (swrites stp) -> stored_rec p = "rec_1") -> lg_rec1 (log_of steps).
Proof.
  intros steps H p Hp. unfold put_in in Hp. apply in_map_iff in Hp. destruct Hp as [cm [Hw Hcm]]. unfold log_of in Hcm. apply in_flat_map in Hcm.
  destruct Hcm as [stp [Hs Hc]]. unfold step_commits in Hc. apply in_map_iff in Hc. destruct Hc as [w [<- Hw']]. simpl in Hw. subst w. exact (H stp Hs p Hw').
Qed.

Lemma hist1 : HistL lst [pv1] steps1.
Proof.
  assert (K : meaning.kept lst host3 [] pc1 (Outcome_Answered (Build_Answered (Answer_Value "N1") [Write_Put pv1])) = true) by (vm_compute; reflexivity).
  assert (E : commit_writes_sp lst host3 [] pc1 [Write_Put pv1] = [Write_Put pv1]) by (vm_compute; reflexivity).
  pose proof (HistLStep lst [] [] host3 pc1 (Answer_Value "N1") [Write_Put pv1] (HistL0 lst) K (fun a _ _ H => H)) as H.
  rewrite E in H. exact H.
Qed.

Lemma hist2 : HistL lst [pv2] steps2.
Proof.
  assert (K : meaning.kept lst host3 [pv1] pc2 (Outcome_Answered (Build_Answered (Answer_Member "ok") [Write_Put pv2])) = true) by (vm_compute; reflexivity).
  assert (E : commit_writes_sp lst host3 [pv1] pc2 [Write_Put pv2] = [Write_Put pv2]) by (vm_compute; reflexivity).
  assert (Hr : lg_rec1 (log_of steps1)) by (apply lg_rec1_steps; intros stp [<-|[]] p [E1|[]]; inversion E1; reflexivity).
  assert (Hl : host_law lst (log_of steps1) pc2) by (apply (proj2 (host_law_lst _ pc2 Hr)); intros H; discriminate).
  pose proof (HistLStep lst [pv1] steps1 host3 pc2 (Answer_Member "ok") [Write_Put pv2] hist1 K Hl) as H.
  rewrite E in H. exact H.
Qed.

Lemma hist3 : HistL lst [pv3; pv1] steps3.
Proof.
  assert (K : meaning.kept lst host3 [pv1] pc3 (Outcome_Answered (Build_Answered (Answer_Value "N3") [Write_Put pv3])) = true) by (vm_compute; reflexivity).
  assert (E : commit_writes_sp lst host3 [pv1] pc3 [Write_Put pv3] = [Write_Put pv3]) by (vm_compute; reflexivity).
  assert (Hr : lg_rec1 (log_of steps1)) by (apply lg_rec1_steps; intros stp [<-|[]] p [E1|[]]; inversion E1; reflexivity).
  assert (Hl : host_law lst (log_of steps1) pc3).
  { apply (proj2 (host_law_lst _ pc3 Hr)). intros _ Hin. simpl in Hin. destruct Hin as [Hin|[]]. unfold key_of, id_of in Hin. simpl in Hin. discriminate. }
  pose proof (HistLStep lst [pv1] steps1 host3 pc3 (Answer_Value "N3") [Write_Put pv3] hist1 K Hl) as H.
  rewrite E in H. exact H.
Qed.

(* Invariant 2.1 said of the name and not of the author: a Rename changes the name, so two versions of one list carry two names *)
Theorem plant_2_1_of_the_name : ~ mean_hist lst (Hist_HRule (Stm_SSame (Build_SSameArgs "rec_1" "fld_1_2"))) [pv2] steps2.
Proof.
  cbv beta iota zeta delta [mean_hist mean_stm]; unfold versions_agree. intros H.
  assert (E : cellOf pv1 "fld_1_2" = cellOf pv2 "fld_1_2") by (apply (H pv1 pv2); [vm_compute; tauto|vm_compute; tauto|reflexivity|reflexivity|exists "N1"; vm_compute; split; reflexivity]).
  revert E. vm_compute. discriminate.
Qed.

(* Invariant 1.1 said of the author: two lists made by one author are two records that share it *)
Theorem plant_1_1_of_the_author : ~ mean_hist lst (Hist_HRule (Stm_SNoTwo (Build_SNoTwoArgs "rec_1" "fld_1_3"))) [pv3; pv1] steps3.
Proof.
  cbv beta iota zeta delta [mean_hist mean_stm]; unfold no_two_share. intros [H _].
  assert (E : 0%nat = 1%nat) by (apply (H 0%nat 1%nat pv3 pv1); [reflexivity|reflexivity|reflexivity|reflexivity|exists "y"; vm_compute; split; reflexivity]).
  discriminate E.
Qed.

(* Check 1.4 with the name among what stays: a Rename changes the name, so a name that differs and a name that stays cannot both be *)
Theorem plant_1_4_with_the_name_staying : ~ mean_hist lst (Hist_HFind (Build_HFindArgs "actor_7" (Stm_SKeep (Build_SKeepArgs "rec_1" "fld_1_2" "fld_1_1" "fld_1_2")))) [pv2] steps2.
Proof.
  cbv beta iota zeta delta [mean_hist mean_stm]; unfold of_one_record. intros H.
  destruct (H (mk_step [pv1] "act_2" [Write_Put pv2]) pv2 pv1 (or_introl eq_refl) (or_introl eq_refl) (or_introl eq_refl) eq_refl eq_refl) as [_ E].
  - vm_compute. discriminate.
  - revert E. vm_compute. discriminate.
Qed.

(* Invariant 1.1 said of two places: a store that holds one row twice holds two records of one id *)
Theorem plant_one_row_twice : ~ no_two_share [pv1; pv1] "rec_1" "fld_1_1".
Proof.
  intros H. assert (E : 0%nat = 1%nat) by (apply (H 0%nat 1%nat pv1 pv1); [reflexivity|reflexivity|reflexivity|reflexivity|exists "N1"; vm_compute; split; reflexivity]). discriminate E.
Qed.

(* An action makes a record where a rule gives the record the field the atom identifies it by. List's term with a second rule that gives a field of a list that stands (a Rename
   that gives the author): a Make and then a Rename is allowed by Invariant 1.1, and stays allowed, for the Rename makes no record. Read as *a rule that gives any field*, the
   same history is false of it. *)
Definition give_extra : Rule := Rule_PRun (Run_RDo (Build_RDoArgs "act_2" (Cnd_CNone tt)
  (Eff_ESet (Build_ESetArgs (Verb_VGive tt) "rec_1" "fld_1_3" (Src_SVal (Val_VRef (Ref_RCarried "inp_2_2"))))))).
Definition lst2 : Spec := Build_Spec (spec_lines lst) (spec_entries lst) (give_extra :: spec_rules lst).
Lemma dl2 : declsOf lst2 = dl.
Proof. vm_compute. reflexivity. Qed.
Lemma gives_lst2 : forall a, gives_kind lst2 a "rec_1" <-> a = "act_1".
Proof.
  intros a. rewrite <- gives_lst. unfold gives_kind. rewrite dl2. change (declsOf lst) with dl. change (spec_rules lst2) with (give_extra :: spec_rules lst). split.
  - intros [x [y [Hin [Ha [He [Hv [Hr Hk]]]]]]]. destruct Hin as [E|Hin].
    + exfalso. unfold give_extra in E. injection E as E. subst x. simpl in He. injection He as He. subst y. simpl in Hk. rewrite keyFld_lst in Hk. discriminate Hk.
    + exists x, y. repeat split; assumption.
  - intros [x [y [Hin [Ha [He [Hv [Hr Hk]]]]]]]. exists x, y. split; [right; exact Hin|]. repeat split; assumption.
Qed.
Theorem plant_give_of_a_field : mean_hist lst2 (Hist_HRule (Stm_SNoTwo (Build_SNoTwoArgs "rec_1" "fld_1_1"))) [pv2] steps2.
Proof.
  cbv beta iota zeta delta [mean_hist mean_stm]. split.
  - intros i j s t Hi Hj _ _ _. destruct i as [|i]; destruct j as [|j]; simpl in Hi, Hj; try reflexivity; try (destruct j; discriminate); try (destruct i; discriminate).
  - intros Hk stp q s k Hstp Hg Hq Hs Hqr Hsr Hqk Hsk. apply gives_lst2 in Hg. unfold steps2, steps1 in Hstp. simpl in Hstp. destruct Hstp as [<-|[<-|[]]]; simpl in Hg, Hs.
    + discriminate Hg.
    + destruct Hs.
Qed.
Definition gives_any (sp : Spec) (a r : string) : Prop :=
  exists x y, In (Rule_PRun (Run_RDo x)) (spec_rules sp) /\ rDoArgs_a x = a /\ rDoArgs_eff x = Eff_ESet y /\ eSetArgs_verb y = Verb_VGive tt /\ eSetArgs_r y = r.
Theorem plant_give_of_a_field_read_any : ~ (forall stp q s k, In stp steps2 -> gives_any lst2 (sact stp) "rec_1" -> In (Write_Put q) (swrites stp) -> In s (sbefore stp) ->
  stored_rec q = "rec_1" -> stored_rec s = "rec_1" -> cellOf q "fld_1_1" = Some k -> cellOf s "fld_1_1" <> Some k).
Proof.
  intros H. refine (H (mk_step [pv1] "act_2" [Write_Put pv2]) pv2 pv1 "N1" _ _ _ _ _ _ _ _).
  - left. reflexivity.
  - exists (Build_RDoArgs "act_2" (Cnd_CNone tt) (Eff_ESet (Build_ESetArgs (Verb_VGive tt) "rec_1" "fld_1_3" (Src_SVal (Val_VRef (Ref_RCarried "inp_2_2")))))),
           (Build_ESetArgs (Verb_VGive tt) "rec_1" "fld_1_3" (Src_SVal (Val_VRef (Ref_RCarried "inp_2_2")))).
    split; [left; reflexivity|]. repeat split.
  - left. reflexivity.
  - left. reflexivity.
  - reflexivity.
  - reflexivity.
  - reflexivity.
  - reflexivity.
Qed.

Print Assumptions histl_hist.
Print Assumptions hist_histl.
Print Assumptions plant_one_row_twice.
Print Assumptions plant_give_of_a_field.
Print Assumptions plant_give_of_a_field_read_any.
Print Assumptions plant_2_1_of_the_name.
Print Assumptions plant_1_1_of_the_author.
Print Assumptions plant_1_4_with_the_name_staying.

(* ================================================================================================ each clause can be broken: ten histories of any writes at all *)
(* The plants change the rule; these change what was done. Each is a short list of steps (newest first), any writes at all, kept rules or not, and its store after them; the
   clause of the rule is false of it, decided by computing. A clause for which there were none would say nothing of a program. *)
Definition final (steps : list Step) : list Stored := match steps with [] => [] | stp :: _ => step_after dl stp end.
Definition pw : Stored := mk3 "N1" "x" "z".
Definition pn : Stored := mk3 "N9" "z" "y".
Definition pk : Stored := mk3 "N1" "z" "w".
Definition pmiss : Stored := Build_Stored "rec_1" [Build_Cell "fld_1_1" "N1"; Build_Cell "fld_1_3" "y"].
Definition rm1 : Write := Write_Remove (Build_Removal "rec_1" "N1").
(* a Make that gives the id of a list the store holds *)
Definition stepsA : list Step := [mk_step [pv1] "act_1" [Write_Put pv1]; mk_step [] "act_1" [Write_Put pv1]].
(* a list taken out, and a list made with its id again *)
Definition stepsB : list Step := [mk_step [] "act_1" [Write_Put pv1]; mk_step [pv1] "act_3" [rm1]; mk_step [] "act_1" [Write_Put pv1]].
(* a rename that changes the author *)
Definition stepsC : list Step := [mk_step [pv1] "act_2" [Write_Put pw]; mk_step [] "act_1" [Write_Put pv1]].
(* a rename that puts a list at a new id *)
Definition stepsD : list Step := [mk_step [pv1] "act_2" [Write_Put pn]; mk_step [] "act_1" [Write_Put pv1]].
(* a list put with no name *)
Definition stepsE : list Step := [mk_step [] "act_1" [Write_Put pmiss]].
(* a rename that changes the name and the author *)
Definition stepsF : list Step := [mk_step [pv1] "act_2" [Write_Put pk]; mk_step [] "act_1" [Write_Put pv1]].
(* a rename that puts the name the list had *)
Definition stepsH : list Step := [mk_step [pv1] "act_2" [Write_Put pv1]; mk_step [] "act_1" [Write_Put pv1]].

Theorem broken_invariant_1_1 : ~ mean_hist lst (Hist_HRule (Stm_SNoTwo (Build_SNoTwoArgs "rec_1" "fld_1_1"))) (final stepsA) stepsA.
Proof.
  cbv beta iota zeta delta [mean_hist mean_stm]. intros [_ H]. refine (H keyFld_lst (mk_step [pv1] "act_1" [Write_Put pv1]) pv1 pv1 "N1" _ _ _ _ _ _ _ _).
  - left. reflexivity.
  - apply gives_lst. reflexivity.
  - left. reflexivity.
  - left. reflexivity.
  - reflexivity.
  - reflexivity.
  - reflexivity.
  - reflexivity.
Qed.

Theorem broken_invariant_1_2 : ~ mean_hist lst (Hist_HRule (Stm_SStays (Build_SStaysArgs "rec_1" "fld_1_1"))) (final stepsB) stepsB.
Proof.
  cbv beta iota zeta delta [mean_hist mean_stm]; unfold not_revived. intros [_ H]. apply (H (mk_commit "act_3" rm1) (Build_Removal "rec_1" "N1") pv1).
  - vm_compute. tauto.
  - reflexivity.
  - reflexivity.
  - vm_compute. tauto.
  - split; reflexivity.
Qed.

Theorem broken_invariant_2_1 : ~ mean_hist lst (Hist_HRule (Stm_SSame (Build_SSameArgs "rec_1" "fld_1_3"))) (final stepsC) stepsC.
Proof.
  cbv beta iota zeta delta [mean_hist mean_stm]; unfold versions_agree. intros H.
  assert (E : cellOf pv1 "fld_1_3" = cellOf pw "fld_1_3") by (apply (H pv1 pw); [vm_compute; tauto|vm_compute; tauto|reflexivity|reflexivity|exists "N1"; vm_compute; split; reflexivity]).
  revert E. vm_compute. discriminate.
Qed.

Theorem broken_list_5 : ~ mean_hist lst (Hist_HRule (Stm_SNoChange (Build_SNoChangeArgs "rec_1" "fld_1_1"))) (final stepsD) stepsD.
Proof.
  cbv beta iota zeta delta [mean_hist mean_stm]. intros [_ H]. destruct (H keyFld_lst (mk_step [pv1] "act_2" [Write_Put pn]) pn (or_introl eq_refl)) as [s [Hs Hp]].
  - intros Hg. apply gives_lst in Hg. discriminate.
  - left. reflexivity.
  - reflexivity.
  - destruct Hs as [<-|[]]. revert Hp. vm_compute. discriminate.
Qed.

Theorem broken_check_1_1 : ~ mean_hist lst (Hist_HFind (Build_HFindArgs "actor_7" (Stm_SCarries (Build_SCarriesArgs "rec_1" [FaaE_FaaOf (Build_FaaOfArgs "rec_1" "fld_1_1"); FaaE_FaaOf (Build_FaaOfArgs "rec_1" "fld_1_2"); FaaE_FaaOf (Build_FaaOfArgs "rec_1" "fld_1_3")])))) (final stepsE) stepsE.
Proof.
  cbv beta iota zeta delta [mean_hist mean_stm]. intros H. destruct (H (final stepsE) (or_introl eq_refl) pmiss (or_introl eq_refl) eq_refl "fld_1_2") as [v E].
  - vm_compute. tauto.
  - revert E. vm_compute. discriminate.
Qed.

(* An auditor reads the versions: a list made again under an ended id (stepsB) is a revival, whatever action made it *)
Theorem broken_check_1_2 : ~ mean_hist lst (Hist_HFind (Build_HFindArgs "actor_7" (Stm_SNoTwo (Build_SNoTwoArgs "rec_1" "fld_1_1")))) (final stepsB) stepsB.
Proof.
  cbv beta iota zeta delta [mean_hist mean_stm]; unfold not_revived. intros [_ [_ H]]. apply (H (mk_commit "act_3" rm1) (Build_Removal "rec_1" "N1") pv1).
  - vm_compute. tauto.
  - reflexivity.
  - reflexivity.
  - vm_compute. tauto.
  - split; reflexivity.
Qed.

Theorem broken_check_1_3 : ~ mean_hist lst (Hist_HFind (Build_HFindArgs "actor_7" (Stm_SSame (Build_SSameArgs "rec_1" "fld_1_3")))) (final stepsC) stepsC.
Proof.
  cbv beta iota zeta delta [mean_hist mean_stm]; unfold versions_agree. intros H.
  assert (E : cellOf pv1 "fld_1_3" = cellOf pw "fld_1_3") by (apply (H pv1 pw); [vm_compute; tauto|vm_compute; tauto|reflexivity|reflexivity|exists "N1"; vm_compute; split; reflexivity]).
  revert E. vm_compute. discriminate.
Qed.

Theorem broken_check_1_4 : ~ mean_hist lst (Hist_HFind (Build_HFindArgs "actor_7" (Stm_SKeep (Build_SKeepArgs "rec_1" "fld_1_2" "fld_1_1" "fld_1_3")))) (final stepsF) stepsF.
Proof.
  cbv beta iota zeta delta [mean_hist mean_stm]; unfold of_one_record. intros H.
  destruct (H (mk_step [pv1] "act_2" [Write_Put pk]) pk pv1 (or_introl eq_refl) (or_introl eq_refl) (or_introl eq_refl) eq_refl eq_refl) as [_ E].
  - vm_compute. discriminate.
  - revert E. vm_compute. discriminate.
Qed.

Theorem broken_check_1_5 : ~ mean_hist lst (Hist_HFind (Build_HFindArgs "actor_7" (Stm_SAfter "rec_1"))) (final stepsB) stepsB.
Proof.
  cbv beta iota zeta delta [mean_hist mean_stm]. intros H. refine (H [mk_commit "act_1" (Write_Put pv1)] (mk_commit "act_3" rm1) [mk_commit "act_1" (Write_Put pv1)] (Build_Removal "rec_1" "N1") _ _ _ (mk_commit "act_1" (Write_Put pv1)) pv1 _ _ _ _).
  - vm_compute. reflexivity.
  - reflexivity.
  - reflexivity.
  - left. reflexivity.
  - reflexivity.
  - reflexivity.
  - vm_compute. reflexivity.
Qed.

Theorem broken_check_1_6 : ~ mean_hist lst (Hist_HFind (Build_HFindArgs "actor_7" (Stm_SRepeat (Build_SRepeatArgs "rec_1" "fld_1_2")))) (final stepsH) stepsH.
Proof.
  cbv beta iota zeta delta [mean_hist mean_stm]; unfold of_one_record. intros H.
  apply (H (mk_step [pv1] "act_2" [Write_Put pv1]) pv1 pv1 (or_introl eq_refl) (or_introl eq_refl) (or_introl eq_refl) eq_refl eq_refl). exists "x". split; reflexivity.
Qed.

Print Assumptions broken_invariant_1_1.
Print Assumptions broken_invariant_1_2.
Print Assumptions broken_invariant_2_1.
Print Assumptions broken_list_5.
Print Assumptions broken_check_1_1.
Print Assumptions broken_check_1_2.
Print Assumptions broken_check_1_3.
Print Assumptions broken_check_1_4.
Print Assumptions broken_check_1_5.
Print Assumptions broken_check_1_6.
