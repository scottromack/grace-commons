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
   }
  ],
  "description": "Make a new list you author; the person you act for is its author too."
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
  "name": "who_I_act_for",
  "action": "who I act for",
  "inputs": [],
  "description": "Read the name and email of the person you act for."
 }
] as const;
