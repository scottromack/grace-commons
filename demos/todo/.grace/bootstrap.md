# Grace bootstrap — read before you change anything here

This render is built from patterns, never edited by hand (Scott, 2026-11-16: "We don't hack code ever"). An agent working in this folder:

1. Never hand-edits generated code or a `.sdd` file. A wrong behaviour is a pattern to change: change the pattern in Grace Commons, or this app's own page, and rebuild.
2. Reads the intent here, in `.grace/`:
   - `todo.idd` — the app page, a copy of `library/apps/todo/index.md` at the commit `pins.tsv` names for it;
   - `pins.tsv` — the page's own row and the eleven atoms its `## Atoms` section names, each with the Grace Commons commit that last changed it and the file's SHA-256. A pulled atom is used only at its pin; a pin moves only by a rebuild. A commit of `self` means the commit that moved the pin changed the page too, so it is that commit: `git log -1 --format=%h -- .grace/pins.tsv`.
3. Reads the target in `../todo.sdd` (the root spec: the platform, the UX and the existing systems) and the render's choices in `../CORNERS.md`.
4. Leaves `.specdd/`, `AGENTS.md` and `CLAUDE.md` as SpecDD's CLI writes them (`specdd init`); SpecDD's own rules there govern the `.sdd` contracts.

The `.sdd` contracts and the code come with the build, written in the same pass; `../CORNERS.md` counts what is not yet lowered by form.
