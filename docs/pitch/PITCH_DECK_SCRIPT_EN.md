# 备选：整套Pitch Deck英文讲解脚本（适配国际海工赛事，标准8分钟路演，9页PPT版本，和你之前敲定的精简9页框架匹配）
> 每页标注预估时长，总时长控制7分40秒左右，预留答辩缓冲
Slide1｜封面（0:00–0:35）
Title: SINOSHOP Verification Hub — For SinoSFT & SinoPORT Offshore Floating Infrastructure
Script:
Good morning, respected judges.
We are the SinoSFT team. Today we present SINOSHOP, an open, auditable sandbox for offshore composite pontoon / zero-pile suspended structure simulation and verification.
Our core innovation is the A/B/C tiered asset management system with SHA‑256 hash attestation.

Slide2｜Project Background & Pain Points（0:35–1:20）
Script:
Submerged floating tunnel and floating harbour face strict challenges: VIV, wave instability, and low reproducibility of simulation data.
Many offshore datasets lack clear boundaries, hard for cross‑team validation.
Our sandbox solves this by standard metadata, automatic CI check and tiered data control.

Slide3｜Core Technical Framework（1:20–2:10）
Script:
The whole system has four layers: community layer, core sandbox engine, asset storage layer and CI pipeline.
The validator reads metadata.yaml, checks asset level, computes SHA256 hash and blocks invalid uploads.
Tier A confidential data only keeps hash; Tier B restricted for sandbox use; Tier C fully open under Apache‑2.0.

Slide4｜VIV & Floating Stability Verification（2:10–3:10）
Script:
For vortex-induced vibration, we follow ASME specification. Our demo cases cover Re 1e4 to 1e5.
We use active load offset to stabilize floating modules under wave and typhoon loads.
All motion limits of heave, pitch and roll are written as assertion rules.

Slide5｜Simulation Boundary & Uncertainty（3:10–4:00）
Script:
Clear boundary conditions are mandatory for every asset.
We mark valid sea state range and warn users not to extrapolate the model out of range.
Sources of uncertainty include mesh discretization and turbulence selection. All curves need error bars.
Simulation outputs are for research only, not engineering approval.

Slide6｜Open Source & Compliance Design（4:00–4:50）
Script:
A/B/C tiering is our key compliance design.
C scripts and test cases are fully open. B datasets are de‑identified, no commercial redistribution.
A raw confidential data will never be uploaded, only hash for traceability.
All contribution follows Conventional Commits and our Code of Conduct.

Slide7｜CI Workflow & Reproducibility（4:50–5:40）
Script:
Once contributors submit assets with metadata, GitHub Actions automatically run verify_submission.py.
The same check runs for every PR and push.
Anyone can repeat our validation, which meets the standard of offshore engineering open research.

Slide8｜Demo Case & Roadmap（5:40–6:30）
Script:
This is our Tier C VIV demo case, ready for public review.
In future, we will add assertion modules for wave energy, zero-pile suspended breakwater module and structural stress.
Core verification logic will stay open continuously.

Slide9｜Conclusion & Q&A（6:30–7:30）
Script:
To sum up, SINOSHOP provides a trusted, reproducible sandbox for extreme marine floating infrastructure.
We balance open sharing and intellectual property protection with tiered attestation.
Thank you for your time. We are ready for your questions.

---

本文件中所有技术表述与边界条件，均以 SINOSHOP 官方核验沙盒（SV-001）及本地底层工程内核输出为唯一事实基准。
