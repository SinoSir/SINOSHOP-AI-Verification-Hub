#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Open-lab exercise e04: Non-increasing sequence.

Teaching-only logic check. No engineering warranty.
Run: python3 assertions/e04_non-increasing-sequence.py cases/case_e04.json
"""
import hashlib, json, math, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from verify_submission import verify_ufic

CASE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "cases" / "case_e04.json"


def main():
    data = json.loads(CASE.read_text(encoding="utf-8"))
    s = data.get("seq", [])
    d = data.get("direction", "up")
    lo, hi = data.get("lower", 0.0), data.get("upper", 1.0)
    p = data.get("points", [])
    ok = bool((all(a <= b for a,b in zip(s,s[1:])) if d=="up" else all(a >= b for a,b in zip(s,s[1:]))))
    if not ok:
        print("[FAIL] e04 Non-increasing sequence")
        return 1
    print("[PASS] e04 direction respected")
    return 0


if __name__ == "__main__":
    sys.exit(main())
