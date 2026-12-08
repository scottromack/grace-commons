(* Generated from library/atoms/profile.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `IF <condition> THEN [Action] MUST answer <refusal>`, about the function Hydra's coder
   printed (grace.profile_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.profile grace.profile_seam grace.profile_service.

(* Operation 1, for [Create]: IF the actor id EQUALS blank THEN [Create], [Set User Name] and [Destroy] MUST answer invalid-actor. *)
Definition operation_1_create : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (email : string) (userName : string),
    (* not Execution Contract Input 3: the actor id is malformed OR the email is malformed OR the user name is malformed *)
    grace.profile_seam.runtime_isMalformed rt actorId = false ->
    grace.profile_seam.runtime_isMalformed rt email = false ->
    grace.profile_seam.runtime_isMalformed rt userName = false ->
    (* Operation 1: the actor id EQUALS blank *)
    grace.profile_seam.runtime_isBlank rt actorId = true ->
    grace.profile_service.create rt reads actorId email userName = inl (grace.profile_seam.CreateRejection_InvalidActor tt).

(* Operation 1, for [Set User Name]: IF the actor id EQUALS blank THEN [Create], [Set User Name] and [Destroy] MUST answer invalid-actor. *)
Definition operation_1_set_user_name : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (userName : string),
    (* not Execution Contract Input 3: the actor id is malformed OR the user name is malformed *)
    grace.profile_seam.runtime_isMalformed rt actorId = false ->
    grace.profile_seam.runtime_isMalformed rt userName = false ->
    (* Operation 1: the actor id EQUALS blank *)
    grace.profile_seam.runtime_isBlank rt actorId = true ->
    grace.profile_service.setUserName rt reads actorId userName = inl (grace.profile_seam.SetUserNameRejection_InvalidActor tt).

(* Operation 1, for [Destroy]: IF the actor id EQUALS blank THEN [Create], [Set User Name] and [Destroy] MUST answer invalid-actor. *)
Definition operation_1_destroy : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string),
    (* not Execution Contract Input 3: the actor id is malformed *)
    grace.profile_seam.runtime_isMalformed rt actorId = false ->
    (* Operation 1: the actor id EQUALS blank *)
    grace.profile_seam.runtime_isBlank rt actorId = true ->
    grace.profile_service.destroy rt reads actorId = inl (grace.profile_seam.DestroyRejection_InvalidActor tt).

(* Operation 2: IF the normalized email IS NOT IN the valid emails OR the normalized email EXCEEDS the email cap THEN [Create] MUST answer invalid-email. *)
Definition operation_2 : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (email : string) (userName : string),
    (* not Execution Contract Input 3: the actor id is malformed OR the email is malformed OR the user name is malformed *)
    grace.profile_seam.runtime_isMalformed rt actorId = false ->
    grace.profile_seam.runtime_isMalformed rt email = false ->
    grace.profile_seam.runtime_isMalformed rt userName = false ->
    (* not Operation 1: the actor id EQUALS blank *)
    grace.profile_seam.runtime_isBlank rt actorId = false ->
    (* Operation 2: the normalized email IS NOT IN the valid emails OR the normalized email EXCEEDS the email cap *)
    (grace.profile_seam.runtime_inValidEmails rt (grace.profile_seam.runtime_normalizeEmail rt email) = false \/ (Z.of_nat (String.length (grace.profile_seam.runtime_normalizeEmail rt email)) > (grace.profile_seam.runtime_emailCap rt))%Z) ->
    grace.profile_service.create rt reads actorId email userName = inl (grace.profile_seam.CreateRejection_InvalidEmail tt).

(* Operation 3, for [Create]: IF the trimmed user name EXCEEDS the user name cap THEN [Create] and [Set User Name] MUST answer invalid-user-name. *)
Definition operation_3_create : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (email : string) (userName : string),
    (* not Execution Contract Input 3: the actor id is malformed OR the email is malformed OR the user name is malformed *)
    grace.profile_seam.runtime_isMalformed rt actorId = false ->
    grace.profile_seam.runtime_isMalformed rt email = false ->
    grace.profile_seam.runtime_isMalformed rt userName = false ->
    (* not Operation 1: the actor id EQUALS blank *)
    grace.profile_seam.runtime_isBlank rt actorId = false ->
    (* not Operation 2: the normalized email IS NOT IN the valid emails OR the normalized email EXCEEDS the email cap *)
    grace.profile_seam.runtime_inValidEmails rt (grace.profile_seam.runtime_normalizeEmail rt email) = true ->
    (Z.of_nat (String.length (grace.profile_seam.runtime_normalizeEmail rt email)) <= (grace.profile_seam.runtime_emailCap rt))%Z ->
    (* Operation 3: the trimmed user name EXCEEDS the user name cap *)
    (Z.of_nat (String.length (grace.profile_seam.runtime_trim rt userName)) > (grace.profile_seam.runtime_userNameCap rt))%Z ->
    grace.profile_service.create rt reads actorId email userName = inl (grace.profile_seam.CreateRejection_InvalidUserName tt).

(* Operation 3, for [Set User Name]: IF the trimmed user name EXCEEDS the user name cap THEN [Create] and [Set User Name] MUST answer invalid-user-name. *)
Definition operation_3_set_user_name : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (userName : string),
    (* not Execution Contract Input 3: the actor id is malformed OR the user name is malformed *)
    grace.profile_seam.runtime_isMalformed rt actorId = false ->
    grace.profile_seam.runtime_isMalformed rt userName = false ->
    (* not Operation 1: the actor id EQUALS blank *)
    grace.profile_seam.runtime_isBlank rt actorId = false ->
    (* Operation 3: the trimmed user name EXCEEDS the user name cap *)
    (Z.of_nat (String.length (grace.profile_seam.runtime_trim rt userName)) > (grace.profile_seam.runtime_userNameCap rt))%Z ->
    grace.profile_service.setUserName rt reads actorId userName = inl (grace.profile_seam.SetUserNameRejection_InvalidUserName tt).

(* Operation 4: IF a profile carries the actor id as the profile's owner THEN [Create] MUST answer profile-exists. *)
Definition operation_4 : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (email : string) (userName : string),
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
    (* Operation 4: a profile carries the actor id as the profile's owner *)
    (exists o : grace.profile.Profile, In o (grace.profile_seam.read_profiles reads) /\ grace.profile.profile_actorId o = actorId) ->
    grace.profile_service.create rt reads actorId email userName = inl (grace.profile_seam.CreateRejection_ProfileExists tt).

(* Operation 5: IF a profile carries the normalized email THEN [Create] MUST answer email-taken. *)
Definition operation_5 : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (email : string) (userName : string),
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
    (* Operation 5: a profile carries the normalized email *)
    (exists o : grace.profile.Profile, In o (grace.profile_seam.read_profiles reads) /\ grace.profile.profile_email o = (grace.profile_seam.runtime_normalizeEmail rt email)) ->
    grace.profile_service.create rt reads actorId email userName = inl (grace.profile_seam.CreateRejection_EmailTaken tt).

(* Operation 10: IF no profile carries the actor id as the profile's owner THEN [Set User Name] MUST answer unknown-profile. *)
Definition operation_10 : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (userName : string),
    (* not Execution Contract Input 3: the actor id is malformed OR the user name is malformed *)
    grace.profile_seam.runtime_isMalformed rt actorId = false ->
    grace.profile_seam.runtime_isMalformed rt userName = false ->
    (* not Operation 1: the actor id EQUALS blank *)
    grace.profile_seam.runtime_isBlank rt actorId = false ->
    (* not Operation 3: the trimmed user name EXCEEDS the user name cap *)
    (Z.of_nat (String.length (grace.profile_seam.runtime_trim rt userName)) <= (grace.profile_seam.runtime_userNameCap rt))%Z ->
    (* Operation 10: no profile carries the actor id as the profile's owner *)
    ~ (exists o : grace.profile.Profile, In o (grace.profile_seam.read_profiles reads) /\ grace.profile.profile_actorId o = actorId) ->
    grace.profile_service.setUserName rt reads actorId userName = inl (grace.profile_seam.SetUserNameRejection_UnknownProfile tt).
