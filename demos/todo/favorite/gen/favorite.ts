// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/favorite.idd by tools/grace/lower_types.py
 */

/**
 * The status (Term status): marked | unmarked
 */
export type FavoriteState = { readonly tag: "marked" } | { readonly tag: "unmarked" };


/**
 * One favorite (Term records: favorite — one person's mark on one item, carrying person reference, item reference, first marked instant and status)
 */
export interface Favorite {
  readonly personReference: string;
  readonly itemReference: string;
  /**
   * instant
   */
  readonly firstMarkedInstant: string;
  readonly status: FavoriteState;
}

