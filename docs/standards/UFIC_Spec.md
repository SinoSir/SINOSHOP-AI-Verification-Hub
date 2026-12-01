# UFIC — Universal Functional Identity Code

> Status: P1 draft, released with v1.0, iteratively maintained.
> Public standard. Contributors may keep internal technology confidential; only functions, interfaces and verification evidence are exposed through the code.

## 1. Overview

UFIC is the open physical-digital identity standard of the SINOSHOP marine-habitat platform. It assigns one globally unique structured identifier to every physical component: pipes, valves, sensors, generators, bolts and third-party supplied equipment.

Core principle: **one object, one code; the code carries functions, stores evidence and drives interconnection.**

An identifier never reveals internal confidential design. Class A/B technology remains protected; only public-facing capability, interface definitions and verification records are bound to the code.

## 2. Code syntax

```
[System-Code]-[Component-Class]-[Functional-Tier]-[Physical-Size]-[Serial-No]-[Check-Digit]
```

| Field | Meaning | Example value |
|---|---|---|
| System code | Owning system abbreviation | `SinoSFT`, `SinoPB`, `SinoHP` |
| Component class | Uppercase English category | `ST`, `VALVE`, `SENSOR`, `GEN`, `BOLT` |
| Functional tier | Functional classification | `ST`, `SAFETY`, `POWER`, `COMMS`, `DAMPING` |
| Physical size | Nominal designation; no bare dimensional statement | `DN300`, `M64`, `SPAN-1000` |
| Serial number | Five-digit global sequence | `00001` ... `99999` |
| Check digit | One uppercase letter from a deterministic check | `A` ... `Z` |

Example: `SinoSFT-ST-VALVE-DN300-00001-A` (illustrative form)

> Check digit is generated, not chosen. The deterministic algorithm is `chr('A' + sum(ord(c) for alnum chars in the first five fields) mod 26)`. For the prefix `SinoSFT-ST-VALVE-DN300-00001` the validator computes `N`; the `A` in the illustrative example is a placeholder only. Always use the value returned by `verify_submission.py`.

Constraints:

- Uppercase letters, digits and hyphens only; no spaces or special characters.
- Globally unique and lifetime-bound. A retired component's code is marked retired and never reused.

## 3. Bound archive (function-hash binding)

Each UFIC is bound to an immutable archive set in the ledger:

1. `metadata.yaml` — functional properties, performance boundaries, public interface definitions.
2. Verification hashes — SHA-256 of test reports, simulation outputs and third-party documents, plus the result records of `verify_submission.py` and `_audit_core_secrets.py`.
3. Lifecycle record — manufacturing, assembly, maintenance, fault events and retirement mark.

Any reader scanning the code can answer: what it does, which standard it conforms to, whether it was verified, and where the evidence is.

## 4. Interconnection mechanism

### 4.1 Internal assembly
When two modules are physically mated, both UFICs are read. Their interface metadata is compared. A match creates a logical-link attestation record in the digital-twin ledger; a mismatch returns `FAIL` and blocks the logical link.

### 4.2 Third-party onboarding
An external device must carry a compliant UFIC and submit complete metadata plus evidence. `verify_submission.py` performs format, field-length, character-set and check-digit validation. Only `PASS` grants an interconnection-permission attestation. `FAIL` is rejected with explicit reasons. `SKIP` is restricted to platform-internal controlled cases and is never available to third-party hardware.

> Hardcoded `PASS` that bypasses UFIC validation is not permitted.

## 5. Relationship to the six standard families

| Family | UFIC role |
|---|---|
| Digital identity | Core implementation |
| Physical interface | Metadata references interface definitions |
| Material & tolerance | Performance boundaries written into bound metadata |
| Assembly & disassembly | Assembly events update lifecycle records |
| Third-party onboarding | Mandatory precondition |
| Data schema | Primary key for logs and simulation data |

## 6. Roadmap

P1: code format, ledger schema and validation logic.
P2: QR-code / chip carrier schemes for hardware-level read-write.

---

All technical statements in this document are limited to public-facing identity, interface and evidence conventions. Confidential engineering parameters are out of scope.
