// A file the build writes beside the generated module (lowering-task.md, the design's name); never edited. The generated tests' service, run through the store's runner (../store/stored.ts):
// ../store/swap-hooks.mjs points the generated tests here when GRACE_STORE names a store.
import * as service from "./gen/assignment_service.js";
import { table, plans } from "./gen/assignment_store.js";
import { stored } from "../store/stored.js";

const s = stored({ service, table, plans }, Object.keys(plans));
export const activeFor = s["activeFor"];
export const assign = s["assign"];
export const historyFor = s["historyFor"];
export const readAssignment = s["readAssignment"];
export const reassign = s["reassign"];
export const reassignForTask = s["reassignForTask"];
export const recall = s["recall"];
export const recallForTask = s["recallForTask"];
export const release = s["release"];
