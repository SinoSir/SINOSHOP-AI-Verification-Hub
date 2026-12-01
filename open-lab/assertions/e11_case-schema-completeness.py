#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Open-lab exercise e11: Case schema completeness.

Teaching-only logic check. No engineering warranty.
Run: python3 assertions/e11_case-schema-completeness.py cases/case_e11.json
"""
import hashlib, json, math, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from verify_submission import verify_ufic

CASE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "cases" / "case_e11.json"


def main():
    data = json.loads(CASE.read_text(encoding="utf-8"))
    s = data.get("seq", [])
    d = data.get("direction", "up")
    lo, hi = data.get("lower", 0.0), data.get("upper", 1.0)
    p = data.get("points", [])
    ok = bool(all(k in data["record"] for k in data["required"]) and all(isinstance(data["record"][k],{"str":str,"list":list,"float":float,"int":int}[t]) for k,t in data["types"].items()))
    if not ok:
        print("[FAIL] e11 Case schema completeness")
        return 1
    print("[PASS] e11 schema complete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
