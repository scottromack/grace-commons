// Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py; never edited.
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
    "action": "Permitted"
   },
   {
    "atom": "Permissions",
    "action": "Read",
    "when": {
     "call": 1,
     "answers": "permitted"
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
    "action": "Grant"
   },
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
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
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
       "definition": "the window the app passes to Task's Read, 604800 seconds (seven days of 86400 seconds each, no calendar and no timezone), the length of Task's default window too, which no call of the app leaves to apply (Task Term default window); a done task lies inside it where its completion instant does not precede now by more than that (Task's Read; Execution Contract Query 2)."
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
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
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
       "definition": "the window the app passes to Task's Read, 604800 seconds (seven days of 86400 seconds each, no calendar and no timezone), the length of Task's default window too, which no call of the app leaves to apply (Task Term default window); a done task lies inside it where its completion instant does not precede now by more than that (Task's Read; Execution Contract Query 2)."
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
       "definition": "the window the app passes to Task's Read, 604800 seconds (seven days of 86400 seconds each, no calendar and no timezone), the length of Task's default window too, which no call of the app leaves to apply (Task Term default window); a done task lies inside it where its completion instant does not precede now by more than that (Task's Read; Execution Contract Query 2)."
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
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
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
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": 0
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
       "definition": "the window the app passes to Task's Read, 604800 seconds (seven days of 86400 seconds each, no calendar and no timezone), the length of Task's default window too, which no call of the app leaves to apply (Task Term default window); a done task lies inside it where its completion instant does not precede now by more than that (Task's Read; Execution Contract Query 2)."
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
    "action": "Permitted"
   },
   {
    "atom": "Assignment",
    "action": "Recall For Task"
   },
   {
    "atom": "Permissions",
    "action": "Read"
   },
   {
    "atom": "Reaction",
    "action": "Look Up"
   },
   {
    "atom": "Permissions",
    "action": "Permitted"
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
  "answer": 0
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
       "definition": "the window the app passes to Task's Read, 604800 seconds (seven days of 86400 seconds each, no calendar and no timezone), the length of Task's default window too, which no call of the app leaves to apply (Task Term default window); a done task lies inside it where its completion instant does not precede now by more than that (Task's Read; Execution Contract Query 2)."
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
    "atom": "Due Date",
    "action": "Set"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": 0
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
       "definition": "the window the app passes to Task's Read, 604800 seconds (seven days of 86400 seconds each, no calendar and no timezone), the length of Task's default window too, which no call of the app leaves to apply (Task Term default window); a done task lies inside it where its completion instant does not precede now by more than that (Task's Read; Execution Contract Query 2)."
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
    "atom": "Due Date",
    "action": "Clear"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": 0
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
       "definition": "the window the app passes to Task's Read, 604800 seconds (seven days of 86400 seconds each, no calendar and no timezone), the length of Task's default window too, which no call of the app leaves to apply (Task Term default window); a done task lies inside it where its completion instant does not precede now by more than that (Task's Read; Execution Contract Query 2)."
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
    "atom": "Reaction",
    "action": "Count"
   },
   {
    "atom": "Permissions",
    "action": "Read"
   },
   {
    "atom": "Reaction",
    "action": "Look Up"
   },
   {
    "atom": "Permissions",
    "action": "Permitted"
   },
   {
    "atom": "Reaction",
    "action": "Withdraw"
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
  "answer": 4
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
       "definition": "the window the app passes to Task's Read, 604800 seconds (seven days of 86400 seconds each, no calendar and no timezone), the length of Task's default window too, which no call of the app leaves to apply (Task Term default window); a done task lies inside it where its completion instant does not precede now by more than that (Task's Read; Execution Contract Query 2)."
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
    "atom": "Reaction",
    "action": "Count"
   },
   {
    "atom": "Permissions",
    "action": "Read"
   },
   {
    "atom": "Reaction",
    "action": "Look Up"
   },
   {
    "atom": "Permissions",
    "action": "Permitted"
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
  "success": "ok"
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
       "definition": "the window the app passes to Task's Read, 604800 seconds (seven days of 86400 seconds each, no calendar and no timezone), the length of Task's default window too, which no call of the app leaves to apply (Task Term default window); a done task lies inside it where its completion instant does not precede now by more than that (Task's Read; Execution Contract Query 2)."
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
    "atom": "Assignment",
    "action": "Assign"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": 0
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
       "definition": "the window the app passes to Task's Read, 604800 seconds (seven days of 86400 seconds each, no calendar and no timezone), the length of Task's default window too, which no call of the app leaves to apply (Task Term default window); a done task lies inside it where its completion instant does not precede now by more than that (Task's Read; Execution Contract Query 2)."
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
    "atom": "Assignment",
    "action": "Active For"
   },
   {
    "atom": "Permissions",
    "action": "Permitted"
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
  "answer": 2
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
       "definition": "the window the app passes to Task's Read, 604800 seconds (seven days of 86400 seconds each, no calendar and no timezone), the length of Task's default window too, which no call of the app leaves to apply (Task Term default window); a done task lies inside it where its completion instant does not precede now by more than that (Task's Read; Execution Contract Query 2)."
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
    "atom": "Permissions",
    "action": "Permitted"
   },
   {
    "atom": "Assignment",
    "action": "Active For"
   },
   {
    "atom": "Assignment",
    "action": "Reassign"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": 2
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
       "definition": "the window the app passes to Task's Read, 604800 seconds (seven days of 86400 seconds each, no calendar and no timezone), the length of Task's default window too, which no call of the app leaves to apply (Task Term default window); a done task lies inside it where its completion instant does not precede now by more than that (Task's Read; Execution Contract Query 2)."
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
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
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
       "definition": "the window the app passes to Task's Read, 604800 seconds (seven days of 86400 seconds each, no calendar and no timezone), the length of Task's default window too, which no call of the app leaves to apply (Task Term default window); a done task lies inside it where its completion instant does not precede now by more than that (Task's Read; Execution Contract Query 2)."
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
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": 0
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
    "atom": "Invitation",
    "action": "Initiate"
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
    "action": "Create"
   },
   {
    "atom": "list Ordering",
    "action": "Place Item",
    "of": "Ordering"
   }
  ],
  "answer": null,
  "success": "ok"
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
    "atom": "Invitation",
    "action": "Read"
   },
   {
    "atom": "Invitation",
    "action": "Revoke"
   }
  ],
  "answer": null,
  "success": "ok"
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
  "answer": 0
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
    "action": "Register",
    "when": {
     "call": 0,
     "answers": "found"
    }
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
    "atom": "Profile",
    "action": "Create",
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
    "atom": "Credential",
    "action": "Verify"
   },
   {
    "atom": "Session",
    "action": "Issue"
   }
  ],
  "answer": 7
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
 "accept and sign up": {
  "session": false,
  "inputs": [
   {
    "name": "actor id",
    "optional": false
   },
   {
    "name": "invitation token",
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
  "answer": 9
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
  "answer": 0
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
    "action": "Read"
   },
   {
    "atom": "Calendar Time",
    "action": "Open",
    "when": {
     "call": 0,
     "answers": "not-known"
    }
   },
   {
    "atom": "Calendar Time",
    "action": "Change"
   }
  ],
  "answer": null,
  "success": "ok"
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
  "answer": 4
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
    "action": "Record Destruction"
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
    "term": "caller's order of lists"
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
 "who I act for": {
  "session": true,
  "inputs": [],
  "gate": null,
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
    "atom": "Profile",
    "action": "Read Profile"
   },
   {
    "atom": "Invitation",
    "action": "Read"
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
    "rule": "App check 14",
    "of": "App check 13"
   },
   "order": {
    "rule": "App check 15",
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
    "rule": "App check 16",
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
 "make agent": {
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
    "atom": "Permissions",
    "action": "Grant"
   }
  ],
  "answer": 0
 },
 "issue agent key": {
  "session": true,
  "inputs": [
   {
    "name": "agent",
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
  "gate": null,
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
  "success": "ok"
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
  "gate": null,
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
  "success": "ok"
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
  "gate": null,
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
  "success": "ok"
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
  "success": "ok"
 }
} as const;
/** Actions left out, each with the atoms it waits for. */
export const waiting = {} as const;
