// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/actor-identity.idd by tools/grace/lower_types.py
 */

/**
 * One attestation (Term records: attestation — one binding, carrying attestation id, action reference, actor reference, proof and attestation instant; actor — one party who acts, carrying the actor id the atom minted and its actor type)
 */
export interface Attestation {
  readonly actionRef: string;
  readonly actorRef: string;
  readonly proof: string;
  /**
   * instant
   */
  readonly attestedAt: string;
  readonly attestationId: string;
}


/**
 * One actor (Term actor), identified by the actor id
 */
export interface Actor {
  readonly actorId: string;
  readonly actorType: string;
}

