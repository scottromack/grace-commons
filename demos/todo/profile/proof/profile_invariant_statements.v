(* Generated from library/atoms/profile.idd by tools/grace/rocq_statements.py: one statement for each invariant
   read as a property of one read, and each action that writes, of the form `IF <invariant> holds of the read THEN it holds of the read after the call's writes`,
   about the function Hydra's coder printed (grace.profile_service). Never edited: a statement changes only when its rule
   or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.profile grace.profile_seam grace.profile_service.

(* The read after a call's writes, as the store keeps them (demos/todo/store/store.sdd: a put stands the
   record under its key in place of any record the key named, a remove takes out the record the key names;
   Database 4 and 6): a record write puts, a take out removes, a row of another of the atom's tables puts
   under its own key, and an append is the journal's, no record of the read. An erase takes out the record and every version of it (Database 5). *)
Definition put_profiles (rs : list (grace.profile.Profile)) (w : grace.profile_seam.Write) : list (grace.profile.Profile) :=
  match w with
  | grace.profile_seam.Write_Record r => r :: List.filter (fun o => negb (String.eqb (grace.profile.profile_actorId o) (grace.profile.profile_actorId r))) rs
  | grace.profile_seam.Write_TakeOut k => List.filter (fun o => negb (String.eqb (grace.profile.profile_actorId o) (grace.profile.profile_actorId k))) rs
  | grace.profile_seam.Write_Erase k => List.filter (fun o => negb (String.eqb (grace.profile.profile_actorId o) (grace.profile.profile_actorId k))) rs
  | _ => rs
  end.
Definition after (r : grace.profile_seam.Read) (ws : list grace.profile_seam.Write) : grace.profile_seam.Read :=
  grace.profile_seam.Build_Read (grace.profile_seam.read_now r) (List.fold_left put_profiles ws (grace.profile_seam.read_profiles r)).

(* Invariant 1.1: Two profile records MUST NOT share an owner. *)
Definition invariant_1_1 (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) : Prop :=
  forall a b : grace.profile.Profile, In a (grace.profile_seam.read_profiles reads) -> In b (grace.profile_seam.read_profiles reads) -> grace.profile.profile_actorId a = grace.profile.profile_actorId b -> a = b.

(* Invariant 1.2: Two profile records MUST NOT share an email. *)
Definition invariant_1_2 (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) : Prop :=
  forall a b : grace.profile.Profile, In a (grace.profile_seam.read_profiles reads) -> In b (grace.profile_seam.read_profiles reads) -> grace.profile.profile_email a = grace.profile.profile_email b -> a = b.

(* Invariant 2.1: EVERY profile MUST carry an email with no leading whitespace, no trailing whitespace AND no uppercase letter A to Z. *)
Definition invariant_2_1 (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) : Prop :=
  forall (t : grace.profile.Profile), In t (grace.profile_seam.read_profiles reads) -> grace.profile_seam.runtime_normalizeEmail rt (grace.profile.profile_email t) = (grace.profile.profile_email t).

(* Invariant 3.1: EVERY profile MUST carry an email that IS IN the valid emails. *)
Definition invariant_3_1 (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) : Prop :=
  forall (t : grace.profile.Profile), In t (grace.profile_seam.read_profiles reads) -> grace.profile_seam.runtime_inValidEmails rt (grace.profile.profile_email t) = true.

(* Invariant 3.2: EVERY profile MUST carry an email that DOES NOT EXCEED the email cap. *)
Definition invariant_3_2 (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) : Prop :=
  forall (t : grace.profile.Profile), In t (grace.profile_seam.read_profiles reads) -> (Z.of_nat (String.length (grace.profile.profile_email t)) <= grace.profile_seam.runtime_emailCap rt)%Z.

(* Invariant 3.3: IF a profile carries a user name THEN the profile MUST carry a user name that DOES NOT EXCEED the user name cap. *)
Definition invariant_3_3 (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) : Prop :=
  forall (t : grace.profile.Profile) (x : string), In t (grace.profile_seam.read_profiles reads) -> grace.profile.profile_userName t = Some x -> (Z.of_nat (String.length x) <= grace.profile_seam.runtime_userNameCap rt)%Z.

(* Invariant 1.1, kept by [Create]: Two profile records MUST NOT share an owner. *)
Definition invariant_1_1_kept_by_create : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (email : string) (userName : string) (out : grace.profile_seam.CreateOutcome),
    (* the invariant holds of the read *)
    invariant_1_1 rt reads ->
    grace.profile_service.create rt reads actorId email userName = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_1 rt (after reads (grace.profile_seam.createOutcome_writes out)).

(* Invariant 1.1, kept by [Set User Name]: Two profile records MUST NOT share an owner. *)
Definition invariant_1_1_kept_by_set_user_name : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (userName : string) (out : grace.profile_seam.SetUserNameOutcome),
    (* the invariant holds of the read *)
    invariant_1_1 rt reads ->
    grace.profile_service.setUserName rt reads actorId userName = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_1 rt (after reads (grace.profile_seam.setUserNameOutcome_writes out)).

(* Invariant 1.1, kept by [Destroy]: Two profile records MUST NOT share an owner. *)
Definition invariant_1_1_kept_by_destroy : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (out : grace.profile_seam.DestroyOutcome),
    (* the invariant holds of the read *)
    invariant_1_1 rt reads ->
    grace.profile_service.destroy rt reads actorId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_1 rt (after reads (grace.profile_seam.destroyOutcome_writes out)).

(* Invariant 1.2, kept by [Create]: Two profile records MUST NOT share an email. *)
Definition invariant_1_2_kept_by_create : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (email : string) (userName : string) (out : grace.profile_seam.CreateOutcome),
    (* the invariant holds of the read *)
    invariant_1_2 rt reads ->
    grace.profile_service.create rt reads actorId email userName = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_2 rt (after reads (grace.profile_seam.createOutcome_writes out)).

(* Invariant 1.2, kept by [Set User Name]: Two profile records MUST NOT share an email. *)
Definition invariant_1_2_kept_by_set_user_name : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (userName : string) (out : grace.profile_seam.SetUserNameOutcome),
    (* the invariant holds of the read *)
    invariant_1_2 rt reads ->
    grace.profile_service.setUserName rt reads actorId userName = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_2 rt (after reads (grace.profile_seam.setUserNameOutcome_writes out)).

(* Invariant 1.2, kept by [Destroy]: Two profile records MUST NOT share an email. *)
Definition invariant_1_2_kept_by_destroy : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (out : grace.profile_seam.DestroyOutcome),
    (* the invariant holds of the read *)
    invariant_1_2 rt reads ->
    grace.profile_service.destroy rt reads actorId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_2 rt (after reads (grace.profile_seam.destroyOutcome_writes out)).

(* Invariant 2.1, kept by [Create]: EVERY profile MUST carry an email with no leading whitespace, no trailing whitespace AND no uppercase letter A to Z. *)
Definition invariant_2_1_kept_by_create : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (email : string) (userName : string) (out : grace.profile_seam.CreateOutcome),
    (* the invariant holds of the read *)
    invariant_2_1 rt reads ->
    grace.profile_service.create rt reads actorId email userName = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_2_1 rt (after reads (grace.profile_seam.createOutcome_writes out)).

(* Invariant 2.1, kept by [Set User Name]: EVERY profile MUST carry an email with no leading whitespace, no trailing whitespace AND no uppercase letter A to Z. *)
Definition invariant_2_1_kept_by_set_user_name : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (userName : string) (out : grace.profile_seam.SetUserNameOutcome),
    (* the invariant holds of the read *)
    invariant_2_1 rt reads ->
    grace.profile_service.setUserName rt reads actorId userName = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_2_1 rt (after reads (grace.profile_seam.setUserNameOutcome_writes out)).

(* Invariant 2.1, kept by [Destroy]: EVERY profile MUST carry an email with no leading whitespace, no trailing whitespace AND no uppercase letter A to Z. *)
Definition invariant_2_1_kept_by_destroy : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (out : grace.profile_seam.DestroyOutcome),
    (* the invariant holds of the read *)
    invariant_2_1 rt reads ->
    grace.profile_service.destroy rt reads actorId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_2_1 rt (after reads (grace.profile_seam.destroyOutcome_writes out)).

(* Invariant 3.1, kept by [Create]: EVERY profile MUST carry an email that IS IN the valid emails. *)
Definition invariant_3_1_kept_by_create : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (email : string) (userName : string) (out : grace.profile_seam.CreateOutcome),
    (* the invariant holds of the read *)
    invariant_3_1 rt reads ->
    grace.profile_service.create rt reads actorId email userName = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_3_1 rt (after reads (grace.profile_seam.createOutcome_writes out)).

(* Invariant 3.1, kept by [Set User Name]: EVERY profile MUST carry an email that IS IN the valid emails. *)
Definition invariant_3_1_kept_by_set_user_name : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (userName : string) (out : grace.profile_seam.SetUserNameOutcome),
    (* the invariant holds of the read *)
    invariant_3_1 rt reads ->
    grace.profile_service.setUserName rt reads actorId userName = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_3_1 rt (after reads (grace.profile_seam.setUserNameOutcome_writes out)).

(* Invariant 3.1, kept by [Destroy]: EVERY profile MUST carry an email that IS IN the valid emails. *)
Definition invariant_3_1_kept_by_destroy : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (out : grace.profile_seam.DestroyOutcome),
    (* the invariant holds of the read *)
    invariant_3_1 rt reads ->
    grace.profile_service.destroy rt reads actorId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_3_1 rt (after reads (grace.profile_seam.destroyOutcome_writes out)).

(* Invariant 3.2, kept by [Create]: EVERY profile MUST carry an email that DOES NOT EXCEED the email cap. *)
Definition invariant_3_2_kept_by_create : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (email : string) (userName : string) (out : grace.profile_seam.CreateOutcome),
    (* the invariant holds of the read *)
    invariant_3_2 rt reads ->
    grace.profile_service.create rt reads actorId email userName = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_3_2 rt (after reads (grace.profile_seam.createOutcome_writes out)).

(* Invariant 3.2, kept by [Set User Name]: EVERY profile MUST carry an email that DOES NOT EXCEED the email cap. *)
Definition invariant_3_2_kept_by_set_user_name : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (userName : string) (out : grace.profile_seam.SetUserNameOutcome),
    (* the invariant holds of the read *)
    invariant_3_2 rt reads ->
    grace.profile_service.setUserName rt reads actorId userName = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_3_2 rt (after reads (grace.profile_seam.setUserNameOutcome_writes out)).

(* Invariant 3.2, kept by [Destroy]: EVERY profile MUST carry an email that DOES NOT EXCEED the email cap. *)
Definition invariant_3_2_kept_by_destroy : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (out : grace.profile_seam.DestroyOutcome),
    (* the invariant holds of the read *)
    invariant_3_2 rt reads ->
    grace.profile_service.destroy rt reads actorId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_3_2 rt (after reads (grace.profile_seam.destroyOutcome_writes out)).

(* Invariant 3.3, kept by [Create]: IF a profile carries a user name THEN the profile MUST carry a user name that DOES NOT EXCEED the user name cap. *)
Definition invariant_3_3_kept_by_create : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (email : string) (userName : string) (out : grace.profile_seam.CreateOutcome),
    (* the invariant holds of the read *)
    invariant_3_3 rt reads ->
    grace.profile_service.create rt reads actorId email userName = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_3_3 rt (after reads (grace.profile_seam.createOutcome_writes out)).

(* Invariant 3.3, kept by [Set User Name]: IF a profile carries a user name THEN the profile MUST carry a user name that DOES NOT EXCEED the user name cap. *)
Definition invariant_3_3_kept_by_set_user_name : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (userName : string) (out : grace.profile_seam.SetUserNameOutcome),
    (* the invariant holds of the read *)
    invariant_3_3 rt reads ->
    grace.profile_service.setUserName rt reads actorId userName = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_3_3 rt (after reads (grace.profile_seam.setUserNameOutcome_writes out)).

(* Invariant 3.3, kept by [Destroy]: IF a profile carries a user name THEN the profile MUST carry a user name that DOES NOT EXCEED the user name cap. *)
Definition invariant_3_3_kept_by_destroy : Prop :=
  forall (rt : grace.profile_seam.Runtime) (reads : grace.profile_seam.Read) (actorId : string) (out : grace.profile_seam.DestroyOutcome),
    (* the invariant holds of the read *)
    invariant_3_3 rt reads ->
    grace.profile_service.destroy rt reads actorId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_3_3 rt (after reads (grace.profile_seam.destroyOutcome_writes out)).
