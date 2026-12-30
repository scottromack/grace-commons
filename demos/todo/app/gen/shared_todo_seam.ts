// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step
 */

/**
 * a value an atom's call takes or answers, opaque to the app; its shape is the runtime's
 */
export interface Value {}


/**
 * the shared runtime pieces the app's steps read values through, written once per target
 */
export interface Runtime {
  /**
   * the arm a call's answer is in, or the text of an answer that is one word (Permitted's)
   */
  readonly tagOf: ((...args: any[]) => any);
  /**
   * what an answer's arm carries, or a refusal a call answered
   */
  readonly valueOf: ((...args: any[]) => any);
  /**
   * a field of a value, by the name it is held under; nothing where it has none
   */
  readonly field: ((...args: any[]) => any);
  /**
   * an optional input of the call, blank where the call omits it (GRACE-lang Term blank: absent)
   */
  readonly omitted: ((...args: any[]) => any);
  /**
   * a code-quoted value of the page, as a value
   */
  readonly text: ((...args: any[]) => any);
  /**
   * an answer's arm that carries nothing (`ok`; Session's `not-known` failure)
   */
  readonly arm: ((...args: any[]) => any);
  /**
   * the value is a string (Execution Contract Input 1: one that is none is malformed)
   */
  readonly isText: ((...args: any[]) => any);
  /**
   * the value is a whole number (Execution Contract Input 1, of an input an atom declares one)
   */
  readonly isWhole: ((...args: any[]) => any);
  /**
   * the two values are the same value (Execution Contract Logic confinement 10's code-point equality, of text)
   */
  readonly same: ((...args: any[]) => any);
  /**
   * a filter naming fields' values (an atom's Term filter), each field by the name it is held under
   */
  readonly filter: ((...args: any[]) => any);
  /**
   * the records an answer holds, in its order
   */
  readonly items: ((...args: any[]) => any);
  /**
   * an answer that is the values one after another, in their order (the form `the answer carries each <record> of <a call's answer> with its <field>`)
   */
  readonly listOf: ((...args: any[]) => any);
  /**
   * the values that are not blank, the first of equals kept, an optional one as the value it holds (a list worked out: each actor id once, Term person on the list)
   */
  readonly once: ((...args: any[]) => any);
  /**
   * the first instant is before the second, instants compared as instants (Term overdue, Term due today)
   */
  readonly precedes: ((...args: any[]) => any);
  /**
   * a yes or a no as a value an answer carries (the marks overdue and due today)
   */
  readonly truth: ((...args: any[]) => any);
  /**
   * a whole number as a value (a place in a sequence: Term place)
   */
  readonly number: ((...args: any[]) => any);
  /**
   * the blank value an answer carries for a field that holds none (GRACE-lang Term blank)
   */
  readonly blank: Value;
  /**
   * the value's text with that suffix taken off where it ends in it (Term scope length)
   */
  readonly dropSuffix: ((...args: any[]) => any);
  /**
   * the values in code-point order of their text (Bonds Key 32; Execution Contract Logic confinement 10)
   */
  readonly ordered: ((...args: any[]) => any);
  /**
   * the value is nothing: an input the call omits, or no record a find answers
   */
  readonly isAbsent: ((...args: any[]) => any);
  /**
   * the value is blank: nothing, empty text, or an optional field not given (GRACE-lang Term blank: absent)
   */
  readonly isBlank: ((...args: any[]) => any);
  /**
   * the values' text, one after another (Term list scope: `<list id>:<standing>`)
   */
  readonly join: ((...args: any[]) => any);
  /**
   * the record of a list an answer holds whose field is the value, or nothing
   */
  readonly find: ((...args: any[]) => any);
  /**
   * a duration of that many seconds, as the target's atoms take one
   */
  readonly seconds: ((...args: any[]) => any);
  /**
   * a length of time as its whole number of seconds, as Capability's lifespan takes one (Term lifespan)
   */
  readonly wholeSeconds: ((...args: any[]) => any);
  /**
   * the value's text before its last such character, blank where it holds none (Term bearer key)
   */
  readonly beforeLast: ((...args: any[]) => any);
  /**
   * the value's text after its last such character, blank where it holds none (Term bearer key)
   */
  readonly afterLast: ((...args: any[]) => any);
  /**
   * an answer of named values, each by the name it is held under (the form `answer none where`'s items)
   */
  readonly record: ((...args: any[]) => any);
  /**
   * no value: an answer not made
   */
  readonly nothing: Value;
  /**
   * the value a Register or Rotate carries as its expiry instant to ask for none (Credential Term no expiry)
   */
  readonly noExpiry: Value;
  /**
   * an email as the call carries it, trimmed and every letter A to Z made a to z (Profile Term normalized email)
   */
  readonly normalizedEmail: ((...args: any[]) => any);
  /**
   * a user name as the call carries it, its leading and trailing whitespace taken off (Profile Term trimmed user name)
   */
  readonly trimmed: ((...args: any[]) => any);
  /**
   * the text of an email after its last at sign, blank where it holds none
   */
  readonly domainOf: ((...args: any[]) => any);
  /**
   * the value is a valid email address as the HTML Living Standard defines one (Profile Term valid emails)
   */
  readonly inValidEmails: ((...args: any[]) => any);
  /**
   * the value is longer than that many code points (Execution Contract Input 2's count)
   */
  readonly longerThan: ((...args: any[]) => any);
  /**
   * the value is shorter than that many code points; blank counts as none (Execution Contract Input 2's count)
   */
  readonly shorterThan: ((...args: any[]) => any);
}


/**
 * a call of an atom's action
 */
export interface Call {
  /**
   * the atom instance, by the page's name
   */
  readonly atom: string;
  /**
   * the atom's action, by its page's name
   */
  readonly action: string;
  /**
   * its arguments, one for each input, in its order
   */
  readonly args: ReadonlyArray<Value>;
  /**
   * a refusal of the call is its answer, not the action's (App answer 1)
   */
  readonly answersRefusal: boolean;
  /**
   * what the host supplies at the seam for the call, by the name the atom reads it under, or nothing
   */
  readonly seam: Value;
}


/**
 * a call made once for each record an earlier answer holds; its answer is the list of their answers
 */
export interface Each {
  /**
   * the atom instance, by the page's name
   */
  readonly atom: string;
  /**
   * the atom's action, by its page's name
   */
  readonly action: string;
  /**
   * each call's arguments, in the order the answer held the records
   */
  readonly args: ReadonlyArray<ReadonlyArray<Value>>;
}


/**
 * a refusal that carries a value
 */
export interface Refusal {
  /**
   * the refusal
   */
  readonly code: string;
  /**
   * what it carries
   */
  readonly carries: Value;
}


/**
 * what an app action does next
 */
export type Next = { readonly tag: "call"; readonly value: Call } | { readonly tag: "each"; readonly value: Each } | { readonly tag: "refuse"; readonly value: string } | { readonly tag: "refuseCarrying"; readonly value: Refusal } | { readonly tag: "answer"; readonly value: Value };

