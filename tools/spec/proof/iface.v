(* iface.v: what the check's literals say of one call (unit `spec-first: what each rule form means, the two theorems, and List checked, in
   Rocq`, step 5, the link from the check to the two theorems). The check puts a rule's condition in one form, a conjunction of literals
   (grace.spec_check: condLits, runInfo, exclusive), and decides "cannot both hold" by a literal of one that the other denies. Here is what that
   is to say of a call; lits.v proves it, answers_link.v and writes_link.v use it. Written by hand, once. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp grace.spec_check meaning_i.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* The check's points of one action are none. Step 3 of `spec-first: [Revoke] of Credential has its meaning, and both theorems are said of it`:
   what is said of one call leans on this, and on no point of another action, nor on a point of the spec as a whole. *)
Definition ActClear (sp : Spec) (a : ActDecl) : Prop :=
  checkAction (declsOf sp) (spec_rules sp) a (infosOf (declsOf sp) (spec_rules sp)) = [].

Lemma flat_map_nil_each : forall {A B} (f : A -> list B) l, flat_map f l = [] -> forall a, In a l -> f a = [].
Proof.
  intros A B f l H a Ha. destruct (f a) as [|x xs] eqn:E; [reflexivity|]. exfalso.
  assert (H0 : In x (flat_map f l)) by (apply in_flat_map; exists a; split; [exact Ha|rewrite E; left; reflexivity]).
  rewrite H in H0. exact H0.
Qed.

(* the whole check finds nothing: so it finds nothing of each action *)
Lemma check_clear : forall sp a, check sp = [] -> In a (decls_acts (declsOf sp)) -> ActClear sp a.
Proof.
  intros sp a H Ha. unfold check in H. cbv zeta in H. unfold hydra.core.lib.lists.concat2, hydra.core.lib.lists.bind in H.
  apply app_eq_nil in H. destruct H as [H _]. exact (flat_map_nil_each _ _ H a Ha).
Qed.

(* the record the call names exists *)
Definition names_one (cx : Ctx) (r : string) : bool := match addressed cx r with Some _ => true | None => false end.

(* The rule `u` is in force on the call: its condition holds, and for a rule that replaces a field of a record or takes a record out, the record the
   call names stands (the literal `E <record> <the key's input>` the check adds). *)
Definition rule_holds (cx : Ctx) (u : Run) : bool :=
  match u with
  | Run_RDo x =>
      let k := rDoArgs_cnd x in
      match rDoArgs_eff x with
      | Eff_ERefuse _ => cndHeld cx k
      | Eff_EAnswer _ => cndHolds cx k
      | Eff_ESet y => match eSetArgs_verb y with
                      | Verb_VReplace _ => cndHolds cx k && names_one cx (eSetArgs_r y)
                      | Verb_VGive _ => cndHolds cx k
                      end
      | Eff_ETakeOut r => cndHolds cx k && names_one cx r
      | Eff_ENoWrite _ => cndHolds cx k
      end
  end.

(* the action a rule is of *)
Definition run_act (u : Run) : string := match u with Run_RDo x => rDoArgs_a x end.

(* the check's word of the rule at place n, read in the declarations the call is read in *)
Definition info_of (cx : Ctx) (n : Z) (u : Run) : RInfo := runInfo (ctx_decls cx) n u.

(* THE LITERALS' MEANING: of two rules of one call that the check finds both in canonical form and with a literal of one denied by the other,
   one is not in force. lits.v proves it for every spec (the check's atoms are lists of words). *)
Definition Hexcl (cx : Ctx) : Prop :=
  forall n1 u1 n2 u2, In (Rule_PRun u1) (ctx_rules cx) -> In (Rule_PRun u2) (ctx_rules cx) ->
    on_action cx (run_act u1) = true -> on_action cx (run_act u2) = true -> rInfo_canon (info_of cx n1 u1) = true -> rInfo_canon (info_of cx n2 u2) = true ->
    exclusive (rInfo_lits (info_of cx n1 u1)) (rInfo_lits (info_of cx n2 u2)) = true ->
    rule_holds cx u1 = false \/ rule_holds cx u2 = false.
