#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Open-lab exercise e25: Functional identity check digit.

Teaching-only logic check. No engineering warranty.
Run: python3 assertions/e25_functional-identity-check-digit.py cases/case_e25.json
"""
import hashlib, json, math, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from verify_submission import verify_ufic

CASE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "cases" / "case_e25.json"


def main():
    data = json.loads(CASE.read_text(encoding="utf-8"))
    s = data.get("seq", [])
    d = data.get("direction", "up")
    lo, hi = data.get("lower", 0.0), data.get("upper", 1.0)
    p = data.get("points", [])
    ok = bool(verify_ufic(data["code"])[0])
    if not ok:
        print("[FAIL] e25 Functional identity check digit")
        return 1
    print("[PASS] e25 check digit valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
