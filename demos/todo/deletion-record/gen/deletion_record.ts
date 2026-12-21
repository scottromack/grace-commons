// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/deletion-record.idd by tools/grace/lower_types.py
 */

/**
 * One key value (Term key value): one key the destroyed record carried — a key word paired with the opaque value the destroyed record carried under that word
 */
export interface KeyValue {
  readonly keyWord: string;
  readonly value: string;
}


/**
 * One deletion record (Term records: deletion record — the record that one record was destroyed, carrying destroyed pattern, destroyed id, destruction instant, authority kind, authority reference, actor reference and key values)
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
  readonly keyValues: ReadonlyArray<KeyValue>;
}

