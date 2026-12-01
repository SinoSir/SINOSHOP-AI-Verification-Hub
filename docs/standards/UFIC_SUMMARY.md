# UFIC — Universal Functional Identity Code (Summary)

**UFIC** is the open-source physical-digital identity standard of the SINOSHOP marine-habitat platform. It assigns one globally unique, non-reusable structured identifier to every physical component — pipes, valves, sensors, generators and third-party supplied equipment — for offshore floating infrastructure.

Format:

```
[System-Code]-[Component-Class]-[Functional-Tier]-[Physical-Size]-[Serial-No]-[Check-Digit]
```

Example: `SinoSFT-ST-VALVE-DN300-00001-A` (illustrative form; the validator computes the actual check digit — `N` for this prefix)

Every code is cryptographically bound to component metadata, public performance boundaries, SHA-256 hashes of test reports and a full lifecycle ledger. Vendors keep internal formulas and proprietary algorithms confidential; only standardized interfaces and verifiable functional records are exposed behind each UFIC.

For third-party integration, external hardware must present a compliant UFIC and pass automated validation via `verify_submission.py`. Only a `PASS` result grants interconnection attestation. When modules are mechanically mated, paired identifiers trigger automatic logical-link validation in the digital-twin ledger.

> From the Interoperability Manifesto: *We deliver not static blueprints, but a universal-coding standard for everything. Any bolt or third-party system complying with UFIC can find its logical position and exercise its function within our shared marine habitat.*

UFIC bridges silicon-based digital trust and carbon-built offshore hardware: plug-and-play interoperability across global vendors, with intellectual property protected for every participant.

Full specification: [UFIC_Spec.md](./UFIC_Spec.md)
