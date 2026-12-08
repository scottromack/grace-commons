(* Generated from library/atoms/session.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST NOT <verb>`, about the function Hydra's coder
   printed (grace.session_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.session grace.session_seam grace.session_service.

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
