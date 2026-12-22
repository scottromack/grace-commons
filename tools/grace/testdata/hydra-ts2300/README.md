# Hydra's TypeScript printer: TS2300 on a module holding a type and a term

The smallest module found that does it: `probe.json` (`grace.probe`), one record type and one function, both
naming a type of the one module it depends on (`task.json`, `grace.task`, Task's lowered record type). Hydra's
TypeScript printer writes the module's types and its terms as two sections of one file, and each section writes
its own imports, so the file imports `./task.js` twice under one name:

    import type * as $type_task from "./task.js";    // line 7, the types' section
    import type * as $type_task from "./task.js";    // line 20, the terms' section

and `tsc` refuses both lines: `error TS2300: Duplicate identifier '$type_task'`. `probe.0.18.1.ts.txt` is
the file as npm 0.18.1 prints it. A module with no dependency, or whose type names nothing of its dependency, imports
once and compiles. Hydra 0.18.2 prints the probe with one import, and `tsc` accepts it (2026-12-22).

Reproduce (the driver is tools/grace/hydra-gen-head.ts.txt, or hydra-gen.ts.txt on the npm packages):

    npx tsx gen.ts --target typescript --json-dir <this folder's copy laid out as grace/probe.json, grace/task.json> --output <dir>
    npx tsc --noEmit <dir>/src/main/typescript/grace/probe.ts

Our side: the lowering emits the seam types (`grace.task_seam`) apart from the functions (lower_actions.py), so no
module we generate holds both.
