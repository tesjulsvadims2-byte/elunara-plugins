#!/usr/bin/env python3
"""Validate, then zip plugins/<plugin>/source into plugins/<plugin>/dist/<name>-<version>.zip.

Usage: python3 tools/package_plugin.py plugins/<plugin>
"""
import json
import pathlib
import subprocess
import sys
import zipfile

SKIP = {"__pycache__", ".DS_Store"}


def main(plugin_dir):
    plugin_dir = pathlib.Path(plugin_dir)
    src = plugin_dir / "source"
    tools = pathlib.Path(__file__).resolve().parent
    subprocess.run([sys.executable, "-I", str(tools / "sync_codex_manifest.py"), str(src)], check=True)
    r = subprocess.run([sys.executable, "-I", str(tools / "validate_plugin.py"), str(src)])
    if r.returncode:
        sys.exit("Validation failed — not packaging.")
    m = json.loads((src / "plugin.json").read_text())
    out = plugin_dir / "dist" / f"{m['name']}-{m['version']}.zip"
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(src.rglob("*")):
            if f.is_file() and not (set(f.parts) & SKIP) and f.suffix != ".pyc":
                z.write(f, f.relative_to(src).as_posix())
    size = out.stat().st_size
    if size > 100 * 1000 * 1000:
        sys.exit(f"ZIP is {size} bytes — over 100 MB limit")
    with zipfile.ZipFile(out) as z:
        names = z.namelist()
    print(f"Wrote {out} ({size} bytes, {len(names)} files)")
    for n in names:
        print("  ", n)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
