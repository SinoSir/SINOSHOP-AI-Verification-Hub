#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Open-lab exercise e21: Identifier uniqueness.

Teaching-only logic check. No engineering warranty.
Run: python3 assertions/e21_identifier-uniqueness.py cases/case_e21.json
"""
import hashlib, json, math, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from verify_submission import verify_ufic

CASE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "cases" / "case_e21.json"


def main():
    data = json.loads(CASE.read_text(encoding="utf-8"))
    s = data.get("seq", [])
    d = data.get("direction", "up")
    lo, hi = data.get("lower", 0.0), data.get("upper", 1.0)
    p = data.get("points", [])
    ok = bool(len(set(data["ids"])) == len(data["ids"]))
    if not ok:
        print("[FAIL] e21 Identifier uniqueness")
        return 1
    print("[PASS] e21 identifiers unique")
    return 0


if __name__ == "__main__":
    sys.exit(main())
