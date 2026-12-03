// Generated from library/apps/todo/index.md by tools/grace/lower_app.py; never edited.
// The flows of the app's actions whose rows call only built atoms; each run through store/runner.ts's runApp by app.ts.
export const flows = {
 "make list": {
  "session": true,
  "gate": null,
  "checks": [],
  "calls": [
   {
    "atom": "List",
    "action": "Make List"
   },
   {
    "atom": "Permissions",
    "action": "Grant"
   }
  ],
  "answer": 0
 },
 "rename list": {
  "session": true,
  "gate": {
   "rule": "App permission 1",
   "standing": "author",
   "on": "list id",
   "asks": [
    "Permissions",
    "Permitted"
   ]
  },
  "checks": [],
  "calls": [
   {
    "atom": "List",
    "action": "Rename List"
   }
  ],
  "answer": 0
 },
 "delete list": {
  "session": true,
  "gate": {
   "rule": "App permission 1",
   "standing": "author",
   "on": "list id",
   "asks": [
    "Permissions",
    "Permitted"
   ]
  },
  "checks": [],
  "calls": [
   {
    "atom": "Ordering",
    "action": "Read Order"
   },
   {
    "atom": "Task",
    "action": "Delete"
   },
   {
    "atom": "List",
    "action": "Delete List"
   }
  ],
  "answer": 1
 },
 "add task": {
  "session": true,
  "gate": {
   "rule": "App permission 1",
   "standing": "author",
   "on": "list id",
   "asks": [
    "Permissions",
    "Permitted"
   ]
  },
  "checks": [
   {
    "rule": "App check 3",
    "form": "confirm",
    "call": {
     "atom": "List",
     "action": "Read List"
    },
    "answers": {
     "arm": "found",
     "record": "list"
    }
   },
   {
    "rule": "App check 8",
    "form": "refuse where",
    "where": {
     "call": {
      "atom": "List",
      "action": "Read List"
     },
     "inputs": {
      "list id": {
       "from": "the call"
      }
     },
     "answers": {
      "arm": "none"
     }
    },
    "refusal": "not-known"
   }
  ],
  "calls": [
   {
    "atom": "Task",
    "action": "Add"
   },
   {
    "atom": "Ordering",
    "action": "Place Item"
   }
  ],
  "answer": 0
 },
 "edit task": {
  "session": true,
  "gate": {
   "rule": "App permission 1",
   "standing": "author",
   "on": "list id",
   "asks": [
    "Permissions",
    "Permitted"
   ]
  },
  "checks": [
   {
    "rule": "App check 1",
    "form": "confirm",
    "call": {
     "atom": "Task",
     "action": "Read"
    },
    "answers": {
     "record carrying": "task id",
     "value": "the call's",
     "of": "task"
    }
   },
   {
    "rule": "App check 7",
    "form": "refuse where",
    "where": {
     "call": {
      "atom": "Task",
      "action": "Read"
     },
     "inputs": {
      "list id": {
       "from": "the call"
      },
      "window": {
       "term": "one week",
       "definition": "the window the app passes to Task's Read, 604800 seconds (seven days of 86400 seconds each, no calendar and no timezone); a done task lies inside it where its completion instant does not precede now by more than that, the instant exactly one week back included (Task's Read; Execution Contract Query 2)."
      }
     },
     "answers not": {
      "record carrying": "task id",
      "value": "the call's",
      "of": "task"
     }
    },
    "refusal": "not-known"
   }
  ],
  "calls": [
   {
    "atom": "Task",
    "action": "Edit"
   }
  ],
  "answer": 0
 },
 "move task": {
  "session": true,
  "gate": {
   "rule": "App permission 1",
   "standing": "author",
   "on": "list id",
   "asks": [
    "Permissions",
    "Permitted"
   ]
  },
  "checks": [
   {
    "rule": "App check 1",
    "form": "confirm",
    "call": {
     "atom": "Task",
     "action": "Read"
    },
    "answers": {
     "record carrying": "task id",
     "value": "the call's",
     "of": "task"
    }
   },
   {
    "rule": "App check 7",
    "form": "refuse where",
    "where": {
     "call": {
      "atom": "Task",
      "action": "Read"
     },
     "inputs": {
      "list id": {
       "from": "the call"
      },
      "window": {
       "term": "one week",
       "definition": "the window the app passes to Task's Read, 604800 seconds (seven days of 86400 seconds each, no calendar and no timezone); a done task lies inside it where its completion instant does not precede now by more than that, the instant exactly one week back included (Task's Read; Execution Contract Query 2)."
      }
     },
     "answers not": {
      "record carrying": "task id",
      "value": "the call's",
      "of": "task"
     }
    },
    "refusal": "not-known"
   },
   {
    "rule": "App check 5",
    "form": "refuse where",
    "where": {
     "read of": "App check 1",
     "record": "task",
     "state": "done"
    },
    "refusal": "not-known"
   }
  ],
  "calls": [
   {
    "atom": "Ordering",
    "action": "Move Item"
   }
  ],
  "answer": 0
 },
 "delete task": {
  "session": true,
  "gate": {
   "rule": "App permission 1",
   "standing": "author",
   "on": "list id",
   "asks": [
    "Permissions",
    "Permitted"
   ]
  },
  "checks": [
   {
    "rule": "App check 1",
    "form": "confirm",
    "call": {
     "atom": "Task",
     "action": "Read"
    },
    "answers": {
     "record carrying": "task id",
     "value": "the call's",
     "of": "task"
    }
   },
   {
    "rule": "App check 7",
    "form": "refuse where",
    "where": {
     "call": {
      "atom": "Task",
      "action": "Read"
     },
     "inputs": {
      "list id": {
       "from": "the call"
      },
      "window": {
       "term": "one week",
       "definition": "the window the app passes to Task's Read, 604800 seconds (seven days of 86400 seconds each, no calendar and no timezone); a done task lies inside it where its completion instant does not precede now by more than that, the instant exactly one week back included (Task's Read; Execution Contract Query 2)."
      }
     },
     "answers not": {
      "record carrying": "task id",
      "value": "the call's",
      "of": "task"
     }
    },
    "refusal": "not-known"
   }
  ],
  "calls": [
   {
    "atom": "Task",
    "action": "Delete"
   }
  ],
  "answer": 0
 },
 "complete": {
  "session": true,
  "gate": {
   "rule": "App permission 2",
   "standing": "member",
   "on": "list id",
   "asks": [
    "Permissions",
    "Permitted"
   ]
  },
  "checks": [
   {
    "rule": "App check 1",
    "form": "confirm",
    "call": {
     "atom": "Task",
     "action": "Read"
    },
    "answers": {
     "record carrying": "task id",
     "value": "the call's",
     "of": "task"
    }
   },
   {
    "rule": "App check 7",
    "form": "refuse where",
    "where": {
     "call": {
      "atom": "Task",
      "action": "Read"
     },
     "inputs": {
      "list id": {
       "from": "the call"
      },
      "window": {
       "term": "one week",
       "definition": "the window the app passes to Task's Read, 604800 seconds (seven days of 86400 seconds each, no calendar and no timezone); a done task lies inside it where its completion instant does not precede now by more than that, the instant exactly one week back included (Task's Read; Execution Contract Query 2)."
      }
     },
     "answers not": {
      "record carrying": "task id",
      "value": "the call's",
      "of": "task"
     }
    },
    "refusal": "not-known"
   }
  ],
  "calls": [
   {
    "atom": "Task",
    "action": "Complete"
   }
  ],
  "answer": 0
 },
 "reopen task": {
  "session": true,
  "gate": {
   "rule": "App permission 2",
   "standing": "member",
   "on": "list id",
   "asks": [
    "Permissions",
    "Permitted"
   ]
  },
  "checks": [
   {
    "rule": "App check 1",
    "form": "confirm",
    "call": {
     "atom": "Task",
     "action": "Read"
    },
    "answers": {
     "record carrying": "task id",
     "value": "the call's",
     "of": "task"
    }
   },
   {
    "rule": "App check 7",
    "form": "refuse where",
    "where": {
     "call": {
      "atom": "Task",
      "action": "Read"
     },
     "inputs": {
      "list id": {
       "from": "the call"
      },
      "window": {
       "term": "one week",
       "definition": "the window the app passes to Task's Read, 604800 seconds (seven days of 86400 seconds each, no calendar and no timezone); a done task lies inside it where its completion instant does not precede now by more than that, the instant exactly one week back included (Task's Read; Execution Contract Query 2)."
      }
     },
     "answers not": {
      "record carrying": "task id",
      "value": "the call's",
      "of": "task"
     }
    },
    "refusal": "not-known"
   }
  ],
  "calls": [
   {
    "atom": "Task",
    "action": "Reopen"
   }
  ],
  "answer": 0
 },
 "sign out": {
  "session": true,
  "gate": null,
  "checks": [],
  "calls": [
   {
    "atom": "Session",
    "action": "Revoke"
   }
  ],
  "answer": 0
 },
 "read my lists": {
  "session": true,
  "gate": null,
  "checks": [],
  "calls": [
   {
    "atom": "Permissions",
    "action": "Read"
   },
   {
    "atom": "List",
    "action": "Read List"
   },
   {
    "atom": "Profile",
    "action": "Read Profile"
   }
  ],
  "answer": null
 },
 "read list": {
  "session": true,
  "gate": {
   "rule": "App permission 2",
   "standing": "member",
   "on": "list id",
   "asks": [
    "Permissions",
    "Permitted"
   ]
  },
  "checks": [
   {
    "rule": "App check 3",
    "form": "confirm",
    "call": {
     "atom": "List",
     "action": "Read List"
    },
    "answers": {
     "arm": "found",
     "record": "list"
    }
   },
   {
    "rule": "App check 8",
    "form": "refuse where",
    "where": {
     "call": {
      "atom": "List",
      "action": "Read List"
     },
     "inputs": {
      "list id": {
       "from": "the call"
      }
     },
     "answers": {
      "arm": "none"
     }
    },
    "refusal": "not-known"
   }
  ],
  "calls": [
   {
    "atom": "List",
    "action": "Read List"
   },
   {
    "atom": "Ordering",
    "action": "Read Order"
   },
   {
    "atom": "Task",
    "action": "Read"
   },
   {
    "atom": "Profile",
    "action": "Read Profile"
   }
  ],
  "answer": null
 }
} as const;
/** Actions left out, each with the atoms it waits for. */
export const waiting = {"sign in": ["Credential"], "request sign up": ["Credential", "Notification"], "finish sign up": ["Credential"], "request reset": ["Credential", "Notification"], "finish reset": ["Credential"]} as const;
