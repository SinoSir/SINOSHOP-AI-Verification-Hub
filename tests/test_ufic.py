#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""UFIC validator unit tests. Exit 0 = all pass, exit 1 = failure."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from verify_submission import verify_ufic, ufic_check_digit

GOOD_PREFIX = 'SinoSFT-ST-VALVE-DN300-00001'
GOOD = GOOD_PREFIX + '-' + ufic_check_digit(GOOD_PREFIX)

CASES = [
    (GOOD, True, 'valid code with computed check digit'),
    (GOOD_PREFIX + '-A', False, 'illustrative placeholder check digit rejected'),
    ('SinoSFT-ST-VALVE-DN300-00001', False, 'missing check digit'),
    ('SinoSFT-ST-VALVE-DN300-0001-N', False, 'serial number too short'),
    ('SinoSFT-ST-valve-DN300-00001-N', False, 'lowercase component class'),
    ('SinoSFT ST VALVE DN300 00001 N', False, 'spaces instead of hyphens'),
    ('', False, 'empty code'),
]

def main():
    failed = 0
    for code, expected, label in CASES:
        ok, reason = verify_ufic(code)
        status = 'PASS' if ok == expected else 'FAIL'
        if status == 'FAIL':
            failed += 1
        print(f'[{status}] {label}: {code!r} -> {ok} ({reason})')
    print(f'GOOD_CODE={GOOD}')
    if failed:
        print(f'[FAIL] {failed}/{len(CASES)} cases failed')
        sys.exit(1)
    print(f'[PASS] {len(CASES)}/{len(CASES)} UFIC cases passed')
    sys.exit(0)

if __name__ == '__main__':
    main()
