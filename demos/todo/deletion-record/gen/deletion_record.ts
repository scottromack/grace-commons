// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/deletion-record.idd by tools/grace/lower_types.py
 */

/**
 * One deletion record (Term records: deletion record — the record that one record was destroyed, carrying destroyed pattern, destroyed id, destruction instant, authority kind, authority reference and actor reference)
 */
export interface DeletionRecord {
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

