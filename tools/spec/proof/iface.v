(* iface.v: what the check's literals say of one call (unit `spec-first: what each rule form means, the two theorems, and List checked, in
   Rocq`, step 5, the link from the check to the two theorems). The check puts a rule's condition in one form, a conjunction of literals
   (grace.spec_check: condLits, runInfo, exclusive), and decides "cannot both hold" by a literal of one that the other denies. Here is what that
   is to say of a call; lits.v proves it, answers_link.v and writes_link.v use it. Written by hand, once. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp grace.spec_check meaning_i.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* the record the call names exists *)
Definition names_one (cx : Ctx) (r : string) : bool := match addressed cx r with Some _ => true | None => false end.

(* The rule `u` is in force on the call: its condition holds, and for a rule that replaces a field of a record or takes a record out, the record the
   call names stands (the literal `E <record> <the key's input>` the check adds). *)
Definition rule_holds (cx : Ctx) (u : Run) : bool :=
  match u with
  | Run_RRefuse x => condHeld cx (rRefuseArgs_cond x)
  | Run_RAnswer _ => true
  | Run_RAnswerIf x => condHolds cx (rAnswerIfArgs_cond x)
  | Run_RGive _ => true
  | Run_RReplace x => names_one cx (rReplaceArgs_r x)
  | Run_RReplaceIf x => condHolds cx (rReplaceIfArgs_cond x) && names_one cx (rReplaceIfArgs_r x)
  | Run_RTakeOut x => names_one cx (rTakeOutArgs_rec x)
  | Run_RNoWrite _ => true
  | Run_RNoWriteIf x => condHolds cx (rNoWriteIfArgs_cond x)
  end.

(* the action a rule is of *)
Definition run_act (u : Run) : string :=
  match u with
  | Run_RRefuse x => rRefuseArgs_a x | Run_RAnswer x => rAnswerArgs_a x | Run_RAnswerIf x => rAnswerIfArgs_a x | Run_RGive x => rGiveArgs_a x
  | Run_RReplace x => rReplaceArgs_a x | Run_RReplaceIf x => rReplaceIfArgs_a x | Run_RTakeOut x => rTakeOutArgs_a x
  | Run_RNoWrite a => a | Run_RNoWriteIf x => rNoWriteIfArgs_a x
  end.

(* the check's word of the rule at place n, read in the declarations the call is read in *)
Definition info_of (cx : Ctx) (n : Z) (u : Run) : RInfo := runInfo (ctx_decls cx) n u.

(* THE LITERALS' MEANING: of two rules of one call that the check finds both in canonical form and with a literal of one denied by the other,
   one is not in force. lits.v proves it for every spec whose names are the tree's own (`lowered_lits`). *)
Definition Hexcl (cx : Ctx) : Prop :=
  forall n1 u1 n2 u2, In (Rule_PRun u1) (ctx_rules cx) -> In (Rule_PRun u2) (ctx_rules cx) ->
    on_action cx (run_act u1) = true -> on_action cx (run_act u2) = true -> rInfo_canon (info_of cx n1 u1) = true -> rInfo_canon (info_of cx n2 u2) = true ->
    exclusive (rInfo_lits (info_of cx n1 u1)) (rInfo_lits (info_of cx n2 u2)) = true ->
    rule_holds cx u1 = false \/ rule_holds cx u2 = false.
