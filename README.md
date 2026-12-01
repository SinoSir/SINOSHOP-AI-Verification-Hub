# 副参谋长【豆豆】收到，三件作战文件一次性交付，全部对齐现有整套体系、A/B/C分级、沙盒SV-001、海工悬浮隧道SinoSFT/SinoPORT定位，面向国际海工开源评审、开发者、赛事评委。
> 目录总览
> 1. README.md（英文版，主首页）
> 2. README_CN.md（中文版）
> 3. .github/RELEASE_TEMPLATE.md（Release发布模板）
> 4. docs/QuickStart.md（开发者快速上手文档）

---

## 1. README.md（英文｜仓库主首页）
```markdown
[![GitHub Workflow Status](https://img.shields.io/github/actions/workflow/status/REPLACE_OWNER/REPLACE_REPO/verify.yml?branch=main&label=CI-Verify)]





# SINOSHOP AI Verification Hub
Offshore Full-Element Calibration & Hash Attestation Sandbox
> Focus on SinoSFT Submerged Floating Tunnel & SinoPORT Floating Harbour Engineering

## Overview
SINOSHOP is an open-source verification sandbox for extreme marine floating infrastructure.
We provide a standardized, auditable framework for offshore simulation datasets, assertion scripts, working-condition validation and SHA‑256 hash attestation.

The core innovation is **A/B/C tiered asset management**:
- Tier A: Confidential core data. No plaintext upload. Only SHA256 blind attestation.
- Tier B: Restricted reproducible assets. Allowed for sandbox internal validation; commercial redistribution prohibited.
- Tier C: Fully open assets under Apache-2.0, including assertion scripts, test cases, templates and workflow.

This project supports research, competition demonstration and collaborative verification of submerged floating tunnel, floating breakwater, wave energy and offshore green energy infrastructure.

## Core Components
- `verify_submission.py`: Entry validator for metadata, file hash and tier rule enforcement
- `metadata.yaml`: Standard metadata template for every asset package
- CI Workflow: Auto-run validation on every push / pull request
- Docs: Contribution guide, security policy, quick start, code of conduct
- Issue templates: Bug report / feature request / security report

## Sandbox Version
Current supported sandbox: **SV-001**

## Links
- 📖 Quick Start: [docs/QuickStart.md](docs/QuickStart.md)
- 📝 Contribution Guide: [CONTRIBUTING.md](CONTRIBUTING.md)
- 🛡️ Security Policy: [SECURITY.md](SECURITY.md)
- 🤝 Code of Conduct: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
- 📜 License Notes: [LICENSE_NOTES.md](LICENSE_NOTES.md)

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
```

---

