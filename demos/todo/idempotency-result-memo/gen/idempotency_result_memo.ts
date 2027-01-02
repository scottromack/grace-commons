// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/idempotency-result-memo.idd by tools/grace/lower_types.py
 */

/**
 * One memo (Term records: memo — one result kept against one idempotency key, under one memo id)
 */
export interface Memo {
  readonly memoId: string;
  readonly idempotencyKey: string;
  readonly requestDigest: string;
  readonly result: string;
  /**
   * instant
   */
  readonly keptAt: string;
  readonly memoEnd: string;
}

