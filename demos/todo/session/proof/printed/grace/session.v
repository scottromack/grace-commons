(* Generated from library/atoms/session.idd by tools/grace/lower_types.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.
Inductive SessionState : Type :=
| SessionState_Active : forall (_ : unit) , SessionState
| SessionState_Revoked : forall (_ : unit) , SessionState.

Record Session : Type := Build_Session {
session_sessionTokenDigest : string ;
session_sessionId : string ;
session_principalRef : string ;
session_credentialId : string ;
session_issuedByRef : string ;
session_issuedAt : string ;
session_expiresAt : string ;
session_status : grace.session.SessionState ;
session_revokedAt : (option) (string) ;
session_revokedByRef : (option) (string) ;
session_revocationReason : (option) (string) ;
session_effectiveStatus : (option) (string) ;
}.

