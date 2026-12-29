(* Event Log's rules of the form `[Action] MUST answer <its answer or fields>`: each statement generated from its
   rule's tree (event_log_answer_statements.v) and proved here by the shared proof for a call (call_form.v, Task's).
   Operation 28 is stated on any landed event the condition finds, under the hypothesis Identity 5 owes (no two
   events carry one event id); Read's answer (Operation 16) is a list of events, read as membership. Invariant 5.1, 5.2
   and 5.4 say which events [Read] answers and in what order, stated of any build of its type; the printed [Read] is
   proved to meet it, and a build that never answers an event, which the statements before it let through, is refused
   by it. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.event_log grace.event_log_seam grace.event_log_service.
Require Import Stdlib.Sorting.Sorted.
Require Import equality refusal_form list_form event_log_refusals call_form event_log_answer_statements.
Import ListNotations.

Theorem operation_4_holds : event_log_answer_statements.operation_4. Proof. call_form. Qed.
Theorem operation_23_holds : event_log_answer_statements.operation_23. Proof. call_form. Qed.
Theorem operation_28_holds : event_log_answer_statements.operation_28. Proof. call_form. Qed.
Theorem operation_29_holds : event_log_answer_statements.operation_29. Proof. call_form. Qed.
Theorem operation_16_holds : event_log_answer_statements.operation_16. Proof. call_form. Qed.

Print Assumptions operation_4_holds.
Print Assumptions operation_23_holds.
Print Assumptions operation_28_holds.
Print Assumptions operation_29_holds.
Print Assumptions operation_16_holds.

(* Which events [Read] answers, and in what order (Invariant 5.1, 5.2 and 5.4). The answer is the read's events of the
   supplied stream that the query matches, whatever the build; strictly rising by sequence number, since no two of one
   stream share one (Invariant 3.1, owed) and the read lists each event once (owed by the store). *)
Theorem invariant_5_1_5_2_and_5_4_holds : event_log_answer_statements.invariant_5_1_5_2_and_5_4 grace.event_log_service.read.
Proof.
  intros rt reads query N U Hs Hq. unfold grace.event_log_service.read, hydra.core.lib.logic.ifElse. cbv beta zeta. rewrite Hs, Hq.
  eexists; split; [reflexivity|]. cbn [readOutcome_answer].
  match goal with |- context [hydra.core.lib.lists.filter ?p _] => set (P := p) end.
  assert (HP : forall e, P e = true <-> event_stream e = read_suppliedStream reads /\ runtime_queryMatches rt query e = true).
  { intros e. subst P. cbv beta. unfold hydra.core.lib.logic.and, hydra.core.lib.equality.equal. rewrite Bool.andb_true_iff, equal_string, String.eqb_eq. reflexivity. }
  assert (HF : forall e, In e (List.filter P (read_events reads)) <-> In e (read_events reads) /\ event_stream e = read_suppliedStream reads /\ runtime_queryMatches rt query e = true).
  { intros e. rewrite filter_In, HP. reflexivity. }
  split.
  - apply sorted_number. unfold hydra.core.lib.lists.filter.
    assert (NF : NoDup (List.filter P (read_events reads))) by (apply NoDup_filter; exact (NoDup_map_inv _ _ N)).
    assert (Sub : forall e, In e (List.filter P (read_events reads)) -> In e (read_events reads) /\ event_stream e = read_suppliedStream reads) by (intros e I; apply HF in I; tauto).
    revert NF Sub. generalize (List.filter P (read_events reads)) as l. induction l as [|a l IH]; cbn; intros NF Sub; [constructor|]. inversion NF as [|? ? Nin Nl]; subst.
    constructor; [|apply IH; [exact Nl|intros; apply Sub; now right]].
    intros I. apply in_map_iff in I as (b & E & Ib). apply Nin.
    destruct (Sub a (or_introl eq_refl)) as [Ia Sa], (Sub b (or_intror Ib)) as [Ib' Sb].
    rewrite <- (U b a Ib' Ia (eq_trans Sb (eq_sym Sa)) E). exact Ib.
  - intros e. unfold hydra.core.lib.lists.sortBy, hydra.core.lib.lists.filter. rewrite in_sortByCmp. apply HF.
Qed.

(* A build that never answers an event: it refuses what [Read] refuses and answers nothing else. It passes every statement
   of the page's rules about [Read] before Invariant 5.1, 5.2 and 5.4's: Operation 15, 16, 17 and 27 (the refusals, an empty
   answer where nothing matches, and no write). This statement refuses it, on a store that holds one event its query
   matches. *)
Definition answers_nothing : grace.event_log_seam.Runtime -> grace.event_log_seam.Read -> grace.event_log_seam.Query ->
    sum grace.event_log_seam.ReadRejection grace.event_log_seam.ReadOutcome :=
  fun rt reads query => match grace.event_log_service.read rt reads query with
    | inr _ => inr (Build_ReadOutcome nil nil) | inl e => inl e end.
Theorem answers_nothing_refused (rt : Runtime) (q : Query) (e : grace.event_log.Event) (now id : string) (ss : list EventLogStream) :
  runtime_isMalformedSuppliedStream rt (event_stream e) = false -> runtime_isMalformedQuery rt q = false ->
  runtime_queryMatches rt q e = true -> ~ event_log_answer_statements.invariant_5_1_5_2_and_5_4 answers_nothing.
Proof.
  intros Hs Hq Hm H. set (reads := Build_Read now id [e] (event_stream e) ss).
  assert (N : event_log_answer_statements.event_ids_listed_once rt reads) by (repeat constructor; intros []).
  assert (U : event_log_answer_statements.invariant_3_1 rt reads) by (intros a b [<-|[]] [<-|[]] _ _; reflexivity).
  destruct (H rt reads q N U Hs Hq) as (o & E & _ & M). unfold answers_nothing in E.
  destruct (grace.event_log_service.read rt reads q); [discriminate E|]. injection E as <-. cbn in M.
  apply (proj2 (M e)). split; [now left|]. split; [reflexivity|exact Hm].
Qed.

Print Assumptions invariant_5_1_5_2_and_5_4_holds.
Print Assumptions answers_nothing_refused.
