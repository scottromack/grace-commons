(* Generated from library/atoms/favorite.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST <effect>`, about the function Hydra's coder
   printed (grace.favorite_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.favorite grace.favorite_seam grace.favorite_service.

(* Operation 3: IF no favorite EXISTS for the pair THEN [Mark] MUST record EXACTLY ONE favorite carrying the person reference AND the item reference of the call. *)
Definition operation_3 : Prop :=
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
    (* Operation 3: no favorite EXISTS for the pair *)
    ~ (exists o : grace.favorite.Favorite, In o (grace.favorite_seam.read_favorites reads) /\ grace.favorite.favorite_personReference o = personReference /\ grace.favorite.favorite_itemReference o = itemReference) ->
    exists out : grace.favorite_seam.MarkOutcome,
      grace.favorite_service.mark rt reads personReference itemReference = inr out /\
      (* Operation 3: the call writes exactly one favorite, carrying the person reference and the item reference it is given *)
      List.length (List.filter (fun w => match w with grace.favorite_seam.Write_Record _ => true | _ => false end) (grace.favorite_seam.markOutcome_writes out)) = 1 /\
      (forall w : grace.favorite.Favorite, In (grace.favorite_seam.Write_Record w) (grace.favorite_seam.markOutcome_writes out) -> grace.favorite.favorite_personReference w = personReference /\ grace.favorite.favorite_itemReference w = itemReference).

(* Operation 4: IF no favorite EXISTS for the pair THEN [Mark] MUST stamp first marked instant from the injected now. *)
Definition operation_4 : Prop :=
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
    (* Operation 4: no favorite EXISTS for the pair *)
    ~ (exists o : grace.favorite.Favorite, In o (grace.favorite_seam.read_favorites reads) /\ grace.favorite.favorite_personReference o = personReference /\ grace.favorite.favorite_itemReference o = itemReference) ->
    exists out : grace.favorite_seam.MarkOutcome,
      grace.favorite_service.mark rt reads personReference itemReference = inr out /\
      (* Operation 4: every favorite the call writes carries the first marked instant it is given, and it writes one at least *)
      (exists w : grace.favorite.Favorite, In (grace.favorite_seam.Write_Record w) (grace.favorite_seam.markOutcome_writes out)) /\
      (forall w : grace.favorite.Favorite, In (grace.favorite_seam.Write_Record w) (grace.favorite_seam.markOutcome_writes out) -> grace.favorite.favorite_firstMarkedInstant w = grace.favorite_seam.read_now reads).

(* Operation 5: IF no favorite EXISTS for the pair THEN [Mark] MUST stand the favorite in marked. *)
Definition operation_5 : Prop :=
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
    (* Operation 5: no favorite EXISTS for the pair *)
    ~ (exists o : grace.favorite.Favorite, In o (grace.favorite_seam.read_favorites reads) /\ grace.favorite.favorite_personReference o = personReference /\ grace.favorite.favorite_itemReference o = itemReference) ->
    exists out : grace.favorite_seam.MarkOutcome,
      grace.favorite_service.mark rt reads personReference itemReference = inr out /\
      (* Operation 5: every favorite the call writes stands in marked, and it writes one at least *)
      (exists w : grace.favorite.Favorite, In (grace.favorite_seam.Write_Record w) (grace.favorite_seam.markOutcome_writes out)) /\
      (forall w : grace.favorite.Favorite, In (grace.favorite_seam.Write_Record w) (grace.favorite_seam.markOutcome_writes out) -> grace.favorite.favorite_status w = (grace.favorite.FavoriteState_Marked tt)).

(* Operation 6: IF the favorite's status EQUALS unmarked THEN [Mark] MUST stand the favorite in marked. *)
Definition operation_6 : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string) (itemReference : string) (before after : list grace.favorite.Favorite) (favorite : grace.favorite.Favorite),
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
    (* not Operation 7: the favorite's status EQUALS marked *)
    grace.favorite.favorite_status favorite <> (grace.favorite.FavoriteState_Marked tt) ->
    (* the favorite the call addresses: the first of the read's favorites that carries the person reference and item reference the call carries *)
    grace.favorite_seam.read_favorites reads = before ++ favorite :: after ->
    Forall (fun r : grace.favorite.Favorite => ~ (grace.favorite.favorite_personReference r = personReference /\ grace.favorite.favorite_itemReference r = itemReference)) before ->
    grace.favorite.favorite_personReference favorite = personReference ->
    grace.favorite.favorite_itemReference favorite = itemReference ->
    (* Operation 6: the favorite's status EQUALS unmarked *)
    grace.favorite.favorite_status favorite = (grace.favorite.FavoriteState_Unmarked tt) ->
    exists out : grace.favorite_seam.MarkOutcome,
      grace.favorite_service.mark rt reads personReference itemReference = inr out /\
      (* Operation 6: every favorite the call writes stands in marked, and it writes one at least *)
      (exists w : grace.favorite.Favorite, In (grace.favorite_seam.Write_Record w) (grace.favorite_seam.markOutcome_writes out)) /\
      (forall w : grace.favorite.Favorite, In (grace.favorite_seam.Write_Record w) (grace.favorite_seam.markOutcome_writes out) -> grace.favorite.favorite_status w = (grace.favorite.FavoriteState_Marked tt)).

(* Operation 9: IF the favorite's status EQUALS marked THEN [Unmark] MUST stand the favorite in unmarked. *)
Definition operation_9 : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string) (itemReference : string) (before after : list grace.favorite.Favorite) (favorite : grace.favorite.Favorite),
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
    (* not Operation 10: the favorite's status EQUALS unmarked *)
    grace.favorite.favorite_status favorite <> (grace.favorite.FavoriteState_Unmarked tt) ->
    (* not Operation 11: no favorite EXISTS for the pair *)
    (exists o : grace.favorite.Favorite, In o (grace.favorite_seam.read_favorites reads) /\ grace.favorite.favorite_personReference o = personReference /\ grace.favorite.favorite_itemReference o = itemReference) ->
    (* the favorite the call addresses: the first of the read's favorites that carries the person reference and item reference the call carries *)
    grace.favorite_seam.read_favorites reads = before ++ favorite :: after ->
    Forall (fun r : grace.favorite.Favorite => ~ (grace.favorite.favorite_personReference r = personReference /\ grace.favorite.favorite_itemReference r = itemReference)) before ->
    grace.favorite.favorite_personReference favorite = personReference ->
    grace.favorite.favorite_itemReference favorite = itemReference ->
    (* Operation 9: the favorite's status EQUALS marked *)
    grace.favorite.favorite_status favorite = (grace.favorite.FavoriteState_Marked tt) ->
    exists out : grace.favorite_seam.UnmarkOutcome,
      grace.favorite_service.unmark rt reads personReference itemReference = inr out /\
      (* Operation 9: every favorite the call writes stands in unmarked, and it writes one at least *)
      (exists w : grace.favorite.Favorite, In (grace.favorite_seam.Write_Record w) (grace.favorite_seam.unmarkOutcome_writes out)) /\
      (forall w : grace.favorite.Favorite, In (grace.favorite_seam.Write_Record w) (grace.favorite_seam.unmarkOutcome_writes out) -> grace.favorite.favorite_status w = (grace.favorite.FavoriteState_Unmarked tt)).
