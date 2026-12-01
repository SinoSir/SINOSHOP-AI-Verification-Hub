#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Open-lab exercise e22: Shared identifier prefix.

Teaching-only logic check. No engineering warranty.
Run: python3 assertions/e22_shared-identifier-prefix.py cases/case_e22.json
"""
import hashlib, json, math, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from verify_submission import verify_ufic

CASE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "cases" / "case_e22.json"


def main():
    data = json.loads(CASE.read_text(encoding="utf-8"))
    s = data.get("seq", [])
    d = data.get("direction", "up")
    lo, hi = data.get("lower", 0.0), data.get("upper", 1.0)
    p = data.get("points", [])
    ok = bool(all(x.startswith(data["prefix"]) for x in data["ids"]))
    if not ok:
        print("[FAIL] e22 Shared identifier prefix")
        return 1
    print("[PASS] e22 prefix shared")
    return 0


if __name__ == "__main__":
    sys.exit(main())
