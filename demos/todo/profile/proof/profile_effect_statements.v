(* Generated from library/atoms/profile.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST <effect>`, about the function Hydra's coder
   printed (grace.profile_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.profile grace.profile_seam grace.profile_service.

(* Profile 1: [Create] MUST give the profile the normalized email. *)
Definition profile_1 : Prop :=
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
      (* Profile 1: every profile the call writes carries the email it is given, and it writes one at least *)
      (exists w : grace.profile.Profile, In (grace.profile_seam.Write_Record w) (grace.profile_seam.createOutcome_writes out)) /\
      (forall w : grace.profile.Profile, In (grace.profile_seam.Write_Record w) (grace.profile_seam.createOutcome_writes out) -> grace.profile.profile_email w = (grace.profile_seam.runtime_normalizeEmail rt email)).

(* Profile 2: [Create] MUST stamp the profile's creation instant from the injected now. *)
Definition profile_2 : Prop :=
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
      (* Profile 2: every profile the call writes carries the creation instant it is given, and it writes one at least *)
      (exists w : grace.profile.Profile, In (grace.profile_seam.Write_Record w) (grace.profile_seam.createOutcome_writes out)) /\
      (forall w : grace.profile.Profile, In (grace.profile_seam.Write_Record w) (grace.profile_seam.createOutcome_writes out) -> grace.profile.profile_creationInstant w = grace.profile_seam.read_now reads).

(* Profile 6: IF a profile carries the actor id as the profile's owner THEN [Destroy] MUST erase EVERY version of the profile (Execution Contract Database 5, Execution Contract Undo 1). *)
Definition profile_6 : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (before after : list grace.profile.Profile) (profile : grace.profile.Profile),
    (* an admitted call *)
    (* not Execution Contract Input 3: the actor id is malformed *)
    grace.profile_seam.runtime_isMalformed rt actorId = false ->
    (* not Operation 1: the actor id EQUALS blank *)
    grace.profile_seam.runtime_isBlank rt actorId = false ->
    (* not Operation 22: no profile carries the actor id as the profile's owner *)
    (exists o : grace.profile.Profile, In o (grace.profile_seam.read_profiles reads) /\ grace.profile.profile_actorId o = actorId) ->
    (* the profile the call addresses: the first of the read's profiles that carries the owner the call carries *)
    grace.profile_seam.read_profiles reads = before ++ profile :: after ->
    Forall (fun r : grace.profile.Profile => grace.profile.profile_actorId r <> actorId) before ->
    grace.profile.profile_actorId profile = actorId ->
    exists out : grace.profile_seam.DestroyOutcome,
      grace.profile_service.destroy rt reads actorId = inr out /\
      (* Profile 6: the call erases the profile it addresses, every version of it *)
      In (grace.profile_seam.Write_Erase profile) (grace.profile_seam.destroyOutcome_writes out).

(* Operation 6: [Create] MUST record EXACTLY ONE profile, carrying the actor id as the profile's owner. *)
Definition operation_6 : Prop :=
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
      (* Operation 6: the call writes exactly one profile, carrying the owner it is given *)
      List.length (List.filter (fun w => match w with grace.profile_seam.Write_Record _ => true | _ => false end) (grace.profile_seam.createOutcome_writes out)) = 1 /\
      (forall w : grace.profile.Profile, In (grace.profile_seam.Write_Record w) (grace.profile_seam.createOutcome_writes out) -> grace.profile.profile_actorId w = actorId).

(* Operation 7: IF the trimmed user name DOES NOT EQUAL blank THEN [Create] MUST give the profile the trimmed user name. *)
Definition operation_7 : Prop :=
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
    (* Operation 7: the trimmed user name DOES NOT EQUAL blank *)
    grace.profile_seam.runtime_isBlank rt (grace.profile_seam.runtime_trim rt userName) = false ->
    exists out : grace.profile_seam.CreateOutcome,
      grace.profile_service.create rt reads actorId email userName = inr out /\
      (* Operation 7: every profile the call writes carries the user name it is given, and it writes one at least *)
      (exists w : grace.profile.Profile, In (grace.profile_seam.Write_Record w) (grace.profile_seam.createOutcome_writes out)) /\
      (forall w : grace.profile.Profile, In (grace.profile_seam.Write_Record w) (grace.profile_seam.createOutcome_writes out) -> grace.profile.profile_userName w = Some ((grace.profile_seam.runtime_trim rt userName))).

(* Operation 8: IF the trimmed user name EQUALS blank THEN [Create] MUST record the profile with no user name. *)
Definition operation_8 : Prop :=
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
    (* Operation 8: the trimmed user name EQUALS blank *)
    grace.profile_seam.runtime_isBlank rt (grace.profile_seam.runtime_trim rt userName) = true ->
    exists out : grace.profile_seam.CreateOutcome,
      grace.profile_service.create rt reads actorId email userName = inr out /\
      (* Operation 8: every profile the call writes carries no user name, and it writes one at least *)
      (exists w : grace.profile.Profile, In (grace.profile_seam.Write_Record w) (grace.profile_seam.createOutcome_writes out)) /\
      (forall w : grace.profile.Profile, In (grace.profile_seam.Write_Record w) (grace.profile_seam.createOutcome_writes out) -> grace.profile.profile_userName w = None).

(* Operation 11: IF the trimmed user name DOES NOT EQUAL blank AND the trimmed user name DOES NOT EQUAL the profile's user name THEN [Set User Name] MUST give the profile the trimmed user name. *)
Definition operation_11 : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (userName : string) (before after : list grace.profile.Profile) (profile : grace.profile.Profile),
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
    (* not Operation 13: the trimmed user name EQUALS the profile's user name *)
    (Some (grace.profile_seam.runtime_trim rt userName)) <> grace.profile.profile_userName profile ->
    (* not Operation 23: the trimmed user name EQUALS blank AND the profile carries no user name *)
    ~ (grace.profile_seam.runtime_isBlank rt (grace.profile_seam.runtime_trim rt userName) = true /\ grace.profile.profile_userName profile = None) ->
    (* the profile the call addresses: the first of the read's profiles that carries the owner the call carries *)
    grace.profile_seam.read_profiles reads = before ++ profile :: after ->
    Forall (fun r : grace.profile.Profile => grace.profile.profile_actorId r <> actorId) before ->
    grace.profile.profile_actorId profile = actorId ->
    (* Operation 11: the trimmed user name DOES NOT EQUAL blank AND the trimmed user name DOES NOT EQUAL the profile's user name *)
    grace.profile_seam.runtime_isBlank rt (grace.profile_seam.runtime_trim rt userName) = false ->
    exists out : grace.profile_seam.SetUserNameOutcome,
      grace.profile_service.setUserName rt reads actorId userName = inr out /\
      (* Operation 11: every profile the call writes carries the user name it is given, and it writes one at least *)
      (exists w : grace.profile.Profile, In (grace.profile_seam.Write_Record w) (grace.profile_seam.setUserNameOutcome_writes out)) /\
      (forall w : grace.profile.Profile, In (grace.profile_seam.Write_Record w) (grace.profile_seam.setUserNameOutcome_writes out) -> grace.profile.profile_userName w = Some ((grace.profile_seam.runtime_trim rt userName))).

(* Operation 12: IF the trimmed user name EQUALS blank AND the profile carries a user name THEN [Set User Name] MUST clear the profile's user name. *)
Definition operation_12 : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (userName : string) (before after : list grace.profile.Profile) (profile : grace.profile.Profile),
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
    (* not Operation 13: the trimmed user name EQUALS the profile's user name *)
    (Some (grace.profile_seam.runtime_trim rt userName)) <> grace.profile.profile_userName profile ->
    (* not Operation 23: the trimmed user name EQUALS blank AND the profile carries no user name *)
    ~ (grace.profile_seam.runtime_isBlank rt (grace.profile_seam.runtime_trim rt userName) = true /\ grace.profile.profile_userName profile = None) ->
    (* the profile the call addresses: the first of the read's profiles that carries the owner the call carries *)
    grace.profile_seam.read_profiles reads = before ++ profile :: after ->
    Forall (fun r : grace.profile.Profile => grace.profile.profile_actorId r <> actorId) before ->
    grace.profile.profile_actorId profile = actorId ->
    (* Operation 12: the trimmed user name EQUALS blank AND the profile carries a user name *)
    grace.profile_seam.runtime_isBlank rt (grace.profile_seam.runtime_trim rt userName) = true ->
    grace.profile.profile_userName profile <> None ->
    exists out : grace.profile_seam.SetUserNameOutcome,
      grace.profile_service.setUserName rt reads actorId userName = inr out /\
      (* Operation 12: every profile the call writes carries no user name, and it writes one at least *)
      (exists w : grace.profile.Profile, In (grace.profile_seam.Write_Record w) (grace.profile_seam.setUserNameOutcome_writes out)) /\
      (forall w : grace.profile.Profile, In (grace.profile_seam.Write_Record w) (grace.profile_seam.setUserNameOutcome_writes out) -> grace.profile.profile_userName w = None).
