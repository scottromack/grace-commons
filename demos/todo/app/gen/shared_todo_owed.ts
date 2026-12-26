// Generated from library/apps/shared-todo/index.md and the need and offer lines of its atoms by tools/grace/lower_app.py --owed; never edited.
// The calls the bonds owe after a call (Bonds Term owed call): the on end calls (Key 3), the follow-up calls (Follow-up 1)
// and the referential integrity checks of the keys a follow-up call takes (Key 22). No line of the app writes them.
/** Each action an offer names under ends: where its deleted parent keys are, and the on end calls owed. */
export const ends = {
 "List Delete List": {
  "key": {
   "input": 0
  },
  "calls": [
   {
    "atom": "Task",
    "action": "Delete List Tasks",
    "bond": "Task's key need of list id that pairs tasks, Bonds Key 3"
   },
   {
    "atom": "task Ordering",
    "action": "Remove List Sequence",
    "bond": "task Ordering's key need of opaque that pairs sequences, Bonds Key 3, Bond instance 6"
   },
   {
    "atom": "list Ordering",
    "action": "Remove Item Everywhere",
    "bond": "list Ordering's key need of item that pairs entries, Bonds Key 3, Bond instance 7"
   },
   {
    "atom": "Invitation",
    "action": "Revoke List Invitations",
    "bond": "Invitation's key need of list id that pairs invitations, Bonds Key 3"
   }
  ]
 },
 "Task Delete List Tasks": {
  "key": {
   "answer": true
  },
  "calls": [
   {
    "atom": "task Ordering",
    "action": "Remove Item Everywhere",
    "bond": "task Ordering's key need of item that pairs entries, Bonds Key 3, Bond instance 5"
   },
   {
    "atom": "Assignment",
    "action": "Recall For Task",
    "bond": "Assignment's key need of item that pairs assignments, Bonds Key 3, Bond instance 11"
   },
   {
    "atom": "Due Date",
    "action": "Clear",
    "bond": "Due Date's key need of item that pairs due dates, Bonds Key 3, Bond instance 9"
   }
  ]
 },
 "Credential Revoke": {
  "key": {
   "input": 0
  },
  "calls": [
   {
    "atom": "Session",
    "action": "Revoke Sessions For Credential",
    "bond": "Session's key need of credential id that pairs sessions, Bonds Key 3"
   },
   {
    "atom": "Delegation",
    "action": "Revoke Delegations For Client",
    "bond": "Delegation's key need of credential id that pairs delegations, Bonds Key 3"
   }
  ]
 }
} as const;
/** Each action a follow-up offer names under after: the follow-up calls owed where it answers what the offer names. */
export const follows = {
 "Invitation Accept": [
  {
   "answering": "accepted",
   "takes": [
    "acceptingIdentityRef",
    "offeredScope"
   ],
   "checks": [
    {
     "atom": "Actor Identity",
     "action": "Read Actor",
     "place": 0,
     "bond": "Permissions' key need of actor id that pairs grants, Bonds Key 22"
    }
   ],
   "atom": "Permissions",
   "action": "Grant",
   "supplied": {
    "accept": [],
    "accept and sign up": []
   },
   "bond": "Permissions' follow-up need of Grant, Bonds Follow-up 1"
  }
 ],
 "Credential Verify": [
  {
   "answering": "verified",
   "takes": [
    "principalRef",
    "credentialId"
   ],
   "checks": [
    {
     "atom": "Actor Identity",
     "action": "Read Actor",
     "place": 0,
     "bond": "Session's key need of actor id that pairs sessions, Bonds Key 22"
    },
    {
     "atom": "Credential",
     "action": "Read",
     "place": 1,
     "bond": "Session's key need of credential id that pairs sessions, Bonds Key 22",
     "filter": "credentialId"
    }
   ],
   "atom": "Session",
   "action": "Issue",
   "supplied": {
    "sign in": [
     "shared todo",
     null
    ],
    "sign in with a provider": [
     "shared todo",
     null
    ],
    "finish sign up": [
     "shared todo",
     null
    ],
    "accept and sign up": [
     "shared todo",
     null
    ],
    "finish reset": [
     "shared todo",
     null
    ],
    "change password": [
     "shared todo",
     null
    ],
    "App permission 49 (a deployment action)": [
     "shared todo",
     null
    ]
   },
   "bond": "Session's follow-up need of Issue, Bonds Follow-up 1"
  }
 ]
} as const;
/** What the bond lines do not say, and is not printed. */
export const left = [] as const;
/** An owed call: its kind, the atom instance and its action by the page's names, its arguments, the bond that
 *  owes it. */
export type Owed = { kind: "check" | "on end" | "follow-up"; atom: string; action: string; args: unknown[]; bond: string };
/** Code-point order (Bonds Key 32; Execution Contract Logic confinement 10). */
const byCodePoint = (a: string, b: string) => {
  const x = [...a], y = [...b];
  for (let i = 0; i < Math.min(x.length, y.length); i++) {
    const d = x[i].codePointAt(0)! - y[i].codePointAt(0)!;
    if (d) return d;
  }
  return x.length - y.length;
};
/** The calls owed after one call answers, in the order Term owed call gives: the on end calls of each value the call
 *  ends, instance by instance, each instance's in code-point order of the deleted parent keys (Key 3, Key 32); then,
 *  where the call answers what a follow-up offer names and the call is made in an app action (Follow-up 1), each
 *  follow-up call's referential integrity checks (Key 22) and the follow-up call, its first inputs taken from the
 *  answer by place (Follow-up 2) and the rest the values the app action's row names (Follow-up 8). */
export function owed(appAction: string | undefined, atom: string, action: string, args: unknown[], answer: any): Owed[] {
  const out: Owed[] = [];
  const e = (ends as any)[`${atom} ${action}`];
  if (e) {
    const keys = ("input" in e.key ? [args[e.key.input]] : Array.isArray(answer) ? answer : []).map(String).sort(byCodePoint);
    for (const c of e.calls) for (const k of keys) out.push({ kind: "on end", atom: c.atom, action: c.action, args: [k], bond: c.bond });
  }
  if (appAction === undefined) return out;
  for (const f of (follows as any)[`${atom} ${action}`] ?? []) {
    if (answer?.tag !== f.answering) continue;
    const taken = f.takes.map((p: string) => answer.value[p]);
    for (const k of f.checks)
      out.push({ kind: "check", atom: k.atom, action: k.action, args: [k.filter ? { [k.filter]: taken[k.place] } : taken[k.place]], bond: k.bond });
    const rest = f.supplied[appAction];
    if (!rest) throw new Error(`${appAction}: its row names no value for ${f.atom}'s ${f.action} beside what it takes (Bonds Follow-up 8)`);
    out.push({ kind: "follow-up", atom: f.atom, action: f.action, args: [...taken, ...rest], bond: f.bond });
  }
  return out;
}
