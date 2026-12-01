#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Open-lab exercise e07: Measured value inside target band.

Teaching-only logic check. No engineering warranty.
Run: python3 assertions/e07_measured-value-inside-target-band.py cases/case_e07.json
"""
import hashlib, json, math, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from verify_submission import verify_ufic

CASE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "cases" / "case_e07.json"


def main():
    data = json.loads(CASE.read_text(encoding="utf-8"))
    s = data.get("seq", [])
    d = data.get("direction", "up")
    lo, hi = data.get("lower", 0.0), data.get("upper", 1.0)
    p = data.get("points", [])
    ok = bool(abs(data["measured"]-data["target"]) <= data["tol"])
    if not ok:
        print("[FAIL] e07 Measured value inside target band")
        return 1
    print("[PASS] e07 measured inside band")
    return 0


if __name__ == "__main__":
    sys.exit(main())
