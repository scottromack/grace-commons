(* Generated from library/atoms/favorite.idd by tools/grace/rocq_statements.py: one statement for each invariant
   read as a property of one read, and each action that writes, of the form `IF <invariant> holds of the read THEN it holds of the read after the call's writes`,
   about the function Hydra's coder printed (grace.favorite_service). Never edited: a statement changes only when its rule
   or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.favorite grace.favorite_seam grace.favorite_service.

(* The read after a call's writes, as the store keeps them (demos/todo/store/store.sdd: a put stands the
   record under its key in place of any record the key named, a remove takes out the record the key names;
   Database 4 and 6): a record write puts, a take out removes, a row of another of the atom's tables puts
   under its own key, and an append is the journal's, no record of the read. *)
Definition put_favorites (rs : list (grace.favorite.Favorite)) (w : grace.favorite_seam.Write) : list (grace.favorite.Favorite) :=
  match w with
  | grace.favorite_seam.Write_Record r => r :: List.filter (fun o => negb (String.eqb (grace.favorite.favorite_personReference o) (grace.favorite.favorite_personReference r) && String.eqb (grace.favorite.favorite_itemReference o) (grace.favorite.favorite_itemReference r))) rs
  | grace.favorite_seam.Write_TakeOut k => List.filter (fun o => negb (String.eqb (grace.favorite.favorite_personReference o) (grace.favorite.favorite_personReference k) && String.eqb (grace.favorite.favorite_itemReference o) (grace.favorite.favorite_itemReference k))) rs
  | _ => rs
  end.
Definition after (r : grace.favorite_seam.Read) (ws : list grace.favorite_seam.Write) : grace.favorite_seam.Read :=
  grace.favorite_seam.Build_Read (grace.favorite_seam.read_now r) (List.fold_left put_favorites ws (grace.favorite_seam.read_favorites r)).

(* Invariant 1.1: Two favorites MUST NOT share a pair. *)
Definition invariant_1_1 (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) : Prop :=
  forall a b : grace.favorite.Favorite, In a (grace.favorite_seam.read_favorites reads) -> In b (grace.favorite_seam.read_favorites reads) -> grace.favorite.favorite_personReference a = grace.favorite.favorite_personReference b -> grace.favorite.favorite_itemReference a = grace.favorite.favorite_itemReference b -> a = b.

(* Invariant 1.1, kept by [Mark]: Two favorites MUST NOT share a pair. *)
Definition invariant_1_1_kept_by_mark : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string) (itemReference : string) (out : grace.favorite_seam.MarkOutcome),
    (* the invariant holds of the read *)
    invariant_1_1 rt reads ->
    grace.favorite_service.mark rt reads personReference itemReference = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_1 rt (after reads (grace.favorite_seam.markOutcome_writes out)).

(* Invariant 1.1, kept by [Unmark]: Two favorites MUST NOT share a pair. *)
Definition invariant_1_1_kept_by_unmark : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string) (itemReference : string) (out : grace.favorite_seam.UnmarkOutcome),
    (* the invariant holds of the read *)
    invariant_1_1 rt reads ->
    grace.favorite_service.unmark rt reads personReference itemReference = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_1 rt (after reads (grace.favorite_seam.unmarkOutcome_writes out)).
