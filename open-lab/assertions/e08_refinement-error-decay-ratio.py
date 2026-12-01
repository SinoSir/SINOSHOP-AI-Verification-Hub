#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Open-lab exercise e08: Refinement error decay ratio.

Teaching-only logic check. No engineering warranty.
Run: python3 assertions/e08_refinement-error-decay-ratio.py cases/case_e08.json
"""
import hashlib, json, math, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from verify_submission import verify_ufic

CASE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "cases" / "case_e08.json"


def main():
    data = json.loads(CASE.read_text(encoding="utf-8"))
    s = data.get("seq", [])
    d = data.get("direction", "up")
    lo, hi = data.get("lower", 0.0), data.get("upper", 1.0)
    p = data.get("points", [])
    ok = bool(data["fine"]/data["coarse"] <= data["limit"])
    if not ok:
        print("[FAIL] e08 Refinement error decay ratio")
        return 1
    print("[PASS] e08 error ratio acceptable")
    return 0


if __name__ == "__main__":
    sys.exit(main())
