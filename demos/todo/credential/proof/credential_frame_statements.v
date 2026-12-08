(* Generated from library/atoms/credential.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST NOT <verb>`, about the function Hydra's coder
   printed (grace.credential_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.credential grace.credential_seam grace.credential_service.

(* Operation 26: [Verify] MUST NOT record a field. *)
Definition operation_26 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialType : string) (presentedMaterial : string),
    (* every call *)
    match grace.credential_service.verify rt reads principalRef credentialType presentedMaterial with
    | inr out => (* Operation 26: the call writes nothing *)
        grace.credential_seam.verifyOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 54: [Read] MUST NOT record a field. *)
Definition operation_54 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (filter : grace.credential_seam.Filter),
    (* every call *)
    match grace.credential_service.read rt reads filter with
    | inr out => (* Operation 54: the call writes nothing *)
        grace.credential_seam.readOutcome_writes out = nil
    | inl _ => True
    end.
