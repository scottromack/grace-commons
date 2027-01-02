// Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py; never edited.
// The flows of the app's actions whose rows call only built atoms; each run through store/runner.ts's runApp by app.ts.
export const flows = {
 "make list": {
  "session": true,
  "inputs": [
   {
    "name": "name",
    "optional": false
   },
   {
    "name": "request key",
    "optional": true
   }
  ],
  "gate": null,
  "checks": [],
  "calls": [
   {
    "atom": "Idempotency Result Memo",
    "action": "Read Result"
   },
   {
    "atom": "List",
    "action": "Make List"
   },
   {
    "atom": "Actor Identity",
    "action": "Read Actor"
   },
   {
    "atom": "Permissions",
    "action": "Read",
    "when": {
     "call": 2,
     "answers": "of the actor type ai"
    }
   },
   {
    "atom": "Permissions",
    "action": "Grant"
   },
   {
    "atom": "Permissions",
    "action": "Grant"
   },
   {
    "atom": "Permissions",
    "action": "Grant",
    "when": {
     "call": 3,
     "answers": "holds a list of one or more grants"
    }
   },
   {
    "atom": "Permissions",
    "action": "Grant",
    "when": {
     "call": 3,
     "answers": "holds a list of one or more grants"
    }
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "when": {
     "call": 3,
     "answers": "holds a list of one or more grants"
    },
    "of": "Ordering"
   },
   {
    "atom": "Idempotency Result Memo",
    "action": "Keep Result"
   }
  ],
  "answer": 1,
  "answer rule": "the make list row"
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
   "rule": "Term need permission",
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
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": 0,
  "answer rule": "App answer 3"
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
   "rule": "Term need permission",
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
  "answer": 0,
  "answer rule": "App answer 3"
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
   "rule": "Term need permission",
   "standing": "member",
   "on": "list id",
   "asks": [
    "Permissions",
    "Permitted"
   ]
  },
  "checks": [],
  "calls": [
   {
    "atom": "Task",
    "action": "Add"
   },
   {
    "atom": "task Ordering",
    "action": "Place Item",
    "of": "Ordering"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": 0,
  "answer rule": "the add task row"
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
   "rule": "Term need permission",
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
     "action": "the read the row names"
    },
    "answers": {
     "record carrying": "task id",
     "value": "the call's",
     "of": "task"
    },
    "per action": {
     "edit task": {
      "action": "Read"
     },
     "delete task": {
      "action": "Read"
     },
     "move task": {
      "action": "Read Active"
     },
     "take": {
      "action": "Read Active"
     },
     "complete": {
      "action": "Read"
     },
     "reopen task": {
      "action": "Read"
     },
     "drop": {
      "action": "Read Active"
     },
     "unassign": {
      "action": "Read Active"
     },
     "reassign": {
      "action": "Read Active"
     },
     "move to list": {
      "action": "Read Active"
     },
     "set due date": {
      "action": "Read Active"
     },
     "clear due date": {
      "action": "Read Active"
     },
     "set reaction": {
      "action": "Read"
     },
     "replace reaction": {
      "action": "Read"
     },
     "clear reaction": {
      "action": "Read"
     },
     "clear any reaction": {
      "action": "Read"
     }
    }
   }
  ],
  "calls": [
   {
    "atom": "Task",
    "action": "Read"
   },
   {
    "atom": "Task",
    "action": "Edit"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": 1,
  "answer rule": "App answer 3"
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
   "rule": "Term need permission",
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
     "action": "the read the row names"
    },
    "answers": {
     "record carrying": "task id",
     "value": "the call's",
     "of": "task"
    },
    "per action": {
     "edit task": {
      "action": "Read"
     },
     "delete task": {
      "action": "Read"
     },
     "move task": {
      "action": "Read Active"
     },
     "take": {
      "action": "Read Active"
     },
     "complete": {
      "action": "Read"
     },
     "reopen task": {
      "action": "Read"
     },
     "drop": {
      "action": "Read Active"
     },
     "unassign": {
      "action": "Read Active"
     },
     "reassign": {
      "action": "Read Active"
     },
     "move to list": {
      "action": "Read Active"
     },
     "set due date": {
      "action": "Read Active"
     },
     "clear due date": {
      "action": "Read Active"
     },
     "set reaction": {
      "action": "Read"
     },
     "replace reaction": {
      "action": "Read"
     },
     "clear reaction": {
      "action": "Read"
     },
     "clear any reaction": {
      "action": "Read"
     }
    }
   }
  ],
  "calls": [
   {
    "atom": "Task",
    "action": "Read Active"
   },
   {
    "atom": "task Ordering",
    "action": "Move Item",
    "of": "Ordering"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": 1,
  "answer rule": "App answer 3"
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
   "rule": "Term need permission",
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
     "action": "the read the row names"
    },
    "answers": {
     "record carrying": "task id",
     "value": "the call's",
     "of": "task"
    },
    "per action": {
     "edit task": {
      "action": "Read"
     },
     "delete task": {
      "action": "Read"
     },
     "move task": {
      "action": "Read Active"
     },
     "take": {
      "action": "Read Active"
     },
     "complete": {
      "action": "Read"
     },
     "reopen task": {
      "action": "Read"
     },
     "drop": {
      "action": "Read Active"
     },
     "unassign": {
      "action": "Read Active"
     },
     "reassign": {
      "action": "Read Active"
     },
     "move to list": {
      "action": "Read Active"
     },
     "set due date": {
      "action": "Read Active"
     },
     "clear due date": {
      "action": "Read Active"
     },
     "set reaction": {
      "action": "Read"
     },
     "replace reaction": {
      "action": "Read"
     },
     "clear reaction": {
      "action": "Read"
     },
     "clear any reaction": {
      "action": "Read"
     }
    }
   }
  ],
  "calls": [
   {
    "atom": "Task",
    "action": "Read"
   },
   {
    "atom": "Task",
    "action": "Delete"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": 1,
  "answer rule": "App answer 3"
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
   "rule": "Term need permission",
   "standing": "member",
   "on": "list id",
   "asks": [
    "Permissions",
    "Permitted"
   ]
  },
  "checks": [],
  "calls": [
   {
    "atom": "Task",
    "action": "Restore"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": 0,
  "answer rule": "App answer 3"
 },
 "move to list": {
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
    "name": "new list id",
    "optional": false
   }
  ],
  "gate": {
   "rule": "Term need permission",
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
     "action": "the read the row names"
    },
    "answers": {
     "record carrying": "task id",
     "value": "the call's",
     "of": "task"
    },
    "per action": {
     "edit task": {
      "action": "Read"
     },
     "delete task": {
      "action": "Read"
     },
     "move task": {
      "action": "Read Active"
     },
     "take": {
      "action": "Read Active"
     },
     "complete": {
      "action": "Read"
     },
     "reopen task": {
      "action": "Read"
     },
     "drop": {
      "action": "Read Active"
     },
     "unassign": {
      "action": "Read Active"
     },
     "reassign": {
      "action": "Read Active"
     },
     "move to list": {
      "action": "Read Active"
     },
     "set due date": {
      "action": "Read Active"
     },
     "clear due date": {
      "action": "Read Active"
     },
     "set reaction": {
      "action": "Read"
     },
     "replace reaction": {
      "action": "Read"
     },
     "clear reaction": {
      "action": "Read"
     },
     "clear any reaction": {
      "action": "Read"
     }
    }
   }
  ],
  "calls": [
   {
    "atom": "Task",
    "action": "Read Active"
   },
   {
    "atom": "Task",
    "action": "Move"
   },
   {
    "atom": "task Ordering",
    "action": "Remove Item",
    "of": "Ordering"
   },
   {
    "atom": "task Ordering",
    "action": "Place Item",
    "of": "Ordering"
   },
   {
    "atom": "Assignment",
    "action": "Active For"
   },
   {
    "atom": "Permissions",
    "action": "Permitted",
    "when": {
     "call": 4,
     "answers": "assignment"
    }
   },
   {
    "atom": "Assignment",
    "action": "Recall For Task",
    "when": {
     "call": 5,
     "answers": "not permitted"
    }
   },
   {
    "atom": "Reaction",
    "action": "Count"
   },
   {
    "atom": "Permissions",
    "action": "Read",
    "when": {
     "call": 7,
     "answers": "holds a tally of one or more reaction names"
    }
   },
   {
    "atom": "Reaction",
    "action": "Look Up",
    "when": {
     "call": 7,
     "answers": "holds a tally of one or more reaction names"
    }
   },
   {
    "atom": "Permissions",
    "action": "Permitted",
    "when": {
     "call": 7,
     "answers": "holds a tally of one or more reaction names"
    }
   },
   {
    "atom": "Reaction",
    "action": "Clear",
    "when": {
     "call": 10,
     "answers": "not permitted"
    }
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": 1,
  "answer rule": "the move to list row"
 },
 "set due date": {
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
    "name": "due day",
    "optional": false
   }
  ],
  "gate": {
   "rule": "Term need permission",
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
     "action": "the read the row names"
    },
    "answers": {
     "record carrying": "task id",
     "value": "the call's",
     "of": "task"
    },
    "per action": {
     "edit task": {
      "action": "Read"
     },
     "delete task": {
      "action": "Read"
     },
     "move task": {
      "action": "Read Active"
     },
     "take": {
      "action": "Read Active"
     },
     "complete": {
      "action": "Read"
     },
     "reopen task": {
      "action": "Read"
     },
     "drop": {
      "action": "Read Active"
     },
     "unassign": {
      "action": "Read Active"
     },
     "reassign": {
      "action": "Read Active"
     },
     "move to list": {
      "action": "Read Active"
     },
     "set due date": {
      "action": "Read Active"
     },
     "clear due date": {
      "action": "Read Active"
     },
     "set reaction": {
      "action": "Read"
     },
     "replace reaction": {
      "action": "Read"
     },
     "clear reaction": {
      "action": "Read"
     },
     "clear any reaction": {
      "action": "Read"
     }
    }
   }
  ],
  "calls": [
   {
    "atom": "Task",
    "action": "Read Active"
   },
   {
    "atom": "Due Date",
    "action": "Set"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": 1,
  "answer rule": "App answer 3"
 },
 "clear due date": {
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
   "rule": "Term need permission",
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
     "action": "the read the row names"
    },
    "answers": {
     "record carrying": "task id",
     "value": "the call's",
     "of": "task"
    },
    "per action": {
     "edit task": {
      "action": "Read"
     },
     "delete task": {
      "action": "Read"
     },
     "move task": {
      "action": "Read Active"
     },
     "take": {
      "action": "Read Active"
     },
     "complete": {
      "action": "Read"
     },
     "reopen task": {
      "action": "Read"
     },
     "drop": {
      "action": "Read Active"
     },
     "unassign": {
      "action": "Read Active"
     },
     "reassign": {
      "action": "Read Active"
     },
     "move to list": {
      "action": "Read Active"
     },
     "set due date": {
      "action": "Read Active"
     },
     "clear due date": {
      "action": "Read Active"
     },
     "set reaction": {
      "action": "Read"
     },
     "replace reaction": {
      "action": "Read"
     },
     "clear reaction": {
      "action": "Read"
     },
     "clear any reaction": {
      "action": "Read"
     }
    }
   }
  ],
  "calls": [
   {
    "atom": "Task",
    "action": "Read Active"
   },
   {
    "atom": "Due Date",
    "action": "Clear"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": 1,
  "answer rule": "App answer 3"
 },
 "set reaction": {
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
    "name": "reaction name",
    "optional": false
   }
  ],
  "gate": {
   "rule": "Term need permission",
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
     "action": "the read the row names"
    },
    "answers": {
     "record carrying": "task id",
     "value": "the call's",
     "of": "task"
    },
    "per action": {
     "edit task": {
      "action": "Read"
     },
     "delete task": {
      "action": "Read"
     },
     "move task": {
      "action": "Read Active"
     },
     "take": {
      "action": "Read Active"
     },
     "complete": {
      "action": "Read"
     },
     "reopen task": {
      "action": "Read"
     },
     "drop": {
      "action": "Read Active"
     },
     "unassign": {
      "action": "Read Active"
     },
     "reassign": {
      "action": "Read Active"
     },
     "move to list": {
      "action": "Read Active"
     },
     "set due date": {
      "action": "Read Active"
     },
     "clear due date": {
      "action": "Read Active"
     },
     "set reaction": {
      "action": "Read"
     },
     "replace reaction": {
      "action": "Read"
     },
     "clear reaction": {
      "action": "Read"
     },
     "clear any reaction": {
      "action": "Read"
     }
    }
   }
  ],
  "calls": [
   {
    "atom": "Task",
    "action": "Read"
   },
   {
    "atom": "Reaction",
    "action": "React"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": 1,
  "answer rule": "App answer 3"
 },
 "replace reaction": {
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
    "name": "reaction name",
    "optional": false
   }
  ],
  "gate": {
   "rule": "Term need permission",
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
     "action": "the read the row names"
    },
    "answers": {
     "record carrying": "task id",
     "value": "the call's",
     "of": "task"
    },
    "per action": {
     "edit task": {
      "action": "Read"
     },
     "delete task": {
      "action": "Read"
     },
     "move task": {
      "action": "Read Active"
     },
     "take": {
      "action": "Read Active"
     },
     "complete": {
      "action": "Read"
     },
     "reopen task": {
      "action": "Read"
     },
     "drop": {
      "action": "Read Active"
     },
     "unassign": {
      "action": "Read Active"
     },
     "reassign": {
      "action": "Read Active"
     },
     "move to list": {
      "action": "Read Active"
     },
     "set due date": {
      "action": "Read Active"
     },
     "clear due date": {
      "action": "Read Active"
     },
     "set reaction": {
      "action": "Read"
     },
     "replace reaction": {
      "action": "Read"
     },
     "clear reaction": {
      "action": "Read"
     },
     "clear any reaction": {
      "action": "Read"
     }
    }
   }
  ],
  "calls": [
   {
    "atom": "Task",
    "action": "Read"
   },
   {
    "atom": "Reaction",
    "action": "Clear"
   },
   {
    "atom": "Reaction",
    "action": "React"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": 2,
  "answer rule": "the replace reaction row"
 },
 "clear reaction": {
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
   "rule": "Term need permission",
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
     "action": "the read the row names"
    },
    "answers": {
     "record carrying": "task id",
     "value": "the call's",
     "of": "task"
    },
    "per action": {
     "edit task": {
      "action": "Read"
     },
     "delete task": {
      "action": "Read"
     },
     "move task": {
      "action": "Read Active"
     },
     "take": {
      "action": "Read Active"
     },
     "complete": {
      "action": "Read"
     },
     "reopen task": {
      "action": "Read"
     },
     "drop": {
      "action": "Read Active"
     },
     "unassign": {
      "action": "Read Active"
     },
     "reassign": {
      "action": "Read Active"
     },
     "move to list": {
      "action": "Read Active"
     },
     "set due date": {
      "action": "Read Active"
     },
     "clear due date": {
      "action": "Read Active"
     },
     "set reaction": {
      "action": "Read"
     },
     "replace reaction": {
      "action": "Read"
     },
     "clear reaction": {
      "action": "Read"
     },
     "clear any reaction": {
      "action": "Read"
     }
    }
   }
  ],
  "calls": [
   {
    "atom": "Task",
    "action": "Read"
   },
   {
    "atom": "Reaction",
    "action": "Look Up"
   },
   {
    "atom": "Reaction",
    "action": "Withdraw"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": null,
  "success": "ok",
  "answer rule": "the clear reaction row"
 },
 "clear any reaction": {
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
   "rule": "Term need permission",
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
     "action": "the read the row names"
    },
    "answers": {
     "record carrying": "task id",
     "value": "the call's",
     "of": "task"
    },
    "per action": {
     "edit task": {
      "action": "Read"
     },
     "delete task": {
      "action": "Read"
     },
     "move task": {
      "action": "Read Active"
     },
     "take": {
      "action": "Read Active"
     },
     "complete": {
      "action": "Read"
     },
     "reopen task": {
      "action": "Read"
     },
     "drop": {
      "action": "Read Active"
     },
     "unassign": {
      "action": "Read Active"
     },
     "reassign": {
      "action": "Read Active"
     },
     "move to list": {
      "action": "Read Active"
     },
     "set due date": {
      "action": "Read Active"
     },
     "clear due date": {
      "action": "Read Active"
     },
     "set reaction": {
      "action": "Read"
     },
     "replace reaction": {
      "action": "Read"
     },
     "clear reaction": {
      "action": "Read"
     },
     "clear any reaction": {
      "action": "Read"
     }
    }
   }
  ],
  "calls": [
   {
    "atom": "Task",
    "action": "Read"
   },
   {
    "atom": "Reaction",
    "action": "Clear"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": null,
  "success": "ok",
  "answer rule": "the clear any reaction row"
 },
 "take": {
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
   "rule": "Term need permission",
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
     "action": "the read the row names"
    },
    "answers": {
     "record carrying": "task id",
     "value": "the call's",
     "of": "task"
    },
    "per action": {
     "edit task": {
      "action": "Read"
     },
     "delete task": {
      "action": "Read"
     },
     "move task": {
      "action": "Read Active"
     },
     "take": {
      "action": "Read Active"
     },
     "complete": {
      "action": "Read"
     },
     "reopen task": {
      "action": "Read"
     },
     "drop": {
      "action": "Read Active"
     },
     "unassign": {
      "action": "Read Active"
     },
     "reassign": {
      "action": "Read Active"
     },
     "move to list": {
      "action": "Read Active"
     },
     "set due date": {
      "action": "Read Active"
     },
     "clear due date": {
      "action": "Read Active"
     },
     "set reaction": {
      "action": "Read"
     },
     "replace reaction": {
      "action": "Read"
     },
     "clear reaction": {
      "action": "Read"
     },
     "clear any reaction": {
      "action": "Read"
     }
    }
   }
  ],
  "calls": [
   {
    "atom": "Task",
    "action": "Read Active"
   },
   {
    "atom": "Assignment",
    "action": "Assign"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": 1,
  "answer rule": "App answer 3"
 },
 "drop": {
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
   "rule": "Term need permission",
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
     "action": "the read the row names"
    },
    "answers": {
     "record carrying": "task id",
     "value": "the call's",
     "of": "task"
    },
    "per action": {
     "edit task": {
      "action": "Read"
     },
     "delete task": {
      "action": "Read"
     },
     "move task": {
      "action": "Read Active"
     },
     "take": {
      "action": "Read Active"
     },
     "complete": {
      "action": "Read"
     },
     "reopen task": {
      "action": "Read"
     },
     "drop": {
      "action": "Read Active"
     },
     "unassign": {
      "action": "Read Active"
     },
     "reassign": {
      "action": "Read Active"
     },
     "move to list": {
      "action": "Read Active"
     },
     "set due date": {
      "action": "Read Active"
     },
     "clear due date": {
      "action": "Read Active"
     },
     "set reaction": {
      "action": "Read"
     },
     "replace reaction": {
      "action": "Read"
     },
     "clear reaction": {
      "action": "Read"
     },
     "clear any reaction": {
      "action": "Read"
     }
    }
   }
  ],
  "calls": [
   {
    "atom": "Task",
    "action": "Read Active"
   },
   {
    "atom": "Assignment",
    "action": "Release"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": 1,
  "answer rule": "App answer 3"
 },
 "unassign": {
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
   "rule": "Term need permission",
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
     "action": "the read the row names"
    },
    "answers": {
     "record carrying": "task id",
     "value": "the call's",
     "of": "task"
    },
    "per action": {
     "edit task": {
      "action": "Read"
     },
     "delete task": {
      "action": "Read"
     },
     "move task": {
      "action": "Read Active"
     },
     "take": {
      "action": "Read Active"
     },
     "complete": {
      "action": "Read"
     },
     "reopen task": {
      "action": "Read"
     },
     "drop": {
      "action": "Read Active"
     },
     "unassign": {
      "action": "Read Active"
     },
     "reassign": {
      "action": "Read Active"
     },
     "move to list": {
      "action": "Read Active"
     },
     "set due date": {
      "action": "Read Active"
     },
     "clear due date": {
      "action": "Read Active"
     },
     "set reaction": {
      "action": "Read"
     },
     "replace reaction": {
      "action": "Read"
     },
     "clear reaction": {
      "action": "Read"
     },
     "clear any reaction": {
      "action": "Read"
     }
    }
   }
  ],
  "calls": [
   {
    "atom": "Task",
    "action": "Read Active"
   },
   {
    "atom": "Assignment",
    "action": "Recall For Task"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": 1,
  "answer rule": "App answer 3"
 },
 "reassign": {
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
    "name": "new assignee",
    "optional": false
   }
  ],
  "gate": {
   "rule": "Term need permission",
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
     "action": "the read the row names"
    },
    "answers": {
     "record carrying": "task id",
     "value": "the call's",
     "of": "task"
    },
    "per action": {
     "edit task": {
      "action": "Read"
     },
     "delete task": {
      "action": "Read"
     },
     "move task": {
      "action": "Read Active"
     },
     "take": {
      "action": "Read Active"
     },
     "complete": {
      "action": "Read"
     },
     "reopen task": {
      "action": "Read"
     },
     "drop": {
      "action": "Read Active"
     },
     "unassign": {
      "action": "Read Active"
     },
     "reassign": {
      "action": "Read Active"
     },
     "move to list": {
      "action": "Read Active"
     },
     "set due date": {
      "action": "Read Active"
     },
     "clear due date": {
      "action": "Read Active"
     },
     "set reaction": {
      "action": "Read"
     },
     "replace reaction": {
      "action": "Read"
     },
     "clear reaction": {
      "action": "Read"
     },
     "clear any reaction": {
      "action": "Read"
     }
    }
   }
  ],
  "calls": [
   {
    "atom": "Task",
    "action": "Read Active"
   },
   {
    "atom": "Permissions",
    "action": "Permitted"
   },
   {
    "atom": "Assignment",
    "action": "Active For"
   },
   {
    "atom": "Assignment",
    "action": "Reassign For Task",
    "when": {
     "call": 2,
     "answers": "assignment"
    }
   },
   {
    "atom": "Assignment",
    "action": "Assign",
    "when": {
     "call": 2,
     "answers": "none"
    }
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": null,
  "success": "ok",
  "answer rule": "the reassign row"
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
   "rule": "Term need permission",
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
     "action": "the read the row names"
    },
    "answers": {
     "record carrying": "task id",
     "value": "the call's",
     "of": "task"
    },
    "per action": {
     "edit task": {
      "action": "Read"
     },
     "delete task": {
      "action": "Read"
     },
     "move task": {
      "action": "Read Active"
     },
     "take": {
      "action": "Read Active"
     },
     "complete": {
      "action": "Read"
     },
     "reopen task": {
      "action": "Read"
     },
     "drop": {
      "action": "Read Active"
     },
     "unassign": {
      "action": "Read Active"
     },
     "reassign": {
      "action": "Read Active"
     },
     "move to list": {
      "action": "Read Active"
     },
     "set due date": {
      "action": "Read Active"
     },
     "clear due date": {
      "action": "Read Active"
     },
     "set reaction": {
      "action": "Read"
     },
     "replace reaction": {
      "action": "Read"
     },
     "clear reaction": {
      "action": "Read"
     },
     "clear any reaction": {
      "action": "Read"
     }
    }
   }
  ],
  "calls": [
   {
    "atom": "Task",
    "action": "Read"
   },
   {
    "atom": "Task",
    "action": "Complete"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": 1,
  "answer rule": "App answer 3"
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
   "rule": "Term need permission",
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
     "action": "the read the row names"
    },
    "answers": {
     "record carrying": "task id",
     "value": "the call's",
     "of": "task"
    },
    "per action": {
     "edit task": {
      "action": "Read"
     },
     "delete task": {
      "action": "Read"
     },
     "move task": {
      "action": "Read Active"
     },
     "take": {
      "action": "Read Active"
     },
     "complete": {
      "action": "Read"
     },
     "reopen task": {
      "action": "Read"
     },
     "drop": {
      "action": "Read Active"
     },
     "unassign": {
      "action": "Read Active"
     },
     "reassign": {
      "action": "Read Active"
     },
     "move to list": {
      "action": "Read Active"
     },
     "set due date": {
      "action": "Read Active"
     },
     "clear due date": {
      "action": "Read Active"
     },
     "set reaction": {
      "action": "Read"
     },
     "replace reaction": {
      "action": "Read"
     },
     "clear reaction": {
      "action": "Read"
     },
     "clear any reaction": {
      "action": "Read"
     }
    }
   }
  ],
  "calls": [
   {
    "atom": "Task",
    "action": "Read"
   },
   {
    "atom": "Task",
    "action": "Reopen"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": 1,
  "answer rule": "App answer 3"
 },
 "invite": {
  "session": true,
  "inputs": [
   {
    "name": "list id",
    "optional": false
   },
   {
    "name": "email",
    "optional": false
   },
   {
    "name": "request key",
    "optional": true
   }
  ],
  "gate": {
   "rule": "Term need permission",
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
    "atom": "Idempotency Result Memo",
    "action": "Read Result"
   },
   {
    "atom": "Profile",
    "action": "Find By Email"
   },
   {
    "atom": "Actor Identity",
    "action": "Mint Actor Id",
    "when": {
     "call": 1,
     "answers": "none"
    }
   },
   {
    "atom": "Invitation",
    "action": "Initiate"
   },
   {
    "atom": "Notification",
    "action": "Create"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   },
   {
    "atom": "Idempotency Result Memo",
    "action": "Keep Result"
   }
  ],
  "answer": null,
  "success": "ok",
  "answer rule": "the invite row"
 },
 "cancel invitation": {
  "session": true,
  "inputs": [
   {
    "name": "list id",
    "optional": false
   },
   {
    "name": "invitation id",
    "optional": false
   }
  ],
  "gate": {
   "rule": "Term need permission",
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
    "atom": "Invitation",
    "action": "Read"
   },
   {
    "atom": "Invitation",
    "action": "Revoke"
   }
  ],
  "answer": null,
  "success": "ok",
  "answer rule": "the cancel invitation row"
 },
 "accept": {
  "session": true,
  "inputs": [
   {
    "name": "invitation token",
    "optional": false
   }
  ],
  "gate": null,
  "checks": [],
  "calls": [
   {
    "atom": "Invitation",
    "action": "Accept"
   },
   {
    "atom": "Permissions",
    "action": "Grant"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": 0,
  "answer rule": "App answer 3"
 },
 "decline": {
  "session": true,
  "inputs": [
   {
    "name": "invitation token",
    "optional": false
   }
  ],
  "gate": null,
  "checks": [],
  "calls": [
   {
    "atom": "Invitation",
    "action": "Decline"
   }
  ],
  "answer": 0,
  "answer rule": "App answer 3"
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
  "answer": 2,
  "answer rule": "the sign in row"
 },
 "sign in with a provider": {
  "session": false,
  "inputs": [
   {
    "name": "provider",
    "optional": false
   },
   {
    "name": "email",
    "optional": false
   },
   {
    "name": "provider id",
    "optional": false
   },
   {
    "name": "provider name",
    "optional": false
   }
  ],
  "gate": null,
  "checks": [],
  "calls": [
   {
    "atom": "Credential",
    "action": "Read"
   },
   {
    "atom": "Profile",
    "action": "Find By Email"
   },
   {
    "atom": "Credential",
    "action": "Read",
    "when": {
     "call": 1,
     "answers": "found"
    }
   },
   {
    "atom": "Credential",
    "action": "Register",
    "when": {
     "call": 1,
     "answers": "found"
    }
   },
   {
    "atom": "Actor Identity",
    "action": "Mint Actor Id",
    "when": {
     "call": 1,
     "answers": "none"
    }
   },
   {
    "atom": "Profile",
    "action": "Create",
    "when": {
     "call": 1,
     "answers": "none"
    }
   },
   {
    "atom": "Credential",
    "action": "Register",
    "when": {
     "call": 1,
     "answers": "none"
    }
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
  "answer": 8,
  "answer rule": "the sign in with a provider row"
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
  "answer": 0,
  "answer rule": "App answer 3"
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
    "atom": "Capability",
    "action": "Allocate",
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
  "success": "ok",
  "answer rule": "the request sign up row"
 },
 "finish sign up": {
  "session": false,
  "inputs": [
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
    "atom": "Capability",
    "action": "Redeem"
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
  "answer": 4,
  "answer rule": "the finish sign up row"
 },
 "accept and sign up": {
  "session": false,
  "inputs": [
   {
    "name": "invitation token",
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
    "atom": "Invitation",
    "action": "Read"
   },
   {
    "atom": "Actor Identity",
    "action": "Mint Actor Id"
   },
   {
    "atom": "Invitation",
    "action": "Accept"
   },
   {
    "atom": "Permissions",
    "action": "Grant"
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
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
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
  "answer": 8,
  "answer rule": "the accept and sign up row"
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
    "atom": "Capability",
    "action": "Revoke Capabilities For Scope",
    "when": {
     "call": 0,
     "answers": "found"
    }
   },
   {
    "atom": "Capability",
    "action": "Allocate",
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
  "success": "ok",
  "answer rule": "the request reset row"
 },
 "finish reset": {
  "session": false,
  "inputs": [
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
    "atom": "Capability",
    "action": "Redeem"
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
  "success": "ok",
  "answer rule": "the finish reset row"
 },
 "set user name": {
  "session": true,
  "inputs": [
   {
    "name": "user name",
    "optional": false
   }
  ],
  "gate": null,
  "checks": [],
  "calls": [
   {
    "atom": "Profile",
    "action": "Set User Name"
   }
  ],
  "answer": 0,
  "answer rule": "App answer 3"
 },
 "set my place": {
  "session": true,
  "inputs": [
   {
    "name": "time zone",
    "optional": false
   },
   {
    "name": "week start",
    "optional": false
   }
  ],
  "gate": null,
  "checks": [],
  "calls": [
   {
    "atom": "Calendar Time",
    "action": "Change"
   },
   {
    "atom": "Calendar Time",
    "action": "Open",
    "when": {
     "call": 0,
     "answers": "not-known"
    }
   }
  ],
  "answer": null,
  "success": "ok",
  "answer rule": "the set my place row"
 },
 "change password": {
  "session": true,
  "inputs": [
   {
    "name": "current password",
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
    "action": "Rotate"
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
  "answer": 4,
  "answer rule": "the change password row"
 },
 "delete account": {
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
    "action": "Delete List"
   },
   {
    "atom": "task Ordering",
    "action": "Read Order",
    "of": "Ordering"
   },
   {
    "atom": "Task",
    "action": "Read Task"
   },
   {
    "atom": "Assignment",
    "action": "Active For"
   },
   {
    "atom": "Assignment",
    "action": "Recall"
   },
   {
    "atom": "Credential",
    "action": "Read"
   },
   {
    "atom": "Credential",
    "action": "Revoke"
   },
   {
    "atom": "Permissions",
    "action": "Revoke"
   },
   {
    "atom": "Credential",
    "action": "Read"
   },
   {
    "atom": "Credential",
    "action": "Revoke"
   },
   {
    "atom": "Session",
    "action": "Revoke Sessions For Credential"
   },
   {
    "atom": "Capability",
    "action": "Revoke Capabilities For Scope"
   },
   {
    "atom": "list Ordering",
    "action": "Remove List Sequence",
    "of": "Ordering"
   },
   {
    "atom": "Profile",
    "action": "Destroy"
   },
   {
    "atom": "Deletion Record",
    "action": "Record Destruction",
    "when": {
     "call": 14,
     "answers": "destroyed"
    }
   }
  ],
  "answer": null,
  "success": "ok",
  "answer rule": "the delete account row"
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
    "atom": "list Ordering",
    "action": "Read Order",
    "of": "Ordering"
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
   },
   {
    "atom": "Task",
    "action": "Read"
   },
   {
    "atom": "Profile",
    "action": "Read Profile"
   },
   {
    "atom": "Credential",
    "action": "Read"
   }
  ],
  "answer": null,
  "read": {
   "every": {
    "rule": "the read my lists row",
    "record": "list",
    "atom": "List",
    "where": [
     {
      "key": "list id",
      "projection": "list_id",
      "named by": {
       "atom": "Permissions",
       "read": "Read",
       "filter": {
        "subject reference": "the caller",
        "status": "active"
       },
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
    "rule": "the read my lists row",
    "of": "the read my lists row"
   },
   "order": {
    "rule": "the read my lists row",
    "term": "caller's order of lists"
   },
   "carries": {
    "rule": "the read my lists row",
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
      ],
      "agent parts": true
     },
     {
      "mark": "author",
      "standing": "author",
      "bytes": "<list id>:author",
      "of field": "list id",
      "of projection": "list_id",
      "projection": "author_mark"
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
         "definition": "the window the app passes to Task's Read, 604800 seconds (seven days of 86400 seconds each, no calendar and no timezone), the length of Task's default window too, which no call of the app leaves to apply (Task Term default window); a done task lies inside it where its completion instant does not precede now by more than that (Task's Read; Execution Contract Query 2)."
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
    "rule": "the read my email row",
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
    "rule": "the read my email row",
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
 "who am I": {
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
  "answer": null
 },
 "who I act for": {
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
    "atom": "Profile",
    "action": "Read Profile"
   }
  ],
  "answer": null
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
   "rule": "Term need permission",
   "standing": "member",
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
    "action": "Read List"
   },
   {
    "atom": "task Ordering",
    "action": "Read Order",
    "of": "Ordering"
   },
   {
    "atom": "Task",
    "action": "Read"
   },
   {
    "atom": "Assignment",
    "action": "Active For"
   },
   {
    "atom": "Permissions",
    "action": "Read"
   },
   {
    "atom": "Profile",
    "action": "Read Profile"
   },
   {
    "atom": "Permissions",
    "action": "Read"
   },
   {
    "atom": "Profile",
    "action": "Read Profile"
   },
   {
    "atom": "Reaction",
    "action": "Look Up"
   },
   {
    "atom": "Profile",
    "action": "Read Profile"
   },
   {
    "atom": "Permissions",
    "action": "Read"
   },
   {
    "atom": "Profile",
    "action": "Read Profile"
   },
   {
    "atom": "Calendar Time",
    "action": "Day"
   }
  ],
  "answer": null,
  "read": {
   "every": {
    "rule": "the read list row",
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
         "definition": "the window the app passes to Task's Read, 604800 seconds (seven days of 86400 seconds each, no calendar and no timezone), the length of Task's default window too, which no call of the app leaves to apply (Task Term default window); a done task lies inside it where its completion instant does not precede now by more than that (Task's Read; Execution Contract Query 2)."
        }
       }
      }
     },
     {
      "key": "task id",
      "projection": "task_id",
      "in answer of": {
       "call": {
        "atom": "task Ordering",
        "action": "Read Order"
       },
       "inputs": {
        "sequence key": {
         "from": "the call",
         "value": "list id"
        }
       }
      }
     }
    ]
   },
   "none outside": {
    "rule": "the read list row",
    "of": "the read list row"
   },
   "order": {
    "rule": "the read list row",
    "answer of": {
     "call": {
      "atom": "task Ordering",
      "action": "Read Order"
     },
     "inputs": {
      "sequence key": {
       "from": "the call",
       "value": "list id"
      }
     }
    },
    "field": "task id",
    "projection": "task_id"
   },
   "carries": {
    "rule": "the read list row",
    "items": [
     {
      "field of the call": "place",
      "in": {
       "call": {
        "atom": "task Ordering",
        "action": "Read Order"
       },
       "inputs": {
        "sequence key": {
         "from": "the call",
         "value": "list id"
        }
       }
      },
      "by": "task id",
      "projection": "task_id"
     }
    ]
   }
  }
 },
 "read invitations": {
  "session": true,
  "inputs": [
   {
    "name": "list id",
    "optional": false
   }
  ],
  "gate": {
   "rule": "Term need permission",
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
    "atom": "Invitation",
    "action": "Read"
   },
   {
    "atom": "Permissions",
    "action": "Read"
   },
   {
    "atom": "Profile",
    "action": "Read Profile"
   }
  ],
  "answer": null
 },
 "make agent": {
  "session": true,
  "inputs": [
   {
    "name": "user name",
    "optional": false
   },
   {
    "name": "request key",
    "optional": true
   }
  ],
  "gate": null,
  "checks": [],
  "calls": [
   {
    "atom": "Idempotency Result Memo",
    "action": "Read Result"
   },
   {
    "atom": "Actor Identity",
    "action": "Mint Actor Id"
   },
   {
    "atom": "Profile",
    "action": "Create"
   },
   {
    "atom": "Permissions",
    "action": "Grant"
   },
   {
    "atom": "Idempotency Result Memo",
    "action": "Keep Result"
   }
  ],
  "answer": 1,
  "answer rule": "the make agent row"
 },
 "issue agent key": {
  "session": true,
  "inputs": [
   {
    "name": "agent",
    "optional": false
   }
  ],
  "gate": {
   "rule": "Term need permission",
   "standing": "keeper",
   "on": "agent",
   "asks": [
    "Permissions",
    "Permitted"
   ]
  },
  "checks": [],
  "calls": [
   {
    "atom": "Credential",
    "action": "Read"
   },
   {
    "atom": "Credential",
    "action": "Revoke"
   },
   {
    "atom": "Credential",
    "action": "Register"
   }
  ],
  "answer": null
 },
 "revoke agent key": {
  "session": true,
  "inputs": [
   {
    "name": "agent",
    "optional": false
   }
  ],
  "gate": {
   "rule": "Term need permission",
   "standing": "keeper",
   "on": "agent",
   "asks": [
    "Permissions",
    "Permitted"
   ]
  },
  "checks": [],
  "calls": [
   {
    "atom": "Credential",
    "action": "Read"
   },
   {
    "atom": "Credential",
    "action": "Revoke"
   }
  ],
  "answer": null,
  "success": "ok",
  "answer rule": "the revoke agent key row"
 },
 "add agent": {
  "session": true,
  "inputs": [
   {
    "name": "list id",
    "optional": false
   },
   {
    "name": "agent",
    "optional": false
   }
  ],
  "gate": {
   "rule": "Term need permission",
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
    "atom": "Permissions",
    "action": "Grant"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": null,
  "success": "ok",
  "answer rule": "the add agent row"
 },
 "remove agent": {
  "session": true,
  "inputs": [
   {
    "name": "list id",
    "optional": false
   },
   {
    "name": "agent",
    "optional": false
   }
  ],
  "gate": {
   "rule": "Term need permission",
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
    "atom": "Permissions",
    "action": "Read"
   },
   {
    "atom": "Permissions",
    "action": "Revoke"
   },
   {
    "atom": "task Ordering",
    "action": "Read Order",
    "of": "Ordering"
   },
   {
    "atom": "Task",
    "action": "Read Task"
   },
   {
    "atom": "Assignment",
    "action": "Active For"
   },
   {
    "atom": "Assignment",
    "action": "Recall"
   },
   {
    "atom": "list Ordering",
    "action": "Remove Item",
    "of": "Ordering"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": null,
  "success": "ok",
  "answer rule": "the remove agent row"
 },
 "leave list": {
  "session": true,
  "inputs": [
   {
    "name": "list id",
    "optional": false
   }
  ],
  "gate": {
   "rule": "Term need permission",
   "standing": "member",
   "on": "list id",
   "asks": [
    "Permissions",
    "Permitted"
   ]
  },
  "checks": [],
  "calls": [
   {
    "atom": "Permissions",
    "action": "Permitted"
   },
   {
    "atom": "Permissions",
    "action": "Read"
   },
   {
    "atom": "Permissions",
    "action": "Revoke"
   },
   {
    "atom": "task Ordering",
    "action": "Read Order",
    "of": "Ordering"
   },
   {
    "atom": "Task",
    "action": "Read Task"
   },
   {
    "atom": "Assignment",
    "action": "Active For"
   },
   {
    "atom": "Assignment",
    "action": "Recall"
   },
   {
    "atom": "list Ordering",
    "action": "Remove Item",
    "of": "Ordering"
   }
  ],
  "answer": null,
  "success": "ok",
  "answer rule": "the leave list row"
 },
 "remove person": {
  "session": true,
  "inputs": [
   {
    "name": "list id",
    "optional": false
   },
   {
    "name": "person",
    "optional": false
   }
  ],
  "gate": {
   "rule": "Term need permission",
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
    "atom": "Permissions",
    "action": "Permitted"
   },
   {
    "atom": "Permissions",
    "action": "Read"
   },
   {
    "atom": "Permissions",
    "action": "Revoke"
   },
   {
    "atom": "task Ordering",
    "action": "Read Order",
    "of": "Ordering"
   },
   {
    "atom": "Task",
    "action": "Read Task"
   },
   {
    "atom": "Assignment",
    "action": "Active For"
   },
   {
    "atom": "Assignment",
    "action": "Recall"
   },
   {
    "atom": "list Ordering",
    "action": "Remove Item",
    "of": "Ordering"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": null,
  "success": "ok",
  "answer rule": "the remove person row"
 }
} as const;
/** Actions left out, each with the atoms it waits for. */
export const waiting = {} as const;
