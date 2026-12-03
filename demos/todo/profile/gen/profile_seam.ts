// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/profile.idd by tools/grace/lower_actions.py
 */

import type * as $type_profile from "./profile.js";

/**
 * The shared runtime pieces, written once per target (lowering-task.md)
 */
export interface Runtime {
  /**
   * GRACE-lang Term blank: absent, empty, or White_Space only
   */
  readonly isBlank: ((...args: any[]) => any);
  /**
   * Execution Contract Input 1: not well-formed text for its kind
   */
  readonly isMalformed: ((...args: any[]) => any);
  /**
   * the description policy (Term description): trim, then normal form C
   */
  readonly normalize: ((...args: any[]) => any);
  /**
   * Term email cap
   */
  readonly emailCap: number;
  /**
   * Term user name cap
   */
  readonly userNameCap: number;
  /**
   * GRACE-lang Term blank: the value with its leading and trailing White_Space taken off
   */
  readonly trim: ((...args: any[]) => any);
  /**
   * Term normalized email: an email as the call carries it, with its leading and trailing whitespace taken off (GRACE-lang Term blank) and every letter A to Z made the matching letter a to z; nothing else in it changes.
   */
  readonly normalizeEmail: ((...args: any[]) => any);
  /**
   * Term valid emails: whether the value is one of them
   */
  readonly inValidEmails: ((...args: any[]) => any);
}


/**
 * What the transaction read and the host injected for one call
 */
export interface Read {
  /**
   * Term now: the deployment's clock reading at the call, injected (Logic confinement 11)
   */
  readonly now: string;
  /**
   * the records the call addresses, read inside the transaction (Database 1, 2; Read 1)
   */
  readonly profiles: ReadonlyArray<$type_profile.Profile>;
}


/**
 * What the journal need is handed for one admitted call; the profile events record itself is opaque (Shared vocabulary), so the journal's offer gives it its form
 */
export interface Event {
  /**
   * the action whose admitted call this is
   */
  readonly action: string;
  /**
   * the record as the call leaves it
   */
  readonly profile: $type_profile.Profile;
}


/**
 * A write the runtime applies inside the call's transaction: a record stands as given, one journal record is appended through the atom's journal need, or the record with this key is taken out (a key of several parts, owner: the record taken out, whose key the store reads from it)
 */
export type Write = { readonly tag: "record"; readonly value: $type_profile.Profile } | { readonly tag: "append"; readonly value: Event } | { readonly tag: "takeOut"; readonly value: $type_profile.Profile } | { readonly tag: "erase"; readonly value: $type_profile.Profile };


/**
 * The refusals Create's guards answer, in its refuses line's order
 */
export type CreateRejection = { readonly tag: "invalidRequest" } | { readonly tag: "invalidActor" } | { readonly tag: "invalidEmail" } | { readonly tag: "invalidUserName" } | { readonly tag: "profileExists" } | { readonly tag: "emailTaken" };


/**
 * What Create answers when admitted (ok), and the writes it asks of the transaction
 */
export interface CreateOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * The refusals Set User Name's guards answer, in its refuses line's order
 */
export type SetUserNameRejection = { readonly tag: "invalidRequest" } | { readonly tag: "invalidActor" } | { readonly tag: "invalidUserName" } | { readonly tag: "unknownProfile" };


/**
 * What Set User Name answers when admitted (ok), and the writes it asks of the transaction
 */
export interface SetUserNameOutcome {
  readonly answer: string;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * Term found
 */
export interface ReadProfileFound {
  readonly email: string;
  readonly userName: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly displayName: string;
  /**
   * instant
   */
  readonly creationInstant: string;
}


/**
 * What Read Profile answers: found(email, user_name, display_name, creation_instant) or none
 */
export type ReadProfileAnswer = { readonly tag: "found"; readonly value: ReadProfileFound } | { readonly tag: "none" };


/**
 * What Read Profile answers when admitted (found(email, user_name, display_name, creation_instant)), and the writes it asks of the transaction
 */
export interface ReadProfileOutcome {
  readonly answer: ReadProfileAnswer;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * Term found
 */
export interface FindByEmailFound {
  readonly actorId: string;
  readonly userName: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly displayName: string;
  /**
   * instant
   */
  readonly creationInstant: string;
}


/**
 * What Find By Email answers: found(actor_id, user_name, display_name, creation_instant) or none
 */
export type FindByEmailAnswer = { readonly tag: "found"; readonly value: FindByEmailFound } | { readonly tag: "none" };


/**
 * What Find By Email answers when admitted (found(actor_id, user_name, display_name, creation_instant)), and the writes it asks of the transaction
 */
export interface FindByEmailOutcome {
  readonly answer: FindByEmailAnswer;
  readonly writes: ReadonlyArray<Write>;
}


/**
 * Term destroyed
 */
export interface DestroyDestroyed {
  readonly actorId: string;
}


/**
 * What Destroy answers: destroyed(actor_id) or none
 */
export type DestroyAnswer = { readonly tag: "destroyed"; readonly value: DestroyDestroyed } | { readonly tag: "none" };


/**
 * The refusals Destroy's guards answer, in its refuses line's order
 */
export type DestroyRejection = { readonly tag: "invalidRequest" } | { readonly tag: "invalidActor" };


/**
 * What Destroy answers when admitted (destroyed(actor_id)), and the writes it asks of the transaction
 */
export interface DestroyOutcome {
  readonly answer: DestroyAnswer;
  readonly writes: ReadonlyArray<Write>;
}

