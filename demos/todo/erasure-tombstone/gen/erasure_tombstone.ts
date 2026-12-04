// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/erasure-tombstone.idd by tools/grace/lower_types.py
 */

/**
 * One erasure tombstone (Term records: erasure tombstone — the record that one record was destroyed, carrying destroyed pattern, destroyed id, destruction instant, authority kind, authority reference and actor reference.)
 */
export interface ErasureTombstone {
  readonly destroyedId: string;
  readonly destroyedPattern: string;
  /**
   * instant
   */
  readonly destructionInstant: string;
  readonly authorityKind: string;
  readonly authorityRef: string;
  readonly actorRef: string;
}

