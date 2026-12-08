(* Generated from library/atoms/session.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST answer <its answer or fields>`, about the function Hydra's coder
   printed (grace.session_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.session grace.session_seam grace.session_service.

(* Operation 14: IF the session token digest names no session THEN [Validate] MUST answer not-known. *)
Definition operation_14 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (sessionTokenDigest : string),
    (* an admitted call *)
    (* Operation 14: the session token digest names no session *)
    ~ (exists o : grace.session.Session, In o (grace.session_seam.read_sessions reads) /\ grace.session.session_sessionTokenDigest o = sessionTokenDigest) ->
    exists out : grace.session_seam.ValidateOutcome,
      grace.session_service.validate rt reads sessionTokenDigest = inr out /\
      (* Operation 14: the call answers invalid, carrying not-known *)
      grace.session_seam.validateOutcome_answer out = (grace.session_seam.ValidateAnswer_Invalid (grace.session_seam.ValidationFailure_NotKnown tt)).

(* Operation 15: IF the session's status EQUALS revoked THEN [Validate] MUST answer revoked. *)
Definition operation_15 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (sessionTokenDigest : string) (before after : list grace.session.Session) (session : grace.session.Session),
    (* an admitted call *)
    (* the session the call addresses: the first of the read's sessions that carries the session token digest the call carries *)
    grace.session_seam.read_sessions reads = before ++ session :: after ->
    Forall (fun r : grace.session.Session => grace.session.session_sessionTokenDigest r <> sessionTokenDigest) before ->
    grace.session.session_sessionTokenDigest session = sessionTokenDigest ->
    (* Operation 15: the session's status EQUALS revoked *)
    grace.session.session_status session = (grace.session.SessionState_Revoked tt) ->
    exists out : grace.session_seam.ValidateOutcome,
      grace.session_service.validate rt reads sessionTokenDigest = inr out /\
      (* Operation 15: the call answers invalid, carrying revoked *)
      grace.session_seam.validateOutcome_answer out = (grace.session_seam.ValidateAnswer_Invalid (grace.session_seam.ValidationFailure_Revoked tt)).

(* Operation 16: IF the session is lapsed THEN [Validate] MUST answer expired. *)
Definition operation_16 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (sessionTokenDigest : string) (before after : list grace.session.Session) (session : grace.session.Session),
    (* an admitted call *)
    (* the session the call addresses: the first of the read's sessions that carries the session token digest the call carries *)
    grace.session_seam.read_sessions reads = before ++ session :: after ->
    Forall (fun r : grace.session.Session => grace.session.session_sessionTokenDigest r <> sessionTokenDigest) before ->
    grace.session.session_sessionTokenDigest session = sessionTokenDigest ->
    (* Operation 16: the session is lapsed *)
    grace.session.session_status session = (grace.session.SessionState_Active tt) /\ hydra.core.lib.ordering.lt (grace.session_seam.runtime_instantKey rt (grace.session_seam.read_now reads)) (grace.session_seam.runtime_instantKey rt (grace.session.session_expiresAt session)) = false ->
    exists out : grace.session_seam.ValidateOutcome,
      grace.session_service.validate rt reads sessionTokenDigest = inr out /\
      (* Operation 16: the call answers invalid, carrying expired *)
      grace.session_seam.validateOutcome_answer out = (grace.session_seam.ValidateAnswer_Invalid (grace.session_seam.ValidationFailure_Expired tt)).

(* Operation 17: [Validate] MUST answer expired ONLY IF the session's status EQUALS active. *)
Definition operation_17 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (sessionTokenDigest : string) (before after : list grace.session.Session) (session : grace.session.Session),
    (* an admitted call *)
    (* the session the call addresses: the first of the read's sessions that carries the session token digest the call carries *)
    grace.session_seam.read_sessions reads = before ++ session :: after ->
    Forall (fun r : grace.session.Session => grace.session.session_sessionTokenDigest r <> sessionTokenDigest) before ->
    grace.session.session_sessionTokenDigest session = sessionTokenDigest ->
    exists out : grace.session_seam.ValidateOutcome,
      grace.session_service.validate rt reads sessionTokenDigest = inr out /\
      (* Operation 17: the call answers invalid, carrying expired, only where the session 's status EQUALS active *)
      (grace.session_seam.validateOutcome_answer out = (grace.session_seam.ValidateAnswer_Invalid (grace.session_seam.ValidationFailure_Expired tt)) -> grace.session.session_status session = (grace.session.SessionState_Active tt)).

(* Operation 18: IF the session's effective status EQUALS active THEN [Validate] MUST answer valid. *)
Definition operation_18 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (sessionTokenDigest : string) (before after : list grace.session.Session) (session : grace.session.Session),
    (* an admitted call *)
    (* the session the call addresses: the first of the read's sessions that carries the session token digest the call carries *)
    grace.session_seam.read_sessions reads = before ++ session :: after ->
    Forall (fun r : grace.session.Session => grace.session.session_sessionTokenDigest r <> sessionTokenDigest) before ->
    grace.session.session_sessionTokenDigest session = sessionTokenDigest ->
    (* Operation 18: the session's effective status EQUALS active *)
    grace.session.session_status session = (grace.session.SessionState_Active tt) /\ ~ (grace.session.session_status session = (grace.session.SessionState_Active tt) /\ hydra.core.lib.ordering.lt (grace.session_seam.runtime_instantKey rt (grace.session_seam.read_now reads)) (grace.session_seam.runtime_instantKey rt (grace.session.session_expiresAt session)) = false) ->
    exists out : grace.session_seam.ValidateOutcome,
      grace.session_service.validate rt reads sessionTokenDigest = inr out /\
      (* Operation 18: the call answers valid, carrying the principal reference, expiry instant of the session the call addresses *)
      grace.session_seam.validateOutcome_answer out = (grace.session_seam.ValidateAnswer_Valid (grace.session_seam.Build_ValidateValid (grace.session.session_principalRef session) (grace.session.session_expiresAt session))).

(* Operation 33: [Revoke] MUST answer revoked. *)
Definition operation_33 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (sessionTokenDigest : string) (revokedByRef : string) (reason : string) (before after : list grace.session.Session) (session : grace.session.Session),
    (* an admitted call *)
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
    (* not Operation 23: the session's status EQUALS revoked *)
    grace.session.session_status session <> (grace.session.SessionState_Revoked tt) ->
    (* the session the call addresses: the first of the read's sessions that carries the session token digest the call carries *)
    grace.session_seam.read_sessions reads = before ++ session :: after ->
    Forall (fun r : grace.session.Session => grace.session.session_sessionTokenDigest r <> sessionTokenDigest) before ->
    grace.session.session_sessionTokenDigest session = sessionTokenDigest ->
    exists out : grace.session_seam.RevokeOutcome,
      grace.session_service.revoke rt reads sessionTokenDigest revokedByRef reason = inr out /\
      (* Operation 33: the call answers revoked *)
      grace.session_seam.revokeOutcome_answer out = "revoked"%string.

(* Operation 73: [Revoke Sessions For Credential] MUST answer ok. *)
Definition operation_73 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (credentialId : string),
    (* an admitted call *)
    exists out : grace.session_seam.RevokeSessionsForCredentialOutcome,
      grace.session_service.revokeSessionsForCredential rt reads credentialId = inr out /\
      (* Operation 73: the call answers ok *)
      grace.session_seam.revokeSessionsForCredentialOutcome_answer out = "ok"%string.
