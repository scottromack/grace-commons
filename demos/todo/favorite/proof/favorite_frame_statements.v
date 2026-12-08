(* Generated from library/atoms/favorite.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST NOT <verb>`, about the function Hydra's coder
   printed (grace.favorite_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.favorite grace.favorite_seam grace.favorite_service.

(* Operation 7: IF the favorite's status EQUALS marked THEN [Mark] MUST NOT write. *)
Definition operation_7 : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string) (itemReference : string) (before after : list grace.favorite.Favorite) (favorite : grace.favorite.Favorite),
    (* every call *)
    (* the favorite the call addresses: the first of the read's favorites that carries the person reference and item reference the call carries *)
    grace.favorite_seam.read_favorites reads = before ++ favorite :: after ->
    Forall (fun r : grace.favorite.Favorite => ~ (grace.favorite.favorite_personReference r = personReference /\ grace.favorite.favorite_itemReference r = itemReference)) before ->
    grace.favorite.favorite_personReference favorite = personReference ->
    grace.favorite.favorite_itemReference favorite = itemReference ->
    (* Operation 7: the favorite's status EQUALS marked *)
    grace.favorite.favorite_status favorite = (grace.favorite.FavoriteState_Marked tt) ->
    match grace.favorite_service.mark rt reads personReference itemReference with
    | inr out => (* Operation 7: the call writes nothing *)
        grace.favorite_seam.markOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 10: IF the favorite's status EQUALS unmarked THEN [Unmark] MUST NOT write. *)
Definition operation_10 : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string) (itemReference : string) (before after : list grace.favorite.Favorite) (favorite : grace.favorite.Favorite),
    (* every call *)
    (* the favorite the call addresses: the first of the read's favorites that carries the person reference and item reference the call carries *)
    grace.favorite_seam.read_favorites reads = before ++ favorite :: after ->
    Forall (fun r : grace.favorite.Favorite => ~ (grace.favorite.favorite_personReference r = personReference /\ grace.favorite.favorite_itemReference r = itemReference)) before ->
    grace.favorite.favorite_personReference favorite = personReference ->
    grace.favorite.favorite_itemReference favorite = itemReference ->
    (* Operation 10: the favorite's status EQUALS unmarked *)
    grace.favorite.favorite_status favorite = (grace.favorite.FavoriteState_Unmarked tt) ->
    match grace.favorite_service.unmark rt reads personReference itemReference with
    | inr out => (* Operation 10: the call writes nothing *)
        grace.favorite_seam.unmarkOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 11: IF no favorite EXISTS for the pair THEN [Unmark] MUST NOT write. *)
Definition operation_11 : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string) (itemReference : string),
    (* every call *)
    (* Operation 11: no favorite EXISTS for the pair *)
    ~ (exists o : grace.favorite.Favorite, In o (grace.favorite_seam.read_favorites reads) /\ grace.favorite.favorite_personReference o = personReference /\ grace.favorite.favorite_itemReference o = itemReference) ->
    match grace.favorite_service.unmark rt reads personReference itemReference with
    | inr out => (* Operation 11: the call writes nothing *)
        grace.favorite_seam.unmarkOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 15: [Look Up] MUST NOT write. *)
Definition operation_15 : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string) (itemReference : string),
    (* every call *)
    match grace.favorite_service.lookUp rt reads personReference itemReference with
    | inr out => (* Operation 15: the call writes nothing *)
        grace.favorite_seam.lookUpOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 19: [List] MUST NOT write. *)
Definition operation_19 : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string),
    (* every call *)
    match grace.favorite_service.list_ rt reads personReference with
    | inr out => (* Operation 19: the call writes nothing *)
        grace.favorite_seam.listOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 27: [List] MUST NOT answer an unmarked favorite. *)
Definition operation_27 : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string),
    (* every call *)
    match grace.favorite_service.list_ rt reads personReference with
    | inr out => (* Operation 27: every favorite answered is, by its fields, one the read holds not standing in unmarked *)
        (forall a : grace.favorite_seam.ListFavorites, In a (grace.favorite_seam.listOutcome_answer out) -> exists t : grace.favorite.Favorite, In t (grace.favorite_seam.read_favorites reads) /\ grace.favorite.favorite_status t <> (grace.favorite.FavoriteState_Unmarked tt) /\ grace.favorite_seam.listFavorites_itemReference a = grace.favorite.favorite_itemReference t /\ grace.favorite_seam.listFavorites_firstMarkedInstant a = grace.favorite.favorite_firstMarkedInstant t)
    | inl _ => True
    end.

(* Operation 28: [List] MUST NOT answer a favorite carrying another person reference. *)
Definition operation_28 : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string),
    (* every call *)
    match grace.favorite_service.list_ rt reads personReference with
    | inr out => (* Operation 28: every favorite answered is, by its fields, one the read holds carrying the person reference the call carries *)
        (forall a : grace.favorite_seam.ListFavorites, In a (grace.favorite_seam.listOutcome_answer out) -> exists t : grace.favorite.Favorite, In t (grace.favorite_seam.read_favorites reads) /\ grace.favorite.favorite_personReference t = personReference /\ grace.favorite_seam.listFavorites_itemReference a = grace.favorite.favorite_itemReference t /\ grace.favorite_seam.listFavorites_firstMarkedInstant a = grace.favorite.favorite_firstMarkedInstant t)
    | inl _ => True
    end.
