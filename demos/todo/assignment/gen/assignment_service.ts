// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/assignment.idd by tools/grace/lower_actions.py
 */

import type * as $type_assignment from "./assignment.js";
import type * as $type_assignment_seam from "./assignment_seam.js";
import * as $mod_core_lib_equality from "./core/overlay/typescript/lib/equality.js";
import * as $mod_core_lib_lists from "./core/overlay/typescript/lib/lists.js";
import * as $mod_core_lib_logic from "./core/overlay/typescript/lib/logic.js";
import * as $mod_core_lib_optionals from "./core/overlay/typescript/lib/optionals.js";

/**
 * Active For (active_for): Invariant 1.1 (two active assignments never share a task reference, so the one found is the one); Operation 25 (answer: the assignment, the one active assignment carrying the task ref as its task reference); Operation 26 (answer: none, where no such assignment carries it; a blank one included, which matches no record); Operation 29 (frame: the action writes nothing); answer: assignment | none (Active For's signature block)
 */
export function activeFor (rt: $type_assignment_seam.Runtime, reads: $type_assignment_seam.Read, taskRef: string) : any {
  const lookupAssignment = $mod_core_lib_lists.find (
    (r: any) => $mod_core_lib_logic.and (
      $mod_core_lib_equality.equal (r.status, ({
        tag : "active"} as any)),
      $mod_core_lib_equality.equal (r.taskRef, taskRef)),
    reads.assignments);
  return $mod_core_lib_optionals.match (
    lookupAssignment,
    () => ({
      tag : "right",
      value : {
        answer : ({
          tag : "none"} as any),
        writes : ([] as any)}} as any),
    (assignment: any) => ({
      tag : "right",
      value : {
        answer : ({
          tag : "assignment",
          value : assignment} as any),
        writes : ([] as any)}} as any));
}

/**
 * Assign (assign): Operation 4 (guard, invalid-request); Operation 5 (guard, invalid-request); Execution Contract Input 3 (guard, invalid-request); Operation 6 (guard, already-assigned); Operation 7 (runner: Execution Contract Read 4, the runner answers storage-failure where the commit fails); State 5 (effect, stamp); Operation 40 (effect, append); Operation 1 (effect, record); Operation 2 (effect, stand); Execution Contract Input 4 (task reference: the input of its name, task_ref); Execution Contract Input 4 (assignee reference: the input of its name, assignee_ref); answer: assignment id (Assign's signature block)
 */
export function assign (rt: $type_assignment_seam.Runtime, reads: $type_assignment_seam.Read, taskRef: string, assigneeRef: string) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isBlank (taskRef),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      rt.isBlank (assigneeRef),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidRequest"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.or (rt.isMalformed (taskRef), rt.isMalformed (assigneeRef)),
        () => ({
          tag : "left",
          value : ({
            tag : "invalidRequest"} as any)} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_optionals.isGiven ($mod_core_lib_lists.find (
            (r: any) => $mod_core_lib_logic.and (
              $mod_core_lib_equality.equal (r.status, ({
                tag : "active"} as any)),
              $mod_core_lib_equality.equal (r.taskRef, taskRef)),
            reads.assignments)),
          () => ({
            tag : "left",
            value : ({
              tag : "alreadyAssigned"} as any)} as any),
          () => (() => {
            const newAssignment = {
              taskRef : taskRef,
              assigneeRef : assigneeRef,
              assignedAt : reads.now,
              recalledAt : ({
                tag : "none"} as any),
              transferredAt : ({
                tag : "none"} as any),
              status : ({
                tag : "active"} as any),
              assignmentId : reads.allocatedAssignmentId};
            return ({
              tag : "right",
              value : {
                answer : newAssignment.assignmentId,
                writes : [({
                  tag : "record",
                  value : newAssignment} as any), ({
                  tag : "append",
                  value : {
                    action : "Assign",
                    assignment : newAssignment}} as any)]}} as any);
          }) ()))));
}

/**
 * History For (history_for): Operation 27 (answer: each record whole); Operation 30 (frame: the query writes nothing); Operation 27 (answer: admits the records it names); Operation 28 (the order: assignment instant, rising); Operation 28a (the tie: the read's own order, by the commit that first wrote each assignment, store Read 5, which the stable sort keeps); answer: assignments (History For's signature block)
 */
export function historyFor (rt: $type_assignment_seam.Runtime, reads: $type_assignment_seam.Read, taskRef: string) : any {
  return ({
    tag : "right",
    value : {
      answer : $mod_core_lib_lists.sortBy (
        (o: any) => rt.instantKey (o.assignedAt),
        $mod_core_lib_lists.filter ((t: any) => $mod_core_lib_equality.equal (t.taskRef, taskRef), reads.assignments)),
      writes : ([] as any)}} as any);
}

/**
 * Read Assignment (read_assignment): Operation 54 (answer: assignment, the assignment); Operation 55 (answer: none, where the lookup by key finds none; a blank or malformed assignment id included, which the lookup admits to no record); Operation 56 (frame: the action writes nothing); answer: assignment | none (Read Assignment's signature block)
 */
export function readAssignment (rt: $type_assignment_seam.Runtime, reads: $type_assignment_seam.Read, assignmentId: string) : any {
  const lookupAssignment = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.assignmentId, assignmentId), reads.assignments);
  return $mod_core_lib_optionals.match (
    lookupAssignment,
    () => ({
      tag : "right",
      value : {
        answer : ({
          tag : "none"} as any),
        writes : ([] as any)}} as any),
    (assignment: any) => ({
      tag : "right",
      value : {
        answer : ({
          tag : "assignment",
          value : assignment} as any),
        writes : ([] as any)}} as any));
}

/**
 * Reassign (reassign): Operation 14 (guard, not-known: the lookup by key); Operation 15 (guard, not-active); Operation 16 (guard, not-active); Operation 17 (guard, invalid-request); Execution Contract Input 3 (guard, invalid-request); Operation 22 (runner: Execution Contract Read 4, the runner answers storage-failure where the commit fails); State 7 (effect, stamp); Operation 40 (effect, append); Operation 18 (effect, stand); Operation 19 (effect, record: a successor carrying the assignment's status active, task reference); Operation 30b (effect, stamp: the successor's assignment instant from the call's reading of now); Operation 38 (effect, set: the successor's assignee reference); Identity 2 (the successor's assignment id, the host's allocation at the seam); answer: new assignment id (Reassign's signature block)
 */
export function reassign (rt: $type_assignment_seam.Runtime, reads: $type_assignment_seam.Read, assignmentId: string, newAssigneeRef: string) : any {
  const lookupAssignment = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.assignmentId, assignmentId), reads.assignments);
  return $mod_core_lib_optionals.match (
    lookupAssignment,
    () => ({
      tag : "left",
      value : ({
        tag : "notKnown"} as any)} as any),
    (assignment: any) => $mod_core_lib_logic.ifElse (
      $mod_core_lib_equality.equal (assignment.status, ({
        tag : "recalled"} as any)),
      () => ({
        tag : "left",
        value : ({
          tag : "notActive"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_equality.equal (assignment.status, ({
          tag : "transferred"} as any)),
        () => ({
          tag : "left",
          value : ({
            tag : "notActive"} as any)} as any),
        () => $mod_core_lib_logic.ifElse (
          rt.isBlank (newAssigneeRef),
          () => ({
            tag : "left",
            value : ({
              tag : "invalidRequest"} as any)} as any),
          () => $mod_core_lib_logic.ifElse (
            $mod_core_lib_logic.or (rt.isMalformed (assignmentId), rt.isMalformed (newAssigneeRef)),
            () => ({
              tag : "left",
              value : ({
                tag : "invalidRequest"} as any)} as any),
            () => (() => {
              const changedAssignment = {
                taskRef : assignment.taskRef,
                assigneeRef : assignment.assigneeRef,
                assignedAt : assignment.assignedAt,
                recalledAt : assignment.recalledAt,
                transferredAt : ({
                  tag : "given",
                  value : reads.now} as any),
                status : ({
                  tag : "transferred"} as any),
                assignmentId : assignment.assignmentId};
              const successorAssignment = {
                taskRef : assignment.taskRef,
                assigneeRef : newAssigneeRef,
                assignedAt : reads.now,
                recalledAt : ({
                  tag : "none"} as any),
                transferredAt : ({
                  tag : "none"} as any),
                status : ({
                  tag : "active"} as any),
                assignmentId : reads.allocatedAssignmentId};
              return ({
                tag : "right",
                value : {
                  answer : successorAssignment.assignmentId,
                  writes : [({
                    tag : "record",
                    value : changedAssignment} as any), ({
                    tag : "record",
                    value : successorAssignment} as any), ({
                    tag : "append",
                    value : {
                      action : "Reassign",
                      assignment : changedAssignment}} as any)]}} as any);
            }) ())))));
}

/**
 * Reassign For Task (reassign_for_task): Operation 57 (guard, not-known: the lookup by key); Operation 58 (guard, invalid-request); Execution Contract Input 3 (guard, invalid-request); Operation 63 (runner: Execution Contract Read 4, the runner answers storage-failure where the commit fails); Operation 40 (effect, append); Operation 59 (effect, stand); Operation 60 (effect, record: a successor carrying the assignment's status active, task reference); Operation 61 (effect, set: the successor's assignee reference); Operation 62 (effect, stamp: the successor's assignment instant and the assignment's transfer instant, from the call's reading of now); Identity 2 (the successor's assignment id, the host's allocation at the seam); answer: new assignment id (Reassign For Task's signature block)
 */
export function reassignForTask (rt: $type_assignment_seam.Runtime, reads: $type_assignment_seam.Read, taskRef: string, newAssigneeRef: string) : any {
  const lookupAssignment = $mod_core_lib_lists.find (
    (r: any) => $mod_core_lib_logic.and (
      $mod_core_lib_equality.equal (r.status, ({
        tag : "active"} as any)),
      $mod_core_lib_equality.equal (r.taskRef, taskRef)),
    reads.assignments);
  return $mod_core_lib_optionals.match (
    lookupAssignment,
    () => ({
      tag : "left",
      value : ({
        tag : "notKnown"} as any)} as any),
    (assignment: any) => $mod_core_lib_logic.ifElse (
      rt.isBlank (newAssigneeRef),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidRequest"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.or (rt.isMalformed (taskRef), rt.isMalformed (newAssigneeRef)),
        () => ({
          tag : "left",
          value : ({
            tag : "invalidRequest"} as any)} as any),
        () => (() => {
          const changedAssignment = {
            taskRef : assignment.taskRef,
            assigneeRef : assignment.assigneeRef,
            assignedAt : assignment.assignedAt,
            recalledAt : assignment.recalledAt,
            transferredAt : ({
              tag : "given",
              value : reads.now} as any),
            status : ({
              tag : "transferred"} as any),
            assignmentId : assignment.assignmentId};
          const successorAssignment = {
            taskRef : taskRef,
            assigneeRef : newAssigneeRef,
            assignedAt : reads.now,
            recalledAt : ({
              tag : "none"} as any),
            transferredAt : ({
              tag : "none"} as any),
            status : ({
              tag : "active"} as any),
            assignmentId : reads.allocatedAssignmentId};
          return ({
            tag : "right",
            value : {
              answer : successorAssignment.assignmentId,
              writes : [({
                tag : "record",
                value : changedAssignment} as any), ({
                tag : "record",
                value : successorAssignment} as any), ({
                tag : "append",
                value : {
                  action : "Reassign For Task",
                  assignment : changedAssignment}} as any)]}} as any);
        }) ())));
}

/**
 * Recall (recall): Operation 8 (guard, not-known: the lookup by key); Operation 9 (guard, not-active); Operation 10 (guard, not-active); Operation 12 (frame: the guards leave the assignment active, the one active assignment carrying its task reference (Invariant 1.1), Operation 11 stands it in another member and Recall records no assignment); Operation 13 (runner: Execution Contract Read 4, the runner answers storage-failure where the commit fails); Operation 39 (answer: ok); State 6 (effect, stamp); Operation 40 (effect, append); Operation 11 (effect, stand); answer: ok (Recall's signature block)
 */
export function recall (rt: $type_assignment_seam.Runtime, reads: $type_assignment_seam.Read, assignmentId: string) : any {
  const lookupAssignment = $mod_core_lib_lists.find ((r: any) => $mod_core_lib_equality.equal (r.assignmentId, assignmentId), reads.assignments);
  return $mod_core_lib_optionals.match (
    lookupAssignment,
    () => ({
      tag : "left",
      value : ({
        tag : "notKnown"} as any)} as any),
    (assignment: any) => $mod_core_lib_logic.ifElse (
      $mod_core_lib_equality.equal (assignment.status, ({
        tag : "recalled"} as any)),
      () => ({
        tag : "left",
        value : ({
          tag : "notActive"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_equality.equal (assignment.status, ({
          tag : "transferred"} as any)),
        () => ({
          tag : "left",
          value : ({
            tag : "notActive"} as any)} as any),
        () => (() => {
          const changedAssignment = {
            taskRef : assignment.taskRef,
            assigneeRef : assignment.assigneeRef,
            assignedAt : assignment.assignedAt,
            recalledAt : ({
              tag : "given",
              value : reads.now} as any),
            transferredAt : assignment.transferredAt,
            status : ({
              tag : "recalled"} as any),
            assignmentId : assignment.assignmentId};
          return ({
            tag : "right",
            value : {
              answer : "ok",
              writes : [({
                tag : "record",
                value : changedAssignment} as any), ({
                tag : "append",
                value : {
                  action : "Recall",
                  assignment : changedAssignment}} as any)]}} as any);
        }) ())));
}

/**
 * Recall For Task (recall_for_task): Operation 49 (effect: every active assignment carrying the task reference stands in recalled); Operation 50 (effect: each assignment the call stands in recalled stamps recall instant from the call's reading of now); Operation 53 (effect: one journal record for each assignment the call stands in recalled, holding the record as the call leaves it); Operation 52 (frame: an empty set gives no write); Operation 51 (answer: ok); answer: ok (Recall For Task's signature block)
 */
export function recallForTask (rt: $type_assignment_seam.Runtime, reads: $type_assignment_seam.Read, taskRef: string) : any {
  const stood = $mod_core_lib_lists.filter (
    (r: any) => $mod_core_lib_equality.equal (r.status, ({
      tag : "active"} as any)),
    $mod_core_lib_lists.filter ((r: any) => $mod_core_lib_equality.equal (r.taskRef, taskRef), reads.assignments));
  return ({
    tag : "right",
    value : {
      answer : "ok",
      writes : $mod_core_lib_lists.concat ($mod_core_lib_lists.map (
        (r: any) => (() => {
          const assignment = {
            taskRef : r.taskRef,
            assigneeRef : r.assigneeRef,
            assignedAt : r.assignedAt,
            recalledAt : ({
              tag : "given",
              value : reads.now} as any),
            transferredAt : r.transferredAt,
            status : ({
              tag : "recalled"} as any),
            assignmentId : r.assignmentId};
          return [({
            tag : "record",
            value : assignment} as any), ({
            tag : "append",
            value : {
              action : "Recall For Task",
              assignment : assignment}} as any)];
        }) (),
        stood))}} as any);
}

/**
 * Release (release): Operation 67 (effect: every active assignment carrying the task reference and the assignee reference stands in recalled); Operation 64 (guard, invalid-request); Operation 65 (guard, invalid-request); Execution Contract Input 3 (guard, invalid-request); Operation 66 (guard, not-held); Operation 68 (effect: each assignment the call stands in recalled stamps recall instant from the call's reading of now); Operation 69 (effect: one journal record for each assignment the call stands in recalled, holding the record as the call leaves it); Operation 70 (frame: an empty set gives no write); Operation 71 (answer: ok); answer: ok (Release's signature block)
 */
export function release (rt: $type_assignment_seam.Runtime, reads: $type_assignment_seam.Read, taskRef: string, assigneeRef: string) : any {
  return $mod_core_lib_logic.ifElse (
    rt.isBlank (taskRef),
    () => ({
      tag : "left",
      value : ({
        tag : "invalidRequest"} as any)} as any),
    () => $mod_core_lib_logic.ifElse (
      rt.isBlank (assigneeRef),
      () => ({
        tag : "left",
        value : ({
          tag : "invalidRequest"} as any)} as any),
      () => $mod_core_lib_logic.ifElse (
        $mod_core_lib_logic.or (rt.isMalformed (taskRef), rt.isMalformed (assigneeRef)),
        () => ({
          tag : "left",
          value : ({
            tag : "invalidRequest"} as any)} as any),
        () => $mod_core_lib_logic.ifElse (
          $mod_core_lib_optionals.isGiven ($mod_core_lib_lists.find (
            (r: any) => $mod_core_lib_logic.and (
              $mod_core_lib_equality.equal (r.status, ({
                tag : "active"} as any)),
              $mod_core_lib_logic.and (
                $mod_core_lib_equality.equal (r.taskRef, taskRef),
                $mod_core_lib_logic.not ($mod_core_lib_equality.equal (r.assigneeRef, assigneeRef)))),
            reads.assignments)),
          () => ({
            tag : "left",
            value : ({
              tag : "notHeld"} as any)} as any),
          () => (() => {
            const stood = $mod_core_lib_lists.filter (
              (r: any) => $mod_core_lib_equality.equal (r.status, ({
                tag : "active"} as any)),
              $mod_core_lib_lists.filter (
                (r: any) => $mod_core_lib_equality.equal (r.assigneeRef, assigneeRef),
                $mod_core_lib_lists.filter ((r: any) => $mod_core_lib_equality.equal (r.taskRef, taskRef), reads.assignments)));
            return ({
              tag : "right",
              value : {
                answer : "ok",
                writes : $mod_core_lib_lists.concat ($mod_core_lib_lists.map (
                  (r: any) => (() => {
                    const assignment = {
                      taskRef : r.taskRef,
                      assigneeRef : r.assigneeRef,
                      assignedAt : r.assignedAt,
                      recalledAt : ({
                        tag : "given",
                        value : reads.now} as any),
                      transferredAt : r.transferredAt,
                      status : ({
                        tag : "recalled"} as any),
                      assignmentId : r.assignmentId};
                    return [({
                      tag : "record",
                      value : assignment} as any), ({
                      tag : "append",
                      value : {
                        action : "Release",
                        assignment : assignment}} as any)];
                  }) (),
                  stood))}} as any);
          }) ()))));
}
