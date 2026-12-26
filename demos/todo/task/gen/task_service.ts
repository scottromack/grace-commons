// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/task.idd by tools/grace/lower_actions.py
 */

import type * as $type_task from "./task.js";
import type * as $type_task_seam from "./task_seam.js";
import * as $mod_core_lib_equality from "./core/overlay/typescript/lib/equality.js";
import * as $mod_core_lib_lists from "./core/overlay/typescript/lib/lists.js";
import * as $mod_core_lib_logic from "./core/overlay/typescript/lib/logic.js";
import * as $mod_core_lib_optionals from "./core/overlay/typescript/lib/optionals.js";
import * as $mod_core_lib_ordering from "./core/overlay/typescript/lib/ordering.js";
import * as $mod_core_lib_strings from "./core/overlay/typescript/lib/strings.js";

/**
 * Add (add): Identity 4 (seam: the signature takes no task id); Operation 39 (guard, invalid-list-id); Operation 40 (guard, invalid-list-id); Description 4 (guard, invalid-description); Description 5 (guard, invalid-description); Description 9 (guard, invalid-description); Operation 78 (guard, invalid-note); Operation 79 (guard, invalid-note); Operation 4 (answer where it holds; Operation 79, Operation 78 decide its other conjuncts); State 5 (effect, stamp); Operation 48 (effect, append); Operation 75 (effect, carry: the journal record holds the action's name and the task as the call leaves it); Operation 1 (effect, record); Operation 2 (effect, stand); Operation 38 (effect, give); Operation 77 (effect, the note where its condition holds; none where it does not); Operation 84 (frame: no effect of Add sets last edit instant, so the new task carries none); answer: task id (Add's signature block); Operation 60 (frame: Operation 4's branch writes nothing)
 */
export function add (rt: $type_task_seam.Runtime, reads: $type_task_seam.Read, listId: string, description: string, note: string) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isBlank (listId),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidListId"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      rt.isMalformed (listId),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidListId"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        rt.isMalformed (description),
        () => ({
          tag : "left",
          value : ({
            tag : "invalidDescription"} as any)} as any),
        () => (() => {
          const normalizedDescription = rt.normalize (description);
          return $mod_core_lib_logic.ifElse (
            rt.isBlank (normalizedDescription),
            () => ({
              tag : "left",
              value : ({
                tag : "invalidDescription"} as any)} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (normalizedDescription), rt.descriptionCap),
              () => ({
                tag : "left",
                value : ({
                  tag : "invalidDescription"} as any)} as any),
              () => $mod_core_lib_logic.ifElse (
                rt.isMalformed (note),
                () => ({
                  tag : "left",
                  value : ({
                    tag : "invalidNote"} as any)} as any),
                () => (() => {
                  const normalizedNote = rt.normalize (note);
                  return $mod_core_lib_logic.ifElse (
                    $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (normalizedNote), rt.noteCap),
                    () => ({
                      tag : "left",
                      value : ({
                        tag : "invalidNote"} as any)} as any),
                    () => (() => {
                      const matchedTask = $mod_core_lib_lists.find (
                        (t: any) => $mod_core_lib_equality.equal (rt.normalize (normalizedDescription), rt.normalize (t.description)),
                        $mod_core_lib_lists.filter (
                          (r: any) => $mod_core_lib_logic.and (
                            $mod_core_lib_logic.and (
                              $mod_core_lib_equality.equal (r.listId, listId),
                              $mod_core_lib_equality.equal (r.state, ({
                                tag : "pending"} as any))),
                            $mod_core_lib_logic.not ($mod_core_lib_optionals.isGiven (r.removedAt))),
                          reads.tasks));
                      return $mod_core_lib_optionals.match (
                        matchedTask,
                        () => (() => {
                          const newTask = {
                            description : normalizedDescription,
                            note : $mod_core_lib_logic.ifElse (
                              $mod_core_lib_logic.and (
                                $mod_core_lib_logic.not ($mod_core_lib_optionals.isGiven (matchedTask)),
                                $mod_core_lib_logic.not (rt.isBlank (normalizedNote))),
                              () => ({
                                tag : "given",
                                value : normalizedNote} as any),
                              () => ({
                                tag : "none"} as any)),
                            addedAt : reads.now,
                            lastEditedAt : ({
                              tag : "none"} as any),
                            completedAt : ({
                              tag : "none"} as any),
                            completedBy : ({
                              tag : "none"} as any),
                            removedAt : ({
                              tag : "none"} as any),
                            taskId : reads.allocatedTaskId,
                            listId : listId,
                            state : ({
                              tag : "pending"} as any)};
                          return ({
                            tag : "right",
                            value : {
                              answer : newTask.taskId,
                              writes : [({
                                tag : "record",
                                value : newTask} as any), ({
                                tag : "append",
                                value : {
                                  action : "Add",
                                  task : newTask}} as any)]}} as any);
                        }) (),
                        (thatTask: any) => ({
                          tag : "right",
                          value : {
                            answer : thatTask.taskId,
                            writes : ([] as any)}} as any));
                    }) ());
                }) ())));
        }) ())));
}

/**
 * Complete (complete): Operation 42 (guard, invalid-completer); Operation 43 (guard, invalid-completer); Operation 36 (guard, not-known); Operation 15 (guard, not-known: the lookup by key); Operation 15 (guard, not-known: where the lookup finds the task); Operation 16 (guard, not-pending); State 7 (effect, stamp); Operation 48 (effect, append); Operation 75 (effect, carry: the journal record holds the action's name and the task as the call leaves it); Operation 17 (effect, stand); Operation 41 (effect, give); Operation 83 (frame: the call sets no field of the task but task state and completion instant and completer); answer: ok (Complete's signature block)
 */
export function complete (rt: $type_task_seam.Runtime, reads: $type_task_seam.Read, taskId: string, completer: string) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isBlank (completer),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidCompleter"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      rt.isMalformed (completer),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidCompleter"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        rt.isMalformed (taskId),
        () => ({
          tag : "left",
          value : ({
            tag : "notKnown"} as any)} as any),
        () => (() => {
          const lookupTask = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.taskId, taskId), reads.tasks);
          return $mod_core_lib_optionals.match (
            lookupTask,
            () => ({
              tag : "left",
              value : ({
                tag : "notKnown"} as any)} as any),
            (task: any) => $mod_core_lib_logic.ifElse (
              $mod_core_lib_optionals.isGiven (task.removedAt),
              () => ({
                tag : "left",
                value : ({
                  tag : "notKnown"} as any)} as any),
              () => $mod_core_lib_logic.ifElse (
                $mod_core_lib_equality.equal (task.state, ({
                  tag : "done"} as any)),
                () => ({
                  tag : "left",
                  value : ({
                    tag : "notPending"} as any)} as any),
                () => (() => {
                  const changedTask = {
                    description : task.description,
                    note : task.note,
                    addedAt : task.addedAt,
                    lastEditedAt : task.lastEditedAt,
                    completedAt : ({
                      tag : "given",
                      value : reads.now} as any),
                    completedBy : ({
                      tag : "given",
                      value : completer} as any),
                    removedAt : task.removedAt,
                    taskId : task.taskId,
                    listId : task.listId,
                    state : ({
                      tag : "done"} as any)};
                  return ({
                    tag : "right",
                    value : {
                      answer : "ok",
                      writes : [({
                        tag : "record",
                        value : changedTask} as any), ({
                        tag : "append",
                        value : {
                          action : "Complete",
                          task : changedTask}} as any)]}} as any);
                }) ())));
        }) ())));
}

/**
 * Delete (delete): Operation 37 (guard, not-known); Operation 18 (guard, not-known: the lookup by key); Operation 18 (guard, not-known: where the lookup finds the task); Operation 48 (effect, append); Operation 75 (effect, carry: the journal record holds the action's name and the task as the call leaves it); Operation 19 (effect, stamp); Operation 20 (frame: the call sets no field of the task but removal instant); answer: ok (Delete's signature block)
 */
export function delete_ (rt: $type_task_seam.Runtime, reads: $type_task_seam.Read, taskId: string) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isMalformed (taskId),
    () => ({
      tag : "left",
      value : ({
        tag : "notKnown"} as any)} as any),
    () => (() => {
      const lookupTask = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.taskId, taskId), reads.tasks);
      return $mod_core_lib_optionals.match (
        lookupTask,
        () => ({
          tag : "left",
          value : ({
            tag : "notKnown"} as any)} as any),
        (task: any) => $mod_core_lib_logic.ifElse (
          $mod_core_lib_optionals.isGiven (task.removedAt),
          () => ({
            tag : "left",
            value : ({
              tag : "notKnown"} as any)} as any),
          () => (() => {
            const changedTask = {
              description : task.description,
              note : task.note,
              addedAt : task.addedAt,
              lastEditedAt : task.lastEditedAt,
              completedAt : task.completedAt,
              completedBy : task.completedBy,
              removedAt : ({
                tag : "given",
                value : reads.now} as any),
              taskId : task.taskId,
              listId : task.listId,
              state : task.state};
            return ({
              tag : "right",
              value : {
                answer : "ok",
                writes : [({
                  tag : "record",
                  value : changedTask} as any), ({
                  tag : "append",
                  value : {
                    action : "Delete",
                    task : changedTask}} as any)]}} as any);
          }) ()));
    }) ());
}

/**
 * Delete List Tasks (delete_list_tasks): Operation 59 (answer where it holds); Operation 52 (frame: every write is one of a task of Operation 50's set, so none where the set is empty); Operation 51 (answer: the task id of every task taken out, by addition instant rising, then task id rising; instants as instants); Operation 50 (effect, take out: every task carrying the list id, every state); Operation 53 (effect, append: one per task taken out, in order of addition instant rising, then task id rising; its IF holds exactly when one is); Operation 76 (effect, carry: the journal record holds the action's name and the task taken out, whose task id it holds); answer: task ids (Delete List Tasks's signature block)
 */
export function deleteListTasks (rt: $type_task_seam.Runtime, reads: $type_task_seam.Read, listId: string) : any {
  const takenTasks = $mod_core_lib_lists.filter ((r: any) => $mod_core_lib_equality.equal (r.listId, listId), reads.tasks);
  return $mod_core_lib_logic.ifElse (
    rt.isMalformed (listId),
    () => ({
      tag : "right",
      value : {
        answer : ([] as any),
        writes : ([] as any)}} as any),
    () => ({
      tag : "right",
      value : {
        answer : $mod_core_lib_lists.map (
          (o: any) => o.taskId,
          $mod_core_lib_lists.sortBy ((o: any) => rt.instantKey (o.addedAt), $mod_core_lib_lists.sortBy ((o: any) => o.taskId, takenTasks))),
        writes : $mod_core_lib_lists.concat ($mod_core_lib_lists.map (
          (taken: any) => [({
            tag : "takeOut",
            value : taken.taskId} as any), ({
            tag : "append",
            value : {
              action : "Delete List Tasks",
              task : taken}} as any)],
          $mod_core_lib_lists.sortBy ((o: any) => rt.instantKey (o.addedAt), $mod_core_lib_lists.sortBy ((o: any) => o.taskId, takenTasks))))}} as any));
}

/**
 * Edit (edit): Operation 35 (guard, not-known); Operation 7 (guard, not-known: the lookup by key); Operation 7 (guard, not-known: where the lookup finds the task); Operation 8 (guard, not-editable); Operation 32 (guard, invalid-description); Operation 33 (guard, invalid-description); Operation 34 (guard, invalid-description); Operation 81 (guard, invalid-note); Operation 82 (guard, invalid-note); Operation 9 (guard, duplicate-active); Operation 10 (answer where it holds; Operation 8, Operation 33, Operation 34, Operation 81, Operation 82 decide its other conjuncts); Operation 14 (frame: the state is carried over, and Operation 8 leaves it pending); State 6 (effect, stamp); Operation 48 (effect, append); Operation 75 (effect, carry: the journal record holds the action's name and the task as the call leaves it); Operation 13 (effect, replace); Operation 80 (effect, replace: the note, none where the value is blank); answer: ok (Edit's signature block); Operation 10 (its branch writes the task with its note too: Operation 80 hold whatever the condition); Operation 12 (frame: Operation 10's branch writes no record, only Operation 48's journal record)
 */
export function edit (rt: $type_task_seam.Runtime, reads: $type_task_seam.Read, taskId: string, newDescription: string, newNote: string) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isMalformed (taskId),
    () => ({
      tag : "left",
      value : ({
        tag : "notKnown"} as any)} as any),
    () => (() => {
      const lookupTask = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.taskId, taskId), reads.tasks);
      return $mod_core_lib_optionals.match (
        lookupTask,
        () => ({
          tag : "left",
          value : ({
            tag : "notKnown"} as any)} as any),
        (task: any) => $mod_core_lib_logic.ifElse (
          $mod_core_lib_optionals.isGiven (task.removedAt),
          () => ({
            tag : "left",
            value : ({
              tag : "notKnown"} as any)} as any),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_equality.equal (task.state, ({
              tag : "done"} as any)),
            () => ({
              tag : "left",
              value : ({
                tag : "notEditable"} as any)} as any),
            () => $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.and ($mod_core_lib_equality.equal (task.state, ({
                tag : "pending"} as any)), rt.isMalformed (newDescription)),
              () => ({
                tag : "left",
                value : ({
                  tag : "invalidDescription"} as any)} as any),
              () => (() => {
                const normalizedNewDescription = rt.normalize (newDescription);
                return $mod_core_lib_logic.ifElse (
                  $mod_core_lib_logic.and (
                    $mod_core_lib_logic.and (
                      $mod_core_lib_equality.equal (task.state, ({
                        tag : "pending"} as any)),
                      $mod_core_lib_logic.not ($mod_core_lib_equality.equal (normalizedNewDescription, task.description))),
                    rt.isBlank (normalizedNewDescription)),
                  () => ({
                    tag : "left",
                    value : ({
                      tag : "invalidDescription"} as any)} as any),
                  () => $mod_core_lib_logic.ifElse (
                    $mod_core_lib_logic.and (
                      $mod_core_lib_equality.equal (task.state, ({
                        tag : "pending"} as any)),
                      $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (normalizedNewDescription), rt.descriptionCap)),
                    () => ({
                      tag : "left",
                      value : ({
                        tag : "invalidDescription"} as any)} as any),
                    () => $mod_core_lib_logic.ifElse (
                      $mod_core_lib_logic.and ($mod_core_lib_equality.equal (task.state, ({
                        tag : "pending"} as any)), rt.isMalformed (newNote)),
                      () => ({
                        tag : "left",
                        value : ({
                          tag : "invalidNote"} as any)} as any),
                      () => (() => {
                        const normalizedNewNote = rt.normalize (newNote);
                        return $mod_core_lib_logic.ifElse (
                          $mod_core_lib_logic.and (
                            $mod_core_lib_equality.equal (task.state, ({
                              tag : "pending"} as any)),
                            $mod_core_lib_ordering.gt ($mod_core_lib_strings.length (normalizedNewNote), rt.noteCap)),
                          () => ({
                            tag : "left",
                            value : ({
                              tag : "invalidNote"} as any)} as any),
                          () => (() => {
                            const matchedTask = $mod_core_lib_lists.find (
                              (t: any) => $mod_core_lib_equality.equal (rt.normalize (normalizedNewDescription), rt.normalize (t.description)),
                              $mod_core_lib_lists.filter (
                                (o: any) => $mod_core_lib_logic.not ($mod_core_lib_equality.equal (o.taskId, task.taskId)),
                                $mod_core_lib_lists.filter (
                                  (r: any) => $mod_core_lib_logic.and (
                                    $mod_core_lib_logic.and (
                                      $mod_core_lib_equality.equal (r.listId, task.listId),
                                      $mod_core_lib_equality.equal (r.state, ({
                                        tag : "pending"} as any))),
                                    $mod_core_lib_logic.not ($mod_core_lib_optionals.isGiven (r.removedAt))),
                                  reads.tasks)));
                            return $mod_core_lib_logic.ifElse (
                              $mod_core_lib_logic.and (
                                $mod_core_lib_equality.equal (task.state, ({
                                  tag : "pending"} as any)),
                                $mod_core_lib_optionals.isGiven (matchedTask)),
                              () => ({
                                tag : "left",
                                value : ({
                                  tag : "duplicateActive"} as any)} as any),
                              () => $mod_core_lib_logic.ifElse (
                                $mod_core_lib_equality.equal (normalizedNewDescription, task.description),
                                () => (() => {
                                  const keptTask = {
                                    description : task.description,
                                    note : $mod_core_lib_logic.ifElse (
                                      rt.isBlank (normalizedNewNote),
                                      () => ({
                                        tag : "none"} as any),
                                      () => ({
                                        tag : "given",
                                        value : normalizedNewNote} as any)),
                                    addedAt : task.addedAt,
                                    lastEditedAt : task.lastEditedAt,
                                    completedAt : task.completedAt,
                                    completedBy : task.completedBy,
                                    removedAt : task.removedAt,
                                    taskId : task.taskId,
                                    listId : task.listId,
                                    state : task.state};
                                  return ({
                                    tag : "right",
                                    value : {
                                      answer : "ok",
                                      writes : [({
                                        tag : "record",
                                        value : keptTask} as any), ({
                                        tag : "append",
                                        value : {
                                          action : "Edit",
                                          task : keptTask}} as any)]}} as any);
                                }) (),
                                () => (() => {
                                  const changedTask = {
                                    description : normalizedNewDescription,
                                    note : $mod_core_lib_logic.ifElse (
                                      rt.isBlank (normalizedNewNote),
                                      () => ({
                                        tag : "none"} as any),
                                      () => ({
                                        tag : "given",
                                        value : normalizedNewNote} as any)),
                                    addedAt : task.addedAt,
                                    lastEditedAt : ({
                                      tag : "given",
                                      value : reads.now} as any),
                                    completedAt : task.completedAt,
                                    completedBy : task.completedBy,
                                    removedAt : task.removedAt,
                                    taskId : task.taskId,
                                    listId : task.listId,
                                    state : task.state};
                                  return ({
                                    tag : "right",
                                    value : {
                                      answer : "ok",
                                      writes : [({
                                        tag : "record",
                                        value : changedTask} as any), ({
                                        tag : "append",
                                        value : {
                                          action : "Edit",
                                          task : changedTask}} as any)]}} as any);
                                }) ()));
                          }) ());
                      }) ())));
              }) ()))));
    }) ());
}

/**
 * Move (move): Operation 86 (guard, not-known); Operation 87 (guard, not-known: the lookup by key); Operation 87 (guard, not-known: where the lookup finds the task); Operation 88 (guard, invalid-list-id); Operation 89 (guard, invalid-list-id); Operation 90 (guard, duplicate-active); Operation 48 (effect, append); Operation 75 (effect, carry: the journal record holds the action's name and the task as the call leaves it); Operation 91 (effect, give); Operation 92 (frame: the call sets no field of the task but list id); answer: ok (Move's signature block)
 */
export function move (rt: $type_task_seam.Runtime, reads: $type_task_seam.Read, taskId: string, listId: string) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isMalformed (taskId),
    () => ({
      tag : "left",
      value : ({
        tag : "notKnown"} as any)} as any),
    () => (() => {
      const lookupTask = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.taskId, taskId), reads.tasks);
      return $mod_core_lib_optionals.match (
        lookupTask,
        () => ({
          tag : "left",
          value : ({
            tag : "notKnown"} as any)} as any),
        (task: any) => $mod_core_lib_logic.ifElse (
          $mod_core_lib_optionals.isGiven (task.removedAt),
          () => ({
            tag : "left",
            value : ({
              tag : "notKnown"} as any)} as any),
          () => $mod_core_lib_logic.ifElse (
            rt.isBlank (listId),
            () => ({
              tag : "left",
              value : ({
                tag : "invalidListId"} as any)} as any),
            () => $mod_core_lib_logic.ifElse (
              rt.isMalformed (listId),
              () => ({
                tag : "left",
                value : ({
                  tag : "invalidListId"} as any)} as any),
              () => (() => {
                const matchedTask = $mod_core_lib_lists.find (
                  (t: any) => $mod_core_lib_equality.equal (rt.normalize (task.description), rt.normalize (t.description)),
                  $mod_core_lib_lists.filter (
                    (o: any) => $mod_core_lib_logic.not ($mod_core_lib_equality.equal (o.taskId, task.taskId)),
                    $mod_core_lib_lists.filter (
                      (r: any) => $mod_core_lib_logic.and (
                        $mod_core_lib_logic.and (
                          $mod_core_lib_equality.equal (r.listId, listId),
                          $mod_core_lib_equality.equal (r.state, ({
                            tag : "pending"} as any))),
                        $mod_core_lib_logic.not ($mod_core_lib_optionals.isGiven (r.removedAt))),
                      reads.tasks)));
                return $mod_core_lib_logic.ifElse (
                  $mod_core_lib_logic.and (
                    $mod_core_lib_equality.equal (task.state, ({
                      tag : "pending"} as any)),
                    $mod_core_lib_optionals.isGiven (matchedTask)),
                  () => ({
                    tag : "left",
                    value : ({
                      tag : "duplicateActive"} as any)} as any),
                  () => (() => {
                    const changedTask = {
                      description : task.description,
                      note : task.note,
                      addedAt : task.addedAt,
                      lastEditedAt : task.lastEditedAt,
                      completedAt : task.completedAt,
                      completedBy : task.completedBy,
                      removedAt : task.removedAt,
                      taskId : task.taskId,
                      listId : listId,
                      state : task.state};
                    return ({
                      tag : "right",
                      value : {
                        answer : "ok",
                        writes : [({
                          tag : "record",
                          value : changedTask} as any), ({
                          tag : "append",
                          value : {
                            action : "Move",
                            task : changedTask}} as any)]}} as any);
                  }) ());
              }) ()))));
    }) ());
}

/**
 * Read (read): Operation 44 (binding: an omitted window is blank, Earned vocabulary 22, and takes the default window); Operation 29 (answer: each record whole); Operation 30 (frame: the query writes nothing); answer: each task whole; its removal instant always none, since Operation 28, Operation 45 admit only a task carrying none; Operation 46 (frame: no record it names is admitted; disjoint from Operation 28, Operation 45 by form); Operation 68 (frame: no record it names is admitted; disjoint from Operation 28, Operation 45 by form); Operation 47 (answer: no tasks, by form: every admitted record carries the list id); Operation 28 (answer: admits the records it names); Operation 45 (answer: admits the records it names); Operation 85 (the order: addition instant, then task id, rising); Operation 49 (answer: no tasks where it holds); answer: tasks (Read's signature block)
 */
export function read (rt: $type_task_seam.Runtime, reads: $type_task_seam.Read, listId: string, window_: string) : any {
  const windowTaken = $mod_core_lib_logic.ifElse (rt.isBlank (window_), () => rt.defaultWindow, () => window_);
  return $mod_core_lib_logic.ifElse (
    rt.isMalformedWindow (window_),
    () => ({
      tag : "right",
      value : {
        answer : ([] as any),
        writes : ([] as any)}} as any),
    () => (() => {
      const windowStart = rt.instantMinus (reads.now, windowTaken);
      return ({
        tag : "right",
        value : {
          answer : $mod_core_lib_lists.sortBy (
            (o: any) => rt.instantKey (o.addedAt),
            $mod_core_lib_lists.sortBy (
              (o: any) => o.taskId,
              $mod_core_lib_lists.filter (
                (t: any) => $mod_core_lib_logic.or (
                  $mod_core_lib_logic.and (
                    $mod_core_lib_logic.and (
                      $mod_core_lib_logic.and (
                        $mod_core_lib_logic.not (rt.isMalformedWindow (windowTaken)),
                        $mod_core_lib_equality.equal (t.state, ({
                          tag : "pending"} as any))),
                      $mod_core_lib_logic.not ($mod_core_lib_optionals.isGiven (t.removedAt))),
                    $mod_core_lib_equality.equal (t.listId, listId)),
                  $mod_core_lib_logic.and (
                    $mod_core_lib_logic.and (
                      $mod_core_lib_logic.and (
                        $mod_core_lib_logic.and (
                          $mod_core_lib_logic.not (rt.isMalformedWindow (windowTaken)),
                          $mod_core_lib_equality.equal (t.state, ({
                            tag : "done"} as any))),
                        $mod_core_lib_equality.equal (t.listId, listId)),
                      $mod_core_lib_logic.not ($mod_core_lib_optionals.isGiven (t.removedAt))),
                    $mod_core_lib_optionals.match (
                      t.completedAt,
                      () => false,
                      (c: any) => $mod_core_lib_logic.not ($mod_core_lib_ordering.lt (rt.instantKey (c), rt.instantKey (windowStart)))))),
                reads.tasks))),
          writes : ([] as any)}} as any);
    }) ());
}

/**
 * Read Active (read_active): Operation 95 (answer: each record whole); Operation 96 (frame: the query writes nothing); answer: each task whole; its removal instant always none, since Operation 93 admit only a task carrying none; Operation 94 (frame: no task outside the active set is admitted; every admitting rule holds the active set's conditions, by form); Operation 93 (answer: admits the records it names); Operation 98 (the order: addition instant, then task id, rising); Operation 97 (answer: no tasks where it holds); answer: tasks (Read Active's signature block)
 */
export function readActive (rt: $type_task_seam.Runtime, reads: $type_task_seam.Read, listId: string) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isMalformed (listId),
    () => ({
      tag : "right",
      value : {
        answer : ([] as any),
        writes : ([] as any)}} as any),
    () => ({
      tag : "right",
      value : {
        answer : $mod_core_lib_lists.sortBy (
          (o: any) => rt.instantKey (o.addedAt),
          $mod_core_lib_lists.sortBy (
            (o: any) => o.taskId,
            $mod_core_lib_lists.filter (
              (t: any) => $mod_core_lib_logic.and (
                $mod_core_lib_logic.and (
                  $mod_core_lib_equality.equal (t.state, ({
                    tag : "pending"} as any)),
                  $mod_core_lib_logic.not ($mod_core_lib_optionals.isGiven (t.removedAt))),
                $mod_core_lib_equality.equal (t.listId, listId)),
              reads.tasks))),
        writes : ([] as any)}} as any));
}

/**
 * Read Task (read_task): Operation 54 (guard, not-known: the lookup by key); Operation 58 (guard, not-known); Operation 56 (frame: the action writes nothing); Operation 55 (answer: the record's fields); Operation 57 (answer: the record's fields); answer: task (Read Task's signature block)
 */
export function readTask (rt: $type_task_seam.Runtime, reads: $type_task_seam.Read, taskId: string) : any {
  const lookupTask = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.taskId, taskId), reads.tasks);
  return $mod_core_lib_optionals.match (
    lookupTask,
    () => ({
      tag : "left",
      value : ({
        tag : "notKnown"} as any)} as any),
    (task: any) => $mod_core_lib_logic.ifElse (
      rt.isMalformed (taskId),
      () => ({
        tag : "left",
        value : ({
          tag : "notKnown"} as any)} as any),
      () => ({
        tag : "right",
        value : {
          answer : task,
          writes : ([] as any)}} as any)));
}

/**
 * Reopen (reopen): Operation 62 (guard, not-known); Operation 61 (guard, not-known: the lookup by key); Operation 61 (guard, not-known: where the lookup finds the task); Operation 63 (guard, not-done); Operation 64 (guard, duplicate-active); Operation 48 (effect, append); Operation 75 (effect, carry: the journal record holds the action's name and the task as the call leaves it); Operation 65 (effect, stand); Operation 66 (effect, replace); Operation 67 (frame: the call sets no field of the task but task state and completion instant and completer); answer: ok (Reopen's signature block)
 */
export function reopen (rt: $type_task_seam.Runtime, reads: $type_task_seam.Read, taskId: string) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isMalformed (taskId),
    () => ({
      tag : "left",
      value : ({
        tag : "notKnown"} as any)} as any),
    () => (() => {
      const lookupTask = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.taskId, taskId), reads.tasks);
      return $mod_core_lib_optionals.match (
        lookupTask,
        () => ({
          tag : "left",
          value : ({
            tag : "notKnown"} as any)} as any),
        (task: any) => $mod_core_lib_logic.ifElse (
          $mod_core_lib_optionals.isGiven (task.removedAt),
          () => ({
            tag : "left",
            value : ({
              tag : "notKnown"} as any)} as any),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_equality.equal (task.state, ({
              tag : "pending"} as any)),
            () => ({
              tag : "left",
              value : ({
                tag : "notDone"} as any)} as any),
            () => (() => {
              const matchedTask = $mod_core_lib_lists.find (
                (t: any) => $mod_core_lib_equality.equal (rt.normalize (task.description), rt.normalize (t.description)),
                $mod_core_lib_lists.filter (
                  (r: any) => $mod_core_lib_logic.and (
                    $mod_core_lib_logic.and (
                      $mod_core_lib_equality.equal (r.listId, task.listId),
                      $mod_core_lib_equality.equal (r.state, ({
                        tag : "pending"} as any))),
                    $mod_core_lib_logic.not ($mod_core_lib_optionals.isGiven (r.removedAt))),
                  reads.tasks));
              return $mod_core_lib_logic.ifElse (
                $mod_core_lib_logic.and ($mod_core_lib_equality.equal (task.state, ({
                  tag : "done"} as any)), $mod_core_lib_optionals.isGiven (matchedTask)),
                () => ({
                  tag : "left",
                  value : ({
                    tag : "duplicateActive"} as any)} as any),
                () => (() => {
                  const changedTask = {
                    description : task.description,
                    note : task.note,
                    addedAt : task.addedAt,
                    lastEditedAt : task.lastEditedAt,
                    completedAt : ({
                      tag : "none"} as any),
                    completedBy : ({
                      tag : "none"} as any),
                    removedAt : task.removedAt,
                    taskId : task.taskId,
                    listId : task.listId,
                    state : ({
                      tag : "pending"} as any)};
                  return ({
                    tag : "right",
                    value : {
                      answer : "ok",
                      writes : [({
                        tag : "record",
                        value : changedTask} as any), ({
                        tag : "append",
                        value : {
                          action : "Reopen",
                          task : changedTask}} as any)]}} as any);
                }) ());
            }) ())));
    }) ());
}

/**
 * Restore (restore): Operation 69 (guard, not-known); Operation 70 (guard, not-known: the lookup by key); Operation 71 (guard, not-removed); Operation 72 (guard, duplicate-active); Operation 48 (effect, append); Operation 75 (effect, carry: the journal record holds the action's name and the task as the call leaves it); Operation 73 (effect, replace); Operation 74 (frame: the call sets no field of the task but removal instant); answer: ok (Restore's signature block)
 */
export function restore (rt: $type_task_seam.Runtime, reads: $type_task_seam.Read, taskId: string) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isMalformed (taskId),
    () => ({
      tag : "left",
      value : ({
        tag : "notKnown"} as any)} as any),
    () => (() => {
      const lookupTask = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.taskId, taskId), reads.tasks);
      return $mod_core_lib_optionals.match (
        lookupTask,
        () => ({
          tag : "left",
          value : ({
            tag : "notKnown"} as any)} as any),
        (task: any) => $mod_core_lib_logic.ifElse (
          $mod_core_lib_logic.not ($mod_core_lib_optionals.isGiven (task.removedAt)),
          () => ({
            tag : "left",
            value : ({
              tag : "notRemoved"} as any)} as any),
          () => (() => {
            const matchedTask = $mod_core_lib_lists.find (
              (t: any) => $mod_core_lib_equality.equal (rt.normalize (task.description), rt.normalize (t.description)),
              $mod_core_lib_lists.filter (
                (r: any) => $mod_core_lib_logic.and (
                  $mod_core_lib_logic.and (
                    $mod_core_lib_equality.equal (r.listId, task.listId),
                    $mod_core_lib_equality.equal (r.state, ({
                      tag : "pending"} as any))),
                  $mod_core_lib_logic.not ($mod_core_lib_optionals.isGiven (r.removedAt))),
                reads.tasks));
            return $mod_core_lib_logic.ifElse (
              $mod_core_lib_logic.and (
                $mod_core_lib_logic.and (
                  $mod_core_lib_optionals.isGiven (task.removedAt),
                  $mod_core_lib_equality.equal (task.state, ({
                    tag : "pending"} as any))),
                $mod_core_lib_optionals.isGiven (matchedTask)),
              () => ({
                tag : "left",
                value : ({
                  tag : "duplicateActive"} as any)} as any),
              () => (() => {
                const changedTask = {
                  description : task.description,
                  note : task.note,
                  addedAt : task.addedAt,
                  lastEditedAt : task.lastEditedAt,
                  completedAt : task.completedAt,
                  completedBy : task.completedBy,
                  removedAt : ({
                    tag : "none"} as any),
                  taskId : task.taskId,
                  listId : task.listId,
                  state : task.state};
                return ({
                  tag : "right",
                  value : {
                    answer : "ok",
                    writes : [({
                      tag : "record",
                      value : changedTask} as any), ({
                      tag : "append",
                      value : {
                        action : "Restore",
                        task : changedTask}} as any)]}} as any);
              }) ());
          }) ()));
    }) ());
}
