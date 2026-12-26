// A file the build writes beside the generated module (lowering-task.md, the design's name); never edited. The generated tests' service, run through the store's runner (../store/stored.ts):
// ../store/swap-hooks.mjs points the generated tests here when GRACE_STORE names a store.
import * as service from "./gen/task_service.js";
import { table, plans } from "./gen/task_store.js";
import { stored } from "../store/stored.js";

const s = stored({ service, table, plans }, Object.keys(plans));
export const add = s["add"];
export const complete = s["complete"];
export const delete_ = s["delete"];
export const deleteListTasks = s["deleteListTasks"];
export const edit = s["edit"];
export const move = s["move"];
export const read = s["read"];
export const readActive = s["readActive"];
export const readTask = s["readTask"];
export const reopen = s["reopen"];
export const restore = s["restore"];
