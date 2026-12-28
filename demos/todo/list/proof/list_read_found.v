(* The bond's half, for List: any build that passes [Read List]'s statements (list_one_outcome.v's passes_read_list)
   answers found where a list of the id is read, and nowhere else. This is `check_means` of assets/design/bond-proof/whole.v
   for List: the parent's read tells the truth about the records it read. By hand; the one outcome of every action is
   printed (list_one_outcome.v), and this says what the one outcome of Read List is for the bond. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.list grace.list_seam grace.list_service.
Require Import list_statements list_effect_statements list_answer_statements list_frame_statements list_invariant_statements list_one_outcome.
Import ListNotations.

Lemma has_or_not (k : string) (rs : list grace.list.List) :
  (exists o, In o rs /\ list_listId o = k) \/ Forall (fun r => list_listId r <> k) rs.
Proof. induction rs as [|r rs IH]; [right; constructor|]. destruct (string_dec (list_listId r) k) as [E|N].
  - left. exists r. split; [left; reflexivity|exact E].
  - destruct IH as [(o & I & E)|F]; [left; exists o; split; [right; exact I|exact E]|right; constructor; assumption]. Qed.
Lemma split_first (k : string) (rs : list grace.list.List) : (exists o, In o rs /\ list_listId o = k) ->
  exists before l after, rs = before ++ l :: after /\ Forall (fun r => list_listId r <> k) before /\ list_listId l = k.
Proof. induction rs as [|r rs IH]; [intros (o & [] & _)|]. intros (o & I & E). destruct (string_dec (list_listId r) k) as [Er|N].
  - exists [], r, rs. split; [reflexivity|]. split; [constructor|exact Er].
  - destruct I as [<-|I]; [exfalso; exact (N E)|]. destruct (IH (ex_intro _ o (conj I E))) as (b & l & a & -> & F & El).
    exists (r :: b), l, a. split; [reflexivity|]. split; [constructor; assumption|exact El]. Qed.

Theorem read_list_found_exactly_where_it_stands (rd : forall (_ : Runtime) , forall (_ : Read) , forall (_ : string) , (sum) (unit) (ReadListOutcome)) :
  passes_read_list rd ->
  forall rt reads i, exists out, rd rt reads i = inr out /\
    ((exists f, readListOutcome_answer out = ReadListAnswer_Found f) <-> exists o, In o (read_lists reads) /\ list_listId o = i).
Proof.
  intros (F & N & _) rt reads i. destruct (has_or_not i (read_lists reads)) as [Ex|None].
  - destruct (split_first _ _ Ex) as (before & l & after & Hs & Hb & Hl). destruct (F rt reads i before after l Hs Hb Hl) as (o & E & A).
    exists o. split; [exact E|]. split; [intros _; exact Ex|intros _]. rewrite A. eexists. reflexivity.
  - destruct (N rt reads i None) as (o & E & A). exists o. split; [exact E|]. split.
    + intros (f & H). rewrite A in H. discriminate H.
    + intros (x & Ix & Ex). rewrite Forall_forall in None. exfalso. exact (None x Ix Ex).
Qed.
Print Assumptions read_list_found_exactly_where_it_stands.
