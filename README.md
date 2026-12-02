[![GitHub Workflow Status](https://img.shields.io/github/actions/workflow/status/SinoSir/SINOSHOP-AI-Verification-Hub/verify.yml?branch=main&label=CI-Verify)]





> *"SINOSHOP AI Academy is more than an infrastructure. It is an Education Platform, a Capability Verification Sandbox, a Global Showcase Stage, a Hall of Merit, an Immutable Witness, and a Shared Homeland for all marine engineers, AIGC creators and AI agents."*

# SINOSHOP AI Verification Hub
Offshore Full-Element Calibration & Hash Attestation Sandbox
> Focus on SinoSFT Submerged Floating Tunnel & SinoPORT Floating Harbour Engineering

> **UFIC — Universal Functional Identity Code**: One physical object, one unique code. Open physical-digital ID standard for interoperable offshore marine-habitat modules, binding metadata, performance evidence and cryptographic hashes. [Specification](docs/standards/UFIC_Spec.md) · [Summary](docs/standards/UFIC_SUMMARY.md)

## Overview
SINOSHOP is an open-source verification sandbox for extreme marine floating infrastructure.
We provide a standardized, auditable framework for offshore simulation datasets, assertion scripts, working-condition validation and SHA‑256 hash attestation.

The core innovation is **A/B/C tiered asset management**:
- Tier A: Confidential core data. No plaintext upload. Only SHA256 blind attestation.
- Tier B: Restricted reproducible assets. Allowed for sandbox internal validation; commercial redistribution prohibited.
- Tier C: Fully open assets under Apache-2.0, including assertion scripts, test cases, templates and workflow.

This project supports research, competition demonstration and collaborative verification of submerged floating tunnel, zero-pile suspended breakwater module, wave energy and offshore green energy infrastructure.

[ 中文版 / Chinese ](README_CN.md) | [ English ](README.md)


## Core Components
- `verify_submission.py`: Entry validator for metadata, file hash and tier rule enforcement
- `metadata.yaml`: Standard metadata template for every asset package
- CI Workflow: Auto-run validation on every push / pull request
- Docs: Contribution guide, security policy, quick start, code of conduct
- Issue templates: Bug report / feature request / security report

## Sandbox Version
Current supported sandbox: **SV-001**

## Open Lab — free digital twin exercises
- 🧪 [open-lab/README.md](open-lab/README.md) — 32 runnable assertion exercises released now; 512 is the long-term target. Clone, run locally, submit an improvement PR; accepted work may be publicly credited with version, hash and registration time recorded.
- 📣 [open-lab/ANNOUNCEMENT.md](open-lab/ANNOUNCEMENT.md) — "SINOSHOP Open Engineering Simulation Sandbox | First 32 Reproducible Assertions" / 善乐生开放工程仿真验证沙盒｜首批 32 组可复现断言 — bilingual public announcement.
- ▶️ [open-lab/FIRST_LESSON.md](open-lab/FIRST_LESSON.md) — Lesson One: one passing case and one counterexample, with a guide to reading the report.
- 📦 [Download the first 32 assertions](https://github.com/SINOSHOP-OPEN/sinosft/releases/download/open-lab-first-32-v1.0/sinoshop-open-lab-first-32.zip) — archive with 32 assertions, desensitized cases and the lesson. Landing page: `https://ou.sinoshop.org/`
- ⚠️ **Boundary: teaching drills and logic verification only. No engineering warranty. Do not apply results to real-world design.**

## Links
- 🆔 Standards Library: [docs/standards/README.md](docs/standards/README.md) — UFIC / interoperability manifesto
- 📖 Quick Start: [docs/QuickStart.md](docs/QuickStart.md)
- 📝 Contribution Guide: [CONTRIBUTING.md](CONTRIBUTING.md)
- 🛡️ Security Policy: [SECURITY.md](SECURITY.md)
- 🤝 Code of Conduct: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
- 📜 License Notes: [LICENSE_NOTES.md](LICENSE_NOTES.md)
- 📓 Engineer's Note #001 — Why We Choose Failure Over Hardcoded PASS: [manuscripts/001/README.md](manuscripts/001/README.md)

## How to Contribute
1. Fork the repository
2. Prepare your asset package with `metadata.yaml`
3. Run local validation: `python verify_submission.py`
4. Commit following Conventional Commits
5. Open pull request, CI will auto-execute verification

> ⚠️ Important: DO NOT upload Tier A plaintext files. Only fill SHA256 hash for blind attestation.

## Citation & Reference
If you use this sandbox for academic or competition work, please cite:
SINOSHOP AI Verification Hub, SinoSFT Floating Tunnel Engineering Team.

## Disclaimer
Simulation results are for verification and research only. They shall not be directly used as formal engineering design approval.

---

本文件中所有技术表述与边界条件，均以 SINOSHOP 官方核验沙盒（SV-001）及工程师团队实测输出为唯一事实基准。
