#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Run every open-lab assertion and report a single exit code."""
import json, subprocess, sys
from pathlib import Path

base = Path(__file__).resolve().parent
man = json.loads((base / "manifest.json").read_text(encoding="utf-8"))
failed = []
for ex in man["exercises"]:
    r = subprocess.run([sys.executable, str(base / ex["script"]), str(base / ex["case"])],
                       capture_output=True, text=True)
    line = (r.stdout or r.stderr).strip().splitlines()
    print((line[-1] if line else "[FAIL] %s no output" % ex["id"]))
    if r.returncode != 0:
        failed.append(ex["id"])
print("RESULT: %d/%d passed" % (len(man["exercises"])-len(failed), len(man["exercises"])))
if failed:
    print("FAILED: " + ", ".join(failed))
    sys.exit(1)
print("[PASS] open-lab first batch complete")
sys.exit(0)
