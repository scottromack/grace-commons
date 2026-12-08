(* Generated from library/atoms/session.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST <effect>`, about the function Hydra's coder
   printed (grace.session_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.session grace.session_seam grace.session_service.

(* Operation 2: [Issue] MUST stand the session in active. *)
Definition operation_2 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (principalRef : string) (credentialId : string) (issuedByRef : string) (sessionDuration : Z),
    (* an admitted call *)
    (* not Operation 4: principal reference EQUALS blank *)
    grace.session_seam.runtime_isBlank rt principalRef = false ->
    (* not Operation 5: issued by reference EQUALS blank *)
    grace.session_seam.runtime_isBlank rt issuedByRef = false ->
    (* not Operation 8: session duration DOES NOT EQUAL blank AND the session duration DOES NOT EXCEED the zero duration *)
    ~ (grace.session_seam.runtime_isBlankInt rt sessionDuration = false /\ (sessionDuration <= 0)%Z) ->
    (* not Operation 55: a supplied session duration is malformed *)
    grace.session_seam.runtime_isMalformedInt rt sessionDuration = false ->
    (* not Operation 66: credential id EQUALS blank *)
    grace.session_seam.runtime_isBlank rt credentialId = false ->
    (* not String 7: a string input EXCEEDS the maximum length *)
    ((Z.of_nat (String.length principalRef) <= (grace.session_seam.runtime_maximumLength rt))%Z) /\ ((Z.of_nat (String.length credentialId) <= (grace.session_seam.runtime_maximumLength rt))%Z) /\ ((Z.of_nat (String.length issuedByRef) <= (grace.session_seam.runtime_maximumLength rt))%Z) ->
    (* not Execution Contract Input 3: the principal ref is malformed OR the credential id is malformed OR the issued by ref is malformed *)
    grace.session_seam.runtime_isMalformed rt principalRef = false ->
    grace.session_seam.runtime_isMalformed rt credentialId = false ->
    grace.session_seam.runtime_isMalformed rt issuedByRef = false ->
    exists out : grace.session_seam.IssueOutcome,
      grace.session_service.issue rt reads principalRef credentialId issuedByRef sessionDuration = inr out /\
      (* Operation 2: every session the call writes stands in active, and it writes one at least *)
      (exists w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.issueOutcome_writes out)) /\
      (forall w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.issueOutcome_writes out) -> grace.session.session_status w = (grace.session.SessionState_Active tt)).

(* Operation 9: [Issue] MUST stamp issuance instant from the injected now. *)
Definition operation_9 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (principalRef : string) (credentialId : string) (issuedByRef : string) (sessionDuration : Z),
    (* an admitted call *)
    (* not Operation 4: principal reference EQUALS blank *)
    grace.session_seam.runtime_isBlank rt principalRef = false ->
    (* not Operation 5: issued by reference EQUALS blank *)
    grace.session_seam.runtime_isBlank rt issuedByRef = false ->
    (* not Operation 8: session duration DOES NOT EQUAL blank AND the session duration DOES NOT EXCEED the zero duration *)
    ~ (grace.session_seam.runtime_isBlankInt rt sessionDuration = false /\ (sessionDuration <= 0)%Z) ->
    (* not Operation 55: a supplied session duration is malformed *)
    grace.session_seam.runtime_isMalformedInt rt sessionDuration = false ->
    (* not Operation 66: credential id EQUALS blank *)
    grace.session_seam.runtime_isBlank rt credentialId = false ->
    (* not String 7: a string input EXCEEDS the maximum length *)
    ((Z.of_nat (String.length principalRef) <= (grace.session_seam.runtime_maximumLength rt))%Z) /\ ((Z.of_nat (String.length credentialId) <= (grace.session_seam.runtime_maximumLength rt))%Z) /\ ((Z.of_nat (String.length issuedByRef) <= (grace.session_seam.runtime_maximumLength rt))%Z) ->
    (* not Execution Contract Input 3: the principal ref is malformed OR the credential id is malformed OR the issued by ref is malformed *)
    grace.session_seam.runtime_isMalformed rt principalRef = false ->
    grace.session_seam.runtime_isMalformed rt credentialId = false ->
    grace.session_seam.runtime_isMalformed rt issuedByRef = false ->
    exists out : grace.session_seam.IssueOutcome,
      grace.session_service.issue rt reads principalRef credentialId issuedByRef sessionDuration = inr out /\
      (* Operation 9: every session the call writes carries the issuance instant it is given, and it writes one at least *)
      (exists w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.issueOutcome_writes out)) /\
      (forall w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.issueOutcome_writes out) -> grace.session.session_issuedAt w = grace.session_seam.read_now reads).

(* Operation 10: [Issue] MUST stamp expiry instant from the expiry deadline. *)
Definition operation_10 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (principalRef : string) (credentialId : string) (issuedByRef : string) (sessionDuration : Z),
    (* an admitted call *)
    (* not Operation 4: principal reference EQUALS blank *)
    grace.session_seam.runtime_isBlank rt principalRef = false ->
    (* not Operation 5: issued by reference EQUALS blank *)
    grace.session_seam.runtime_isBlank rt issuedByRef = false ->
    (* not Operation 8: session duration DOES NOT EQUAL blank AND the session duration DOES NOT EXCEED the zero duration *)
    ~ (grace.session_seam.runtime_isBlankInt rt sessionDuration = false /\ (sessionDuration <= 0)%Z) ->
    (* not Operation 55: a supplied session duration is malformed *)
    grace.session_seam.runtime_isMalformedInt rt sessionDuration = false ->
    (* not Operation 66: credential id EQUALS blank *)
    grace.session_seam.runtime_isBlank rt credentialId = false ->
    (* not String 7: a string input EXCEEDS the maximum length *)
    ((Z.of_nat (String.length principalRef) <= (grace.session_seam.runtime_maximumLength rt))%Z) /\ ((Z.of_nat (String.length credentialId) <= (grace.session_seam.runtime_maximumLength rt))%Z) /\ ((Z.of_nat (String.length issuedByRef) <= (grace.session_seam.runtime_maximumLength rt))%Z) ->
    (* not Execution Contract Input 3: the principal ref is malformed OR the credential id is malformed OR the issued by ref is malformed *)
    grace.session_seam.runtime_isMalformed rt principalRef = false ->
    grace.session_seam.runtime_isMalformed rt credentialId = false ->
    grace.session_seam.runtime_isMalformed rt issuedByRef = false ->
    exists out : grace.session_seam.IssueOutcome,
      grace.session_service.issue rt reads principalRef credentialId issuedByRef sessionDuration = inr out /\
      (* Operation 10: every session the call writes carries the expiry instant it is given, and it writes one at least *)
      (exists w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.issueOutcome_writes out)) /\
      (forall w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.issueOutcome_writes out) -> grace.session.session_expiresAt w = (grace.session_seam.runtime_instantPlusSeconds rt (grace.session.session_issuedAt w) (if grace.session_seam.runtime_isBlankInt rt sessionDuration then grace.session_seam.runtime_defaultSessionDuration rt else sessionDuration))).

(* Operation 50: [Issue] MUST give the session the principal reference the call carries. *)
Definition operation_50 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (principalRef : string) (credentialId : string) (issuedByRef : string) (sessionDuration : Z),
    (* an admitted call *)
    (* not Operation 4: principal reference EQUALS blank *)
    grace.session_seam.runtime_isBlank rt principalRef = false ->
    (* not Operation 5: issued by reference EQUALS blank *)
    grace.session_seam.runtime_isBlank rt issuedByRef = false ->
    (* not Operation 8: session duration DOES NOT EQUAL blank AND the session duration DOES NOT EXCEED the zero duration *)
    ~ (grace.session_seam.runtime_isBlankInt rt sessionDuration = false /\ (sessionDuration <= 0)%Z) ->
    (* not Operation 55: a supplied session duration is malformed *)
    grace.session_seam.runtime_isMalformedInt rt sessionDuration = false ->
    (* not Operation 66: credential id EQUALS blank *)
    grace.session_seam.runtime_isBlank rt credentialId = false ->
    (* not String 7: a string input EXCEEDS the maximum length *)
    ((Z.of_nat (String.length principalRef) <= (grace.session_seam.runtime_maximumLength rt))%Z) /\ ((Z.of_nat (String.length credentialId) <= (grace.session_seam.runtime_maximumLength rt))%Z) /\ ((Z.of_nat (String.length issuedByRef) <= (grace.session_seam.runtime_maximumLength rt))%Z) ->
    (* not Execution Contract Input 3: the principal ref is malformed OR the credential id is malformed OR the issued by ref is malformed *)
    grace.session_seam.runtime_isMalformed rt principalRef = false ->
    grace.session_seam.runtime_isMalformed rt credentialId = false ->
    grace.session_seam.runtime_isMalformed rt issuedByRef = false ->
    exists out : grace.session_seam.IssueOutcome,
      grace.session_service.issue rt reads principalRef credentialId issuedByRef sessionDuration = inr out /\
      (* Operation 50: every session the call writes carries the principal reference it is given, and it writes one at least *)
      (exists w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.issueOutcome_writes out)) /\
      (forall w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.issueOutcome_writes out) -> grace.session.session_principalRef w = principalRef).

(* Operation 51: [Issue] MUST give the session the issued by reference the call carries. *)
Definition operation_51 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (principalRef : string) (credentialId : string) (issuedByRef : string) (sessionDuration : Z),
    (* an admitted call *)
    (* not Operation 4: principal reference EQUALS blank *)
    grace.session_seam.runtime_isBlank rt principalRef = false ->
    (* not Operation 5: issued by reference EQUALS blank *)
    grace.session_seam.runtime_isBlank rt issuedByRef = false ->
    (* not Operation 8: session duration DOES NOT EQUAL blank AND the session duration DOES NOT EXCEED the zero duration *)
    ~ (grace.session_seam.runtime_isBlankInt rt sessionDuration = false /\ (sessionDuration <= 0)%Z) ->
    (* not Operation 55: a supplied session duration is malformed *)
    grace.session_seam.runtime_isMalformedInt rt sessionDuration = false ->
    (* not Operation 66: credential id EQUALS blank *)
    grace.session_seam.runtime_isBlank rt credentialId = false ->
    (* not String 7: a string input EXCEEDS the maximum length *)
    ((Z.of_nat (String.length principalRef) <= (grace.session_seam.runtime_maximumLength rt))%Z) /\ ((Z.of_nat (String.length credentialId) <= (grace.session_seam.runtime_maximumLength rt))%Z) /\ ((Z.of_nat (String.length issuedByRef) <= (grace.session_seam.runtime_maximumLength rt))%Z) ->
    (* not Execution Contract Input 3: the principal ref is malformed OR the credential id is malformed OR the issued by ref is malformed *)
    grace.session_seam.runtime_isMalformed rt principalRef = false ->
    grace.session_seam.runtime_isMalformed rt credentialId = false ->
    grace.session_seam.runtime_isMalformed rt issuedByRef = false ->
    exists out : grace.session_seam.IssueOutcome,
      grace.session_service.issue rt reads principalRef credentialId issuedByRef sessionDuration = inr out /\
      (* Operation 51: every session the call writes carries the issued by reference it is given, and it writes one at least *)
      (exists w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.issueOutcome_writes out)) /\
      (forall w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.issueOutcome_writes out) -> grace.session.session_issuedByRef w = issuedByRef).

(* Operation 58: [Issue] MUST give the session the session token digest of the session token the host allocates (Identity 3, Capability requirement 12). *)
Definition operation_58 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (principalRef : string) (credentialId : string) (issuedByRef : string) (sessionDuration : Z),
    (* an admitted call *)
    (* not Operation 4: principal reference EQUALS blank *)
    grace.session_seam.runtime_isBlank rt principalRef = false ->
    (* not Operation 5: issued by reference EQUALS blank *)
    grace.session_seam.runtime_isBlank rt issuedByRef = false ->
    (* not Operation 8: session duration DOES NOT EQUAL blank AND the session duration DOES NOT EXCEED the zero duration *)
    ~ (grace.session_seam.runtime_isBlankInt rt sessionDuration = false /\ (sessionDuration <= 0)%Z) ->
    (* not Operation 55: a supplied session duration is malformed *)
    grace.session_seam.runtime_isMalformedInt rt sessionDuration = false ->
    (* not Operation 66: credential id EQUALS blank *)
    grace.session_seam.runtime_isBlank rt credentialId = false ->
    (* not String 7: a string input EXCEEDS the maximum length *)
    ((Z.of_nat (String.length principalRef) <= (grace.session_seam.runtime_maximumLength rt))%Z) /\ ((Z.of_nat (String.length credentialId) <= (grace.session_seam.runtime_maximumLength rt))%Z) /\ ((Z.of_nat (String.length issuedByRef) <= (grace.session_seam.runtime_maximumLength rt))%Z) ->
    (* not Execution Contract Input 3: the principal ref is malformed OR the credential id is malformed OR the issued by ref is malformed *)
    grace.session_seam.runtime_isMalformed rt principalRef = false ->
    grace.session_seam.runtime_isMalformed rt credentialId = false ->
    grace.session_seam.runtime_isMalformed rt issuedByRef = false ->
    exists out : grace.session_seam.IssueOutcome,
      grace.session_service.issue rt reads principalRef credentialId issuedByRef sessionDuration = inr out /\
      (* Operation 58: every session the call writes carries the session token digest it is given, and it writes one at least *)
      (exists w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.issueOutcome_writes out)) /\
      (forall w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.issueOutcome_writes out) -> grace.session.session_sessionTokenDigest w = (grace.session_seam.read_allocatedSessionTokenDigest reads)).

(* Operation 62: [Issue] MUST give the session the session id the host allocated for the call (Identity 13). *)
Definition operation_62 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (principalRef : string) (credentialId : string) (issuedByRef : string) (sessionDuration : Z),
    (* an admitted call *)
    (* not Operation 4: principal reference EQUALS blank *)
    grace.session_seam.runtime_isBlank rt principalRef = false ->
    (* not Operation 5: issued by reference EQUALS blank *)
    grace.session_seam.runtime_isBlank rt issuedByRef = false ->
    (* not Operation 8: session duration DOES NOT EQUAL blank AND the session duration DOES NOT EXCEED the zero duration *)
    ~ (grace.session_seam.runtime_isBlankInt rt sessionDuration = false /\ (sessionDuration <= 0)%Z) ->
    (* not Operation 55: a supplied session duration is malformed *)
    grace.session_seam.runtime_isMalformedInt rt sessionDuration = false ->
    (* not Operation 66: credential id EQUALS blank *)
    grace.session_seam.runtime_isBlank rt credentialId = false ->
    (* not String 7: a string input EXCEEDS the maximum length *)
    ((Z.of_nat (String.length principalRef) <= (grace.session_seam.runtime_maximumLength rt))%Z) /\ ((Z.of_nat (String.length credentialId) <= (grace.session_seam.runtime_maximumLength rt))%Z) /\ ((Z.of_nat (String.length issuedByRef) <= (grace.session_seam.runtime_maximumLength rt))%Z) ->
    (* not Execution Contract Input 3: the principal ref is malformed OR the credential id is malformed OR the issued by ref is malformed *)
    grace.session_seam.runtime_isMalformed rt principalRef = false ->
    grace.session_seam.runtime_isMalformed rt credentialId = false ->
    grace.session_seam.runtime_isMalformed rt issuedByRef = false ->
    exists out : grace.session_seam.IssueOutcome,
      grace.session_service.issue rt reads principalRef credentialId issuedByRef sessionDuration = inr out /\
      (* Operation 62: every session the call writes carries the session id it is given, and it writes one at least *)
      (exists w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.issueOutcome_writes out)) /\
      (forall w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.issueOutcome_writes out) -> grace.session.session_sessionId w = (grace.session_seam.read_allocatedSessionId reads)).

(* Operation 67: [Issue] MUST give the session the credential id the call carries. *)
Definition operation_67 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (principalRef : string) (credentialId : string) (issuedByRef : string) (sessionDuration : Z),
    (* an admitted call *)
    (* not Operation 4: principal reference EQUALS blank *)
    grace.session_seam.runtime_isBlank rt principalRef = false ->
    (* not Operation 5: issued by reference EQUALS blank *)
    grace.session_seam.runtime_isBlank rt issuedByRef = false ->
    (* not Operation 8: session duration DOES NOT EQUAL blank AND the session duration DOES NOT EXCEED the zero duration *)
    ~ (grace.session_seam.runtime_isBlankInt rt sessionDuration = false /\ (sessionDuration <= 0)%Z) ->
    (* not Operation 55: a supplied session duration is malformed *)
    grace.session_seam.runtime_isMalformedInt rt sessionDuration = false ->
    (* not Operation 66: credential id EQUALS blank *)
    grace.session_seam.runtime_isBlank rt credentialId = false ->
    (* not String 7: a string input EXCEEDS the maximum length *)
    ((Z.of_nat (String.length principalRef) <= (grace.session_seam.runtime_maximumLength rt))%Z) /\ ((Z.of_nat (String.length credentialId) <= (grace.session_seam.runtime_maximumLength rt))%Z) /\ ((Z.of_nat (String.length issuedByRef) <= (grace.session_seam.runtime_maximumLength rt))%Z) ->
    (* not Execution Contract Input 3: the principal ref is malformed OR the credential id is malformed OR the issued by ref is malformed *)
    grace.session_seam.runtime_isMalformed rt principalRef = false ->
    grace.session_seam.runtime_isMalformed rt credentialId = false ->
    grace.session_seam.runtime_isMalformed rt issuedByRef = false ->
    exists out : grace.session_seam.IssueOutcome,
      grace.session_service.issue rt reads principalRef credentialId issuedByRef sessionDuration = inr out /\
      (* Operation 67: every session the call writes carries the credential id it is given, and it writes one at least *)
      (exists w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.issueOutcome_writes out)) /\
      (forall w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.issueOutcome_writes out) -> grace.session.session_credentialId w = credentialId).

(* Operation 28: [Revoke] MUST stand the session in revoked. *)
Definition operation_28 : Prop :=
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
      (* Operation 28: every session the call writes stands in revoked, and it writes one at least *)
      (exists w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.revokeOutcome_writes out)) /\
      (forall w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.revokeOutcome_writes out) -> grace.session.session_status w = (grace.session.SessionState_Revoked tt)).

(* Operation 29: [Revoke] MUST stamp revocation instant from the injected now. *)
Definition operation_29 : Prop :=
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
      (* Operation 29: every session the call writes carries the revocation instant it is given, and it writes one at least *)
      (exists w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.revokeOutcome_writes out)) /\
      (forall w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.revokeOutcome_writes out) -> grace.session.session_revokedAt w = Some (grace.session_seam.read_now reads)).

(* Operation 30: [Revoke] MUST give the session the revoked by reference the call carries. *)
Definition operation_30 : Prop :=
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
      (* Operation 30: every session the call writes carries the revoked by reference it is given, and it writes one at least *)
      (exists w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.revokeOutcome_writes out)) /\
      (forall w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.revokeOutcome_writes out) -> grace.session.session_revokedByRef w = Some (revokedByRef)).

(* Operation 31: [Revoke] MUST give the session the reason the call carries as the revocation reason. *)
Definition operation_31 : Prop :=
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
      (* Operation 31: every session the call writes carries the revocation reason it is given, and it writes one at least *)
      (exists w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.revokeOutcome_writes out)) /\
      (forall w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.revokeOutcome_writes out) -> grace.session.session_revocationReason w = Some (reason)).

(* Operation 68: [Revoke Sessions For Credential] MUST stand in revoked EVERY active session that carries the credential id. *)
Definition operation_68 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (credentialId : string),
    (* an admitted call *)
    (* not Operation 74: no active session carries the credential id *)
    (exists o : grace.session.Session, In o (grace.session_seam.read_sessions reads) /\ grace.session.session_credentialId o = credentialId /\ grace.session.session_status o = (grace.session.SessionState_Active tt)) ->
    exists out : grace.session_seam.RevokeSessionsForCredentialOutcome,
      grace.session_service.revokeSessionsForCredential rt reads credentialId = inr out /\
      (* Operation 68: every session the call writes stands in revoked, and it writes one at least *)
      (exists w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.revokeSessionsForCredentialOutcome_writes out)) /\
      (forall w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.revokeSessionsForCredentialOutcome_writes out) -> grace.session.session_status w = (grace.session.SessionState_Revoked tt)).
