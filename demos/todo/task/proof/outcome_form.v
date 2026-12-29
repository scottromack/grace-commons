(* One outcome, the method: any build that passes a page's statements answers as the printed build does, on every call.
   Nothing of one atom is named here. The printed function's own tests drive the proof: each branch it has ends in a
   refusal, which one statement of the page gives, or in an answer with its writes, which the page's statements give
   together. Two builds that pass then agree with each other, each through the printed one. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.micromega.Lia Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.equality hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals hydra.core.lib.ordering hydra.core.lib.strings.
Require Import equality refusal_form list_form.
Import ListNotations.
Local Open Scope list_scope.

(* A lookup by key finds the first record that carries it, or no record does: in the statements' own words. *)
Lemma find_cases {A K} `{Equal_means K} (k : A -> K) (v : K) (l : list A) :
  (exists b x a, l = b ++ x :: a /\ Forall (fun r => k r <> v) b /\ k x = v /\ hydra.core.lib.lists.find (fun r => hydra.core.lib.equality.equal (k r) v) l = Some x)
  \/ (Forall (fun r => k r <> v) l /\ hydra.core.lib.lists.find (fun r => hydra.core.lib.equality.equal (k r) v) l = None).
Proof.
  induction l as [|r l IH]; [right; split; [constructor|reflexivity]|]. unfold hydra.core.lib.equality.equal in *. cbn.
  destruct (hydra_eq (k r) v) eqn:E.
  - left. exists [], r, l. repeat split; [constructor|apply equal_means; exact E].
  - apply equal_false_means in E. destruct IH as [(b & x & a & -> & F & X & G)|(F & G)].
    + left. exists (r :: b), x, a. split; [reflexivity|]. split; [constructor; assumption|]. split; assumption.
    + right. split; [constructor; assumption|exact G].
Qed.
Lemma none_carries {A K} (k : A -> K) (v : K) (l : list A) : Forall (fun r => k r <> v) l -> ~ exists o, In o l /\ k o = v.
Proof. intros F (o & I & E). rewrite Forall_forall in F. exact (F o I E). Qed.
Lemma one_carries {A K} (k : A -> K) (v : K) b x a : k x = v -> exists o, In o (b ++ x :: a) /\ k o = v.
Proof. intros E. exists x. split; [apply in_or_app; right; left; reflexivity|exact E]. Qed.


(* Two answers to one call agree: the same refusal, or the same answer and the same set of writes. *)
Definition agree {E O A W} (answer : O -> A) (writes : O -> list W) (x y : E + O) : Prop :=
  match x, y with
  | inl e, inl g => e = g
  | inr o, inr p => answer o = answer p /\ forall w, In w (writes o) <-> In w (writes p)
  | _, _ => False end.
Lemma agree_trans {E O A W} (answer : O -> A) (writes : O -> list W) (x y z : E + O) :
  agree answer writes x z -> agree answer writes y z -> agree answer writes x y.
Proof. destruct x, y, z; cbn; try tauto; [congruence|]. intros (A1 & W1) (A2 & W2). split; [congruence|]. intros w. rewrite W1, W2. reflexivity. Qed.

(* A premise of a statement, from what the branch knows. *)
Ltac side := first [ eassumption | reflexivity | lia | congruence | exact I
  | solve [eapply none_carries; eassumption]
  | solve [match goal with L : _ = _ ++ _ :: _ |- _ => rewrite L; eapply one_carries; first [eassumption | reflexivity] end]
  | solve [intuition (first [eassumption | lia | congruence])] ].

(* Read one statement for the call at hand: give it the call's own values, then each premise the branch knows. A
   statement with a premise the branch does not know is not about this branch, and the reading fails. *)
Ltac read_on T := lazymatch type of T with
  | forall w, In (@?g w) _ -> _ => idtac
  | forall x : ?A, _ => lazymatch type of A with
      | Prop => let p := fresh in assert (p : A) by side; specialize (T p); clear p; read_on T
      | _ => let e := fresh in evar (e : A); specialize (T e); subst e; read_on T end
  | _ => idtac end.

(* A statement about two calls says nothing the one call at hand can use: its second call is left open. *)
Ltac read_whole T := read_on T; let X := type of T in tryif has_evar X then fail else idtac.

Ltac at_call H T := match goal with
  | |- agree _ _ (?f ?a ?b) _ => pose proof (H a b) as T
  | |- agree _ _ (?f ?a ?b ?c) _ => pose proof (H a b c) as T
  | |- agree _ _ (?f ?a ?b ?c ?d) _ => pose proof (H a b c d) as T
  | |- agree _ _ (?f ?a ?b ?c ?d ?e) _ => pose proof (H a b c d e) as T
  | |- agree _ _ (?f ?a ?b ?c ?d ?e ?g) _ => pose proof (H a b c d e g) as T
  | |- agree _ _ (?f ?a ?b ?c ?d ?e ?g ?h) _ => pose proof (H a b c d e g h) as T
  | |- agree _ _ (?f ?a ?b ?c ?d ?e ?g ?h ?i) _ => pose proof (H a b c d e g h i) as T end.

(* Walk the printed function: its lookups, then its tests. *)
Ltac walk h :=
  unfold h; cbv beta;
  repeat match goal with |- context [hydra.core.lib.lists.find (fun r => hydra.core.lib.equality.equal (?k r) ?v) ?l] =>
    let b := fresh "before" in let x := fresh "found" in let a := fresh "after" in let L := fresh "L" in let F := fresh "F" in let X := fresh "X" in let G := fresh "G" in
    destruct (find_cases k v l) as [(b & x & a & L & F & X & G)|(F & G)]; rewrite G; clear G end;
  unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not, hydra.core.lib.optionals.match_,
    hydra.core.lib.optionals.isGiven, hydra.core.lib.strings.length, hydra.core.lib.equality.equal;
  cbv beta zeta iota;
  repeat (match goal with
    | |- agree _ _ _ ?R => match R with
       | context [if ?b then _ else _] => split_test b
       | context [match ?o with Some _ => _ | None => _ end] => let E := fresh "E" in destruct o eqn:E end end; cbn [andb orb negb]; cbv beta iota);
  hydra_facts.

(* A branch that refuses: one statement says so. *)
Ltac refuses := match goal with H : forall _, _ |- _ => let T := fresh "T" in at_call H T; read_whole T; rewrite T; reflexivity end.

Ltac open_all := repeat match goal with H : _ /\ _ |- _ => destruct H | H : exists _, _ |- _ => destruct H end.
Ltac one_out := repeat match goal with E1 : ?x = inr ?a, E2 : ?x = inr ?b |- _ => rewrite E1 in E2; injection E2 as <- end.
Ltac read_all := repeat match goal with H : forall _, _ |- _ => let T := fresh "T" in at_call H T; read_whole T; clear H end; open_all; one_out.
(* A branch that answers: every statement about it is read, and all speak of one outcome. *)
Ltac gather := read_all; read_all;
  repeat match goal with H : forall _, _ |- _ => let T := fresh "T" in at_call H T; clear H T end;
  match goal with E : ?x = inr ?o |- agree _ _ ?x _ => rewrite E in * end;
  cbn [agree] in *; unfold hydra.core.lib.lists.cons_ in *; open_all.

(* What the statements say of every write, said of each write in hand. *)
Inductive told {P Q : Prop} (h : P) (j : Q) : Prop := told_once.
Ltac each_write := repeat match goal with J : In _ ?l, H : forall v, In (@?g v) ?l -> _ |- _ =>
    lazymatch goal with _ : told H J |- _ => fail | _ => idtac end;
    let K := fresh "K" in pose proof (H _ J) as K; pose proof (told_once H J) end;
  repeat match goal with M : told _ _ |- _ => clear M end;
  (* the fields statement's one premise more, that the record written has the key of the record addressed *)
  repeat match goal with K : ?x = ?y -> _ |- _ => let p := fresh in assert (p : x = y) by congruence; specialize (K p); clear p end; open_all.
Ltac same_record := first [ solve [congruence]
  | match goal with |- ?c ?x = ?c ?y => apply (f_equal c) end;
    match goal with |- ?r = _ => is_var r; destruct r | |- _ = ?r => is_var r; destruct r end; cbn in *; subst; congruence ].
Ltac an_empty := match goal with H : ?l = [] |- _ <-> _ => rewrite H; reflexivity end.
Ltac out_of_build := let Iw := fresh "Iw" in intros Iw; each_write; repeat match goal with H : _ \/ _ |- _ => destruct H end; open_all; subst; each_write;
  cbn; repeat first [ solve [left; same_record] | right ].
(* An EXACTLY ONE the page says as a count (Due Date's Operation 5: one due date carries the item reference): the record is
   the first the count's filter keeps, and the one outcome reads it as a found record. *)
Lemma counted {A} (p : A -> bool) (l : list A) : List.length (List.filter p l) = 1 -> exists x, In x l /\ p x = true.
Proof. intros H. destruct (List.filter p l) as [|x r] eqn:E; [discriminate|]. exists x. apply filter_In. rewrite E. left. reflexivity. Qed.
Ltac count_one := repeat match goal with H : List.length (List.filter ?p ?l) = 1 |- _ =>
  let x := fresh "one" in let I := fresh "I" in let P := fresh "P" in destruct (counted p l H) as (x & I & P); clear H; destruct x; try discriminate P; clear P end.
(* Where a hypothesis already says the two writes are equal, the write is the one it names. *)
Ltac into_build := let Iw := fresh "Iw" in intros Iw; repeat (destruct Iw as [<-|Iw]); [..|contradiction Iw]; each_write;
  match goal with J : In ?e ?l |- In ?d ?l => first [exact J | replace d with e; [exact J|same_record]] end.
Ltac finish := cbn; split; [first [congruence | solve [each_write; congruence] | solve [list_answer]]|intros w; first [an_empty | split; [out_of_build | into_build]]].
Ltac one_outcome h := intros; walk h; first [solve [refuses] | solve [gather; count_one; finish] | idtac].
