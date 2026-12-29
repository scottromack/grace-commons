(* Generated from library/atoms/session.idd by tools/grace/rocq_statements.py: one statement for each invariant
   read as a property of one read, and each action that writes, of the form `IF <invariant> holds of the read THEN it holds of the read after the call's writes`,
   about the function Hydra's coder printed (grace.session_service). Never edited: a statement changes only when its rule
   or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.session grace.session_seam grace.session_service.

(* The read after a call's writes, as the store keeps them (demos/todo/store/store.sdd: a put stands the
   record under its key in place of any record the key named, a remove takes out the record the key names;
   Database 4 and 6): a record write puts, a take out removes, a row of another of the atom's tables puts
   under its own key, and an append is the journal's, no record of the read. *)
Definition put_sessions (rs : list (grace.session.Session)) (w : grace.session_seam.Write) : list (grace.session.Session) :=
  match w with
  | grace.session_seam.Write_Record r => r :: List.filter (fun o => negb (String.eqb (grace.session.session_sessionTokenDigest o) (grace.session.session_sessionTokenDigest r))) rs
  | grace.session_seam.Write_TakeOut k => List.filter (fun o => negb (String.eqb (grace.session.session_sessionTokenDigest o) k)) rs
  | _ => rs
  end.
Definition after (r : grace.session_seam.Read) (ws : list grace.session_seam.Write) : grace.session_seam.Read :=
  grace.session_seam.Build_Read (grace.session_seam.read_now r) (grace.session_seam.read_allocatedSessionTokenDigest r) (grace.session_seam.read_allocatedSessionId r) (List.fold_left put_sessions ws (grace.session_seam.read_sessions r)).

(* Identity 5: The atom MUST NOT reuse a session token digest. *)
Definition identity_5 (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) : Prop :=
  forall a b : grace.session.Session, In a (grace.session_seam.read_sessions reads) -> In b (grace.session_seam.read_sessions reads) -> grace.session.session_sessionTokenDigest a = grace.session.session_sessionTokenDigest b -> a = b.

(* Invariant 7.1: Two sessions MUST NOT share a session token digest. *)
Definition invariant_7_1 (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) : Prop :=
  forall a b : grace.session.Session, In a (grace.session_seam.read_sessions reads) -> In b (grace.session_seam.read_sessions reads) -> grace.session.session_sessionTokenDigest a = grace.session.session_sessionTokenDigest b -> a = b.

(* Invariant 7.3: Two sessions MUST NOT share a session id. *)
Definition invariant_7_3 (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) : Prop :=
  forall a b : grace.session.Session, In a (grace.session_seam.read_sessions reads) -> In b (grace.session_seam.read_sessions reads) -> grace.session.session_sessionId a = grace.session.session_sessionId b -> a = b.

(* Identity 5, kept by [Issue]: The atom MUST NOT reuse a session token digest. *)
Definition identity_5_kept_by_issue : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (principalRef : string) (credentialId : string) (issuedByRef : string) (sessionDuration : Z) (out : grace.session_seam.IssueOutcome),
    (* the invariant holds of the read *)
    identity_5 rt reads ->
    grace.session_service.issue rt reads principalRef credentialId issuedByRef sessionDuration = inr out ->
    (* it holds of the read after the call's writes *)
    identity_5 rt (after reads (grace.session_seam.issueOutcome_writes out)).

(* Identity 5, kept by [Revoke]: The atom MUST NOT reuse a session token digest. *)
Definition identity_5_kept_by_revoke : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (sessionTokenDigest : string) (revokedByRef : string) (reason : string) (out : grace.session_seam.RevokeOutcome),
    (* the invariant holds of the read *)
    identity_5 rt reads ->
    grace.session_service.revoke rt reads sessionTokenDigest revokedByRef reason = inr out ->
    (* it holds of the read after the call's writes *)
    identity_5 rt (after reads (grace.session_seam.revokeOutcome_writes out)).

(* Identity 5, kept by [Revoke Sessions For Credential]: The atom MUST NOT reuse a session token digest. *)
Definition identity_5_kept_by_revoke_sessions_for_credential : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (credentialId : string) (out : grace.session_seam.RevokeSessionsForCredentialOutcome),
    (* the invariant holds of the read *)
    identity_5 rt reads ->
    grace.session_service.revokeSessionsForCredential rt reads credentialId = inr out ->
    (* it holds of the read after the call's writes *)
    identity_5 rt (after reads (grace.session_seam.revokeSessionsForCredentialOutcome_writes out)).

(* Invariant 7.1, kept by [Issue]: Two sessions MUST NOT share a session token digest. *)
Definition invariant_7_1_kept_by_issue : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (principalRef : string) (credentialId : string) (issuedByRef : string) (sessionDuration : Z) (out : grace.session_seam.IssueOutcome),
    (* the invariant holds of the read *)
    invariant_7_1 rt reads ->
    grace.session_service.issue rt reads principalRef credentialId issuedByRef sessionDuration = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_1 rt (after reads (grace.session_seam.issueOutcome_writes out)).

(* Invariant 7.1, kept by [Revoke]: Two sessions MUST NOT share a session token digest. *)
Definition invariant_7_1_kept_by_revoke : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (sessionTokenDigest : string) (revokedByRef : string) (reason : string) (out : grace.session_seam.RevokeOutcome),
    (* the invariant holds of the read *)
    invariant_7_1 rt reads ->
    grace.session_service.revoke rt reads sessionTokenDigest revokedByRef reason = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_1 rt (after reads (grace.session_seam.revokeOutcome_writes out)).

(* Invariant 7.1, kept by [Revoke Sessions For Credential]: Two sessions MUST NOT share a session token digest. *)
Definition invariant_7_1_kept_by_revoke_sessions_for_credential : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (credentialId : string) (out : grace.session_seam.RevokeSessionsForCredentialOutcome),
    (* the invariant holds of the read *)
    invariant_7_1 rt reads ->
    grace.session_service.revokeSessionsForCredential rt reads credentialId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_1 rt (after reads (grace.session_seam.revokeSessionsForCredentialOutcome_writes out)).

(* Invariant 7.3, kept by [Issue]: Two sessions MUST NOT share a session id. *)
Definition invariant_7_3_kept_by_issue : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (principalRef : string) (credentialId : string) (issuedByRef : string) (sessionDuration : Z) (out : grace.session_seam.IssueOutcome),
    (* the invariant holds of the read *)
    invariant_7_3 rt reads ->
    (* Capability requirement 14: the host supplies a session id no session has carried *)
    Forall (fun r : grace.session.Session => grace.session.session_sessionId r <> grace.session_seam.read_allocatedSessionId reads) (grace.session_seam.read_sessions reads) ->
    grace.session_service.issue rt reads principalRef credentialId issuedByRef sessionDuration = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_3 rt (after reads (grace.session_seam.issueOutcome_writes out)).

(* Invariant 7.3, kept by [Revoke]: Two sessions MUST NOT share a session id. *)
Definition invariant_7_3_kept_by_revoke : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (sessionTokenDigest : string) (revokedByRef : string) (reason : string) (out : grace.session_seam.RevokeOutcome),
    (* the invariant holds of the read *)
    invariant_7_3 rt reads ->
    grace.session_service.revoke rt reads sessionTokenDigest revokedByRef reason = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_3 rt (after reads (grace.session_seam.revokeOutcome_writes out)).

(* Invariant 7.3, kept by [Revoke Sessions For Credential]: Two sessions MUST NOT share a session id. *)
Definition invariant_7_3_kept_by_revoke_sessions_for_credential : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (credentialId : string) (out : grace.session_seam.RevokeSessionsForCredentialOutcome),
    (* the invariant holds of the read *)
    invariant_7_3 rt reads ->
    grace.session_service.revokeSessionsForCredential rt reads credentialId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_3 rt (after reads (grace.session_seam.revokeSessionsForCredentialOutcome_writes out)).

(* Invariant 1.1, of [Revoke]: A recorded session's session token digest, principal reference, credential id, issued by reference, issuance instant and expiry instant MUST NOT change. *)
Definition invariant_1_1_unchanging_revoke : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (sessionTokenDigest : string) (revokedByRef : string) (reason : string) (before after : list grace.session.Session) (session : grace.session.Session) (out : grace.session_seam.RevokeOutcome),
    (* the session the call addresses: the first of the read's sessions that carries the session token digest the call carries *)
    grace.session_seam.read_sessions reads = before ++ session :: after ->
    Forall (fun r : grace.session.Session => grace.session.session_sessionTokenDigest r <> sessionTokenDigest) before ->
    grace.session.session_sessionTokenDigest session = sessionTokenDigest ->
    grace.session_service.revoke rt reads sessionTokenDigest revokedByRef reason = inr out ->
    (* every session the call writes carries the addressed one's value of each field *)
    forall w : grace.session.Session, In (grace.session_seam.Write_Record w) (grace.session_seam.revokeOutcome_writes out) -> grace.session.session_sessionTokenDigest w = grace.session.session_sessionTokenDigest session /\ grace.session.session_principalRef w = grace.session.session_principalRef session /\ grace.session.session_credentialId w = grace.session.session_credentialId session /\ grace.session.session_issuedByRef w = grace.session.session_issuedByRef session /\ grace.session.session_issuedAt w = grace.session.session_issuedAt session /\ grace.session.session_expiresAt w = grace.session.session_expiresAt session.
