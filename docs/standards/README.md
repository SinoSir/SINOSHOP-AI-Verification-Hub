# Standards Library — 标准库总览

Seven open standards of the SINOSHOP marine-habitat platform. The library is public; confidential implementation details stay inside each contributor's controlled layer.

| # | Standard | Path | Status |
|---|---|---|---|
| 1 | Digital Identity | [UFIC_Spec.md](./UFIC_Spec.md) | P1 draft, v1.0 |
| 2 | Physical Interface | _to be published_ | planned |
| 3 | Material & Tolerance | _to be published_ | planned |
| 4 | Assembly & Disassembly | _to be published_ | planned |
| 5 | Third-party Onboarding | _to be published_ | planned |
| 6 | Data Schema | _to be published_ | planned |
| 7 | Interoperability Manifesto | [Interoperability_Manifesto.md](./Interoperability_Manifesto.md) | published |

## 🆔 UFIC 万物功能唯一码 / Universal Functional Identity Code

> **核心理念：一物一码，码载功能，码存证据，码驱互联**
> One physical object, one unique code. Code carries functions, stores evidence, drives interconnection.

UFIC is an open physical-digital identity standard assigning a globally unique structured identifier to every physical component — pipes, valves, sensors, generators and third-party hardware.

Format: `[System-Code]-[Component-Class]-[Functional-Tier]-[Physical-Size]-[Serial-No]-[Check-Digit]`

Example: `SinoSFT-ST-VALVE-DN300-00001-A` (illustrative; the validator computes the real check digit — `N` for this prefix — via `verify_submission.py`)

Each code binds functional metadata, performance boundaries, SHA-256 evidence hashes and lifecycle records. Contributors may keep proprietary technology confidential; only public functions, interfaces and verification evidence are exposed.

Third-party hardware must present a compliant UFIC and pass `verify_submission.py`. Only `PASS` grants interconnection attestation.

📎 Full specification: [UFIC_Spec.md](./UFIC_Spec.md)
📎 Vendor summary: [UFIC_SUMMARY.md](./UFIC_SUMMARY.md)
📎 Manifesto: [Interoperability_Manifesto.md](./Interoperability_Manifesto.md)
