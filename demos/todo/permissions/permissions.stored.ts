// A file the build writes beside the generated module (lowering-task.md, the design's name); never edited. The generated tests' service, run through the store's runner (../store/stored.ts):
// ../store/swap-hooks.mjs points the generated tests here when GRACE_STORE names a store.
import * as service from "./gen/permissions_service.js";
import { table, plans } from "./gen/permissions_store.js";
import { stored } from "../store/stored.js";

const s = stored({ service, table, plans }, Object.keys(plans));
export const grant = s["grant"];
export const permitted = s["permitted"];
export const read = s["read"];
export const readGrant = s["readGrant"];
export const revoke = s["revoke"];
