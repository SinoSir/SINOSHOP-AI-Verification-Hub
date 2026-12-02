#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Open-lab first lesson - exercise E01: finite and bounded normalized values.

Teaching-only logic check. No engineering warranty.
This lesson script uses ONLY the Python standard library, so it runs in a clean
environment with no third-party packages installed.

Run:
    python3 assertions/e01_finite-and-bounded-normalized-values.py cases/case_e01.json
    python3 assertions/e01_finite-and-bounded-normalized-values.py cases/case_e01_counterexample.json
"""
import json, math, sys
from pathlib import Path

CASE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "cases" / "case_e01.json"


def main():
    data = json.loads(CASE.read_text(encoding="utf-8"))
    values = data.get("values", [])
    lo, hi = data.get("lower", 0.0), data.get("upper", 1.0)
    case_id = data.get("case_id", "UNKNOWN")

    bad = []
    for i, v in enumerate(values):
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
            bad.append("index %d value=%r is not a finite number" % (i, v))
        elif not (lo <= v <= hi):
            bad.append("index %d value=%r is outside the inclusive band [%s, %s]" % (i, v, lo, hi))

    if bad:
        print("[FAIL] E01 finite & bounded normalized values | case=%s" % case_id)
        print("        checked %d value(s) against band [%s, %s]" % (len(values), lo, hi))
        print("        unmet condition(s): %s" % "; ".join(bad))
        print("        meaning: a stated input condition was not met; no engineering conclusion is drawn.")
        return 1

    print("[PASS] E01 finite & bounded normalized values | case=%s" % case_id)
    print("        verified: all %d value(s) are finite numbers within the inclusive band [%s, %s]" % (len(values), lo, hi))
    print("        scope: this PASS means ONLY that this assertion passed for this case under these inputs; it is NOT an engineering validation.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
