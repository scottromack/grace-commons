// A file the build writes beside the generated module (lowering-task.md, the design's name); never edited. The generated tests' service, run through the store's runner (../store/stored.ts):
// ../store/swap-hooks.mjs points the generated tests here when GRACE_STORE names a store.
import * as service from "./gen/favorite_service.js";
import { table, plans } from "./gen/favorite_store.js";
import { stored } from "../store/stored.js";

const s = stored({ service, table, plans }, Object.keys(plans));
export const list = s["list"];
export const lookUp = s["lookUp"];
export const mark = s["mark"];
export const unmark = s["unmark"];
