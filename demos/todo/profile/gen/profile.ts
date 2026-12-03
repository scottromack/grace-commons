// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/profile.idd by tools/grace/lower_types.py
 */

/**
 * One profile (Term records: profile — one person's email and optional user name under the person's actor id, carrying owner, email, user name and creation instant.)
 */
export interface Profile {
  readonly actorId: string;
  readonly email: string;
  readonly userName: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  /**
   * instant
   */
  readonly creationInstant: string;
}

