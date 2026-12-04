// Generated from library/apps/todo/index.md by tools/grace/lower_app.py; never edited.
// The flows of the app's actions whose rows call only built atoms; each run through store/runner.ts's runApp by app.ts.
export const flows = {
 "make list": {
  "session": true,
  "inputs": [
   {
    "name": "name",
    "optional": false
   }
  ],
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
  "inputs": [
   {
    "name": "list id",
    "optional": false
   },
   {
    "name": "name",
    "optional": false
   }
  ],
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
  "inputs": [
   {
    "name": "list id",
    "optional": false
   }
  ],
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
    "action": "Delete List"
   }
  ],
  "answer": 0
 },
 "add task": {
  "session": true,
  "inputs": [
   {
    "name": "list id",
    "optional": false
   },
   {
    "name": "description",
    "optional": false
   },
   {
    "name": "note",
    "optional": true
   }
  ],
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
  "inputs": [
   {
    "name": "list id",
    "optional": false
   },
   {
    "name": "task id",
    "optional": false
   },
   {
    "name": "new description",
    "optional": false
   },
   {
    "name": "new note",
    "optional": true
   }
  ],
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
  "inputs": [
   {
    "name": "list id",
    "optional": false
   },
   {
    "name": "task id",
    "optional": false
   },
   {
    "name": "place",
    "optional": false
   }
  ],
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
  "inputs": [
   {
    "name": "list id",
    "optional": false
   },
   {
    "name": "task id",
    "optional": false
   }
  ],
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
 "restore task": {
  "session": true,
  "inputs": [
   {
    "name": "list id",
    "optional": false
   },
   {
    "name": "task id",
    "optional": false
   }
  ],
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
    "rule": "App check 17",
    "form": "confirm",
    "call": {
     "atom": "Task",
     "action": "Read Task"
    },
    "answers": {
     "record carrying": "list id",
     "value": "the call's",
     "of": "task"
    }
   },
   {
    "rule": "App check 18",
    "form": "refuse where",
    "where": {
     "call": {
      "atom": "Task",
      "action": "Read Task"
     },
     "inputs": {
      "task id": {
       "from": "the call"
      }
     },
     "answers not": {
      "record carrying": "list id",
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
    "action": "Restore"
   }
  ],
  "answer": 0
 },
 "complete": {
  "session": true,
  "inputs": [
   {
    "name": "list id",
    "optional": false
   },
   {
    "name": "task id",
    "optional": false
   }
  ],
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
  "inputs": [
   {
    "name": "list id",
    "optional": false
   },
   {
    "name": "task id",
    "optional": false
   }
  ],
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
 "sign in": {
  "session": false,
  "inputs": [
   {
    "name": "email",
    "optional": false
   },
   {
    "name": "password",
    "optional": false
   }
  ],
  "gate": null,
  "checks": [],
  "calls": [
   {
    "atom": "Profile",
    "action": "Find By Email"
   },
   {
    "atom": "Credential",
    "action": "Verify"
   },
   {
    "atom": "Session",
    "action": "Issue"
   }
  ],
  "answer": 2
 },
 "sign out": {
  "session": true,
  "inputs": [],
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
 "request sign up": {
  "session": false,
  "inputs": [
   {
    "name": "email",
    "optional": false
   }
  ],
  "gate": null,
  "checks": [],
  "calls": [
   {
    "atom": "Profile",
    "action": "Find By Email"
   },
   {
    "atom": "Actor Identity",
    "action": "Mint Actor Id",
    "when": {
     "call": 0,
     "answers": "none"
    }
   },
   {
    "atom": "Credential",
    "action": "Register",
    "when": {
     "call": 0,
     "answers": "none"
    }
   },
   {
    "atom": "Notification",
    "action": "Create",
    "when": {
     "call": 0,
     "answers": "none"
    }
   }
  ],
  "answer": null,
  "success": "ok"
 },
 "finish sign up": {
  "session": false,
  "inputs": [
   {
    "name": "actor id",
    "optional": false
   },
   {
    "name": "link token",
    "optional": false
   },
   {
    "name": "email",
    "optional": false
   },
   {
    "name": "password",
    "optional": false
   },
   {
    "name": "user name",
    "optional": true
   }
  ],
  "gate": null,
  "checks": [],
  "calls": [
   {
    "atom": "Credential",
    "action": "Verify"
   },
   {
    "atom": "Session",
    "action": "Issue"
   },
   {
    "atom": "Credential",
    "action": "Revoke"
   },
   {
    "atom": "Profile",
    "action": "Create"
   },
   {
    "atom": "Credential",
    "action": "Register"
   },
   {
    "atom": "Credential",
    "action": "Verify"
   },
   {
    "atom": "Session",
    "action": "Issue"
   }
  ],
  "answer": 6
 },
 "request reset": {
  "session": false,
  "inputs": [
   {
    "name": "email",
    "optional": false
   }
  ],
  "gate": null,
  "checks": [],
  "calls": [
   {
    "atom": "Profile",
    "action": "Find By Email"
   },
   {
    "atom": "Credential",
    "action": "Read",
    "when": {
     "call": 0,
     "answers": "found"
    }
   },
   {
    "atom": "Credential",
    "action": "Revoke",
    "when": {
     "call": 0,
     "answers": "found"
    }
   },
   {
    "atom": "Credential",
    "action": "Register",
    "when": {
     "call": 0,
     "answers": "found"
    }
   },
   {
    "atom": "Notification",
    "action": "Create",
    "when": {
     "call": 0,
     "answers": "found"
    }
   }
  ],
  "answer": null,
  "success": "ok"
 },
 "finish reset": {
  "session": false,
  "inputs": [
   {
    "name": "actor id",
    "optional": false
   },
   {
    "name": "link token",
    "optional": false
   },
   {
    "name": "email",
    "optional": false
   },
   {
    "name": "new password",
    "optional": false
   }
  ],
  "gate": null,
  "checks": [],
  "calls": [
   {
    "atom": "Credential",
    "action": "Verify"
   },
   {
    "atom": "Session",
    "action": "Issue"
   },
   {
    "atom": "Credential",
    "action": "Revoke"
   },
   {
    "atom": "Credential",
    "action": "Read"
   },
   {
    "atom": "Credential",
    "action": "Rotate"
   },
   {
    "atom": "Credential",
    "action": "Register"
   }
  ],
  "answer": null,
  "success": "ok"
 },
 "read my lists": {
  "session": true,
  "inputs": [],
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
   },
   {
    "atom": "Task",
    "action": "Read"
   }
  ],
  "answer": null,
  "read": {
   "every": {
    "rule": "App check 6",
    "record": "list",
    "atom": "List",
    "where": [
     {
      "key": "list id",
      "projection": "list_id",
      "named by": {
       "atom": "Permissions",
       "read": "Read",
       "record": "grant",
       "state": {
        "field": "status",
        "projection": "status",
        "member": "active"
       },
       "subject": {
        "field": "subject reference",
        "projection": "subject_ref",
        "is": "the caller"
       },
       "scope": {
        "field": "action scope",
        "projection": "action_scope",
        "standing": "member",
        "bytes": "<list id>:member"
       }
      }
     },
     {
      "call": {
       "atom": "List",
       "action": "Read List"
      },
      "of": "list id",
      "projection": "list_id",
      "answers": {
       "arm": "found"
      }
     }
    ]
   },
   "none outside": {
    "rule": "App check 10",
    "of": "App check 6"
   },
   "order": {
    "rule": "App check 11",
    "field": "list id",
    "projection": "list_id",
    "direction": "ascending"
   },
   "carries": {
    "rule": "App check 12, App check 19",
    "items": [
     {
      "field": "list id",
      "projection": "list_id"
     },
     {
      "field": "name",
      "projection": "name"
     },
     {
      "field": "author",
      "projection": "author"
     },
     {
      "term": "shown name",
      "of field": "author",
      "projection": "author",
      "calls": [
       {
        "atom": "Profile",
        "action": "Read Profile"
       }
      ]
     },
     {
      "count of": "task",
      "state": "pending",
      "state field": "state",
      "in": {
       "call": {
        "atom": "Task",
        "action": "Read"
       },
       "inputs": {
        "list id": {
         "from": "the record",
         "record": "list",
         "field": "list id"
        },
        "window": {
         "term": "one week",
         "definition": "the window the app passes to Task's Read, 604800 seconds (seven days of 86400 seconds each, no calendar and no timezone); a done task lies inside it where its completion instant does not precede now by more than that, the instant exactly one week back included (Task's Read; Execution Contract Query 2)."
        }
       }
      },
      "projection": "pending_task_count"
     }
    ]
   }
  }
 },
 "read my email": {
  "session": true,
  "inputs": [],
  "gate": null,
  "checks": [],
  "calls": [
   {
    "atom": "Profile",
    "action": "Read Profile"
   }
  ],
  "answer": null,
  "read": {
   "field": {
    "rule": "App check 20",
    "call": {
     "atom": "Profile",
     "action": "Read Profile"
    },
    "inputs": {
     "actor id": {
      "from": "the caller"
     }
    },
    "arm": "found",
    "record": "profile",
    "field": "email",
    "projection": "email"
   },
   "none where": {
    "rule": "App check 21",
    "call": {
     "atom": "Profile",
     "action": "Read Profile"
    },
    "inputs": {
     "actor id": {
      "from": "the caller"
     }
    },
    "answers": {
     "arm": "none"
    }
   }
  }
 },
 "read list": {
  "session": true,
  "inputs": [
   {
    "name": "list id",
    "optional": false
   }
  ],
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
  "answer": null,
  "read": {
   "every": {
    "rule": "App check 13",
    "record": "task",
    "atom": "Task",
    "where": [
     {
      "source": {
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
       }
      }
     },
     {
      "key": "task id",
      "projection": "task_id",
      "in answer of": {
       "call": {
        "atom": "Ordering",
        "action": "Read Order"
       },
       "inputs": {
        "list id": {
         "from": "the call"
        }
       }
      }
     }
    ]
   },
   "none outside": {
    "rule": "App check 14",
    "of": "App check 13"
   },
   "order": {
    "rule": "App check 15",
    "answer of": {
     "call": {
      "atom": "Ordering",
      "action": "Read Order"
     },
     "inputs": {
      "list id": {
       "from": "the call"
      }
     }
    },
    "field": "task id",
    "projection": "task_id"
   },
   "carries": {
    "rule": "App check 16",
    "items": [
     {
      "field of the call": "place",
      "in": {
       "call": {
        "atom": "Ordering",
        "action": "Read Order"
       },
       "inputs": {
        "list id": {
         "from": "the call"
        }
       }
      },
      "by": "task id",
      "projection": "task_id"
     },
     {
      "term": "shown name",
      "of field": "completer",
      "projection": "completed_by",
      "calls": [
       {
        "atom": "Profile",
        "action": "Read Profile"
       }
      ]
     }
    ]
   }
  }
 }
} as const;
/** Actions left out, each with the atoms it waits for. */
export const waiting = {} as const;
