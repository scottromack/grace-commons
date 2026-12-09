(* Generated from library/atoms/deletion-record.idd by tools/grace/lower_actions.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.

(* Module dependencies *)
Require Import grace.deletion_record.
Definition ContinuationKey : Type := unit.

Record Event : Type := Build_Event {
event_action : string ;
event_deletionRecord : grace.deletion_record.DeletionRecord ;
}.

Inductive Write : Type :=
| Write_Record : forall (_ : grace.deletion_record.DeletionRecord) , Write
| Write_Append : forall (_ : grace.deletion_record_seam.Event) , Write
| Write_TakeOut : forall (_ : grace.deletion_record.DeletionRecord) , Write.

Record ListDestroyedOutcome : Type := Build_ListDestroyedOutcome {
listDestroyedOutcome_answer : (list) (grace.deletion_record.DeletionRecord) ;
listDestroyedOutcome_writes : (list) (grace.deletion_record_seam.Write) ;
}.

Inductive ListDestroyedRejection : Type :=
| ListDestroyedRejection_InvalidRequest : forall (_ : unit) , ListDestroyedRejection.

Record Read : Type := Build_Read {
read_now : string ;
read_deletionRecords : (list) (grace.deletion_record.DeletionRecord) ;
}.

Inductive ReadDeletionRecordAnswer : Type :=
| ReadDeletionRecordAnswer_DeletionRecord : forall (_ : grace.deletion_record.DeletionRecord) , ReadDeletionRecordAnswer
| ReadDeletionRecordAnswer_None : forall (_ : unit) , ReadDeletionRecordAnswer.

Record ReadDeletionRecordOutcome : Type := Build_ReadDeletionRecordOutcome {
readDeletionRecordOutcome_answer : grace.deletion_record_seam.ReadDeletionRecordAnswer ;
readDeletionRecordOutcome_writes : (list) (grace.deletion_record_seam.Write) ;
}.

Inductive ReadDeletionRecordRejection : Type :=
| ReadDeletionRecordRejection_InvalidRequest : forall (_ : unit) , ReadDeletionRecordRejection.

Record RecordDestructionOutcome : Type := Build_RecordDestructionOutcome {
recordDestructionOutcome_answer : string ;
recordDestructionOutcome_writes : (list) (grace.deletion_record_seam.Write) ;
}.

Inductive RecordDestructionRejection : Type :=
| RecordDestructionRejection_Duplicate : forall (_ : unit) , RecordDestructionRejection
| RecordDestructionRejection_InvalidRequest : forall (_ : unit) , RecordDestructionRejection.

Record Runtime : Type := Build_Runtime {
runtime_isBlank : forall (_ : string) , bool ;
runtime_isMalformed : forall (_ : string) , bool ;
runtime_normalize : forall (_ : string) , string ;
runtime_referenceCap : Z ;
runtime_patternNameCap : Z ;
runtime_pageSize : Z ;
runtime_keyValueCap : Z ;
runtime_zero : Z ;
runtime_inRecognizedKinds : forall (_ : string) , bool ;
runtime_isMalformedContinuationKey : forall (_ : grace.deletion_record_seam.ContinuationKey) , bool ;
runtime_isBlankContinuationKey : forall (_ : grace.deletion_record_seam.ContinuationKey) , bool ;
runtime_listingKeyAfter : forall (_ : grace.deletion_record_seam.ContinuationKey) , forall (_ : string) , forall (_ : string) , bool ;
runtime_isMalformedKeyValues : forall (_ : (list) (grace.deletion_record.KeyValue)) , bool ;
runtime_isMalformedInstant : forall (_ : string) , bool ;
runtime_instantKey : forall (_ : string) , string ;
runtime_instantMinus : forall (_ : string) , forall (_ : string) , string ;
}.

