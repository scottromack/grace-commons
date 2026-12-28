(* List: any two builds that pass every statement of the folder give the same answer and the same writes on every
   call (unit `proof: List's statements hold any build to one outcome`, step 4). The statements are the printed ones
   (list_statements.v, list_effect_statements.v, list_answer_statements.v, list_frame_statements.v and
   list_invariant_statements.v, each a function of the build), with two sets of hypotheses typed here and named: the frame
   rule (every write is one a rule of the page names: `shapes: an action changes only what its rules name`, not
   landed) and Invariant 2.1 (a list's author does not change), which the printer states in no form.
   "The same writes" is the same set of writes: no statement says the order, or that a write is not repeated. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool Stdlib.micromega.Lia.
Require Import grace.list grace.list_seam.
Require Import list_statements list_effect_statements list_answer_statements list_frame_statements list_invariant_statements.
Import ListNotations.


Definition MakeT := Runtime -> Read -> string -> string -> sum MakeListRejection MakeListOutcome.
Definition RenameT := Runtime -> Read -> string -> string -> sum RenameListRejection RenameListOutcome.
Definition DeleteT := Runtime -> Read -> string -> sum DeleteListRejection DeleteListOutcome.
Definition ReadT := Runtime -> Read -> string -> sum unit ReadListOutcome.
Record Build := { b_make : MakeT ; b_rename : RenameT ; b_delete : DeleteT ; b_read : ReadT }.

(* ---- the hypotheses typed here, each named ---- *)

(* The frame rule, for each action: every write an answered call makes is one a rule of the page names. [Make List]:
   a list record (List 1, Execution Contract Input 4). [Rename List]: a list record (List 4, Input 4). [Delete List]: the
   take out of the list id the call carries (List 6). No rule of the page names the journal's append, so none is allowed
   to any action. *)
Definition frame_make (mk : MakeT) : Prop := forall rt reads n a out, mk rt reads n a = inr out ->
  forall w, In w (makeListOutcome_writes out) -> exists r, w = Write_Record r.
Definition frame_rename (rn : RenameT) : Prop := forall rt reads i n out, rn rt reads i n = inr out ->
  forall w, In w (renameListOutcome_writes out) -> exists r, w = Write_Record r.
Definition frame_delete (dl : DeleteT) : Prop := forall rt reads i out, dl rt reads i = inr out ->
  forall w, In w (deleteListOutcome_writes out) -> w = Write_TakeOut i.
(* Invariant 2.1: A list's author MUST NOT change. Of [Rename List]: every list it writes carries the author of the list the call addresses. *)
Definition invariant_2_1_rename (rn : RenameT) : Prop := forall (rt : Runtime) (reads : Read) (i n : string) (before : list grace.list.List) (l : grace.list.List) (after : list grace.list.List) (out : RenameListOutcome),
  read_lists reads = before ++ l :: after -> Forall (fun r => list_listId r <> i) before -> list_listId l = i ->
  rn rt reads i n = inr out -> forall r, In (Write_Record r) (renameListOutcome_writes out) -> list_author r = list_author l.

(* ---- what it is for a build to pass ---- *)
Definition passes_make (mk : MakeT) : Prop :=
  execution_contract_input_3_make_list mk /\ operation_2_make_list mk /\ operation_3 mk /\
  list_1 mk /\ operation_4 mk /\ execution_contract_input_4_make_list mk /\ identity_3 mk /\
  invariant_1_1_kept_by_make_list mk /\ frame_make mk.
Definition passes_rename (rn : RenameT) : Prop :=
  execution_contract_input_3_rename_list rn /\ operation_1_rename_list rn /\ operation_2_rename_list rn /\ operation_5 rn /\
  list_4 rn /\ operation_6 rn /\ execution_contract_input_4_rename_list rn /\ operation_7 rn /\
  invariant_1_1_kept_by_rename_list rn /\ frame_rename rn /\ invariant_2_1_rename rn.
Definition passes_delete (dl : DeleteT) : Prop :=
  execution_contract_input_3_delete_list dl /\ operation_1_delete_list dl /\
  list_6 dl /\ operation_8 dl /\ operation_9 dl /\ invariant_1_1_kept_by_delete_list dl /\ frame_delete dl.
Definition passes_read (rd : ReadT) : Prop := operation_10 rd /\ operation_11 rd /\ operation_12 rd.
Definition passes (b : Build) : Prop :=
  passes_make (b_make b) /\ passes_rename (b_rename b) /\ passes_delete (b_delete b) /\ passes_read (b_read b).

(* ---- the same outcome ---- *)
Definition same_writes (a b : list Write) : Prop := forall w, In w a <-> In w b.
Definition same_make (x y : sum MakeListRejection MakeListOutcome) : Prop := match x, y with
  | inl e, inl f => e = f
  | inr o, inr p => makeListOutcome_answer o = makeListOutcome_answer p /\ same_writes (makeListOutcome_writes o) (makeListOutcome_writes p)
  | _, _ => False end.
Definition same_rename (x y : sum RenameListRejection RenameListOutcome) : Prop := match x, y with
  | inl e, inl f => e = f
  | inr o, inr p => renameListOutcome_answer o = renameListOutcome_answer p /\ same_writes (renameListOutcome_writes o) (renameListOutcome_writes p)
  | _, _ => False end.
Definition same_delete (x y : sum DeleteListRejection DeleteListOutcome) : Prop := match x, y with
  | inl e, inl f => e = f
  | inr o, inr p => deleteListOutcome_answer o = deleteListOutcome_answer p /\ same_writes (deleteListOutcome_writes o) (deleteListOutcome_writes p)
  | _, _ => False end.
Definition same_read (x y : sum unit ReadListOutcome) : Prop := match x, y with
  | inl e, inl f => e = f
  | inr o, inr p => readListOutcome_answer o = readListOutcome_answer p /\ same_writes (readListOutcome_writes o) (readListOutcome_writes p)
  | _, _ => False end.

(* ---- small facts ---- *)
Lemma bool_cases (b : bool) : b = true \/ b = false. Proof. destruct b; [left|right]; reflexivity. Qed.
Lemma bad_or_good (b : bool) (x y : Z) : (b = true \/ (x > y)%Z) \/ (b = false /\ (x <= y)%Z).
Proof. destruct b; [left; left; reflexivity|]. destruct (Z_gt_le_dec x y); [left; right; assumption|right; split; [reflexivity|assumption]]. Qed.
Lemma over_or_not (x y : Z) : (x > y)%Z \/ (x <= y)%Z. Proof. destruct (Z_gt_le_dec x y); [left|right]; assumption. Qed.
Lemma rec_ext (r s : grace.list.List) : list_name r = list_name s -> list_author r = list_author s -> list_listId r = list_listId s -> r = s.
Proof. destruct r, s; cbn; intros -> -> ->; reflexivity. Qed.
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
(* a set of writes that is exactly one write *)
Definition just (x : Write) (ws : list Write) : Prop := In x ws /\ forall w, In w ws -> w = x.
Lemma just_same x a b : just x a -> just x b -> same_writes a b.
Proof. intros (Ia & Aa) (Ib & Ab) w. split; intros H; [rewrite (Aa w H); exact Ib|rewrite (Ab w H); exact Ia]. Qed.
Lemma none_same : same_writes [] []. Proof. intros w. split; intros H; exact H. Qed.
Lemma sum_inr {A B} (f : A + B) (o p : B) : f = inr o -> f = inr p -> o = p.
Proof. intros H1 H2. rewrite H1 in H2. injection H2 as <-. reflexivity. Qed.

(* ---- [Make List] ---- *)
Theorem make_one_outcome (mk1 mk2 : MakeT) : passes_make mk1 -> passes_make mk2 ->
  forall rt reads n a, same_make (mk1 rt reads n a) (mk2 rt reads n a).
Proof.
  intros (I31 & O21 & O31 & L11 & A41 & I41 & _ & _ & F1) (I32 & O22 & O32 & L12 & A42 & I42 & _ & _ & F2) rt reads n a.
  destruct (bool_cases (runtime_isMalformed rt n)) as [Mn|Mn].
  { rewrite (I31 rt reads n a (or_introl Mn)), (I32 rt reads n a (or_introl Mn)). reflexivity. }
  destruct (bool_cases (runtime_isMalformed rt a)) as [Ma|Ma].
  { rewrite (I31 rt reads n a (or_intror Ma)), (I32 rt reads n a (or_intror Ma)). reflexivity. }
  destruct (bad_or_good (runtime_isBlank rt n) (Z.of_nat (String.length n)) (runtime_stringCap rt)) as [Bn|(Bn & Ln)].
  { rewrite (O21 rt reads n a Mn Ma Bn), (O22 rt reads n a Mn Ma Bn). reflexivity. }
  destruct (bad_or_good (runtime_isBlank rt a) (Z.of_nat (String.length a)) (runtime_stringCap rt)) as [Ba|(Ba & La)].
  { rewrite (O31 rt reads n a Mn Ma Bn Ln Ba), (O32 rt reads n a Mn Ma Bn Ln Ba). reflexivity. }
  (* admitted: each build answers, and its writes are the one list the rules name *)
  destruct (L11 rt reads n a Mn Ma Bn Ln Ba La) as (o1 & E1 & (w1 & W1) & K1).
  destruct (L12 rt reads n a Mn Ma Bn Ln Ba La) as (o2 & E2 & (w2 & W2) & K2).
  destruct (A41 rt reads n a Mn Ma Bn Ln Ba La) as (o1a & E1a & _ & Ans1). pose proof (sum_inr _ _ _ E1 E1a) as X1; subst o1a.
  destruct (A42 rt reads n a Mn Ma Bn Ln Ba La) as (o2a & E2a & _ & Ans2). pose proof (sum_inr _ _ _ E2 E2a) as X2; subst o2a.
  destruct (I41 rt reads n a Mn Ma Bn Ln Ba La) as (o1b & E1b & Nm1 & Au1). pose proof (sum_inr _ _ _ E1 E1b) as Y1; subst o1b.
  destruct (I42 rt reads n a Mn Ma Bn Ln Ba La) as (o2b & E2b & Nm2 & Au2). pose proof (sum_inr _ _ _ E2 E2b) as Y2; subst o2b.
  set (R := Build_List n a (read_allocatedListId reads)).
  assert (Just1 : just (Write_Record R) (makeListOutcome_writes o1)).
  { split.
    - assert (HR : R = w1) by (apply rec_ext; [cbn; symmetry; exact (Nm1 w1 W1)|cbn; symmetry; exact (Au1 w1 W1)|cbn; symmetry; exact (K1 w1 W1)]). rewrite HR. exact W1.
    - intros w Iw. destruct (F1 rt reads n a o1 E1 w Iw) as (r & ->). f_equal. apply rec_ext; [cbn; exact (Nm1 r Iw)|cbn; exact (Au1 r Iw)|cbn; exact (K1 r Iw)]. }
  assert (Just2 : just (Write_Record R) (makeListOutcome_writes o2)).
  { split.
    - assert (HR : R = w2) by (apply rec_ext; [cbn; symmetry; exact (Nm2 w2 W2)|cbn; symmetry; exact (Au2 w2 W2)|cbn; symmetry; exact (K2 w2 W2)]). rewrite HR. exact W2.
    - intros w Iw. destruct (F2 rt reads n a o2 E2 w Iw) as (r & ->). f_equal. apply rec_ext; [cbn; exact (Nm2 r Iw)|cbn; exact (Au2 r Iw)|cbn; exact (K2 r Iw)]. }
  rewrite E1, E2. cbn. split.
  - rewrite (Ans1 w1 W1), (Ans2 w2 W2). rewrite (K1 w1 W1), (K2 w2 W2). reflexivity.
  - exact (just_same _ _ _ Just1 Just2).
Qed.
Print Assumptions make_one_outcome.

(* ---- [Rename List] ---- *)
Theorem rename_one_outcome (rn1 rn2 : RenameT) : passes_rename rn1 -> passes_rename rn2 ->
  forall rt reads i n, same_rename (rn1 rt reads i n) (rn2 rt reads i n).
Proof.
  intros (I31 & O11 & O21 & O51 & L41 & A61 & I41 & O71 & _ & F1 & V1) (I32 & O12 & O22 & O52 & L42 & A62 & I42 & O72 & _ & F2 & V2) rt reads i n.
  destruct (bool_cases (runtime_isMalformed rt i)) as [Mi|Mi].
  { rewrite (I31 rt reads i n (or_introl Mi)), (I32 rt reads i n (or_introl Mi)). reflexivity. }
  destruct (bool_cases (runtime_isMalformed rt n)) as [Mn|Mn].
  { rewrite (I31 rt reads i n (or_intror (or_introl Mn))), (I32 rt reads i n (or_intror (or_introl Mn))). reflexivity. }
  destruct (over_or_not (Z.of_nat (String.length i)) (runtime_stringCap rt)) as [Gi|Li].
  { rewrite (I31 rt reads i n (or_intror (or_intror Gi))), (I32 rt reads i n (or_intror (or_intror Gi))). reflexivity. }
  destruct (bool_cases (runtime_isBlank rt i)) as [Bi|Bi].
  { rewrite (O11 rt reads i n Mi Mn Li Bi), (O12 rt reads i n Mi Mn Li Bi). reflexivity. }
  destruct (bad_or_good (runtime_isBlank rt n) (Z.of_nat (String.length n)) (runtime_stringCap rt)) as [Bn|(Bn & Ln)].
  { rewrite (O21 rt reads i n Mi Mn Li Bi Bn), (O22 rt reads i n Mi Mn Li Bi Bn). reflexivity. }
  destruct (has_or_not i (read_lists reads)) as [Ex|None].
  { destruct (split_first _ _ Ex) as (before & l & after & Hs & Hb & Hl).
    destruct (A61 rt reads i n before after l Mi Mn Li Bi Bn Ln Hs Hb Hl) as (o1 & E1 & Ok1).
    destruct (A62 rt reads i n before after l Mi Mn Li Bi Bn Ln Hs Hb Hl) as (o2 & E2 & Ok2).
    rewrite E1, E2. cbn. rewrite Ok1, Ok2. split; [reflexivity|].
    destruct (string_dec n (list_name l)) as [Eq|Ne].
    - pose proof (O71 rt reads i n before after l Hs Hb Hl Eq) as Z1. rewrite E1 in Z1. pose proof (O72 rt reads i n before after l Hs Hb Hl Eq) as Z2. rewrite E2 in Z2.
      rewrite Z1, Z2. exact none_same.
    - destruct (L41 rt reads i n before after l Mi Mn Li Bi Bn Ln Hs Hb Hl Ne) as (o1a & E1a & (w1 & W1) & Nm1). pose proof (sum_inr _ _ _ E1 E1a) as X1; subst o1a.
      destruct (L42 rt reads i n before after l Mi Mn Li Bi Bn Ln Hs Hb Hl Ne) as (o2a & E2a & (w2 & W2) & Nm2). pose proof (sum_inr _ _ _ E2 E2a) as X2; subst o2a.
      destruct (I41 rt reads i n before after l Mi Mn Li Bi Bn Ln Hs Hb Hl Ne) as (o1b & E1b & Id1 & Nm1'). pose proof (sum_inr _ _ _ E1 E1b) as Y1; subst o1b.
      destruct (I42 rt reads i n before after l Mi Mn Li Bi Bn Ln Hs Hb Hl Ne) as (o2b & E2b & Id2 & Nm2'). pose proof (sum_inr _ _ _ E2 E2b) as Y2; subst o2b.
      set (R := Build_List n (list_author l) i).
      assert (Just1 : just (Write_Record R) (renameListOutcome_writes o1)).
      { split.
        - assert (HR : R = w1) by (apply rec_ext; [cbn; symmetry; exact (Nm1 w1 W1)|cbn; symmetry; exact (V1 rt reads i n before l after o1 Hs Hb Hl E1 w1 W1)|cbn; symmetry; exact (Id1 w1 W1)]). rewrite HR. exact W1.
        - intros w Iw. destruct (F1 rt reads i n o1 E1 w Iw) as (r & ->). f_equal. apply rec_ext; [cbn; exact (Nm1 r Iw)|cbn; exact (V1 rt reads i n before l after o1 Hs Hb Hl E1 r Iw)|cbn; exact (Id1 r Iw)]. }
      assert (Just2 : just (Write_Record R) (renameListOutcome_writes o2)).
      { split.
        - assert (HR : R = w2) by (apply rec_ext; [cbn; symmetry; exact (Nm2 w2 W2)|cbn; symmetry; exact (V2 rt reads i n before l after o2 Hs Hb Hl E2 w2 W2)|cbn; symmetry; exact (Id2 w2 W2)]). rewrite HR. exact W2.
        - intros w Iw. destruct (F2 rt reads i n o2 E2 w Iw) as (r & ->). f_equal. apply rec_ext; [cbn; exact (Nm2 r Iw)|cbn; exact (V2 rt reads i n before l after o2 Hs Hb Hl E2 r Iw)|cbn; exact (Id2 r Iw)]. }
      exact (just_same _ _ _ Just1 Just2). }
  { rewrite (O51 rt reads i n Mi Mn Li Bi Bn Ln None), (O52 rt reads i n Mi Mn Li Bi Bn Ln None). reflexivity. }
Qed.
Print Assumptions rename_one_outcome.

(* ---- [Delete List] ---- *)
Theorem delete_one_outcome (dl1 dl2 : DeleteT) : passes_delete dl1 -> passes_delete dl2 ->
  forall rt reads i, same_delete (dl1 rt reads i) (dl2 rt reads i).
Proof.
  intros (I31 & O11 & L61 & A81 & O91 & _ & F1) (I32 & O12 & L62 & A82 & O92 & _ & F2) rt reads i.
  destruct (bool_cases (runtime_isMalformed rt i)) as [Mi|Mi].
  { rewrite (I31 rt reads i (or_introl Mi)), (I32 rt reads i (or_introl Mi)). reflexivity. }
  destruct (over_or_not (Z.of_nat (String.length i)) (runtime_stringCap rt)) as [Gi|Li].
  { rewrite (I31 rt reads i (or_intror Gi)), (I32 rt reads i (or_intror Gi)). reflexivity. }
  destruct (bool_cases (runtime_isBlank rt i)) as [Bi|Bi].
  { rewrite (O11 rt reads i Mi Li Bi), (O12 rt reads i Mi Li Bi). reflexivity. }
  destruct (A81 rt reads i Mi Li Bi) as (o1 & E1 & Ok1).
  destruct (A82 rt reads i Mi Li Bi) as (o2 & E2 & Ok2).
  rewrite E1, E2. cbn. rewrite Ok1, Ok2. split; [reflexivity|].
  destruct (has_or_not i (read_lists reads)) as [Ex|None].
  - destruct (split_first _ _ Ex) as (before & l & after & Hs & Hb & Hl).
    destruct (L61 rt reads i before after l Mi Li Bi Ex Hs Hb Hl) as (o1a & E1a & T1). pose proof (sum_inr _ _ _ E1 E1a) as X1; subst o1a.
    destruct (L62 rt reads i before after l Mi Li Bi Ex Hs Hb Hl) as (o2a & E2a & T2). pose proof (sum_inr _ _ _ E2 E2a) as X2; subst o2a.
    rewrite Hl in T1, T2.
    assert (Just1 : just (Write_TakeOut i) (deleteListOutcome_writes o1)) by (split; [exact T1|intros w Iw; exact (F1 rt reads i o1 E1 w Iw)]).
    assert (Just2 : just (Write_TakeOut i) (deleteListOutcome_writes o2)) by (split; [exact T2|intros w Iw; exact (F2 rt reads i o2 E2 w Iw)]).
    exact (just_same _ _ _ Just1 Just2).
  - assert (NE : ~ (exists o : grace.list.List, In o (read_lists reads) /\ list_listId o = i)).
    { intros (o & Io & Eo). rewrite Forall_forall in None. exact (None o Io Eo). }
    pose proof (O91 rt reads i NE) as Z1. rewrite E1 in Z1. pose proof (O92 rt reads i NE) as Z2. rewrite E2 in Z2.
    rewrite Z1, Z2. exact none_same.
Qed.
Print Assumptions delete_one_outcome.

(* ---- [Read List] ---- *)
Theorem read_one_outcome (rd1 rd2 : ReadT) : passes_read rd1 -> passes_read rd2 ->
  forall rt reads i, same_read (rd1 rt reads i) (rd2 rt reads i).
Proof.
  intros (F1 & N1 & W1) (F2 & N2 & W2) rt reads i.
  destruct (has_or_not i (read_lists reads)) as [Ex|None].
  - destruct (split_first _ _ Ex) as (before & l & after & Hs & Hb & Hl).
    destruct (F1 rt reads i before after l Hs Hb Hl) as (o1 & E1 & A1). destruct (F2 rt reads i before after l Hs Hb Hl) as (o2 & E2 & A2).
    pose proof (W1 rt reads i) as Z1. rewrite E1 in Z1. pose proof (W2 rt reads i) as Z2. rewrite E2 in Z2.
    rewrite E1, E2. cbn. split; [rewrite A1, A2; reflexivity|]. rewrite Z1, Z2. exact none_same.
  - destruct (N1 rt reads i None) as (o1 & E1 & A1). destruct (N2 rt reads i None) as (o2 & E2 & A2).
    pose proof (W1 rt reads i) as Z1. rewrite E1 in Z1. pose proof (W2 rt reads i) as Z2. rewrite E2 in Z2.
    rewrite E1, E2. cbn. split; [rewrite A1, A2; reflexivity|]. rewrite Z1, Z2. exact none_same.
Qed.
Print Assumptions read_one_outcome.

(* ---- the whole: two builds that pass give one outcome on every call ---- *)
Theorem one_outcome (b1 b2 : Build) : passes b1 -> passes b2 ->
  (forall rt reads n a, same_make (b_make b1 rt reads n a) (b_make b2 rt reads n a)) /\
  (forall rt reads i n, same_rename (b_rename b1 rt reads i n) (b_rename b2 rt reads i n)) /\
  (forall rt reads i, same_delete (b_delete b1 rt reads i) (b_delete b2 rt reads i)) /\
  (forall rt reads i, same_read (b_read b1 rt reads i) (b_read b2 rt reads i)).
Proof.
  intros (M1 & R1 & D1 & Q1) (M2 & R2 & D2 & Q2). repeat split;
  [exact (make_one_outcome _ _ M1 M2)|exact (rename_one_outcome _ _ R1 R2)|exact (delete_one_outcome _ _ D1 D2)|exact (read_one_outcome _ _ Q1 Q2)].
Qed.
Print Assumptions one_outcome.

(* ---- the bond's half: Read List answers found where a list of the id is read, and nowhere else ---- *)
(* For any build that passes [Read List]'s rules. This is `check_means` of assets/design/bond-proof/whole.v for List: the parent's
   read tells the truth about the records it read. *)
Theorem read_list_found_exactly_where_it_stands (rd : ReadT) : passes_read rd ->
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
