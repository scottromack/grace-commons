// A file the build writes beside the generated module (lowering-task.md, the design's name); never edited. The generated tests' service, run through the store's runner (../store/stored.ts):
// ../store/swap-hooks.mjs points the generated tests here when GRACE_STORE names a store.
import * as service from "./gen/actor_identity_service.js";
import { table, plans, tables } from "./gen/actor_identity_store.js";
import { stored } from "../store/stored.js";

const s = stored({ service, table, plans, tables }, Object.keys(plans));
export const attest = s["attest"];
export const mintActorId = s["mintActorId"];
export const read = s["read"];
export const readActor = s["readActor"];
export const readAttestation = s["readAttestation"];
export const verify = s["verify"];
