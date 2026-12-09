(* Generated from library/atoms/deletion-record.idd by tools/grace/rocq_statements.py: one statement for each invariant
   read as a property of one read, and each action that writes, of the form `IF <invariant> holds of the read THEN it holds of the read after the call's writes`,
   about the function Hydra's coder printed (grace.deletion_record_service). Never edited: a statement changes only when its rule
   or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.deletion_record grace.deletion_record_seam grace.deletion_record_service.

(* The read after a call's writes, as the store keeps them (demos/todo/store/store.sdd: a put stands the
   record under its key in place of any record the key named, a remove takes out the record the key names;
   Database 4 and 6): a record write puts, a take out removes, a row of another of the atom's tables puts
   under its own key, and an append is the journal's, no record of the read. *)
Definition put_deletionRecords (rs : list (grace.deletion_record.DeletionRecord)) (w : grace.deletion_record_seam.Write) : list (grace.deletion_record.DeletionRecord) :=
  match w with
  | grace.deletion_record_seam.Write_Record r => r :: List.filter (fun o => negb (String.eqb (grace.deletion_record.deletionRecord_destroyedPattern o) (grace.deletion_record.deletionRecord_destroyedPattern r) && String.eqb (grace.deletion_record.deletionRecord_destroyedId o) (grace.deletion_record.deletionRecord_destroyedId r))) rs
  | grace.deletion_record_seam.Write_TakeOut k => List.filter (fun o => negb (String.eqb (grace.deletion_record.deletionRecord_destroyedPattern o) (grace.deletion_record.deletionRecord_destroyedPattern k) && String.eqb (grace.deletion_record.deletionRecord_destroyedId o) (grace.deletion_record.deletionRecord_destroyedId k))) rs
  | _ => rs
  end.
Definition after (r : grace.deletion_record_seam.Read) (ws : list grace.deletion_record_seam.Write) : grace.deletion_record_seam.Read :=
  grace.deletion_record_seam.Build_Read (grace.deletion_record_seam.read_now r) (List.fold_left put_deletionRecords ws (grace.deletion_record_seam.read_deletionRecords r)).

(* Invariant 2.1: Two deletion records MUST NOT share a destroyed pattern and a destroyed id. *)
Definition invariant_2_1 (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) : Prop :=
  forall a b : grace.deletion_record.DeletionRecord, In a (grace.deletion_record_seam.read_deletionRecords reads) -> In b (grace.deletion_record_seam.read_deletionRecords reads) -> grace.deletion_record.deletionRecord_destroyedPattern a = grace.deletion_record.deletionRecord_destroyedPattern b -> grace.deletion_record.deletionRecord_destroyedId a = grace.deletion_record.deletionRecord_destroyedId b -> a = b.

(* Invariant 4.1: The atom MUST NOT record a deletion record whose authority kind IS NOT IN the recognized kinds. *)
Definition invariant_4_1 (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) : Prop :=
  forall (t : grace.deletion_record.DeletionRecord), In t (grace.deletion_record_seam.read_deletionRecords reads) -> grace.deletion_record_seam.runtime_inRecognizedKinds rt (grace.deletion_record.deletionRecord_authorityKind t) = true.

(* Invariant 4.2: EVERY deletion record's authority reference MUST stand as a value that DOES NOT EQUAL blank. *)
Definition invariant_4_2 (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) : Prop :=
  forall t : grace.deletion_record.DeletionRecord, In t (grace.deletion_record_seam.read_deletionRecords reads) -> grace.deletion_record_seam.runtime_isBlank rt (grace.deletion_record.deletionRecord_authorityRef t) = false.

(* Invariant 4.3: EVERY deletion record's actor reference MUST stand as a value that DOES NOT EQUAL blank. *)
Definition invariant_4_3 (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) : Prop :=
  forall t : grace.deletion_record.DeletionRecord, In t (grace.deletion_record_seam.read_deletionRecords reads) -> grace.deletion_record_seam.runtime_isBlank rt (grace.deletion_record.deletionRecord_actorRef t) = false.

(* Invariant 2.1, kept by [Record Destruction]: Two deletion records MUST NOT share a destroyed pattern and a destroyed id. *)
Definition invariant_2_1_kept_by_record_destruction : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (destroyedId : string) (authorityKind : string) (authorityRef : string) (actorRef : string) (keyValues : (list) (grace.deletion_record.KeyValue)) (out : grace.deletion_record_seam.RecordDestructionOutcome),
    (* the invariant holds of the read *)
    invariant_2_1 rt reads ->
    grace.deletion_record_service.recordDestruction rt reads destroyedPattern destroyedId authorityKind authorityRef actorRef keyValues = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_2_1 rt (after reads (grace.deletion_record_seam.recordDestructionOutcome_writes out)).

(* Invariant 4.1, kept by [Record Destruction]: The atom MUST NOT record a deletion record whose authority kind IS NOT IN the recognized kinds. *)
Definition invariant_4_1_kept_by_record_destruction : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (destroyedId : string) (authorityKind : string) (authorityRef : string) (actorRef : string) (keyValues : (list) (grace.deletion_record.KeyValue)) (out : grace.deletion_record_seam.RecordDestructionOutcome),
    (* the invariant holds of the read *)
    invariant_4_1 rt reads ->
    grace.deletion_record_service.recordDestruction rt reads destroyedPattern destroyedId authorityKind authorityRef actorRef keyValues = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_4_1 rt (after reads (grace.deletion_record_seam.recordDestructionOutcome_writes out)).

(* Invariant 4.2, kept by [Record Destruction]: EVERY deletion record's authority reference MUST stand as a value that DOES NOT EQUAL blank. *)
Definition invariant_4_2_kept_by_record_destruction : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (destroyedId : string) (authorityKind : string) (authorityRef : string) (actorRef : string) (keyValues : (list) (grace.deletion_record.KeyValue)) (out : grace.deletion_record_seam.RecordDestructionOutcome),
    (* the invariant holds of the read *)
    invariant_4_2 rt reads ->
    grace.deletion_record_service.recordDestruction rt reads destroyedPattern destroyedId authorityKind authorityRef actorRef keyValues = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_4_2 rt (after reads (grace.deletion_record_seam.recordDestructionOutcome_writes out)).

(* Invariant 4.3, kept by [Record Destruction]: EVERY deletion record's actor reference MUST stand as a value that DOES NOT EQUAL blank. *)
Definition invariant_4_3_kept_by_record_destruction : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (destroyedId : string) (authorityKind : string) (authorityRef : string) (actorRef : string) (keyValues : (list) (grace.deletion_record.KeyValue)) (out : grace.deletion_record_seam.RecordDestructionOutcome),
    (* the invariant holds of the read *)
    invariant_4_3 rt reads ->
    grace.deletion_record_service.recordDestruction rt reads destroyedPattern destroyedId authorityKind authorityRef actorRef keyValues = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_4_3 rt (after reads (grace.deletion_record_seam.recordDestructionOutcome_writes out)).
