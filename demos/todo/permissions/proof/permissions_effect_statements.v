(* Generated from library/atoms/permissions.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST <effect>`, about the function Hydra's coder
   printed (grace.permissions_service), or of any build of the action's type: the function is a Variable, and a theorem about the printed one applies it. Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.permissions grace.permissions_seam grace.permissions_service.

Section AnyBuild.
Variable grant : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.permissions_seam.GrantRejection) (grace.permissions_seam.GrantOutcome).
Variable revoke : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : string) , (sum) (grace.permissions_seam.RevokeRejection) (grace.permissions_seam.RevokeOutcome).

(* Identity 8: [Revoke] MUST leave EVERY grant other than the grant the grant id identifies (Identity 1). *)
Definition identity_8 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (grantId : string) (before after : list grace.permissions.Grant) (grant : grace.permissions.Grant),
    (* an admitted call *)
    (* the grant the call addresses: the first of the read's grants that carries the grant id the call carries *)
    grace.permissions_seam.read_grants reads = before ++ grant :: after ->
    Forall (fun r : grace.permissions.Grant => grace.permissions.grant_grantId r <> grantId) before ->
    grace.permissions.grant_grantId grant = grantId ->
    (* not String 8: the grant id is malformed OR the grant id EXCEEDS the string cap *)
    grace.permissions_seam.runtime_isMalformed rt grantId = false ->
    (Z.of_nat (String.length grantId) <= (grace.permissions_seam.runtime_stringCap rt))%Z ->
    (* not Operation 10: the grant's status EQUALS revoked *)
    grace.permissions.grant_status grant <> (grace.permissions.GrantState_Revoked tt) ->
    exists out : grace.permissions_seam.RevokeOutcome,
      revoke rt reads grantId = inr out /\
      (* Identity 8: every grant the call writes or takes out is the one its grant id identifies *)
      (forall w : grace.permissions.Grant, In (grace.permissions_seam.Write_Record w) (grace.permissions_seam.revokeOutcome_writes out) -> grace.permissions.grant_grantId w = grantId) /\
      (forall k : string, In (grace.permissions_seam.Write_TakeOut k) (grace.permissions_seam.revokeOutcome_writes out) -> k = grantId).

(* State 4: IF no active grant matches the pair THEN [Grant] MUST stamp grant instant from the injected now. *)
Definition state_4 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (subjectRef : string) (actionScope : string),
    (* an admitted call *)
    (* not Operation 4: subject reference EQUALS blank *)
    grace.permissions_seam.runtime_isBlank rt subjectRef = false ->
    (* not Operation 5: action scope EQUALS blank *)
    grace.permissions_seam.runtime_isBlank rt actionScope = false ->
    (* not String 6: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length subjectRef) <= (grace.permissions_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length actionScope) <= (grace.permissions_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the subject ref is malformed OR the action scope is malformed *)
    grace.permissions_seam.runtime_isMalformed rt subjectRef = false ->
    grace.permissions_seam.runtime_isMalformed rt actionScope = false ->
    (* not Operation 34: an active grant matches the pair *)
    ~ ((exists o : grace.permissions.Grant, In o (grace.permissions_seam.read_grants reads) /\ grace.permissions.grant_status o = (grace.permissions.GrantState_Active tt) /\ grace.permissions.grant_subjectRef o = subjectRef /\ grace.permissions.grant_actionScope o = actionScope)) ->
    (* State 4: no active grant matches the pair *)
    ~ (exists o : grace.permissions.Grant, In o (grace.permissions_seam.read_grants reads) /\ grace.permissions.grant_status o = (grace.permissions.GrantState_Active tt) /\ grace.permissions.grant_subjectRef o = subjectRef /\ grace.permissions.grant_actionScope o = actionScope) ->
    exists out : grace.permissions_seam.GrantOutcome,
      grant rt reads subjectRef actionScope = inr out /\
      (* State 4: every grant the call writes carries the grant instant it is given, and it writes one at least *)
      (exists w : grace.permissions.Grant, In (grace.permissions_seam.Write_Record w) (grace.permissions_seam.grantOutcome_writes out)) /\
      (forall w : grace.permissions.Grant, In (grace.permissions_seam.Write_Record w) (grace.permissions_seam.grantOutcome_writes out) -> grace.permissions.grant_grantedAt w = grace.permissions_seam.read_now reads).

(* State 5: [Revoke] MUST stamp revocation instant from the injected now. *)
Definition state_5 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (grantId : string) (before after : list grace.permissions.Grant) (grant : grace.permissions.Grant),
    (* an admitted call *)
    (* the grant the call addresses: the first of the read's grants that carries the grant id the call carries *)
    grace.permissions_seam.read_grants reads = before ++ grant :: after ->
    Forall (fun r : grace.permissions.Grant => grace.permissions.grant_grantId r <> grantId) before ->
    grace.permissions.grant_grantId grant = grantId ->
    (* not String 8: the grant id is malformed OR the grant id EXCEEDS the string cap *)
    grace.permissions_seam.runtime_isMalformed rt grantId = false ->
    (Z.of_nat (String.length grantId) <= (grace.permissions_seam.runtime_stringCap rt))%Z ->
    (* not Operation 10: the grant's status EQUALS revoked *)
    grace.permissions.grant_status grant <> (grace.permissions.GrantState_Revoked tt) ->
    exists out : grace.permissions_seam.RevokeOutcome,
      revoke rt reads grantId = inr out /\
      (* State 5: every grant the call writes carries the revocation instant it is given, and it writes one at least *)
      (exists w : grace.permissions.Grant, In (grace.permissions_seam.Write_Record w) (grace.permissions_seam.revokeOutcome_writes out)) /\
      (forall w : grace.permissions.Grant, In (grace.permissions_seam.Write_Record w) (grace.permissions_seam.revokeOutcome_writes out) -> grace.permissions.grant_revokedAt w = Some (grace.permissions_seam.read_now reads)).

(* Operation 1: IF no active grant matches the pair THEN [Grant] MUST record EXACTLY ONE grant per successful call, the grant carrying the pair. *)
Definition operation_1 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (subjectRef : string) (actionScope : string),
    (* an admitted call *)
    (* not Operation 4: subject reference EQUALS blank *)
    grace.permissions_seam.runtime_isBlank rt subjectRef = false ->
    (* not Operation 5: action scope EQUALS blank *)
    grace.permissions_seam.runtime_isBlank rt actionScope = false ->
    (* not String 6: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length subjectRef) <= (grace.permissions_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length actionScope) <= (grace.permissions_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the subject ref is malformed OR the action scope is malformed *)
    grace.permissions_seam.runtime_isMalformed rt subjectRef = false ->
    grace.permissions_seam.runtime_isMalformed rt actionScope = false ->
    (* not Operation 34: an active grant matches the pair *)
    ~ ((exists o : grace.permissions.Grant, In o (grace.permissions_seam.read_grants reads) /\ grace.permissions.grant_status o = (grace.permissions.GrantState_Active tt) /\ grace.permissions.grant_subjectRef o = subjectRef /\ grace.permissions.grant_actionScope o = actionScope)) ->
    (* Operation 1: no active grant matches the pair *)
    ~ (exists o : grace.permissions.Grant, In o (grace.permissions_seam.read_grants reads) /\ grace.permissions.grant_status o = (grace.permissions.GrantState_Active tt) /\ grace.permissions.grant_subjectRef o = subjectRef /\ grace.permissions.grant_actionScope o = actionScope) ->
    exists out : grace.permissions_seam.GrantOutcome,
      grant rt reads subjectRef actionScope = inr out /\
      (* Operation 1: the call writes exactly one grant, carrying the pair it is given *)
      List.length (List.filter (fun w => match w with grace.permissions_seam.Write_Record _ => true | _ => false end) (grace.permissions_seam.grantOutcome_writes out)) = 1 /\
      (forall w : grace.permissions.Grant, In (grace.permissions_seam.Write_Record w) (grace.permissions_seam.grantOutcome_writes out) -> grace.permissions.grant_subjectRef w = subjectRef /\ grace.permissions.grant_actionScope w = actionScope).

(* Operation 2: IF no active grant matches the pair THEN [Grant] MUST stand the grant in active. *)
Definition operation_2 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (subjectRef : string) (actionScope : string),
    (* an admitted call *)
    (* not Operation 4: subject reference EQUALS blank *)
    grace.permissions_seam.runtime_isBlank rt subjectRef = false ->
    (* not Operation 5: action scope EQUALS blank *)
    grace.permissions_seam.runtime_isBlank rt actionScope = false ->
    (* not String 6: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length subjectRef) <= (grace.permissions_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length actionScope) <= (grace.permissions_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the subject ref is malformed OR the action scope is malformed *)
    grace.permissions_seam.runtime_isMalformed rt subjectRef = false ->
    grace.permissions_seam.runtime_isMalformed rt actionScope = false ->
    (* not Operation 34: an active grant matches the pair *)
    ~ ((exists o : grace.permissions.Grant, In o (grace.permissions_seam.read_grants reads) /\ grace.permissions.grant_status o = (grace.permissions.GrantState_Active tt) /\ grace.permissions.grant_subjectRef o = subjectRef /\ grace.permissions.grant_actionScope o = actionScope)) ->
    (* Operation 2: no active grant matches the pair *)
    ~ (exists o : grace.permissions.Grant, In o (grace.permissions_seam.read_grants reads) /\ grace.permissions.grant_status o = (grace.permissions.GrantState_Active tt) /\ grace.permissions.grant_subjectRef o = subjectRef /\ grace.permissions.grant_actionScope o = actionScope) ->
    exists out : grace.permissions_seam.GrantOutcome,
      grant rt reads subjectRef actionScope = inr out /\
      (* Operation 2: every grant the call writes stands in active, and it writes one at least *)
      (exists w : grace.permissions.Grant, In (grace.permissions_seam.Write_Record w) (grace.permissions_seam.grantOutcome_writes out)) /\
      (forall w : grace.permissions.Grant, In (grace.permissions_seam.Write_Record w) (grace.permissions_seam.grantOutcome_writes out) -> grace.permissions.grant_status w = (grace.permissions.GrantState_Active tt)).

(* Operation 11: [Revoke] MUST stand the grant in revoked (Operation 10). *)
Definition operation_11 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (grantId : string) (before after : list grace.permissions.Grant) (grant : grace.permissions.Grant),
    (* an admitted call *)
    (* the grant the call addresses: the first of the read's grants that carries the grant id the call carries *)
    grace.permissions_seam.read_grants reads = before ++ grant :: after ->
    Forall (fun r : grace.permissions.Grant => grace.permissions.grant_grantId r <> grantId) before ->
    grace.permissions.grant_grantId grant = grantId ->
    (* not String 8: the grant id is malformed OR the grant id EXCEEDS the string cap *)
    grace.permissions_seam.runtime_isMalformed rt grantId = false ->
    (Z.of_nat (String.length grantId) <= (grace.permissions_seam.runtime_stringCap rt))%Z ->
    (* not Operation 10: the grant's status EQUALS revoked *)
    grace.permissions.grant_status grant <> (grace.permissions.GrantState_Revoked tt) ->
    exists out : grace.permissions_seam.RevokeOutcome,
      revoke rt reads grantId = inr out /\
      (* Operation 11: every grant the call writes stands in revoked, and it writes one at least *)
      (exists w : grace.permissions.Grant, In (grace.permissions_seam.Write_Record w) (grace.permissions_seam.revokeOutcome_writes out)) /\
      (forall w : grace.permissions.Grant, In (grace.permissions_seam.Write_Record w) (grace.permissions_seam.revokeOutcome_writes out) -> grace.permissions.grant_status w = (grace.permissions.GrantState_Revoked tt)).

(* Execution Contract Input 4, for [Grant]: an admitted call records the inputs its record keeps. *)
Definition execution_contract_input_4_grant : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (subjectRef : string) (actionScope : string),
    (* an admitted call *)
    (* not Operation 4: subject reference EQUALS blank *)
    grace.permissions_seam.runtime_isBlank rt subjectRef = false ->
    (* not Operation 5: action scope EQUALS blank *)
    grace.permissions_seam.runtime_isBlank rt actionScope = false ->
    (* not String 6: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length subjectRef) <= (grace.permissions_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length actionScope) <= (grace.permissions_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the subject ref is malformed OR the action scope is malformed *)
    grace.permissions_seam.runtime_isMalformed rt subjectRef = false ->
    grace.permissions_seam.runtime_isMalformed rt actionScope = false ->
    (* not Operation 34: an active grant matches the pair *)
    ~ ((exists o : grace.permissions.Grant, In o (grace.permissions_seam.read_grants reads) /\ grace.permissions.grant_status o = (grace.permissions.GrantState_Active tt) /\ grace.permissions.grant_subjectRef o = subjectRef /\ grace.permissions.grant_actionScope o = actionScope)) ->
    exists out : grace.permissions_seam.GrantOutcome,
      grant rt reads subjectRef actionScope = inr out /\
      (* Execution Contract Input 4: every list the call writes carries the action scope the call carries *)
      (forall w : grace.permissions.Grant, In (grace.permissions_seam.Write_Record w) (grace.permissions_seam.grantOutcome_writes out) -> grace.permissions.grant_actionScope w = actionScope).

(* Execution Contract Input 4, for [Revoke]: an admitted call records the inputs its record keeps. *)
Definition execution_contract_input_4_revoke : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (grantId : string) (before after : list grace.permissions.Grant) (grant : grace.permissions.Grant),
    (* an admitted call *)
    (* the grant the call addresses: the first of the read's grants that carries the grant id the call carries *)
    grace.permissions_seam.read_grants reads = before ++ grant :: after ->
    Forall (fun r : grace.permissions.Grant => grace.permissions.grant_grantId r <> grantId) before ->
    grace.permissions.grant_grantId grant = grantId ->
    (* not String 8: the grant id is malformed OR the grant id EXCEEDS the string cap *)
    grace.permissions_seam.runtime_isMalformed rt grantId = false ->
    (Z.of_nat (String.length grantId) <= (grace.permissions_seam.runtime_stringCap rt))%Z ->
    (* not Operation 10: the grant's status EQUALS revoked *)
    grace.permissions.grant_status grant <> (grace.permissions.GrantState_Revoked tt) ->
    exists out : grace.permissions_seam.RevokeOutcome,
      revoke rt reads grantId = inr out /\
      (* Execution Contract Input 4: every list the call writes carries the grant id the call carries *)
      (forall w : grace.permissions.Grant, In (grace.permissions_seam.Write_Record w) (grace.permissions_seam.revokeOutcome_writes out) -> grace.permissions.grant_grantId w = grantId).

(* Execution Contract Read 8, for [Grant]: an admitted call writes only what a rule of its action names. *)
Definition execution_contract_read_8_grant : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (subjectRef : string) (actionScope : string) (out : grace.permissions_seam.GrantOutcome),
    grant rt reads subjectRef actionScope = inr out ->
    (* every write the call makes is one a rule of the action names: a record *)
    forall w, In w (grace.permissions_seam.grantOutcome_writes out) -> (exists r : grace.permissions.Grant, w = grace.permissions_seam.Write_Record r).

(* Execution Contract Read 8, for [Revoke]: an admitted call writes only what a rule of its action names. *)
Definition execution_contract_read_8_revoke : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (grantId : string) (out : grace.permissions_seam.RevokeOutcome),
    revoke rt reads grantId = inr out ->
    (* every write the call makes is one a rule of the action names: a record *)
    forall w, In w (grace.permissions_seam.revokeOutcome_writes out) -> (exists r : grace.permissions.Grant, w = grace.permissions_seam.Write_Record r).

(* Execution Contract Read 8, the fields, for [Revoke]: a record the call writes under the key of the record it addresses keeps that record's value of each field no rule of the action names (grant id, revocation instant, status named). *)
Definition execution_contract_read_8_fields_revoke : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (grantId : string) (before after : list grace.permissions.Grant) (grant : grace.permissions.Grant) (out : grace.permissions_seam.RevokeOutcome),
    (* the grant the call addresses: the first of the read's grants that carries the grant id the call carries *)
    grace.permissions_seam.read_grants reads = before ++ grant :: after ->
    Forall (fun r : grace.permissions.Grant => grace.permissions.grant_grantId r <> grantId) before ->
    grace.permissions.grant_grantId grant = grantId ->
    revoke rt reads grantId = inr out ->
    forall w : grace.permissions.Grant, In (grace.permissions_seam.Write_Record w) (grace.permissions_seam.revokeOutcome_writes out) -> grace.permissions.grant_grantId w = grace.permissions.grant_grantId grant ->
      grace.permissions.grant_subjectRef w = grace.permissions.grant_subjectRef grant /\ grace.permissions.grant_actionScope w = grace.permissions.grant_actionScope grant /\ grace.permissions.grant_grantedAt w = grace.permissions.grant_grantedAt grant.


End AnyBuild.