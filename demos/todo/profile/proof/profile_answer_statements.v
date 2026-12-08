(* Generated from library/atoms/profile.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST answer <its answer or fields>`, about the function Hydra's coder
   printed (grace.profile_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.profile grace.profile_seam grace.profile_service.

(* Operation 9: [Create] MUST answer ok. *)
Definition operation_9 : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (email : string) (userName : string),
    (* an admitted call *)
    (* not Execution Contract Input 3: the actor id is malformed OR the email is malformed OR the user name is malformed *)
    grace.profile_seam.runtime_isMalformed rt actorId = false ->
    grace.profile_seam.runtime_isMalformed rt email = false ->
    grace.profile_seam.runtime_isMalformed rt userName = false ->
    (* not Operation 1: the actor id EQUALS blank *)
    grace.profile_seam.runtime_isBlank rt actorId = false ->
    (* not Operation 2: the normalized email IS NOT IN the valid emails OR the normalized email EXCEEDS the email cap *)
    grace.profile_seam.runtime_inValidEmails rt (grace.profile_seam.runtime_normalizeEmail rt email) = true ->
    (Z.of_nat (String.length (grace.profile_seam.runtime_normalizeEmail rt email)) <= (grace.profile_seam.runtime_emailCap rt))%Z ->
    (* not Operation 3: the trimmed user name EXCEEDS the user name cap *)
    (Z.of_nat (String.length (grace.profile_seam.runtime_trim rt userName)) <= (grace.profile_seam.runtime_userNameCap rt))%Z ->
    (* not Operation 4: a profile carries the actor id as the profile's owner *)
    ~ (exists o : grace.profile.Profile, In o (grace.profile_seam.read_profiles reads) /\ grace.profile.profile_actorId o = actorId) ->
    (* not Operation 5: a profile carries the normalized email *)
    ~ (exists o : grace.profile.Profile, In o (grace.profile_seam.read_profiles reads) /\ grace.profile.profile_email o = (grace.profile_seam.runtime_normalizeEmail rt email)) ->
    exists out : grace.profile_seam.CreateOutcome,
      grace.profile_service.create rt reads actorId email userName = inr out /\
      (* Operation 9: the call answers ok *)
      grace.profile_seam.createOutcome_answer out = "ok"%string.

(* Operation 14: [Set User Name] MUST answer ok. *)
Definition operation_14 : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (userName : string),
    (* an admitted call *)
    (* not Execution Contract Input 3: the actor id is malformed OR the user name is malformed *)
    grace.profile_seam.runtime_isMalformed rt actorId = false ->
    grace.profile_seam.runtime_isMalformed rt userName = false ->
    (* not Operation 1: the actor id EQUALS blank *)
    grace.profile_seam.runtime_isBlank rt actorId = false ->
    (* not Operation 3: the trimmed user name EXCEEDS the user name cap *)
    (Z.of_nat (String.length (grace.profile_seam.runtime_trim rt userName)) <= (grace.profile_seam.runtime_userNameCap rt))%Z ->
    (* not Operation 10: no profile carries the actor id as the profile's owner *)
    (exists o : grace.profile.Profile, In o (grace.profile_seam.read_profiles reads) /\ grace.profile.profile_actorId o = actorId) ->
    exists out : grace.profile_seam.SetUserNameOutcome,
      grace.profile_service.setUserName rt reads actorId userName = inr out /\
      (* Operation 14: the call answers ok *)
      grace.profile_seam.setUserNameOutcome_answer out = "ok"%string.

(* Operation 15: IF a profile carries the actor id as the profile's owner THEN [Read Profile] MUST answer found, carrying the profile's email, user name, display name AND creation instant. *)
Definition operation_15 : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (before after : list grace.profile.Profile) (profile : grace.profile.Profile),
    (* an admitted call *)
    (* Operation 15: a profile carries the actor id as the profile's owner; the profile the call addresses: the first of the read's profiles that carries the owner the call carries *)
    grace.profile_seam.read_profiles reads = before ++ profile :: after ->
    Forall (fun r : grace.profile.Profile => grace.profile.profile_actorId r <> actorId) before ->
    grace.profile.profile_actorId profile = actorId ->
    exists out : grace.profile_seam.ReadProfileOutcome,
      grace.profile_service.readProfile rt reads actorId = inr out /\
      (* Operation 15: the call answers found, carrying the email, user name, display name, creation instant of the profile the call addresses *)
      grace.profile_seam.readProfileOutcome_answer out = (grace.profile_seam.ReadProfileAnswer_Found (grace.profile_seam.Build_ReadProfileFound (grace.profile.profile_email profile) (grace.profile.profile_userName profile) (match grace.profile.profile_userName profile with Some x => x | None => grace.profile.profile_email profile end) (grace.profile.profile_creationInstant profile))).

(* Operation 16: IF no profile carries the actor id as the profile's owner THEN [Read Profile] MUST answer none. *)
Definition operation_16 : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string),
    (* an admitted call *)
    (* Operation 16: no profile carries the actor id as the profile's owner *)
    ~ (exists o : grace.profile.Profile, In o (grace.profile_seam.read_profiles reads) /\ grace.profile.profile_actorId o = actorId) ->
    exists out : grace.profile_seam.ReadProfileOutcome,
      grace.profile_service.readProfile rt reads actorId = inr out /\
      (* Operation 16: the call answers none *)
      grace.profile_seam.readProfileOutcome_answer out = (grace.profile_seam.ReadProfileAnswer_None tt).

(* Operation 18: IF a profile carries the normalized email THEN [Find By Email] MUST answer found, carrying the profile's owner, user name, display name AND creation instant. *)
Definition operation_18 : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (email : string) (before after : list grace.profile.Profile) (profile : grace.profile.Profile),
    (* an admitted call *)
    (* not Operation 19: the email the call carries is no string *)
    grace.profile_seam.runtime_isMalformed rt email = false ->
    (* Operation 18: a profile carries the normalized email; the profile the call addresses: the first of the read's profiles that carries it *)
    grace.profile_seam.read_profiles reads = before ++ profile :: after ->
    Forall (fun r : grace.profile.Profile => grace.profile.profile_email r <> (grace.profile_seam.runtime_normalizeEmail rt email)) before ->
    grace.profile.profile_email profile = (grace.profile_seam.runtime_normalizeEmail rt email) ->
    exists out : grace.profile_seam.FindByEmailOutcome,
      grace.profile_service.findByEmail rt reads email = inr out /\
      (* Operation 18: the call answers found, carrying the actor id, user name, display name, creation instant of the profile the call addresses *)
      grace.profile_seam.findByEmailOutcome_answer out = (grace.profile_seam.FindByEmailAnswer_Found (grace.profile_seam.Build_FindByEmailFound (grace.profile.profile_actorId profile) (grace.profile.profile_userName profile) (match grace.profile.profile_userName profile with Some x => x | None => grace.profile.profile_email profile end) (grace.profile.profile_creationInstant profile))).

(* Operation 19: IF the email the call carries is no string OR no profile carries the normalized email THEN [Find By Email] MUST answer none. *)
Definition operation_19 : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (email : string),
    (* an admitted call *)
    (* Operation 19: the email the call carries is no string OR no profile carries the normalized email *)
    (grace.profile_seam.runtime_isMalformed rt email = true) \/ (~ (exists o : grace.profile.Profile, In o (grace.profile_seam.read_profiles reads) /\ grace.profile.profile_email o = (grace.profile_seam.runtime_normalizeEmail rt email))) ->
    exists out : grace.profile_seam.FindByEmailOutcome,
      grace.profile_service.findByEmail rt reads email = inr out /\
      (* Operation 19: the call answers none *)
      grace.profile_seam.findByEmailOutcome_answer out = (grace.profile_seam.FindByEmailAnswer_None tt).

(* Operation 21: IF a profile carries the actor id as the profile's owner THEN [Destroy] MUST answer destroyed, carrying the actor id. *)
Definition operation_21 : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (before after : list grace.profile.Profile) (profile : grace.profile.Profile),
    (* an admitted call *)
    (* not Execution Contract Input 3: the actor id is malformed *)
    grace.profile_seam.runtime_isMalformed rt actorId = false ->
    (* not Operation 1: the actor id EQUALS blank *)
    grace.profile_seam.runtime_isBlank rt actorId = false ->
    (* Operation 21: a profile carries the actor id as the profile's owner; the profile the call addresses: the first of the read's profiles that carries the owner the call carries *)
    grace.profile_seam.read_profiles reads = before ++ profile :: after ->
    Forall (fun r : grace.profile.Profile => grace.profile.profile_actorId r <> actorId) before ->
    grace.profile.profile_actorId profile = actorId ->
    exists out : grace.profile_seam.DestroyOutcome,
      grace.profile_service.destroy rt reads actorId = inr out /\
      (* Operation 21: the call answers destroyed, carrying the owner of the profile the call addresses *)
      grace.profile_seam.destroyOutcome_answer out = (grace.profile_seam.DestroyAnswer_Destroyed (grace.profile_seam.Build_DestroyDestroyed (grace.profile.profile_actorId profile))).

(* Operation 24: IF no profile carries the actor id as the profile's owner THEN [Destroy] MUST answer none. *)
Definition operation_24 : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string),
    (* an admitted call *)
    (* not Execution Contract Input 3: the actor id is malformed *)
    grace.profile_seam.runtime_isMalformed rt actorId = false ->
    (* not Operation 1: the actor id EQUALS blank *)
    grace.profile_seam.runtime_isBlank rt actorId = false ->
    (* Operation 24: no profile carries the actor id as the profile's owner *)
    ~ (exists o : grace.profile.Profile, In o (grace.profile_seam.read_profiles reads) /\ grace.profile.profile_actorId o = actorId) ->
    exists out : grace.profile_seam.DestroyOutcome,
      grace.profile_service.destroy rt reads actorId = inr out /\
      (* Operation 24: the call answers none *)
      grace.profile_seam.destroyOutcome_answer out = (grace.profile_seam.DestroyAnswer_None tt).
