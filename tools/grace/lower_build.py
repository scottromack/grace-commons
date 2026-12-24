#!/usr/bin/env python3
"""Build an atom's lowering end to end: lower_types.py and lower_actions.py to Hydra JSON, Hydra's generator
to TypeScript, then the import shims that point the generated files at Hydra's published runtime, and the
atom's table and read plans for the store contract (lower_store.py).

    python3 tools/grace/lower_build.py library/atoms/task.idd <hydra-ts dir> <out dir> [Action ...]

<hydra-ts dir> holds gen.ts (Hydra's own driver, its imports pointed at npm; tools/grace/hydra-gen.ts.txt) and
node_modules with hydra-kernel and hydra-typescript. <out dir> must sit under <hydra-ts dir> so the shims
resolve hydra-kernel. Nothing the generator writes is edited: the shims are files beside it.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def generate(json_dir: Path, hydra: Path, out: Path) -> Path:
    """Hydra's generator over the JSON modules of <json_dir>, into <out>/gen, and the import shims beside the generated
    files; answers the folder of the generated TypeScript (an atom's, and an app's steps: lower_app.py --step)."""
    gen = out / "gen"
    subprocess.run(["npx", "tsx", "gen.ts", "--target", "typescript", "--json-dir", str(json_dir),
                    "--output", str(gen)], cwd=hydra, check=True, capture_output=True)
    src = gen / "src/main/typescript/grace"
    shims = set()
    for f in src.glob("*.ts"):
        for m in re.finditer(r'from "\./(core/[^"]+)\.js"', f.read_text(encoding="utf-8")):
            shims.add(m.group(1))
    for s in sorted(shims):
        p = src / f"{s}.ts"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(f'// A shim the build writes: the generated import, pointed at Hydra\'s published runtime.\n'
                     f'export * from "hydra-kernel/dist/hydra/{s}.js";\n', encoding="utf-8")
    return src


def main(argv: list[str]) -> int:
    page, hydra, out = Path(argv[1]), Path(argv[2]).resolve(), Path(argv[3]).resolve()
    actions = argv[4:]
    json_dir = out / "json"
    shutil.rmtree(out, ignore_errors=True)
    json_dir.mkdir(parents=True)
    subprocess.run([sys.executable, str(HERE / "lower_types.py"), str(page), str(json_dir)], check=True)
    r = subprocess.run([sys.executable, str(HERE / "lower_actions.py"), str(page), str(json_dir), *actions],
                       check=True, capture_output=True, text=True)
    print(r.stdout, end="")
    src = generate(json_dir, hydra, out)
    shims = {str(f.relative_to(src))[:-3] for f in src.rglob("core/**/*.ts")}
    # the atom's table and read plans for the store contract (lower_store.py), beside the generated modules
    r = subprocess.run([sys.executable, str(HERE / "lower_store.py"), str(page), str(src / f"{page.stem.replace('-', '_')}_store.ts"),
                        *actions],
                       check=True, capture_output=True, text=True)
    print(r.stdout, end="")
    print(f"{src} ({len(list(src.glob('*.ts')))} generated, {len(shims)} shims)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
