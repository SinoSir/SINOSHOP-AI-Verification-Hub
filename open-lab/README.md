# SINOSHOP Open Lab — Digital Twin Exercises

> ⚠️ **BOUNDARY FIRST — PLEASE READ BEFORE RUNNING ANYTHING**
>
> **This code is provided solely for teaching drills and logic verification. It carries no engineering warranty and is not an engineering design basis. Do NOT apply exercise results directly to real-world engineering design or construction.**
>
> All cases are public, desensitized and dimensionless. Core control strategies, proprietary material data and full-scale validation assets are intentionally excluded.

SINOSHOP AI Open Academy publishes a long-term free open-source teaching collection of simulation verification assertions. The first public batch contains **32 runnable exercises**, forming the starting point of the **512-item open programme**. Each exercise is a small, standalone logic check that anyone can clone and run locally with nothing but Python's standard library plus this repository's verifier.

Learning to verify matters more than learning to generate. This lab is where you can reproduce a check, find a weak assumption, improve it, and submit the improvement.

---

## What is in this batch

| Item | Count | Location |
|---|---|---|
| Standalone assertion scripts | 32 | `assertions/` |
| Desensitized sample data packages | 32 | `cases/` |
| One-command runner | 1 | `run_all.py` |
| Machine-readable index | 1 | `manifest.json` |

Coverage includes: bounded values, tolerance bands, sequence checks, symmetry, residual logic, refinement trends, checksums, identity-code validation, schema completeness, provenance records and deterministic regeneration. All values are normalized dimensionless samples — no physical dimensions, no material specifications, no implementation parameters.

---

## 1. Clone the code

```bash
git clone https://github.com/SinoSir/SINOSHOP-AI-Verification-Hub.git
cd SINOSHOP-AI-Verification-Hub/open-lab
```

Python 3.10 or newer is sufficient. No third-party package is required for the exercises; the identity-code check imports the verifier from the repository root.

## 2. Run the verification locally

Run the whole batch:

```bash
python3 run_all.py
```

Expected result:

```
RESULT: 32/32 passed
[PASS] open-lab first batch complete
```

Run a single exercise:

```bash
python3 assertions/e01_finite-and-bounded-normalized-values.py cases/case_e01.json
```

Every script follows the same contract:

| Exit code | Meaning |
|---|---|
| `0` | PASS — the assertion held for the supplied case |
| `1` | FAIL — the assertion did not hold; inspect the case and improve it |
| `2` | BLOCKED — the submitted case is not eligible for public verification |

You may edit a case, add a case, or improve an assertion. Reproducibility is the point: an assertion without a runnable case is not a contribution.

## 3. Submit an improvement PR

1. Fork this repository and create a topic branch.
2. Change only exercise scripts, case packages or documentation inside `open-lab/`.
3. Run `python3 run_all.py` locally and keep the exit code at `0`.
4. Run the repository audit from the Hub root: `python3 _audit_core_secrets.py --path .` — it must exit `0`.
5. Open a pull request describing **what assumption you found, what you changed, and how you verified it**.

Accepted contributions receive a timestamped hash record through the UFIC attestation system and public credit in the contributor list. Your original work stays yours; attribution is recorded, not transferred.

---

## Scope and exclusions

**In scope:** normalized logic checks, teaching cases, verification workflow, documentation improvements.

**Out of scope:** full-scale engineering validation, material strength data, implementation-level control logic, real sea-trial measurements, and any content that cannot be safely published.

All community submissions pass automated security auditing before merging, so the lab stays safe for everyone.

## Related reading

- Verification entry: `../verify_submission.py`
- Contribution rules: `../CONTRIBUTING.md`
- Public announcement: `ANNOUNCEMENT.md`
- Academy page: https://sinoshop-open.github.io/webpage/academy/
