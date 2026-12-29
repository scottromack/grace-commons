(* [Clear]'s one write is the take out of the due date the call addresses (Execution Contract Read 8, as the folder prints it:
   `every write the call makes is the take out of the due date the call addresses`), proved of the printed [Clear]. A build that
   takes out every due date the store holds passes every other statement of the page about [Clear] and is refused by this one
   (due_date_one_outcome_bites.v). Unit `proof: a take out names the record it takes, and Due Date closes whole`. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.ordering equality refusal_form outcome_form.
Require Import grace.due_date grace.due_date_seam grace.due_date_service.
Require Import due_date_statements due_date_effect_statements due_date_answer_statements due_date_frame_statements due_date_invariant_statements due_date_one_outcome.
Import ListNotations.

#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.

Theorem clear_frame_holds : due_date_effect_statements.execution_contract_read_8_clear grace.due_date_service.clear.
Proof. intros rt reads ref b a d out L F X C w I. unfold grace.due_date_service.clear in C. cbv beta zeta in C.
  assert (G : hydra.core.lib.lists.find (fun r => hydra.core.lib.equality.equal (dueDate_itemReference r) ref) (read_dueDates reads) = Some d).
  { rewrite L. clear L C I. unfold hydra.core.lib.equality.equal. induction b as [|r b IH]; cbn.
    - replace (hydra_eq (dueDate_itemReference d) ref) with true; [reflexivity|]. symmetry. apply (equal_means (A := string)). exact X.
    - inversion F as [|? ? N F']; subst. destruct (hydra_eq (dueDate_itemReference r) (dueDate_itemReference d)) eqn:E; [exfalso; apply N; apply (equal_means (A := string)); exact E|]. apply IH. exact F'. }
  cbv beta in G. rewrite G in C. cbn in C. injection C as <-. cbn in I. destruct I as [<-|[]]. reflexivity. Qed.
Print Assumptions clear_frame_holds.

(* The bite: a build that takes out every due date the store holds. What the folder printed before this unit said of [Clear]'s
   writes, that each is the take out of some due date, it passes with every other statement about [Clear]; the statement as
   printed now refuses it on a store that holds two due dates. *)
Definition weak_frame (f : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ClearOutcome)) : Prop :=
  forall rt reads itemReference out, f rt reads itemReference = inr out -> forall w, In w (clearOutcome_writes out) -> exists r : DueDate, w = Write_TakeOut r.

Definition clear_all (rt : Runtime) (reads : Read) (ref : string) : unit + ClearOutcome := match clear rt reads ref with inl e => inl e | inr o => match clearOutcome_writes o with [] => inr o | _ => inr (Build_ClearOutcome "ok" (map Write_TakeOut (read_dueDates reads))) end end.
Lemma find_none_ex (l : list DueDate) ref : ~ (exists o, In o l /\ dueDate_itemReference o = ref) -> hydra.core.lib.lists.find (fun r => hydra.core.lib.equality.equal (dueDate_itemReference r) ref) l = None.
Proof. intros N. destruct (find_cases dueDate_itemReference ref l) as [(b & x & a & -> & F & X & G)|(F & G)]; [|exact G]. exfalso. apply N. exists x. split; [apply in_or_app; right; left; reflexivity|exact X]. Qed.
Lemma cl rt reads ref : exists ws, clear rt reads ref = inr (Build_ClearOutcome "ok" ws) /\ (ws = [] \/ exists r, In r (read_dueDates reads) /\ dueDate_itemReference r = ref /\ ws = [Write_TakeOut r]).
Proof. unfold clear. cbv beta zeta. destruct (find_cases dueDate_itemReference ref (read_dueDates reads)) as [(b & x & a & L & F & X & G)|(F & G)]; cbv beta in G; rewrite G; cbn; eexists; (split; [reflexivity|]); [right|left; reflexivity].
 exists x. rewrite L. split; [apply in_or_app; right; left; reflexivity|split; [exact X|reflexivity]]. Qed.
Theorem clear_all_passes_the_rest : operation_9 clear_all /\ weak_frame clear_all /\ operation_11 clear_all /\ operation_12 clear_all /\ operation_10 clear_all.
Proof. repeat split; hnf; intros.
- destruct (cl rt reads itemReference) as (ws & C & [->|(r & I & X & ->)]).
  + exfalso. unfold clear in C. cbv beta zeta in C. destruct (find_cases dueDate_itemReference itemReference (read_dueDates reads)) as [(b & x & a & L & F & X & G)|(F & G)]; cbv beta in G; rewrite G in C; cbn in C; [discriminate|]. destruct H as (o & I & X). rewrite Forall_forall in F. exact (F o I X).
  + unfold clear_all. rewrite C. cbn. eexists. split; [reflexivity|]. cbn. apply in_map. rewrite H0. apply in_or_app. right. left. reflexivity.
- destruct (cl rt reads itemReference) as (ws & C & [->|(r & I & X & ->)]); unfold clear_all in H; rewrite C in H; cbn in H; injection H as <-; cbn in H0; [contradiction|]. apply in_map_iff in H0. destruct H0 as (r' & <- & _). exists r'. reflexivity.
- destruct (cl rt reads itemReference) as (ws & C & [->|(r & I & X & ->)]); unfold clear_all; rewrite C; cbn; eexists; split; reflexivity.
- destruct (cl rt reads itemReference) as (ws & C & [->|(r & I & X & ->)]); unfold clear_all; rewrite C; cbn; eexists; split; reflexivity.
- unfold clear_all, clear. cbv beta zeta. pose proof (find_none_ex _ _ H) as G. cbv beta in G. rewrite G. reflexivity.
Qed.
Lemma takeouts (l rs : list DueDate) : forall t : DueDate, In t (fold_left put_dueDates (map Write_TakeOut l) rs) -> In t rs.
Proof. revert rs. induction l as [|x l IH]; intros rs t I; [exact I|]. cbn in I. apply IH in I. apply filter_In in I. exact (proj1 I). Qed.
Theorem clear_all_keeps_the_invariants : invariant_1_1_kept_by_clear clear_all /\ invariant_3_1_kept_by_clear clear_all.
Proof. split; hnf; intros rt reads ref out Hi Hc; destruct (cl rt reads ref) as (ws & C & [->|(r & I & X & ->)]); unfold clear_all in Hc; rewrite C in Hc; cbn in Hc; injection Hc as <-; hnf; cbn; intros.
all: try (repeat match goal with H : In _ (fold_left _ _ _) |- _ => apply takeouts in H end; eapply Hi; eassumption). Qed.
