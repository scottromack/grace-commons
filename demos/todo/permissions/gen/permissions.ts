// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/permissions.idd by tools/grace/lower_types.py
 */

/**
 * The status (Term status): active | revoked
 */
export type GrantState = { readonly tag: "active" } | { readonly tag: "revoked" };


/**
 * One grant (Term records: grant record — one binding, carrying grant id, subject reference (an actor id), action scope, grant instant, status and, once withdrawn, revocation instant.)
 */
export interface Grant {
  readonly subjectRef: string;
  readonly actionScope: string;
  /**
   * instant
   */
  readonly grantedAt: string;
  readonly revokedAt: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly status: GrantState;
  readonly grantId: string;
}

