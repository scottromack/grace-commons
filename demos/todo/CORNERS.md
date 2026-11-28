# CORNERS — Shared to-do list, the first SpecDD render

The render's corners (Execution Contract Conformance 10). A **finding** names a contradiction or a gap inside the patterns and goes to the review channel; a **preference** is a choice where the patterns leave room, with the reading the render took (the section titled *Implementation-discovered findings* in `how/pressure-testing.md`). A **stand-in** is a ready-made piece that keeps an atom's rules, or does a layer's job, one line each (assets/design/stack.md, *Stand-ins*):

    stand-in: <atom>, <atom> ← <piece> <version> · passes N of M atom tests · replace when: <condition>

An **AI-built** piece is code built under its `.sdd` contract where its form has no lowering yet (the build is by form, Scott 2026-11-28), one line each:

    ai-built: <file> · form: <the form that would replace it> · replace when: its lowering exists

The render has not run, so no finding, preference or AI-built line yet; they come with the build (release 0.3). The one stand-in line is the contract layer's (Scott, 2026-11-28 12:59 PM Central: "SDD should be marked for 'maybe replace' now that we see how light it is").

---

## Findings

## Preferences

## Stand-ins

    stand-in: the contract layer ← SpecDD 1.6 (the .sdd format, its spec types, specdd lint) · replace when: a contract form of our own says the same and our gate checks every line
