(* Generated from library/atoms/permissions.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST answer <its answer or fields>`, about the function Hydra's coder
   printed (grace.permissions_service), or of any build of the action's type: the function is a Variable, and a theorem about the printed one applies it. Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.permissions grace.permissions_seam grace.permissions_service.

(* Invariant 11.1: The active grant set MUST NOT hold two grants over one pair (Identity 7). Owed by the atom's invariants: a later form proves that every action keeps it. *)
Definition invariant_11_1 (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) : Prop :=
  forall a b : grace.permissions.Grant, In a (grace.permissions_seam.read_grants reads) -> In b (grace.permissions_seam.read_grants reads) -> grace.permissions.grant_status a = (grace.permissions.GrantState_Active tt) -> grace.permissions.grant_status b = (grace.permissions.GrantState_Active tt) -> grace.permissions.grant_subjectRef a = grace.permissions.grant_subjectRef b -> grace.permissions.grant_actionScope a = grace.permissions.grant_actionScope b -> a = b.

Section AnyBuild.
Variable grant : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.permissions_seam.GrantRejection) (grace.permissions_seam.GrantOutcome).
Variable permitted : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (unit) (grace.permissions_seam.PermittedOutcome).
Variable readGrant : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : string) , (sum) (unit) (grace.permissions_seam.ReadGrantOutcome).
Variable revoke : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : string) , (sum) (grace.permissions_seam.RevokeRejection) (grace.permissions_seam.RevokeOutcome).

(* Operation 3: [Grant] MUST answer grant id. *)
Definition operation_3 : Prop :=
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
      (* Operation 3: the call answers the grant id of the grant it writes, and it writes one at least *)
      (exists w : grace.permissions.Grant, In (grace.permissions_seam.Write_Record w) (grace.permissions_seam.grantOutcome_writes out)) /\
      (forall w : grace.permissions.Grant, In (grace.permissions_seam.Write_Record w) (grace.permissions_seam.grantOutcome_writes out) -> grace.permissions_seam.grantOutcome_answer out = grace.permissions.grant_grantId w).

(* Operation 33: IF an active grant matches the pair THEN [Grant] MUST answer the grant id of that grant. *)
Definition operation_33 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (subjectRef : string) (actionScope : string) (that : grace.permissions.Grant),
    (* an admitted call *)
    (* owed by the atom's invariants: Invariant 11.1 *)
    invariant_11_1 rt reads ->
    (* not Operation 4: subject reference EQUALS blank *)
    grace.permissions_seam.runtime_isBlank rt subjectRef = false ->
    (* not Operation 5: action scope EQUALS blank *)
    grace.permissions_seam.runtime_isBlank rt actionScope = false ->
    (* not String 6: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length subjectRef) <= (grace.permissions_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length actionScope) <= (grace.permissions_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the subject ref is malformed OR the action scope is malformed *)
    grace.permissions_seam.runtime_isMalformed rt subjectRef = false ->
    grace.permissions_seam.runtime_isMalformed rt actionScope = false ->
    (* Operation 33: an active grant matches the pair; that grant: any grant the read holds that the condition finds *)
    In that (grace.permissions_seam.read_grants reads) ->
    grace.permissions.grant_status that = (grace.permissions.GrantState_Active tt) ->
    grace.permissions.grant_subjectRef that = subjectRef ->
    grace.permissions.grant_actionScope that = actionScope ->
    exists out : grace.permissions_seam.GrantOutcome,
      grant rt reads subjectRef actionScope = inr out /\
      (* Operation 33: the call answers that grant's grant id *)
      grace.permissions_seam.grantOutcome_answer out = grace.permissions.grant_grantId that.

(* Revoke signature 1: [Revoke] MUST answer ok. *)
Definition revoke_signature_1 : Prop :=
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
      (* Revoke signature 1: the call answers ok *)
      grace.permissions_seam.revokeOutcome_answer out = "ok"%string.

(* Operation 17: [Permitted] MUST answer permitted ONLY IF an active grant matches the pair. *)
Definition operation_17 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (subjectRef : string) (actionScope : string),
    (* an admitted call *)
    exists out : grace.permissions_seam.PermittedOutcome,
      permitted rt reads subjectRef actionScope = inr out /\
      (* Operation 17: the call answers permitted, only where an active grant matches the pair *)
      (grace.permissions_seam.permittedOutcome_answer out = "permitted"%string -> (exists o : grace.permissions.Grant, In o (grace.permissions_seam.read_grants reads) /\ grace.permissions.grant_status o = (grace.permissions.GrantState_Active tt) /\ grace.permissions.grant_subjectRef o = subjectRef /\ grace.permissions.grant_actionScope o = actionScope)).

(* Operation 18: [Permitted] MUST answer denied for a pair no active grant matches. *)
Definition operation_18 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (subjectRef : string) (actionScope : string),
    (* an admitted call *)
    (* Operation 18: no grant matches the pair *)
    ~ (exists o : grace.permissions.Grant, In o (grace.permissions_seam.read_grants reads) /\ grace.permissions.grant_status o = (grace.permissions.GrantState_Active tt) /\ grace.permissions.grant_subjectRef o = subjectRef /\ grace.permissions.grant_actionScope o = actionScope) ->
    exists out : grace.permissions_seam.PermittedOutcome,
      permitted rt reads subjectRef actionScope = inr out /\
      (* Operation 18: the call answers denied *)
      grace.permissions_seam.permittedOutcome_answer out = "denied"%string.

(* Operation 37: IF no grant carries the grant id THEN [Read Grant] MUST answer none, a blank or malformed grant id included (Execution Contract Query 1, Execution Contract Query 5). *)
Definition operation_37 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (grantId : string),
    (* an admitted call *)
    (* Operation 37: no grant carries the grant id *)
    ~ (exists o : grace.permissions.Grant, In o (grace.permissions_seam.read_grants reads) /\ grace.permissions.grant_grantId o = grantId) ->
    exists out : grace.permissions_seam.ReadGrantOutcome,
      readGrant rt reads grantId = inr out /\
      (* Operation 37: the call answers none *)
      grace.permissions_seam.readGrantOutcome_answer out = (grace.permissions_seam.ReadGrantAnswer_None tt).

(* String 7: IF the pair's subject reference EXCEEDS the string cap OR the pair's action scope EXCEEDS the string cap THEN [Permitted] MUST answer denied. *)
Definition string_7 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (subjectRef : string) (actionScope : string),
    (* an admitted call *)
    (* String 7: the pair's subject reference EXCEEDS the string cap OR the pair's action scope EXCEEDS the string cap *)
    ((Z.of_nat (String.length subjectRef) > (grace.permissions_seam.runtime_stringCap rt))%Z) \/ ((Z.of_nat (String.length actionScope) > (grace.permissions_seam.runtime_stringCap rt))%Z) ->
    exists out : grace.permissions_seam.PermittedOutcome,
      permitted rt reads subjectRef actionScope = inr out /\
      (* String 7: the call answers denied *)
      grace.permissions_seam.permittedOutcome_answer out = "denied"%string.


End AnyBuild.