(* Generated from library/atoms/favorite.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST answer <its answer or fields>`, about the function Hydra's coder
   printed (grace.favorite_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.favorite grace.favorite_seam grace.favorite_service.

(* Invariant 1.1: Two favorites MUST NOT share a pair. Owed by the atom's invariants: a later form proves that every action keeps it. *)
Definition invariant_1_1 (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) : Prop :=
  forall a b : grace.favorite.Favorite, In a (grace.favorite_seam.read_favorites reads) -> In b (grace.favorite_seam.read_favorites reads) -> grace.favorite.favorite_personReference a = grace.favorite.favorite_personReference b -> grace.favorite.favorite_itemReference a = grace.favorite.favorite_itemReference b -> a = b.

(* Operation 8: [Mark] MUST answer ok. *)
Definition operation_8 : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string) (itemReference : string),
    (* an admitted call *)
    (* not Operation 1: the person reference EQUALS blank OR the person reference EXCEEDS the string cap *)
    grace.favorite_seam.runtime_isBlank rt personReference = false ->
    (Z.of_nat (String.length personReference) <= (grace.favorite_seam.runtime_stringCap rt))%Z ->
    (* not Operation 20: the person reference is malformed *)
    grace.favorite_seam.runtime_isMalformed rt personReference = false ->
    (* not Operation 2: the item reference EQUALS blank OR the item reference EXCEEDS the string cap *)
    grace.favorite_seam.runtime_isBlank rt itemReference = false ->
    (Z.of_nat (String.length itemReference) <= (grace.favorite_seam.runtime_stringCap rt))%Z ->
    (* not Operation 21: the item reference is malformed *)
    grace.favorite_seam.runtime_isMalformed rt itemReference = false ->
    exists out : grace.favorite_seam.MarkOutcome,
      grace.favorite_service.mark rt reads personReference itemReference = inr out /\
      (* Operation 8: the call answers ok *)
      grace.favorite_seam.markOutcome_answer out = "ok"%string.

(* Operation 12: [Unmark] MUST answer ok. *)
Definition operation_12 : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string) (itemReference : string),
    (* an admitted call *)
    (* not Operation 1: the person reference EQUALS blank OR the person reference EXCEEDS the string cap *)
    grace.favorite_seam.runtime_isBlank rt personReference = false ->
    (Z.of_nat (String.length personReference) <= (grace.favorite_seam.runtime_stringCap rt))%Z ->
    (* not Operation 20: the person reference is malformed *)
    grace.favorite_seam.runtime_isMalformed rt personReference = false ->
    (* not Operation 2: the item reference EQUALS blank OR the item reference EXCEEDS the string cap *)
    grace.favorite_seam.runtime_isBlank rt itemReference = false ->
    (Z.of_nat (String.length itemReference) <= (grace.favorite_seam.runtime_stringCap rt))%Z ->
    (* not Operation 21: the item reference is malformed *)
    grace.favorite_seam.runtime_isMalformed rt itemReference = false ->
    exists out : grace.favorite_seam.UnmarkOutcome,
      grace.favorite_service.unmark rt reads personReference itemReference = inr out /\
      (* Operation 12: the call answers ok *)
      grace.favorite_seam.unmarkOutcome_answer out = "ok"%string.

(* Operation 13: [Look Up] MUST answer EXACTLY ONE OF marked, unmarked. *)
Definition operation_13 : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string) (itemReference : string),
    (* an admitted call *)
    exists out : grace.favorite_seam.LookUpOutcome,
      grace.favorite_service.lookUp rt reads personReference itemReference = inr out /\
      (* Operation 13: the call answers one of marked, unmarked *)
      (grace.favorite_seam.lookUpOutcome_answer out = "marked"%string \/ grace.favorite_seam.lookUpOutcome_answer out = "unmarked"%string).

(* Operation 14: [Look Up] MUST answer marked ONLY IF a marked favorite EXISTS for the pair. *)
Definition operation_14 : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string) (itemReference : string),
    (* an admitted call *)
    exists out : grace.favorite_seam.LookUpOutcome,
      grace.favorite_service.lookUp rt reads personReference itemReference = inr out /\
      (* Operation 14: the call answers marked, only where a marked favorite carrying the pair the call carries stands *)
      (grace.favorite_seam.lookUpOutcome_answer out = "marked"%string -> (exists o : grace.favorite.Favorite, In o (grace.favorite_seam.read_favorites reads) /\ grace.favorite.favorite_personReference o = personReference /\ grace.favorite.favorite_itemReference o = itemReference /\ grace.favorite.favorite_status o = (grace.favorite.FavoriteState_Marked tt))).

(* Operation 22: IF the person reference is malformed OR the person reference EQUALS blank OR the person reference EXCEEDS the string cap THEN [Look Up] MUST answer unmarked (Execution Contract Query 5). *)
Definition operation_22 : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string) (itemReference : string),
    (* an admitted call *)
    (* Operation 22: the person reference is malformed OR the person reference EQUALS blank OR the person reference EXCEEDS the string cap *)
    (grace.favorite_seam.runtime_isMalformed rt personReference = true) \/ (grace.favorite_seam.runtime_isBlank rt personReference = true) \/ ((Z.of_nat (String.length personReference) > (grace.favorite_seam.runtime_stringCap rt))%Z) ->
    exists out : grace.favorite_seam.LookUpOutcome,
      grace.favorite_service.lookUp rt reads personReference itemReference = inr out /\
      (* Operation 22: the call answers unmarked *)
      grace.favorite_seam.lookUpOutcome_answer out = "unmarked"%string.

(* Operation 23: IF the item reference is malformed OR the item reference EQUALS blank OR the item reference EXCEEDS the string cap THEN [Look Up] MUST answer unmarked (Execution Contract Query 5). *)
Definition operation_23 : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string) (itemReference : string),
    (* an admitted call *)
    (* Operation 23: the item reference is malformed OR the item reference EQUALS blank OR the item reference EXCEEDS the string cap *)
    (grace.favorite_seam.runtime_isMalformed rt itemReference = true) \/ (grace.favorite_seam.runtime_isBlank rt itemReference = true) \/ ((Z.of_nat (String.length itemReference) > (grace.favorite_seam.runtime_stringCap rt))%Z) ->
    exists out : grace.favorite_seam.LookUpOutcome,
      grace.favorite_service.lookUp rt reads personReference itemReference = inr out /\
      (* Operation 23: the call answers unmarked *)
      grace.favorite_seam.lookUpOutcome_answer out = "unmarked"%string.

(* Operation 26: IF a marked favorite EXISTS for the pair THEN [Look Up] MUST answer marked. *)
Definition operation_26 : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string) (itemReference : string),
    (* an admitted call *)
    (* owed by the atom's invariants: Invariant 1.1 *)
    invariant_1_1 rt reads ->
    (* not Operation 22: the person reference is malformed OR the person reference EQUALS blank OR the person reference EXCEEDS the string cap *)
    grace.favorite_seam.runtime_isMalformed rt personReference = false ->
    grace.favorite_seam.runtime_isBlank rt personReference = false ->
    (Z.of_nat (String.length personReference) <= (grace.favorite_seam.runtime_stringCap rt))%Z ->
    (* not Operation 23: the item reference is malformed OR the item reference EQUALS blank OR the item reference EXCEEDS the string cap *)
    grace.favorite_seam.runtime_isMalformed rt itemReference = false ->
    grace.favorite_seam.runtime_isBlank rt itemReference = false ->
    (Z.of_nat (String.length itemReference) <= (grace.favorite_seam.runtime_stringCap rt))%Z ->
    (* Operation 26: a marked favorite EXISTS for the pair *)
    (exists o : grace.favorite.Favorite, In o (grace.favorite_seam.read_favorites reads) /\ grace.favorite.favorite_personReference o = personReference /\ grace.favorite.favorite_itemReference o = itemReference /\ grace.favorite.favorite_status o = (grace.favorite.FavoriteState_Marked tt)) ->
    exists out : grace.favorite_seam.LookUpOutcome,
      grace.favorite_service.lookUp rt reads personReference itemReference = inr out /\
      (* Operation 26: the call answers marked *)
      grace.favorite_seam.lookUpOutcome_answer out = "marked"%string.

(* Operation 16: [List] MUST answer EVERY marked favorite carrying the person reference. *)
Definition operation_16 : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string),
    (* an admitted call *)
    (* not Operation 24: the person reference is malformed OR the person reference EQUALS blank OR the person reference EXCEEDS the string cap *)
    grace.favorite_seam.runtime_isMalformed rt personReference = false ->
    grace.favorite_seam.runtime_isBlank rt personReference = false ->
    (Z.of_nat (String.length personReference) <= (grace.favorite_seam.runtime_stringCap rt))%Z ->
    exists out : grace.favorite_seam.ListOutcome,
      grace.favorite_service.list_ rt reads personReference = inr out /\
      (* Operation 16: the favorites answered are those the read holds in marked carrying the person reference the call carries, every one, each by its item reference and first marked instant *)
      (forall t : grace.favorite.Favorite, In t (grace.favorite_seam.read_favorites reads) -> grace.favorite.favorite_status t = (grace.favorite.FavoriteState_Marked tt) /\ grace.favorite.favorite_personReference t = personReference -> exists a : grace.favorite_seam.ListFavorites, In a (grace.favorite_seam.listOutcome_answer out) /\ grace.favorite_seam.listFavorites_itemReference a = grace.favorite.favorite_itemReference t /\ grace.favorite_seam.listFavorites_firstMarkedInstant a = grace.favorite.favorite_firstMarkedInstant t) /\
      (forall a : grace.favorite_seam.ListFavorites, In a (grace.favorite_seam.listOutcome_answer out) -> exists t : grace.favorite.Favorite, In t (grace.favorite_seam.read_favorites reads) /\ grace.favorite.favorite_status t = (grace.favorite.FavoriteState_Marked tt) /\ grace.favorite.favorite_personReference t = personReference /\ grace.favorite_seam.listFavorites_itemReference a = grace.favorite.favorite_itemReference t /\ grace.favorite_seam.listFavorites_firstMarkedInstant a = grace.favorite.favorite_firstMarkedInstant t).

(* Operation 17: [List] MUST answer a favorite's item reference AND first marked instant. *)
Definition operation_17 : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string),
    (* an admitted call *)
    (* not Operation 24: the person reference is malformed OR the person reference EQUALS blank OR the person reference EXCEEDS the string cap *)
    grace.favorite_seam.runtime_isMalformed rt personReference = false ->
    grace.favorite_seam.runtime_isBlank rt personReference = false ->
    (Z.of_nat (String.length personReference) <= (grace.favorite_seam.runtime_stringCap rt))%Z ->
    exists out : grace.favorite_seam.ListOutcome,
      grace.favorite_service.list_ rt reads personReference = inr out /\
      (* Operation 17: every favorite the call answers carries the item reference and the first marked instant of one the read holds *)
      (forall a : grace.favorite_seam.ListFavorites, In a (grace.favorite_seam.listOutcome_answer out) -> exists t : grace.favorite.Favorite, In t (grace.favorite_seam.read_favorites reads) /\ grace.favorite_seam.listFavorites_itemReference a = grace.favorite.favorite_itemReference t /\ grace.favorite_seam.listFavorites_firstMarkedInstant a = grace.favorite.favorite_firstMarkedInstant t).

(* Operation 18: [List] MUST answer an empty list for a person reference no marked favorite carries. *)
Definition operation_18 : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string),
    (* an admitted call *)
    (* not Operation 24: the person reference is malformed OR the person reference EQUALS blank OR the person reference EXCEEDS the string cap *)
    grace.favorite_seam.runtime_isMalformed rt personReference = false ->
    grace.favorite_seam.runtime_isBlank rt personReference = false ->
    (Z.of_nat (String.length personReference) <= (grace.favorite_seam.runtime_stringCap rt))%Z ->
    (* Operation 18: no marked favorite the read holds carries the person reference the call carries *)
    ~ (exists t : grace.favorite.Favorite, In t (grace.favorite_seam.read_favorites reads) /\ grace.favorite.favorite_status t = (grace.favorite.FavoriteState_Marked tt) /\ grace.favorite.favorite_personReference t = personReference) ->
    exists out : grace.favorite_seam.ListOutcome,
      grace.favorite_service.list_ rt reads personReference = inr out /\
      (* Operation 18: the call answers an empty list *)
      (grace.favorite_seam.listOutcome_answer out) = nil.

(* Operation 24: IF the person reference is malformed OR the person reference EQUALS blank OR the person reference EXCEEDS the string cap THEN [List] MUST answer an empty list (Execution Contract Query 5). *)
Definition operation_24 : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string),
    (* an admitted call *)
    (* Operation 24: the person reference is malformed OR the person reference EQUALS blank OR the person reference EXCEEDS the string cap *)
    (grace.favorite_seam.runtime_isMalformed rt personReference = true) \/ (grace.favorite_seam.runtime_isBlank rt personReference = true) \/ ((Z.of_nat (String.length personReference) > (grace.favorite_seam.runtime_stringCap rt))%Z) ->
    exists out : grace.favorite_seam.ListOutcome,
      grace.favorite_service.list_ rt reads personReference = inr out /\
      (* Operation 24: the call answers an empty list *)
      (grace.favorite_seam.listOutcome_answer out) = nil.

(* Operation 25: [List] MUST answer favorites by first marked instant, earliest first, then by item reference (Execution Contract Read 5, Execution Contract Logic confinement 10). *)
Definition operation_25 : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string),
    (* an admitted call *)
    (* not Operation 24: the person reference is malformed OR the person reference EQUALS blank OR the person reference EXCEEDS the string cap *)
    grace.favorite_seam.runtime_isMalformed rt personReference = false ->
    grace.favorite_seam.runtime_isBlank rt personReference = false ->
    (Z.of_nat (String.length personReference) <= (grace.favorite_seam.runtime_stringCap rt))%Z ->
    exists out : grace.favorite_seam.ListOutcome,
      grace.favorite_service.list_ rt reads personReference = inr out /\
      (* Operation 25: no favorite answered comes before one with an earlier first marked instant, or with the same and an item reference before its own *)
      (forall (before rest : list grace.favorite_seam.ListFavorites) (a : grace.favorite_seam.ListFavorites), (grace.favorite_seam.listOutcome_answer out) = before ++ a :: rest -> forall b : grace.favorite_seam.ListFavorites, In b rest -> hydra.core.lib.ordering.lt (grace.favorite_seam.runtime_instantKey rt (grace.favorite_seam.listFavorites_firstMarkedInstant b)) (grace.favorite_seam.runtime_instantKey rt (grace.favorite_seam.listFavorites_firstMarkedInstant a)) = false /\ ((grace.favorite_seam.runtime_instantKey rt (grace.favorite_seam.listFavorites_firstMarkedInstant a)) = (grace.favorite_seam.runtime_instantKey rt (grace.favorite_seam.listFavorites_firstMarkedInstant b)) -> hydra.core.lib.ordering.lt (grace.favorite_seam.listFavorites_itemReference b) (grace.favorite_seam.listFavorites_itemReference a) = false)).
