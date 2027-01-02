// Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --connector; never edited.
// The connector's tools, one for each row of the page's Connector table, in its order: the tool's name, its action,
// its inputs as the Actions table names them and the row's Description; a tool's answer is its action's flow's.
export const tools = [
 {
  "name": "read_my_lists",
  "action": "read my lists",
  "inputs": [],
  "description": "Read every list you are on, with its name and open task count."
 },
 {
  "name": "read_list",
  "action": "read list",
  "inputs": [
   {
    "name": "list id",
    "optional": false
   }
  ],
  "description": "Read a list you are on: its tasks, who is on it, and who holds each task."
 },
 {
  "name": "add_task",
  "action": "add task",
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
  "description": "Add a task to a list you are on, with its words and, if you like, a note."
 },
 {
  "name": "take",
  "action": "take",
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
  "description": "Take a task that no one holds, so it is yours."
 },
 {
  "name": "drop",
  "action": "drop",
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
  "description": "Drop a task you hold."
 },
 {
  "name": "unassign",
  "action": "unassign",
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
  "description": "Take a task off whoever holds it, so anyone can take it."
 },
 {
  "name": "complete",
  "action": "complete",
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
  "description": "Check a task off."
 },
 {
  "name": "reopen_task",
  "action": "reopen task",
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
  "description": "Put a checked task back."
 },
 {
  "name": "set_reaction",
  "action": "set reaction",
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
  "description": "Set your one emoji on a task (heart, fire, ice, thumbs-up, thumbs-down, eyes)."
 },
 {
  "name": "replace_reaction",
  "action": "replace reaction",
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
  "description": "Set your emoji on a task in place of the one there, whoever set it (heart, fire, ice, thumbs-up, thumbs-down, eyes)."
 },
 {
  "name": "clear_reaction",
  "action": "clear reaction",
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
  "description": "Clear the emoji you set on a task."
 },
 {
  "name": "clear_any_reaction",
  "action": "clear any reaction",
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
  "description": "Clear the emoji on a task, whoever set it."
 },
 {
  "name": "make_list",
  "action": "make list",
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
  "description": "Make a new list you author; the person you act for is its author too. Send a request key, a code you make up for this call; if no answer comes, send the same call with the same key and no second list is made."
 },
 {
  "name": "delete_list",
  "action": "delete list",
  "inputs": [
   {
    "name": "list id",
    "optional": false
   }
  ],
  "description": "Delete a list you made, with its tasks. A deleted list is not brought back."
 },
 {
  "name": "rename_list",
  "action": "rename list",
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
  "description": "Rename a list you made; the old name is not brought back."
 },
 {
  "name": "edit_task",
  "action": "edit task",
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
  "description": "Change the words and the note of a task on a list you made; the old words and note are not brought back."
 },
 {
  "name": "move_task",
  "action": "move task",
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
  "description": "Move a task to a place in a list you made; its old place is not brought back, but moving it again puts it there."
 },
 {
  "name": "delete_task",
  "action": "delete task",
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
  "description": "Delete a task from a list you are on; restore task brings it back as it was."
 },
 {
  "name": "restore_task",
  "action": "restore task",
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
  "description": "Bring back a deleted task of a list you are on, as it was."
 },
 {
  "name": "move_to_list",
  "action": "move to list",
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
  "description": "Move a task to another list you made; a claim or an emoji the move takes off it is not brought back."
 },
 {
  "name": "set_due_date",
  "action": "set due date",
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
  "description": "Set the day a task of a list you made is due; the day it replaces is not brought back."
 },
 {
  "name": "clear_due_date",
  "action": "clear due date",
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
  "description": "Clear the day a task of a list you made is due; the day is not brought back."
 },
 {
  "name": "reassign",
  "action": "reassign",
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
  "description": "Put a member of a list you made on a task, whoever was on it before."
 },
 {
  "name": "read_invitations",
  "action": "read invitations",
  "inputs": [
   {
    "name": "list id",
    "optional": false
   }
  ],
  "description": "Read the invitations of a list you made that have not been answered; a read brings nothing back because it takes nothing away."
 },
 {
  "name": "leave_list",
  "action": "leave list",
  "inputs": [
   {
    "name": "list id",
    "optional": false
   }
  ],
  "description": "Leave a list you were added to; you are on it again only if its author adds you."
 },
 {
  "name": "who_I_act_for",
  "action": "who I act for",
  "inputs": [],
  "description": "Read the name and email of the person you act for."
 }
] as const;
