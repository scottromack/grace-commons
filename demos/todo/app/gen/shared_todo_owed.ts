// Generated from library/apps/shared-todo/index.md and the need and offer lines of its atoms by tools/grace/lower_app.py --owed; never edited.
// The calls the bonds owe after a call (Bonds Term owed call): the on end calls (Key 3), the follow-up calls (Follow-up 1)
// and the referential integrity checks of the keys a follow-up call takes (Key 22), as data, each naming the bond it keeps. The function that makes them is gen/shared_todo_owing.ts, printed by --step.
/** Each action an offer names under ends: where its deleted parent keys are, and the on end calls owed. */
export const ends = {
 "List Delete List": {
  "key": {
   "input": 0
  },
  "instance": "List",
  "action": "Delete List",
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
  "instance": "Task",
  "action": "Delete List Tasks",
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
  "instance": "Credential",
  "action": "Revoke",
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
   "instance": "Invitation",
   "after": "Accept",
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
   "instance": "Credential",
   "after": "Verify",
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
