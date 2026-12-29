(* The runner, proved over its print (unit `proof: the runner is one printed function, on accept alone`).

   grace.shared_todo_runner (printed from tools/grace/lower_runner.py by stock Hydra, in no hand's words) holds `load`, `settle`,
   `stop`, `start` and `advance`: a core that does no input or output. It is asked what to put to the world next (a Plan over the
   entries so far), is told the reply, and is asked again. `advance` moves by one reply and never calls itself: no hydra_fix. A
   run is a left fold of `advance` over the replies. The module names no app, no atom and no action: the step, the owed calls,
   the none test, the code of a check that found no record and the value a refusal read as an answer shows as are its arguments.

   Planning's runner.v and whole.v (the council's assets/design/bond-proof/) stated and proved these on a hand-written
   `advance`; here the same statements stand over the printed one, the tactics ported. The printed `advance` is shown equal to
   planning's three-case form by `reflexivity` (advance_cases), and each proof goes by that form.

   In plain words:
   - advance_inv: every call the runner makes is one the step asked for on exactly the entries before it, and an entry's answers
     are the world's replies to those calls, in order (the place of a call is its entry's place);
   - over_is_over: once the action is over, `advance` moves no more;
   - refusal_ends: a refusal of a call nobody reads as an answer ends the action with that refusal, and nothing is asked after;
   - all_owed_once: what an action that answers put to the world is its steps' own calls in order, each with the calls its answer owes
     right behind it, and theirs behind them, and nothing else: a call owed is made once, with the values of the answer that owes it,
     and a call nothing owes is never made (section 4; follow_bites.v shows a second session for one sign-in refused);
   - key_bond_whole (Section Whole): in the database after the commit the parent stands, whatever others wrote in between and
     however often it tried again. It asks `bond_in_step` of the printed step, `check_means` of the parent's atom, the store's
     `honest` and `same_none`, and that no owed call is an own call. Trusted, not proved: check_means (the next trial), the store.
   - bond_proof (the one tactic, at the end of this file; unit `proof: the runner ends an action itself, and its proofs print for
     every action`): of each action's printed step over entries, `bond_in_step`, one statement for each check and each call that
     takes its value, printed in shared_todo_bond_statements.v and proved in shared_todo_bonds.v by `bond_proof <place>`: wherever
     the step makes the call that writes the checked value, the same step on the entries before the check makes the check, a read
     of that very value, and its entry's answer does not say the parent is absent. The place is the number of calls the step makes
     before the check; the printer reads it from the moves, Rocq checks it.
   Planted bugs (Module Twins): each a changed print of `advance` (grace.shared_todo_runner_twins), shown false by a computed case:
   goes on after a refusal; a refusal ends the action with a code that is not the one told; a refusal read as an answer ends the
   action; a check that finds none goes on; a follow-up call dropped; a follow-up's answer put among the step's own; a call for
   each of nothing that never goes on. The planted bugs of each bond statement (the check's refusal dropped, the write made ahead
   of the check) stand in twins/shared_todo_bond_twin_false.v, each shown false by a computed case on entries_witness.v's world
   (`refute_bond`), and in twins/shared_todo_bond_twins.v, each shown not proved by `bond_proof` where no entries were found that
   show it false (the write made ahead is another write than the statement's).

   Each theorem is closed under the global context but the bond statements, which rest on equality.v's four trusted statements
   (what `equal` and `gt` mean on strings and whole numbers) as every statement of key_form.v does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.Arith.Arith Stdlib.micromega.Lia Stdlib.Bool.Bool.
Require Import hydra.lib.base.
Require Import grace.shared_todo_seam grace.shared_todo_runner.
Import ListNotations.
Set Warnings "-notation-for-abbreviation".
Ltac uh := unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not, hydra.core.lib.optionals.isNone,
  hydra.core.lib.optionals.match_, hydra.core.lib.lists.null, hydra.core.lib.lists.uncons, hydra.core.lib.pairs.first, hydra.core.lib.pairs.second,
  hydra.core.lib.lists.concat2, hydra.core.lib.lists.cons_.
Section Runner.
Variables (step : list Entry -> Plan) (owed : Call -> Value -> list Owed) (none : Value -> bool) (notKnown : string) (shown : string -> Value).
Hypothesis owed_not_own : forall q v o, In o (owed q v) -> owed_tag o <> Tag_Own tt.
Local Notation load := (grace.shared_todo_runner.load step).
Local Notation settle := (grace.shared_todo_runner.settle step).
Local Notation stop := grace.shared_todo_runner.stop.
Local Notation start := (grace.shared_todo_runner.start step).
Local Notation advance := (grace.shared_todo_runner.advance step owed none notKnown shown).
Local Notation sees q := (call_answersRefusal q).

Definition adv_next (st : St) (t : Tag) (q : Call) (rest : list Owed) (r : Reply) : St :=
  let s := st_said st ++ [Build_Said q r] in match r with
  | Reply_Refused c => if sees q then settle st rest (match t with Tag_Own _ => st_own st ++ [shown c] | _ => st_own st end) (st_kept st) s else stop st c s
  | Reply_Ok v => if (match t with Tag_Check _ => true | _ => false end) && none v then stop st notKnown s else
      settle st ((if sees q then [] else owed q v) ++ rest) (match t with Tag_Own _ => st_own st ++ [v] | _ => st_own st end)
        (match t with Tag_FollowUp _ => st_kept st ++ [v] | _ => st_kept st end) s end.
Lemma advance_cases st r : (exists e, st_over st = Some e /\ advance st r = st)
  \/ (st_over st = None /\ st_todo st = [] /\ advance st r = settle st [] (st_own st) (st_kept st) (st_said st))
  \/ (exists t q rest, st_over st = None /\ st_todo st = Build_Owed t q :: rest /\ advance st r = adv_next st t q rest r).
Proof.
  unfold grace.shared_todo_runner.advance. destruct (st_over st) as [e|] eqn:O.
  - left. exists e. split; [reflexivity|]. cbn. reflexivity.
  - right. destruct (st_todo st) as [|[t q] rest] eqn:T.
    + left. repeat split; reflexivity.
    + right. exists t, q, rest. repeat split; reflexivity.
Qed.

(* The printed functions, each case of them written out (the print is these, by reflexivity). *)
Lemma load_make d a s qs : step d = Plan_Make qs -> load d a s = Build_St d (a ++ [qs]) (map (fun q => Build_Owed (Tag_Own tt) q) qs) [] [] s None.
Proof. intros E. unfold grace.shared_todo_runner.load. rewrite E. reflexivity. Qed.
Lemma load_refuse d a s c : step d = Plan_Refuse c -> load d a s = Build_St d a [] [] [] s (Some (Ending_Stopped c)).
Proof. intros E. unfold grace.shared_todo_runner.load. rewrite E. reflexivity. Qed.
Lemma load_answer d a s v : step d = Plan_Answer v -> load d a s = Build_St d a [] [] [] s (Some (Ending_Answered v)).
Proof. intros E. unfold grace.shared_todo_runner.load. rewrite E. reflexivity. Qed.
Lemma settle_nil st o k s : settle st [] o k s = load (st_done st ++ [Build_Entry o k]) (st_asked st) s.
Proof. reflexivity. Qed.
Lemma settle_cons st p td o k s : settle st (p :: td) o k s = Build_St (st_done st) (st_asked st) (p :: td) o k s None.
Proof. reflexivity. Qed.
Lemma stop_def st c s : stop st c s = Build_St (st_done st) (st_asked st) [] (st_own st) (st_kept st) s (Some (Ending_Stopped (Build_Stop c None))).
Proof. reflexivity. Qed.

(* 1. Once it is over it asks nothing more, and a refusal nobody reads as an answer ends it at once. *)
Theorem over_is_over st e r : st_over st = Some e -> advance st r = st.
Proof. intros H. destruct (advance_cases st r) as [(e0 & _ & E)|[(O & _)|(t & q & rest & O & _)]]; [exact E|rewrite H in O; discriminate O|rewrite H in O; discriminate O]. Qed.
Theorem refusal_ends st t q rest c : st_over st = None -> st_todo st = Build_Owed t q :: rest -> sees q = false -> st_over (advance st (Reply_Refused c)) = Some (Ending_Stopped (Build_Stop c None)).
Proof.
  intros O T S. destruct (advance_cases st (Reply_Refused c)) as [(e0 & O0 & _)|[(_ & T0 & _)|(t0 & q0 & rest0 & _ & T0 & E)]].
  - rewrite O in O0. discriminate O0.
  - rewrite T in T0. discriminate T0.
  - rewrite E. rewrite T in T0. injection T0 as <- <- <-. unfold adv_next. cbn. rewrite S. reflexivity.
Qed.

(* 2. Every call it makes is one the step asked for on exactly the entries before it, and an entry's answers are the
   world's replies to those calls, in their order. No place is ever another call's. *)
Definition read_as (q : Call) (r : Reply) (v : Value) : Prop := r = Reply_Ok v \/ exists c, r = Reply_Refused c /\ sees q = true /\ v = shown c.
Definition told (s : list Said) (q : Call) (v : Value) : Prop := exists r, In (Build_Said q r) s /\ read_as q r v.
Definition owns (td : list Owed) : list Call := flat_map (fun x => match owed_tag x with Tag_Own _ => [owed_ask x] | _ => [] end) td.
Record Inv (st : St) : Prop := {
  i_step : forall n qs, nth_error (st_asked st) n = Some qs -> (n <= length (st_done st))%nat /\ step (firstn n (st_done st)) = Plan_Make qs ;
  i_open : st_over st = None -> length (st_asked st) = S (length (st_done st)) ;
  i_done : (length (st_done st) <= length (st_asked st))%nat ;
  i_told : forall n qs e, nth_error (st_asked st) n = Some qs -> nth_error (st_done st) n = Some e -> Forall2 (told (st_said st)) qs (entry_own e) ;
  i_now : st_over st = None -> exists qs l1, nth_error (st_asked st) (length (st_done st)) = Some qs /\ qs = l1 ++ owns (st_todo st) /\ Forall2 (told (st_said st)) l1 (st_own st) }.
Lemma told_more s x q v : told s q v -> told (s ++ [x]) q v. Proof. intros (r & I & R). exists r. split; [apply in_or_app; left; exact I|exact R]. Qed.
Lemma told_all s x qs vs : Forall2 (told s) qs vs -> Forall2 (told (s ++ [x])) qs vs. Proof. induction 1; constructor; [apply told_more|]; assumption. Qed.
Lemma owns_own qs : owns (map (fun q => Build_Owed (Tag_Own tt) q) qs) = qs. Proof. induction qs as [|q qs IH]; [reflexivity|]. cbn. f_equal. exact IH. Qed.
Lemma owns_app a b : owns (a ++ b) = owns a ++ owns b. Proof. apply flat_map_app. Qed.
Lemma owns_owed q v : owns (owed q v) = [].
Proof.
  assert (H := owed_not_own q v). revert H. generalize (owed q v). intros l. induction l as [|[t o] l IH]; intros H; [reflexivity|].
  unfold owns in *. cbn. rewrite IH by (intros o0 I0; apply (H o0); right; exact I0).
  destruct t as [u|u|u|u]; try reflexivity. exfalso. destruct u. apply (H {| owed_tag := Tag_Own tt; owed_ask := o |}); [left; reflexivity|reflexivity].
Qed.

Lemma load_inv d a s : length a = length d ->
  (forall n qs, nth_error a n = Some qs -> (n <= length d)%nat /\ step (firstn n d) = Plan_Make qs) ->
  (forall n qs e, nth_error a n = Some qs -> nth_error d n = Some e -> Forall2 (told s) qs (entry_own e)) -> Inv (load d a s).
Proof.
  intros L H T. destruct (step d) as [qs|c|v] eqn:E.
  - rewrite (load_make _ _ _ _ E). constructor; cbn.
    + intros n q Hn. destruct (lt_dec n (length a)) as [B|B].
      * rewrite nth_error_app1 in Hn by exact B. exact (H n q Hn).
      * rewrite nth_error_app2 in Hn by lia. destruct (n - length a)%nat as [|m] eqn:M; [|destruct m; discriminate Hn].
        cbn in Hn. injection Hn as <-. assert (n = length d) as -> by lia. rewrite firstn_all. split; [lia|exact E].
    + intros _. rewrite length_app. cbn. lia.
    + rewrite length_app. cbn. lia.
    + intros n q e Hn He. assert (n < length d)%nat by (apply nth_error_Some; rewrite He; discriminate). rewrite nth_error_app1 in Hn by lia. exact (T n q e Hn He).
    + intros _. exists qs, []. rewrite nth_error_app2 by lia. replace (length d - length a)%nat with 0%nat by lia. rewrite owns_own. repeat split. constructor.
  - rewrite (load_refuse _ _ _ _ E). constructor; cbn; [exact H|intros D; discriminate D|lia|exact T|intros D; discriminate D].
  - rewrite (load_answer _ _ _ _ E). constructor; cbn; [exact H|intros D; discriminate D|lia|exact T|intros D; discriminate D].
Qed.
Lemma settle_inv st td o k x : Inv st -> st_over st = None ->
  (exists qs l1, nth_error (st_asked st) (length (st_done st)) = Some qs /\ qs = l1 ++ owns td /\ Forall2 (told (st_said st ++ x)) l1 o) ->
  (forall q v, told (st_said st) q v -> told (st_said st ++ x) q v) -> Inv (settle st td o k (st_said st ++ x)).
Proof.
  intros [I1 I2 I3 I4 I5] O (qs & l1 & Hq & Eq & F) M.
  assert (T : forall n q e, nth_error (st_asked st) n = Some q -> nth_error (st_done st) n = Some e -> Forall2 (told (st_said st ++ x)) q (entry_own e)).
  { intros n q e Hn He. specialize (I4 n q e Hn He). clear - I4 M. induction I4; constructor; auto. }
  destruct td as [|p td].
  - rewrite settle_nil. apply load_inv.
    + rewrite length_app. cbn. rewrite (I2 O). lia.
    + intros n q Hn. destruct (I1 n q Hn) as [B S]. split; [rewrite length_app; cbn; lia|]. rewrite firstn_app.
      replace (n - length (st_done st))%nat with 0%nat by lia. cbn. rewrite app_nil_r. exact S.
    + intros n q e Hn He. destruct (lt_dec n (length (st_done st))) as [B|B].
      * rewrite nth_error_app1 in He by exact B. exact (T n q e Hn He).
      * rewrite nth_error_app2 in He by lia. destruct (n - length (st_done st))%nat as [|m] eqn:D; [|destruct m; discriminate He].
        cbn in He. injection He as <-. assert (n = length (st_done st)) as -> by lia. rewrite Hq in Hn. injection Hn as <-. cbn in Eq. rewrite app_nil_r in Eq. subst qs. exact F.
  - rewrite settle_cons. constructor; cbn [st_done st_asked st_todo st_own st_kept st_said st_over]; [exact I1|intros _; exact (I2 O)|exact I3|exact T|]. intros _. exists qs, l1. repeat split; assumption.
Qed.
Lemma stop_inv st c x : Inv st -> (forall q v, told (st_said st) q v -> told (st_said st ++ x) q v) -> Inv (stop st c (st_said st ++ x)).
Proof. intros [I1 I2 I3 I4 I5] M. rewrite stop_def. constructor; cbn; [exact I1|intros D; discriminate D|exact I3| |intros D; discriminate D].
  intros n q e Hn He. specialize (I4 n q e Hn He). clear - I4 M. induction I4; constructor; auto. Qed.

Theorem advance_inv st r : Inv st -> Inv (advance st r).
Proof.
  intros I. destruct (advance_cases st r) as [(e & O & E)|[(O & T & E)|(t & q & rest & O & T & E)]]; rewrite E; [exact I| |].
  - destruct (i_now st I O) as (qs & l1 & Hq & Eq & F). rewrite T in Eq.
    replace (st_said st) with (st_said st ++ []) by apply app_nil_r. apply settle_inv; try assumption; [|intros; rewrite app_nil_r; assumption].
    exists qs, l1. split; [exact Hq|split; [exact Eq|rewrite app_nil_r; exact F]].
  - destruct (i_now st I O) as (qs & l1 & Hq & Eq & F). rewrite T in Eq. unfold owns in Eq. cbn [flat_map] in Eq. fold (owns rest) in Eq.
    assert (M : forall q0 v, told (st_said st) q0 v -> told (st_said st ++ [Build_Said q r]) q0 v) by (intros; apply told_more; assumption).
    assert (N : forall v, read_as q r v -> told (st_said st ++ [Build_Said q r]) q v) by (intros v R; exists r; split; [apply in_or_app; right; left; reflexivity|exact R]).
    unfold adv_next. cbn [owed_tag owed_ask] in Eq.
    destruct r as [v|c].
    + destruct ((match t with Tag_Check _ => true | _ => false end) && none v); [apply stop_inv; assumption|]. apply settle_inv; try assumption.
      rewrite owns_app. replace (owns (if sees q then [] else owed q v)) with (@nil Call) by (destruct (sees q); [reflexivity|symmetry; apply owns_owed]). cbn [app].
      destruct t as [[]|[]|[]|[]]; [exists qs, (l1 ++ [q])|exists qs, l1|exists qs, l1|exists qs, l1]; repeat split; try assumption; try (apply told_all; exact F).
      * rewrite <- app_assoc. exact Eq.
      * apply Forall2_app; [apply told_all; exact F|]. constructor; [apply N; left; reflexivity|constructor].
    + destruct (sees q) eqn:S; [|apply stop_inv; assumption]. apply settle_inv; try assumption.
      destruct t as [[]|[]|[]|[]]; [exists qs, (l1 ++ [q])|exists qs, l1|exists qs, l1|exists qs, l1]; repeat split; try assumption; try (apply told_all; exact F).
      * rewrite <- app_assoc. exact Eq.
      * apply Forall2_app; [apply told_all; exact F|]. constructor; [apply N; right; exists c; repeat split; assumption|constructor].
Qed.
Theorem start_inv : Inv start.
Proof. apply load_inv; [reflexivity|intros [|n] q H; discriminate H|intros [|n] q e H; discriminate H]. Qed.

(* 3. No owed call is forgotten: an action that answers has made every call its calls' answers owed. *)
Definition Kept (st : St) : Prop := forall q v x, In (Build_Said q (Reply_Ok v)) (st_said st) -> sees q = false -> In x (owed q v) ->
  (exists r, In (Build_Said (owed_ask x) r) (st_said st)) \/ In x (st_todo st) \/ exists c, st_over st = Some (Ending_Stopped c).
Lemma said_load d a s : st_said (load d a s) = s.
Proof. destruct (step d) as [qs|c|v] eqn:E; [rewrite (load_make _ _ _ _ E)|rewrite (load_refuse _ _ _ _ E)|rewrite (load_answer _ _ _ _ E)]; reflexivity. Qed.
Lemma said_settle st td o k s : st_said (settle st td o k s) = s.
Proof. destruct td; [rewrite settle_nil; apply said_load|reflexivity]. Qed.
Lemma todo_settle st td o k s x : In x td -> In x (st_todo (settle st td o k s)).
Proof. destruct td; [intros []|intros H; exact H]. Qed.
Theorem advance_kept st r : Kept st -> Kept (advance st r).
Proof.
  intros K. destruct (advance_cases st r) as [(e & O & E)|[(O & T & E)|(t0 & q0 & rest & O & T & E)]]; rewrite E; [exact K| |].
  - intros q v x Hs S Ho. rewrite said_settle in *. destruct (K q v x Hs S Ho) as [L|[L|(c & L)]]; [left; exact L|rewrite T in L; destruct L|rewrite O in L; discriminate L].
  - assert (G : forall td o' k', (forall x, In x rest -> In x td) -> (forall v, r = Reply_Ok v -> sees q0 = false -> forall x, In x (owed q0 v) -> In x td) ->
      Kept (settle st td o' k' (st_said st ++ [Build_Said q0 r]))).
    { intros td o' k' R N q v x Hs S Ho. rewrite said_settle in *. apply in_app_or in Hs. destruct Hs as [Hs|[Hs|[]]].
      - destruct (K q v x Hs S Ho) as [(r1 & L)|[L|(c & L)]]; [left; exists r1; apply in_or_app; left; exact L| |rewrite O in L; discriminate L].
        rewrite T in L. destruct L as [L|L]; [subst x; left; exists r; apply in_or_app; right; left; reflexivity|right; left; apply todo_settle, R, L].
      - injection Hs as -> ->. right; left. apply todo_settle. exact (N v eq_refl S x Ho). }
    assert (X : forall c s, Kept (stop st c s)) by (intros c s q v x _ _ _; right; right; exists (Build_Stop c None); rewrite stop_def; reflexivity).
    unfold adv_next. destruct r as [v|c].
    + destruct ((match t0 with Tag_Check _ => true | _ => false end) && none v); [apply X|]. apply G; [intros x Hx; apply in_or_app; right; exact Hx|].
      intros v0 E0 S x Hx. injection E0 as <-. rewrite S. apply in_or_app. left. exact Hx.
    + destruct (sees q0) eqn:S; [|apply X]. apply G; [intros x Hx; exact Hx|intros v0 E0; discriminate E0].
Qed.
Lemma done_load d a s : st_done (load d a s) = d.
Proof. destruct (step d) as [qs|c|v] eqn:E; [rewrite (load_make _ _ _ _ E)|rewrite (load_refuse _ _ _ _ E)|rewrite (load_answer _ _ _ _ E)]; reflexivity. Qed.
Definition runs (rs : list Reply) : St := fold_left advance rs start.
Definition Idle (st : St) : Prop := forall v, st_over st = Some (Ending_Answered v) -> st_todo st = [].
Lemma idle_load d a s : Idle (load d a s).
Proof. intros v. destruct (step d) as [qs|c|v0] eqn:E; [rewrite (load_make _ _ _ _ E)|rewrite (load_refuse _ _ _ _ E)|rewrite (load_answer _ _ _ _ E)]; cbn; [intros H; discriminate H|intros H; discriminate H|reflexivity]. Qed.
Lemma idle_settle st0 td o k s : Idle (settle st0 td o k s).
Proof. destruct td as [|p td]; [rewrite settle_nil; apply idle_load|intros v H; discriminate H]. Qed.
Lemma idle_stop st c s : Idle (stop st c s).
Proof. rewrite stop_def. intros v H. discriminate H. Qed.
Lemma advance_idle st r : Idle st -> Idle (advance st r).
Proof.
  intros I. destruct (advance_cases st r) as [(e & O & E)|[(O & T & E)|(t & q & rest & O & T & E)]]; rewrite E; [exact I|apply idle_settle|].
  unfold adv_next. destruct r as [v|c]; [destruct ((match t with Tag_Check _ => true | _ => false end) && none v)|destruct (sees q)]; try apply idle_stop; apply idle_settle.
Qed.
(* 4. Every call a bond owes is made once, and no other (unit `proof: every call a bond owes is made once, and no other`; the
   council's assets/design/bond-proof/follow.v, ported to the printed types). What an action that answers put to the world IS its
   steps' own calls in order, each with the calls its answer owes right behind it, and theirs behind them, and nothing else: a
   call owed is made once, for the answer that owes it and with that answer's values, and a call nothing owes is never made. It
   covers a follow-up, an on end call and a referential integrity check alike, since the runner owes them the same way. A call
   whose refusal is read as an answer (`sees`) owes nothing, whatever it answers: the printer refuses a call that has it and
   owes a call. *)
Definition owes (q : Call) (r : Reply) : list Call := match r with Reply_Ok v => if sees q then [] else map owed_ask (owed q v) | Reply_Refused _ => [] end.
(* the calls in hand and the replies they got, each with what it owes made in full right behind it *)
Inductive Made : list Call -> list Said -> Prop :=
  | made_nothing : Made [] []
  | made_one q r qs s : Made (owes q r ++ qs) s -> Made (q :: qs) (Build_Said q r :: s).
Lemma made_app a : forall s b t, Made a s -> Made b t -> Made (a ++ b) (s ++ t).
Proof.
  intros s b t H. revert b t. induction H as [|q r qs s H IH]; intros b t K; [exact K|]. cbn. constructor. rewrite app_assoc. exact (IH _ _ K).
Qed.
(* what stands at any moment: whatever is still to do, once made, completes the steps' own calls so far *)
Definition Full (st : St) : Prop := (exists c, st_over st = Some (Ending_Stopped c)) \/
  forall s, Made (map owed_ask (st_todo st)) s -> Made (concat (st_asked st)) (st_said st ++ s).
Lemma load_full d a s : Made (concat a) s -> Full (load d a s).
Proof.
  intros M. destruct (step d) as [qs|c|v] eqn:E; [rewrite (load_make _ _ _ _ E)|rewrite (load_refuse _ _ _ _ E)|rewrite (load_answer _ _ _ _ E)].
  - right. cbn. intros t K. rewrite map_map in K. cbn in K. rewrite map_id in K. rewrite concat_app. cbn. rewrite app_nil_r. exact (made_app _ _ _ _ M K).
  - left. exists c. reflexivity.
  - right. cbn. intros t K. inversion K; subst. rewrite app_nil_r. exact M.
Qed.
Lemma settle_full st td o k s : (forall t, Made (map owed_ask td) t -> Made (concat (st_asked st)) (s ++ t)) -> Full (settle st td o k s).
Proof.
  intros H. destruct td as [|p td]; [rewrite settle_nil|rewrite settle_cons].
  - apply load_full. specialize (H [] made_nothing). rewrite app_nil_r in H. exact H.
  - right. exact H.
Qed.
Lemma advance_full st r : Full st -> Full (advance st r).
Proof.
  intros H. destruct (advance_cases st r) as [(e & O & E)|[(O & T & E)|(t & q & rest & O & T & E)]]; rewrite E.
  - exact H.
  - destruct H as [(c & X)|F]; [rewrite O in X; discriminate X|]. apply settle_full. rewrite T in F. exact F.
  - destruct H as [(c & X)|F]; [rewrite O in X; discriminate X|]. rewrite T in F. cbn in F.
    assert (G : forall td : list Owed, (forall u, Made (map owed_ask td) u -> Made (owes q r ++ map owed_ask rest) u) ->
      forall u, Made (map owed_ask td) u -> Made (concat (st_asked st)) ((st_said st ++ [Build_Said q r]) ++ u)).
    { intros td N u K. rewrite <- app_assoc. cbn. apply F. constructor. exact (N u K). }
    unfold adv_next. destruct r as [v|c].
    + destruct ((match t with Tag_Check _ => true | _ => false end) && none v); [left; eexists; rewrite stop_def; reflexivity|]. apply settle_full, G. intros u K. rewrite map_app in K.
      unfold owes. destruct (sees q); exact K.
    + destruct (sees q) eqn:S; [|left; eexists; rewrite stop_def; reflexivity]. apply settle_full, G. intros u K. exact K.
Qed.
Theorem all_owed_once rs a : st_over (runs rs) = Some (Ending_Answered a) -> Made (concat (st_asked (runs rs))) (st_said (runs rs)).
Proof.
  intros O. assert (F : Full (runs rs)).
  { unfold runs. assert (B : Full start) by (unfold grace.shared_todo_runner.start; apply load_full; constructor). revert B. generalize start. clear O.
    induction rs as [|r rs IH]; intros st B; [exact B|]. cbn. apply IH, advance_full, B. }
  destruct F as [(c & X)|F]; [rewrite O in X; discriminate X|].
  assert (I : st_todo (runs rs) = []).
  { clear F. revert O. unfold runs. assert (B : Idle start) by (unfold grace.shared_todo_runner.start; apply idle_load).
    revert B. generalize start. induction rs as [|r rs IH]; intros st B O; [exact (B _ O)|]. cbn in O. exact (IH _ (advance_idle st r B) O). }
  specialize (F []). rewrite I, app_nil_r in F. apply F. constructor.
Qed.
End Runner.

(* ------------------------------------------------------------------------------------------------------------------ *)
(* The whole action: the printed runner, the snapshot it reads, the writes it lays over its own reads, the commit that
   checks every read again, and trying again. Conclusion: in the database AFTER the commit the parent stands. *)
Section Whole.
Variables (Draw : Type) (step : Draw -> list Entry -> Plan) (owed : Call -> Value -> list Owed) (none : Value -> bool) (notKnown : string) (shown : string -> Value).
Hypothesis owed_not_own : forall q v o, In o (owed q v) -> owed_tag o <> Tag_Own tt.
Local Notation sees q := (call_answersRefusal q).
Local Notation adv g := (grace.shared_todo_runner.advance (step g) owed none notKnown shown).
Local Notation st0 g := (grace.shared_todo_runner.start (step g)).
Variables (Key Rec : Type) (key_dec : forall a b : Key, {a = b} + {a <> b}) (same : option Rec -> option Rec -> bool).
Hypothesis same_none : forall b, same None b = true -> b = None.
Definition Db := Key -> option Rec. Definition Write := (Key * option Rec)%type. Definition Read := (Key * option Rec)%type.
Definition apply (db : Db) (ws : list Write) : Db := fold_left (fun d w k => if key_dec k (fst w) then snd w else d k) ws db.
Variable world : Draw -> Db -> list Write -> Call -> Reply * list Read * list Write.
Hypothesis honest : forall g snap ws q r rd w k, world g snap ws q = (r, rd, w) -> In (k, None) rd -> snap k = None.

Fixpoint play (g : Draw) (fuel : nat) (snap : Db) (st : St) (ws : list Write) (rs : list Read) : St * list Write * list Read := match fuel with
  | O => (st, ws, rs)
  | S n => match st_over st with Some _ => (st, ws, rs) | None => match st_todo st with
      | [] => play g n snap (adv g st (Reply_Refused notKnown)) ws rs
      | x :: _ => let '(r, rd, w) := world g snap ws (owed_ask x) in play g n snap (adv g st r) (ws ++ w) (rs ++ rd) end end end.
Record Attempt := { final : St ; writes : list Write ; reads : list Read ; answer : Value }.
Definition attempt (g : Draw) (fuel : nat) (snap : Db) : option Attempt := let '(st, ws, rs) := play g fuel snap (st0 g) [] [] in match st_over st with
  | Some (Ending_Answered v) => Some {| final := st ; writes := ws ; reads := rs ; answer := v |} | _ => None end.
Fixpoint tries (fuel : nat) (rounds : list (Draw * Db * Db)) : option (Attempt * Db) := match rounds with
  | [] => None
  | (g, snap, now) :: rest => match attempt g fuel snap with None => None
      | Some a => if forallb (fun r => same (now (fst r)) (snd r)) (reads a) then Some (a, apply now (writes a)) else tries fuel rest end end.

Definition Knows (g : Draw) (snap : Db) (st : St) (ws : list Write) (rs : list Read) : Prop :=
  Inv (step g) shown st /\ (forall k, In (k, None) rs -> snap k = None) /\
  (forall q r, In (Build_Said q r) (st_said st) -> exists ws0 rd w ws1, world g snap ws0 q = (r, rd, w) /\ ws = ws0 ++ w ++ ws1 /\ incl rd rs).
Lemma said_advance g st r : st_said (adv g st r) = st_said st \/ exists t q rest, st_over st = None /\ st_todo st = Build_Owed t q :: rest /\ st_said (adv g st r) = st_said st ++ [Build_Said q r].
Proof.
  destruct (advance_cases (step g) owed none notKnown shown st r) as [(e & O & E)|[(O & T & E)|(t & q & rest & O & T & E)]]; rewrite E; [left; reflexivity| |].
  - left. apply said_settle.
  - right. exists t, q, rest. repeat split; try assumption. unfold adv_next.
    destruct r as [v|c]; [destruct ((match t with Tag_Check _ => true | _ => false end) && none v)|destruct (sees q)]; rewrite ?stop_def; try reflexivity; rewrite said_settle; reflexivity.
Qed.

Lemma play_knows g snap : forall fuel st ws rs st' ws' rs', Knows g snap st ws rs -> play g fuel snap st ws rs = (st', ws', rs') -> Knows g snap st' ws' rs'.
Proof.
  induction fuel as [|n IH]; intros st ws rs st' ws' rs' K H; cbn [play] in H; [injection H as <- <- <-; exact K|].
  destruct (st_over st) eqn:O; [injection H as <- <- <-; exact K|]. destruct K as (I & HR & HS).
  destruct (st_todo st) as [|[tx qx] rest] eqn:T.
  - refine (IH _ _ _ _ _ _ _ H). split; [apply (advance_inv (step g) owed none notKnown shown owed_not_own), I|]. split; [exact HR|].
    destruct (said_advance g st (Reply_Refused notKnown)) as [E|(t & q & rest & _ & T' & _)]; [rewrite E; exact HS|rewrite T in T'; discriminate T'].
  - cbn [owed_ask] in H. destruct (world g snap ws qx) as [[r rd] w] eqn:W. refine (IH _ _ _ _ _ _ _ H).
    split; [apply (advance_inv (step g) owed none notKnown shown owed_not_own), I|]. split.
    + intros k Hin. apply in_app_or in Hin. destruct Hin as [Hin|Hin]; [exact (HR k Hin)|exact (honest _ _ _ _ _ _ _ _ W Hin)].
    + assert (OLD : forall q0 r0, In (Build_Said q0 r0) (st_said st) -> exists ws0 rd0 w0 ws1, world g snap ws0 q0 = (r0, rd0, w0) /\ ws ++ w = ws0 ++ w0 ++ ws1 /\ incl rd0 (rs ++ rd)).
      { intros q0 r0 Hin. destruct (HS q0 r0 Hin) as (ws0 & rd0 & w0 & ws1 & A & B & C). exists ws0, rd0, w0, (ws1 ++ w). split; [exact A|]. split; [rewrite B, <- !app_assoc; reflexivity|].
        apply incl_appl, C. }
      intros q0 r0 Hin. destruct (said_advance g st r) as [E|(t' & q' & rest' & _ & T' & E)]; rewrite E in Hin; [exact (OLD q0 r0 Hin)|].
      rewrite T in T'. injection T' as <- <- <-. apply in_app_or in Hin. destruct Hin as [Hin|[Hin|[]]]; [exact (OLD q0 r0 Hin)|]. injection Hin as <- <-.
      exists ws, rd, w, []. rewrite app_nil_r. split; [exact W|]. split; [reflexivity|apply incl_appr, incl_refl].
Qed.
Lemma apply_none k : forall ws db, apply db ws k = None -> ~ In (k, None) ws -> db k = None /\ forall v, ~ In (k, v) ws.
Proof.
  induction ws as [|[k0 v0] ws IH]; intros db H N; [split; [exact H|intros v []]|]. cbn in H.
  destruct (IH _ H (fun X => N (or_intror X))) as [D W]. cbn in D. destruct (key_dec k k0) as [->|Q].
  - subst v0. exfalso. apply N. left. reflexivity.
  - split; [exact D|]. intros v [X|X]; [injection X as -> ->; apply Q; reflexivity|exact (W v X)].
Qed.
Lemma apply_other k : forall ws db, (forall v, ~ In (k, v) ws) -> apply db ws k = db k.
Proof. induction ws as [|[k0 v0] ws IH]; intros db N; [reflexivity|]. cbn. change (apply (fun k1 => if key_dec k1 k0 then v0 else db k1) ws k = db k). rewrite IH by (intros v X; exact (N v (or_intror X))).
  destruct (key_dec k k0) as [->|Q]; [exfalso; apply (N v0); left; reflexivity|reflexivity]. Qed.

(* What is asked of the printed step, for one bond: a write is asked for only where some place before it holds a check on the same key,
   whose refusal is not read as an answer, and whose answer is not absent. *)
Variables (writes_child checks_parent : Call -> Value -> Prop) (absent : Value -> Value -> Prop) (parent : Value -> Key).
Definition bond_in_step : Prop := forall g d qs q ky, step g d = Plan_Make qs -> In q qs -> writes_child q ky ->
  exists p ck, (p < length d)%nat /\ step g (firstn p d) = Plan_Make [ck] /\ checks_parent ck ky /\ sees ck = false /\
    forall a kept, nth_error d p = Some (Build_Entry [a] kept) -> ~ absent ky a.
(* What is asked of the parent's atom: an answer that is not absent means the check read that key, and the record stands
   in what it saw, the snapshot with this action's writes laid over. *)
Hypothesis check_means : forall g snap ws ck ky a rd w, checks_parent ck ky -> world g snap ws ck = (Reply_Ok a, rd, w) -> ~ absent ky a ->
  (exists v, In (parent ky, v) rd) /\ apply snap ws (parent ky) <> None.

Theorem key_bond_whole : bond_in_step -> forall fuel rounds a after n qs q ky, tries fuel rounds = Some (a, after) ->
  nth_error (st_asked (final a)) n = Some qs -> In q qs -> writes_child q ky ->
  ~ In (parent ky, None) (writes a) ->
  after (parent ky) <> None.
Proof.
  intros B fuel rounds a after n qs q ky H Hn Hq Hw Keep. induction rounds as [|[[g snap] now] rest IH]; [discriminate H|]. cbn [tries] in H.
  destruct (attempt g fuel snap) as [a0|] eqn:A; [|discriminate H].
  match type of H with context [forallb ?g ?l] => destruct (forallb g l) eqn:U end; [|exact (IH H)]. injection H as -> <-. clear IH. rewrite forallb_forall in U.
  unfold attempt in A. destruct (play g fuel snap (st0 g) [] []) as [[st ws] rs] eqn:P.
  destruct (st_over st) as [[c|v]|]; try discriminate A. injection A as <-. cbn [final writes reads] in *.
  destruct (play_knows g snap fuel (st0 g) [] [] st ws rs) as (I & HR & HS); [|exact P|].
  { split; [apply start_inv; exact owed_not_own|]. split; [intros k []|]. unfold grace.shared_todo_runner.start. rewrite said_load. intros q0 r0 []. }
  destruct I as [I1 I2 I3 I4 I5]. destruct (I1 n qs Hn) as [Ln Sn]. destruct (B g _ qs q ky Sn Hq Hw) as (p & ck & Lp & Sp & Ck & See & Not).
  rewrite length_firstn in Lp. rewrite firstn_firstn, Nat.min_l in Sp by lia.
  assert (Hp : exists qp, nth_error (st_asked st) p = Some qp) by (destruct (nth_error (st_asked st) p) eqn:E; [eexists; reflexivity|apply nth_error_None in E; lia]).
  destruct Hp as (qp & Hp). destruct (I1 p qp Hp) as [_ Sp']. rewrite Sp in Sp'. injection Sp' as <-.
  destruct (nth_error (st_done st) p) as [[o kept]|] eqn:Dp; [|apply nth_error_None in Dp; lia].
  specialize (I4 p [ck] (Build_Entry o kept) Hp Dp). cbn in I4. inversion I4 as [|? a1 ? ? (r & Hs & R) F Q1 Q2]. subst. inversion F. subst.
  assert (r = Reply_Ok a1) as -> by (destruct R as [R|(c & _ & X & _)]; [exact R|congruence]).
  assert (NA : ~ absent ky a1).
  { apply (Not a1 kept). refine (eq_trans _ Dp). clear - Lp. revert n Lp. revert p. generalize (st_done st). induction l as [|x l IHl]; intros [|p] [|n] L; cbn in *; try lia; try reflexivity. apply IHl. lia. }
  destruct (HS ck (Reply_Ok a1) Hs) as (ws0 & rd & w & ws1 & W & Ew & Inc). destruct (check_means _ _ _ _ _ _ _ _ Ck W NA) as ((v1 & Rd) & Std).
  intros Gone. destruct (apply_none _ _ _ Gone Keep) as [Now NW]. apply Std.
  rewrite apply_other by (intros v0 X; apply (NW v0); rewrite Ew; apply in_or_app; left; exact X).
  specialize (U _ (Inc _ Rd)). cbn in U. rewrite Now in U. apply same_none in U. subst v1. exact (HR _ (Inc _ Rd)).
Qed.
End Whole.

(* ------------------------------------------------------------------------------------------------------------------ *)
(* What each theorem says of ANY function of advance's shape, and the printed `advance` is one of them; then each planted bug
   (grace.shared_todo_runner_twins, the print with one change) is not. *)
Definition Adv := (list Entry -> Plan) -> (Call -> Value -> list Owed) -> (Value -> bool) -> string -> (string -> Value) -> St -> Reply -> St.
Definition RefusalEnds (adv : Adv) : Prop := forall step owed none notKnown shown st t q rest c, st_over st = None ->
  st_todo st = Build_Owed t q :: rest -> call_answersRefusal q = false -> st_over (adv step owed none notKnown shown st (Reply_Refused c)) = Some (Ending_Stopped (Build_Stop c None)).
Definition SeenRead (adv : Adv) : Prop := forall step owed none notKnown shown st q c, st_over st = None -> st_todo st = [Build_Owed (Tag_Own tt) q] ->
  call_answersRefusal q = true -> st_done (adv step owed none notKnown shown st (Reply_Refused c)) = st_done st ++ [Build_Entry (st_own st ++ [shown c]) (st_kept st)].
Definition CheckStops (adv : Adv) : Prop := forall step owed none notKnown shown st q rest v, st_over st = None -> st_todo st = Build_Owed (Tag_Check tt) q :: rest ->
  none v = true -> st_over (adv step owed none notKnown shown st (Reply_Ok v)) = Some (Ending_Stopped (Build_Stop notKnown None)).
Definition FollowUpKept (adv : Adv) : Prop := forall step owed none notKnown shown st q o2 rest v, st_over st = None ->
  st_todo st = Build_Owed (Tag_FollowUp tt) q :: o2 :: rest -> call_answersRefusal q = true ->
  st_kept (adv step owed none notKnown shown st (Reply_Ok v)) = st_kept st ++ [v] /\ st_own (adv step owed none notKnown shown st (Reply_Ok v)) = st_own st.
Definition EmptyGoesOn (adv : Adv) : Prop := forall step owed none notKnown shown st r, st_over st = None -> st_todo st = [] ->
  st_done (adv step owed none notKnown shown st r) = st_done st ++ [Build_Entry (st_own st) (st_kept st)].
Definition AllOwedOnce (adv : Adv) : Prop := forall step owed none notKnown shown rs a,
  st_over (fold_left (adv step owed none notKnown shown) rs (grace.shared_todo_runner.start step)) = Some (Ending_Answered a) ->
  Made owed (concat (st_asked (fold_left (adv step owed none notKnown shown) rs (grace.shared_todo_runner.start step)))) (st_said (fold_left (adv step owed none notKnown shown) rs (grace.shared_todo_runner.start step))).

Lemma refusal_ends_print : RefusalEnds grace.shared_todo_runner.advance.
Proof. intros step owed none notKnown shown st t q rest c. exact (refusal_ends step owed none notKnown shown st t q rest c). Qed.
Lemma seen_read_print : SeenRead grace.shared_todo_runner.advance.
Proof.
  intros step owed none notKnown shown st q c O T S.
  destruct (advance_cases step owed none notKnown shown st (Reply_Refused c)) as [(e & O0 & _)|[(_ & T0 & _)|(t & q0 & rest & _ & T0 & E)]].
  - rewrite O in O0. discriminate O0.
  - rewrite T in T0. discriminate T0.
  - rewrite E. rewrite T in T0. injection T0 as <- <- <-. unfold adv_next. cbv beta iota zeta. rewrite S. rewrite settle_nil, done_load. reflexivity.
Qed.
Lemma check_stops_print : CheckStops grace.shared_todo_runner.advance.
Proof.
  intros step owed none notKnown shown st q rest v O T N.
  destruct (advance_cases step owed none notKnown shown st (Reply_Ok v)) as [(e & O0 & _)|[(_ & T0 & _)|(t & q0 & rest0 & _ & T0 & E)]].
  - rewrite O in O0. discriminate O0.
  - rewrite T in T0. discriminate T0.
  - rewrite E. rewrite T in T0. injection T0 as <- <- <-. unfold adv_next. cbv beta iota zeta. rewrite N. cbv beta iota zeta. rewrite stop_def. reflexivity.
Qed.
Lemma follow_up_kept_print : FollowUpKept grace.shared_todo_runner.advance.
Proof.
  intros step owed none notKnown shown st q o2 rest v O T S.
  destruct (advance_cases step owed none notKnown shown st (Reply_Ok v)) as [(e & O0 & _)|[(_ & T0 & _)|(t & q0 & rest0 & _ & T0 & E)]].
  - rewrite O in O0. discriminate O0.
  - rewrite T in T0. discriminate T0.
  - rewrite E. rewrite T in T0. injection T0 as <- <- <-. unfold adv_next. cbv beta iota zeta. rewrite S. cbv beta iota zeta. cbn [app]. rewrite settle_cons. split; reflexivity.
Qed.
Lemma empty_goes_on_print : EmptyGoesOn grace.shared_todo_runner.advance.
Proof.
  intros step owed none notKnown shown st r O T.
  destruct (advance_cases step owed none notKnown shown st r) as [(e & O0 & _)|[(_ & _ & E)|(t & q0 & rest0 & _ & T0 & _)]].
  - rewrite O in O0. discriminate O0.
  - rewrite E. rewrite settle_nil, done_load. reflexivity.
  - rewrite T in T0. discriminate T0.
Qed.
Lemma all_owed_once_print : AllOwedOnce grace.shared_todo_runner.advance.
Proof. intros step owed none notKnown shown rs a O. exact (all_owed_once step owed none notKnown shown rs a O). Qed.

Local Open Scope string_scope.
(* the world the computed cases run in: one call, a step that makes it and answers, nothing owed *)
Definition qA := Build_Call "A" "go" [] false "". Definition qS := Build_Call "A" "go" [] true "". Definition qF := Build_Call "F" "follow" [] false "".
Definition step_one (d : list Entry) : Plan := match d with [] => Plan_Make [qA] | _ => Plan_Answer "done" end.
Definition owes_none (q : Call) (v : Value) : list Owed := [].
Definition owes_follow (q : Call) (v : Value) : list Owed := [Build_Owed (Tag_FollowUp tt) qF].
Definition any_none (v : Value) : bool := true.
Definition shows (c : string) : Value := c.
Definition one (t : Tag) (q : Call) (rest : list Owed) : St := Build_St [] [[qA]] (Build_Owed t q :: rest) [] [] [] None.

Require grace.shared_todo_runner_twins.
Module Twins.
  Import grace.shared_todo_runner_twins.
  Lemma goes_on_after_refusal_false : ~ RefusalEnds advance_goes_on_after_refusal.
  Proof. intros H. specialize (H step_one owes_none any_none "nk" shows (one (Tag_Own tt) qA []) (Tag_Own tt) qA [] "x" eq_refl eq_refl eq_refl). cbn in H. discriminate H. Qed.
  Lemma refusal_wrong_code_false : ~ RefusalEnds advance_refusal_wrong_code.
  Proof. intros H. specialize (H step_one owes_none any_none "nk" shows (one (Tag_Own tt) qA []) (Tag_Own tt) qA [] "x" eq_refl eq_refl eq_refl). cbn in H. discriminate H. Qed.
  Lemma seen_refusal_ends_false : ~ SeenRead advance_seen_refusal_ends.
  Proof. intros H. specialize (H step_one owes_none any_none "nk" shows (one (Tag_Own tt) qS []) qS "x" eq_refl eq_refl eq_refl). cbn in H. discriminate H. Qed.
  Lemma check_goes_on_false : ~ CheckStops advance_check_goes_on.
  Proof. intros H. specialize (H step_one owes_none any_none "nk" shows (one (Tag_Check tt) qA []) qA [] "v" eq_refl eq_refl eq_refl). cbn in H. discriminate H. Qed.
  Lemma follow_up_among_own_false : ~ FollowUpKept advance_follow_up_among_own.
  Proof. intros H. specialize (H step_one owes_none any_none "nk" shows (one (Tag_FollowUp tt) qS [Build_Owed (Tag_Own tt) qA]) qS (Build_Owed (Tag_Own tt) qA) [] "v" eq_refl eq_refl eq_refl).
    cbn in H. destruct H as [_ H]. discriminate H. Qed.
  Lemma empty_stuck_false : ~ EmptyGoesOn advance_empty_stuck.
  Proof. intros H. specialize (H step_one owes_none any_none "nk" shows (Build_St [] [[qA]] [] [] [] [] None) (Reply_Ok "v") eq_refl eq_refl). cbn in H. discriminate H. Qed.
  Lemma follow_up_dropped_false : ~ AllOwedOnce advance_follow_up_dropped.
  Proof.
    intros H. specialize (H step_one owes_follow any_none "nk" shows [Reply_Ok "v"] "done" eq_refl). cbn in H.
    inversion H as [|? ? ? ? H1]; subst. cbn in H1. inversion H1.
  Qed.
End Twins.
Print Assumptions Twins.goes_on_after_refusal_false.
Print Assumptions Twins.refusal_wrong_code_false.
Print Assumptions Twins.follow_up_dropped_false.
Print Assumptions refusal_ends_print. Print Assumptions seen_read_print. Print Assumptions check_stops_print. Print Assumptions follow_up_kept_print.
Print Assumptions empty_goes_on_print. Print Assumptions all_owed_once_print. Print Assumptions advance_inv. Print Assumptions over_is_over.
Print Assumptions refusal_ends. Print Assumptions all_owed_once. Print Assumptions key_bond_whole.

(* ------------------------------------------------------------------------------------------------------------------ *)
(* `bond_in_step` of every action's step printed over entries (shared_todo_bond_statements.v, printed by lower_app.py --step-rocq,
   one for each check and each call that takes its value), and the one tactic that proves each (shared_todo_bonds.v). The
   statement names no place: the proof does, as the number of calls the step makes before the check, which the printer reads from
   the moves it printed the step from; Rocq checks it. The tactic takes the step apart as the key proofs do (a test, a branch),
   leaves the branches that make the write, and for each shows the step asked over the entries before the check makes the
   check, the check's arguments being the write's, and the test of its answer the one the statement calls absent. *)
Require Import Stdlib.ZArith.ZArith.
Require Import equality refusal_form key_form.

Lemma atNat_nth {A} (l : list A) : forall n, hydra.core.lib.lists.atNat n l = List.nth_error l n.
Proof. induction l as [|x l IH]; intros [|n]; cbn; try reflexivity. apply IH. Qed.
Lemma at_nth {A} (l : list A) (n : nat) : hydra.core.lib.lists.at_ (Z.of_nat n) l = List.nth_error l n.
Proof. unfold hydra.core.lib.lists.at_. destruct (Z.ltb (Z.of_nat n) 0) eqn:E; [exfalso; apply Z.ltb_lt in E; lia|]. rewrite Nat2Z.id. apply atNat_nth. Qed.

(* the answer the step is told at place p stands in the test the statement calls absent; the test said it does not *)
Ltac bond_not_absent p Hn Hs :=
  let pz := eval compute in (Z.of_nat p) in
  match goal with |- False =>
    match goal with Hn' : List.nth_error ?d p = Some ?e |- _ =>
      assert (Hat : hydra.core.lib.lists.at_ pz d = Some e) by (change pz with (Z.of_nat p); rewrite at_nth; exact Hn');
      cbn in Hs; try (unfold hydra.core.lib.logic.not in Hs; apply Bool.negb_true_iff in Hs);
      match goal with E : _ = _ |- _ => solve [ rewrite Hat in E; cbn in E; first [ (rewrite ?Hs in E; rewrite ?equal_string in E; rewrite ?String.eqb_refl in E; cbn in E; discriminate E) | congruence ] ] end
    end
  end.

Ltac bond_proof p :=
  lazymatch goal with |- ?g => let h := head_of g in unfold h end;
  intros [[input session] injected] d qs q ky H Hq (Hqa & Hqb & Hqk);
  cbv beta iota in H;
  lazymatch type of H with ?g = _ => let h := head_of g in unfold h in H end;
  cbv beta in H;
  unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not, hydra.core.lib.equality.equal in H;
  cbv beta zeta iota in H;
  repeat (match type of H with context [if ?b then _ else _] => key_split b end; cbn [andb orb negb] in H; try discriminate H);
  try (injection H as <-; destruct Hq as [<-|[]]; cbn in Hqa, Hqb; first [discriminate Hqa | discriminate Hqb]);
  try (injection H as <-; unfold hydra.core.lib.lists.map in Hq; apply in_map_iff in Hq; destruct Hq as [? [<- _]]; cbn in Hqa, Hqb; first [discriminate Hqa | discriminate Hqb]);
  try solve [injection H as <-; repeat (destruct Hq as [<-|Hq]; [cbn in Hqa, Hqb; first [discriminate Hqa | discriminate Hqb]|]); destruct Hq];
  (injection H as <-; first [destruct Hq as [<-|[]] | unfold hydra.core.lib.lists.map in Hq; apply in_map_iff in Hq; destruct Hq as [? [<- _]]]; cbn in Hqk; injection Hqk as <-;
    let L := fresh "L" in
    assert (L : (Z.of_nat p < hydra.core.lib.lists.length d)%Z) by (hydra_facts; lia);
    exists p; eexists; split; [unfold hydra.core.lib.lists.length in L; lia|];
    split; [|split; [|split]];
    [ cbv beta iota;
      lazymatch goal with |- ?g = _ => let h := head_of g in unfold h end;
      cbv beta;
      unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not, hydra.core.lib.equality.equal;
      cbv beta zeta iota;
      rewrite !(len_firstn p d L); gt_eval; cbv iota;
      rewrite ?(at_firstn p) by (cbn; lia);
      repeat match goal with E : ?b = _ |- context [if ?b then _ else _] => rewrite E; cbn [andb orb negb]; cbv iota end;
      repeat match goal with E : ?b = _ |- context [?b] => rewrite E; cbn [andb orb negb]; cbv iota end;
      reflexivity
    | cbn; repeat split; reflexivity
    | reflexivity
    | let a := fresh "a" in let kept := fresh "kept" in let Hn := fresh "Hn" in let Hs := fresh "Hs" in
      intros a kept Hn Hs; bond_not_absent p Hn Hs ]).
