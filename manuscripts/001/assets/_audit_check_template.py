#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generic validation template for Engineer's Note #001.

Rule: never hardcode assert True / static PASS.
A suspended check must be an explicit SKIP with a reason, a ticket reference,
a planned review date and a SHA-256 evidence hash.
"""
from dataclasses import dataclass
import hashlib


@dataclass
class CheckResult:
    check_id: str
    status: str       # Enum: PASS / FAIL / SKIP
    message: str
    evidence_hash: str  # SHA256 of input file for traceability
    planned_review_date: str = None  # Mandatory for SKIP status


def calc_sha256(filepath: str) -> str:
    """Calculate SHA256 hash for evidence archiving."""
    h = hashlib.sha256()
    with open(filepath, "rb") as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest()


def run_check(check_name: str, condition: bool, evidence_path: str,
              skip_reason: str = None, planned_review_date: str = None):
    """Return a verifiable CheckResult; exit code must be derived from it."""
    evidence_hash = calc_sha256(evidence_path)
    if skip_reason is not None:
        return CheckResult(
            check_id=check_name,
            status="SKIP",
            message=f"Validation suspended: {skip_reason}",
            evidence_hash=evidence_hash,
            planned_review_date=planned_review_date,
        )
    if condition:
        return CheckResult(check_id=check_name, status="PASS",
                           message="Validation passed", evidence_hash=evidence_hash)
    return CheckResult(check_id=check_name, status="FAIL",
                       message="Validation failed, pipeline aborted",
                       evidence_hash=evidence_hash)


# ---------------- Example Usage ----------------
# Bad practice: assert True
# Proper suspension: explicit SKIP linked to a tracked ticket
# res = run_check(
#     "viv_amplitude_check",
#     condition=False,
#     evidence_path="sim_result.csv",
#     skip_reason="VIV amplitude for one span pending calibration, tracked at Issue#127",
#     planned_review_date="2026-12-15",
# )
