#!/usr/bin/env python3
"""Generate .codex-plugin/plugin.json from plugin.json so both stay identical.

Usage: python3 tools/sync_codex_manifest.py plugins/<plugin>/source
"""
import json
import pathlib
import sys

src = pathlib.Path(sys.argv[1])
m = json.loads((src / "plugin.json").read_text())
c = {k: m[k] for k in ("name", "version", "description", "author", "homepage", "keywords") if k in m}
c["interface"] = m["extensions"]["com.openai"]["interface"]
c["skills"] = "./skills"
(src / ".codex-plugin").mkdir(exist_ok=True)
(src / ".codex-plugin" / "plugin.json").write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n")
print("Synced .codex-plugin/plugin.json")
