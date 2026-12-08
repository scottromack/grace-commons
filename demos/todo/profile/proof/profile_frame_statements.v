(* Generated from library/atoms/profile.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST NOT <verb>`, about the function Hydra's coder
   printed (grace.profile_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.profile grace.profile_seam grace.profile_service.

(* Operation 13: IF the trimmed user name EQUALS the profile's user name THEN [Set User Name] MUST NOT write. *)
Definition operation_13 : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (userName : string) (before after : list grace.profile.Profile) (profile : grace.profile.Profile),
    (* every call *)
    (* the profile the call addresses: the first of the read's profiles that carries the owner the call carries *)
    grace.profile_seam.read_profiles reads = before ++ profile :: after ->
    Forall (fun r : grace.profile.Profile => grace.profile.profile_actorId r <> actorId) before ->
    grace.profile.profile_actorId profile = actorId ->
    (* Operation 13: the trimmed user name EQUALS the profile's user name *)
    (Some (grace.profile_seam.runtime_trim rt userName)) = grace.profile.profile_userName profile ->
    match grace.profile_service.setUserName rt reads actorId userName with
    | inr out => (* Operation 13: the call writes nothing *)
        grace.profile_seam.setUserNameOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 23: IF the trimmed user name EQUALS blank AND the profile carries no user name THEN [Set User Name] MUST NOT write. *)
Definition operation_23 : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (userName : string) (before after : list grace.profile.Profile) (profile : grace.profile.Profile),
    (* every call *)
    (* the profile the call addresses: the first of the read's profiles that carries the owner the call carries *)
    grace.profile_seam.read_profiles reads = before ++ profile :: after ->
    Forall (fun r : grace.profile.Profile => grace.profile.profile_actorId r <> actorId) before ->
    grace.profile.profile_actorId profile = actorId ->
    (* Operation 23: the trimmed user name EQUALS blank AND the profile carries no user name *)
    grace.profile_seam.runtime_isBlank rt (grace.profile_seam.runtime_trim rt userName) = true ->
    grace.profile.profile_userName profile = None ->
    match grace.profile_service.setUserName rt reads actorId userName with
    | inr out => (* Operation 23: the call writes nothing *)
        grace.profile_seam.setUserNameOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 17: [Read Profile] MUST NOT write. *)
Definition operation_17 : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string),
    (* every call *)
    match grace.profile_service.readProfile rt reads actorId with
    | inr out => (* Operation 17: the call writes nothing *)
        grace.profile_seam.readProfileOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 20: [Find By Email] MUST NOT write. *)
Definition operation_20 : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (email : string),
    (* every call *)
    match grace.profile_service.findByEmail rt reads email with
    | inr out => (* Operation 20: the call writes nothing *)
        grace.profile_seam.findByEmailOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 22: IF no profile carries the actor id as the profile's owner THEN [Destroy] MUST NOT write. *)
Definition operation_22 : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string),
    (* every call *)
    (* Operation 22: no profile carries the actor id as the profile's owner *)
    ~ (exists o : grace.profile.Profile, In o (grace.profile_seam.read_profiles reads) /\ grace.profile.profile_actorId o = actorId) ->
    match grace.profile_service.destroy rt reads actorId with
    | inr out => (* Operation 22: the call writes nothing *)
        grace.profile_seam.destroyOutcome_writes out = nil
    | inl _ => True
    end.
