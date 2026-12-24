(* Generated from library/atoms/session.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST NOT <verb>`, about the function Hydra's coder
   printed (grace.session_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.session grace.session_seam grace.session_service.

(* Identity 14: [Issue] MUST NOT take a session id from the business caller. *)
Definition identity_14 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (principalRef : string) (credentialId : string) (issuedByRef : string) (sessionDuration : Z) (principalRef' : string) (credentialId' : string) (issuedByRef' : string) (sessionDuration' : Z),
    (* two calls on one read, each carrying any inputs *)
    match grace.session_service.issue rt reads principalRef credentialId issuedByRef sessionDuration, grace.session_service.issue rt reads principalRef' credentialId' issuedByRef' sessionDuration' with
    | inr out, inr out' => (* Identity 14: every session the two calls write carries one session id, whatever each carries *)
        forall w w' : grace.session_seam.Write, In w (grace.session_seam.issueOutcome_writes out) -> In w' (grace.session_seam.issueOutcome_writes out') ->
        match w, w' with grace.session_seam.Write_Record r, grace.session_seam.Write_Record r' => grace.session.session_sessionId r = grace.session.session_sessionId r' | _, _ => True end
    | _, _ => True
    end.

(* Operation 20: [Validate] MUST NOT write. *)
Definition operation_20 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (sessionTokenDigest : string),
    (* every call *)
    match grace.session_service.validate rt reads sessionTokenDigest with
    | inr out => (* Operation 20: the call writes nothing *)
        grace.session_seam.validateOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 74: IF no active session carries the credential id THEN [Revoke Sessions For Credential] MUST NOT write. *)
Definition operation_74 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (credentialId : string),
    (* every call *)
    (* Operation 74: no active session carries the credential id *)
    ~ (exists o : grace.session.Session, In o (grace.session_seam.read_sessions reads) /\ grace.session.session_credentialId o = credentialId /\ grace.session.session_status o = (grace.session.SessionState_Active tt)) ->
    match grace.session_service.revokeSessionsForCredential rt reads credentialId with
    | inr out => (* Operation 74: the call writes nothing *)
        grace.session_seam.revokeSessionsForCredentialOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 39: [Read] MUST NOT write. *)
Definition operation_39 : Prop :=
  forall (rt : grace.session_seam.Runtime) (reads : grace.session_seam.Read) (filter : grace.session_seam.Filter),
    (* every call *)
    match grace.session_service.read rt reads filter with
    | inr out => (* Operation 39: the call writes nothing *)
        grace.session_seam.readOutcome_writes out = nil
    | inl _ => True
    end.
