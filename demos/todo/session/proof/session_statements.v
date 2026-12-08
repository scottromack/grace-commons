(* Generated from library/atoms/session.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `IF <condition> THEN [Action] MUST answer <refusal>`, about the function Hydra's coder
   printed (grace.session_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.session grace.session_seam grace.session_service.

(* Operation 4: IF principal reference EQUALS blank THEN [Issue] MUST answer invalid-request. *)
Definition operation_4 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (principalRef : string) (credentialId : string) (issuedByRef : string) (sessionDuration : Z),
    (* Operation 4: principal reference EQUALS blank *)
    grace.session_seam.runtime_isBlank rt principalRef = true ->
    grace.session_service.issue rt reads principalRef credentialId issuedByRef sessionDuration = inl (grace.session_seam.IssueRejection_InvalidRequest tt).

(* Operation 5: IF issued by reference EQUALS blank THEN [Issue] MUST answer invalid-request. *)
Definition operation_5 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (principalRef : string) (credentialId : string) (issuedByRef : string) (sessionDuration : Z),
    (* Operation 5: issued by reference EQUALS blank *)
    grace.session_seam.runtime_isBlank rt issuedByRef = true ->
    grace.session_service.issue rt reads principalRef credentialId issuedByRef sessionDuration = inl (grace.session_seam.IssueRejection_InvalidRequest tt).

(* Operation 8: IF session duration DOES NOT EQUAL blank AND the session duration DOES NOT EXCEED the zero duration THEN [Issue] MUST answer invalid-request. *)
Definition operation_8 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (principalRef : string) (credentialId : string) (issuedByRef : string) (sessionDuration : Z),
    (* Operation 8: session duration DOES NOT EQUAL blank AND the session duration DOES NOT EXCEED the zero duration *)
    grace.session_seam.runtime_isBlankInt rt sessionDuration = false ->
    (sessionDuration <= 0)%Z ->
    grace.session_service.issue rt reads principalRef credentialId issuedByRef sessionDuration = inl (grace.session_seam.IssueRejection_InvalidRequest tt).

(* Operation 55: IF a supplied session duration is malformed THEN [Issue] MUST answer invalid-request (Execution Contract Input 1). *)
Definition operation_55 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (principalRef : string) (credentialId : string) (issuedByRef : string) (sessionDuration : Z),
    (* Operation 55: a supplied session duration is malformed *)
    grace.session_seam.runtime_isMalformedInt rt sessionDuration = true ->
    grace.session_service.issue rt reads principalRef credentialId issuedByRef sessionDuration = inl (grace.session_seam.IssueRejection_InvalidRequest tt).

(* Operation 66: IF credential id EQUALS blank THEN [Issue] MUST answer invalid-request. *)
Definition operation_66 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (principalRef : string) (credentialId : string) (issuedByRef : string) (sessionDuration : Z),
    (* Operation 66: credential id EQUALS blank *)
    grace.session_seam.runtime_isBlank rt credentialId = true ->
    grace.session_service.issue rt reads principalRef credentialId issuedByRef sessionDuration = inl (grace.session_seam.IssueRejection_InvalidRequest tt).

(* Operation 22: IF no session EXISTS for the session token digest THEN [Revoke] MUST answer not-known. *)
Definition operation_22 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (sessionTokenDigest : string) (revokedByRef : string) (reason : string),
    (* not Execution Contract Input 3: the session token digest is malformed OR the revoked by ref is malformed *)
    grace.session_seam.runtime_isMalformed rt sessionTokenDigest = false ->
    grace.session_seam.runtime_isMalformed rt revokedByRef = false ->
    (* Operation 22: no session EXISTS for the session token digest *)
    Forall (fun r : grace.session.Session => grace.session.session_sessionTokenDigest r <> sessionTokenDigest) (grace.session_seam.read_sessions reads) ->
    grace.session_service.revoke rt reads sessionTokenDigest revokedByRef reason = inl (grace.session_seam.RevokeRejection_NotKnown tt).

(* Operation 23: IF the session's status EQUALS revoked THEN [Revoke] MUST answer already-terminal. *)
Definition operation_23 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (sessionTokenDigest : string) (revokedByRef : string) (reason : string) (before after : list grace.session.Session) (session : grace.session.Session),
    (* not Operation 25: the session's status EQUALS active AND the revoked by reference the call carries EQUALS blank *)
    ~ (grace.session.session_status session = (grace.session.SessionState_Active tt) /\ grace.session_seam.runtime_isBlank rt revokedByRef = true) ->
    (* not Operation 26: the session's status EQUALS active AND reason EQUALS blank *)
    ~ (grace.session.session_status session = (grace.session.SessionState_Active tt) /\ grace.session_seam.runtime_isBlank rt reason = true) ->
    (* not Operation 57: the session's status EQUALS active AND reason is malformed *)
    ~ (grace.session.session_status session = (grace.session.SessionState_Active tt) /\ grace.session_seam.runtime_isMalformed rt reason = true) ->
    (* not String 9: the session's status EQUALS active AND the revoked by reference the call carries EXCEEDS the maximum length *)
    ~ (grace.session.session_status session = (grace.session.SessionState_Active tt) /\ (Z.of_nat (String.length revokedByRef) > (grace.session_seam.runtime_maximumLength rt))%Z) ->
    (* not String 10: the session's status EQUALS active AND reason EXCEEDS the maximum length *)
    ~ (grace.session.session_status session = (grace.session.SessionState_Active tt) /\ (Z.of_nat (String.length reason) > (grace.session_seam.runtime_maximumLength rt))%Z) ->
    (* not Execution Contract Input 3: the session token digest is malformed OR the revoked by ref is malformed *)
    grace.session_seam.runtime_isMalformed rt sessionTokenDigest = false ->
    grace.session_seam.runtime_isMalformed rt revokedByRef = false ->
    (* the session the call addresses: the first of the read's sessions that carries the session token digest the call carries *)
    grace.session_seam.read_sessions reads = before ++ session :: after ->
    Forall (fun r : grace.session.Session => grace.session.session_sessionTokenDigest r <> sessionTokenDigest) before ->
    grace.session.session_sessionTokenDigest session = sessionTokenDigest ->
    (* Operation 23: the session's status EQUALS revoked *)
    grace.session.session_status session = (grace.session.SessionState_Revoked tt) ->
    grace.session_service.revoke rt reads sessionTokenDigest revokedByRef reason = inl (grace.session_seam.RevokeRejection_AlreadyTerminal tt).

(* Operation 25: IF the session's status EQUALS active AND the revoked by reference the call carries EQUALS blank THEN [Revoke] MUST answer invalid-request. *)
Definition operation_25 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (sessionTokenDigest : string) (revokedByRef : string) (reason : string) (before after : list grace.session.Session) (session : grace.session.Session),
    (* the session the call addresses: the first of the read's sessions that carries the session token digest the call carries *)
    grace.session_seam.read_sessions reads = before ++ session :: after ->
    Forall (fun r : grace.session.Session => grace.session.session_sessionTokenDigest r <> sessionTokenDigest) before ->
    grace.session.session_sessionTokenDigest session = sessionTokenDigest ->
    (* Operation 25: the session's status EQUALS active AND the revoked by reference the call carries EQUALS blank *)
    grace.session.session_status session = (grace.session.SessionState_Active tt) ->
    grace.session_seam.runtime_isBlank rt revokedByRef = true ->
    grace.session_service.revoke rt reads sessionTokenDigest revokedByRef reason = inl (grace.session_seam.RevokeRejection_InvalidRequest tt).

(* Operation 26: IF the session's status EQUALS active AND reason EQUALS blank THEN [Revoke] MUST answer invalid-request. *)
Definition operation_26 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (sessionTokenDigest : string) (revokedByRef : string) (reason : string) (before after : list grace.session.Session) (session : grace.session.Session),
    (* the session the call addresses: the first of the read's sessions that carries the session token digest the call carries *)
    grace.session_seam.read_sessions reads = before ++ session :: after ->
    Forall (fun r : grace.session.Session => grace.session.session_sessionTokenDigest r <> sessionTokenDigest) before ->
    grace.session.session_sessionTokenDigest session = sessionTokenDigest ->
    (* Operation 26: the session's status EQUALS active AND reason EQUALS blank *)
    grace.session.session_status session = (grace.session.SessionState_Active tt) ->
    grace.session_seam.runtime_isBlank rt reason = true ->
    grace.session_service.revoke rt reads sessionTokenDigest revokedByRef reason = inl (grace.session_seam.RevokeRejection_InvalidRequest tt).

(* Operation 57: IF the session's status EQUALS active AND reason is malformed THEN [Revoke] MUST answer invalid-request (Execution Contract Input 1, Execution Contract Input 3). *)
Definition operation_57 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (sessionTokenDigest : string) (revokedByRef : string) (reason : string) (before after : list grace.session.Session) (session : grace.session.Session),
    (* the session the call addresses: the first of the read's sessions that carries the session token digest the call carries *)
    grace.session_seam.read_sessions reads = before ++ session :: after ->
    Forall (fun r : grace.session.Session => grace.session.session_sessionTokenDigest r <> sessionTokenDigest) before ->
    grace.session.session_sessionTokenDigest session = sessionTokenDigest ->
    (* Operation 57: the session's status EQUALS active AND reason is malformed *)
    grace.session.session_status session = (grace.session.SessionState_Active tt) ->
    grace.session_seam.runtime_isMalformed rt reason = true ->
    grace.session_service.revoke rt reads sessionTokenDigest revokedByRef reason = inl (grace.session_seam.RevokeRejection_InvalidRequest tt).

(* String 7: IF a string input EXCEEDS the maximum length THEN [Issue] MUST answer invalid-request. *)
Definition string_7 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (principalRef : string) (credentialId : string) (issuedByRef : string) (sessionDuration : Z),
    (* String 7: a string input EXCEEDS the maximum length *)
    ((Z.of_nat (String.length principalRef) > (grace.session_seam.runtime_maximumLength rt))%Z) \/ ((Z.of_nat (String.length credentialId) > (grace.session_seam.runtime_maximumLength rt))%Z) \/ ((Z.of_nat (String.length issuedByRef) > (grace.session_seam.runtime_maximumLength rt))%Z) ->
    grace.session_service.issue rt reads principalRef credentialId issuedByRef sessionDuration = inl (grace.session_seam.IssueRejection_InvalidRequest tt).

(* String 9: IF the session's status EQUALS active AND the revoked by reference the call carries EXCEEDS the maximum length THEN [Revoke] MUST answer invalid-request. *)
Definition string_9 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (sessionTokenDigest : string) (revokedByRef : string) (reason : string) (before after : list grace.session.Session) (session : grace.session.Session),
    (* the session the call addresses: the first of the read's sessions that carries the session token digest the call carries *)
    grace.session_seam.read_sessions reads = before ++ session :: after ->
    Forall (fun r : grace.session.Session => grace.session.session_sessionTokenDigest r <> sessionTokenDigest) before ->
    grace.session.session_sessionTokenDigest session = sessionTokenDigest ->
    (* String 9: the session's status EQUALS active AND the revoked by reference the call carries EXCEEDS the maximum length *)
    grace.session.session_status session = (grace.session.SessionState_Active tt) ->
    (Z.of_nat (String.length revokedByRef) > (grace.session_seam.runtime_maximumLength rt))%Z ->
    grace.session_service.revoke rt reads sessionTokenDigest revokedByRef reason = inl (grace.session_seam.RevokeRejection_InvalidRequest tt).

(* String 10: IF the session's status EQUALS active AND reason EXCEEDS the maximum length THEN [Revoke] MUST answer invalid-request. *)
Definition string_10 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (sessionTokenDigest : string) (revokedByRef : string) (reason : string) (before after : list grace.session.Session) (session : grace.session.Session),
    (* the session the call addresses: the first of the read's sessions that carries the session token digest the call carries *)
    grace.session_seam.read_sessions reads = before ++ session :: after ->
    Forall (fun r : grace.session.Session => grace.session.session_sessionTokenDigest r <> sessionTokenDigest) before ->
    grace.session.session_sessionTokenDigest session = sessionTokenDigest ->
    (* String 10: the session's status EQUALS active AND reason EXCEEDS the maximum length *)
    grace.session.session_status session = (grace.session.SessionState_Active tt) ->
    (Z.of_nat (String.length reason) > (grace.session_seam.runtime_maximumLength rt))%Z ->
    grace.session_service.revoke rt reads sessionTokenDigest revokedByRef reason = inl (grace.session_seam.RevokeRejection_InvalidRequest tt).
