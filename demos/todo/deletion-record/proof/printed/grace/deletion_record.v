(* Generated from library/atoms/deletion-record.idd by tools/grace/lower_types.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.
Record KeyValue : Type := Build_KeyValue {
keyValue_keyWord : string ;
keyValue_value : string ;
}.

Record DeletionRecord : Type := Build_DeletionRecord {
deletionRecord_destroyedId : string ;
deletionRecord_destroyedPattern : string ;
deletionRecord_destructionInstant : string ;
deletionRecord_authorityKind : string ;
deletionRecord_authorityRef : string ;
deletionRecord_actorRef : string ;
deletionRecord_keyValues : (list) (grace.deletion_record.KeyValue) ;
}.

