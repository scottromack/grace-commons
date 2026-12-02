// A file the build writes beside the generated module (lowering-task.md, the design's name); never edited. The generated tests' service, run through the store's runner (../store/stored.ts):
// ../store/swap-hooks.mjs points the generated tests here when GRACE_STORE names a store.
import * as service from "./gen/ordering_service.js";
import { table, plans } from "./gen/ordering_store.js";
import { stored } from "../store/stored.js";

const s = stored({ service, table, plans }, Object.keys(plans));
export const moveItem = s["moveItem"];
export const placeItem = s["placeItem"];
export const readOrder = s["readOrder"];
export const removeItem = s["removeItem"];
export const removeItemEverywhere = s["removeItemEverywhere"];
export const removeListSequence = s["removeListSequence"];
