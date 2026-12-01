# CONTRIBUTING-en.md (English Version)

SINOSHOP AI Verification Hub

> 
> Matched one-to-one with the Chinese version, for overseas branch repository

## Table of Contents

1. Preface
2. Foundational Ground Rules for All Contributors
3. A/B/C Tiered Asset Open-Source Policy (Core)
4. What You May Submit
5. Prohibited Submissions
6. Issue Guidelines & Template
7. Pull Request (PR) Guidelines
8. Verification Script Development Specification
9. Attestation & Intellectual Property Statement
9.1 Conventional Commits Specification
9.2 Security Reporting Process
10. Code of Conduct
11. Engineer's Note Column · Content Standards and Contribution Covenant

---

## 1. Preface

Welcome to contribute to SINOSHOP AI Verification Hub.
This platform is a sandbox verification and hash attestation infrastructure for full-element offshore engineering, not an engineering certification authority.
All contributions, verification records, simulation datasets and assertion scripts will be logged in a traceable ledger.
**Human contributors may write verification scripts, but manual PASS marking is strictly forbidden. Verification results are determined automatically by script exit codes.**

Our core values: truth-seeking, reproducibility and clear boundaries.

## 2. Foundational Ground Rules for All Contributors

1. Verification status `PASS / FAIL / BLOCKED` is only output by automated script exit codes. No one may manually modify or forge verification markers.
2. Failure records and deviation logs shall be attested together; unfavorable results cannot be selectively deleted or hidden.
3. The platform **does not guarantee physical safety of any engineering design, material, structure or control algorithm**. It only records the execution result under a fixed environment and predefined script.
4. Highly sensitive core assets shall use the blind hash attestation workflow: compute SHA‑256 locally, submit only the hash value plus de-identified metadata, without uploading plaintext files.
5. **Technical Facts & Confidentiality Red Line**: All physical parameters, control laws and specific specifications concerning SINOSHOP, SINOPORT or SINOSFT must be reviewed and cleared by the engineer team. Text-generation models are limited to copywriting, framework drafting and translation; they are strictly forbidden to infer or generate core technical parameters on their own. Any parameter not confirmed by local measurement must be marked `[Pending Verification]`.

## 3. A/B/C Tiered Asset Open-Source Policy (Core)

All assets submitted to the repository or platform for verification must be labeled with a tier in metadata.

| Tier | Definition | Access Policy | Typical Examples |
| --- | --- | --- | --- |
| **Tier A (Core Confidential Assets)** | Critical commercial secrets, key parameters that can fully reproduce engineering schemes, formulas, control law source code, raw confidential prototype test data | Plaintext files are NOT accepted in the repository. Only blind hash attestation is supported. Hash records are publicly traceable; original files remain in the submitter’s custody | New material formulation, closed-loop control law, critical structural parameters, confidential raw sea trial datasets |
| **Tier B (Restricted Reproducible Assets)** | Simulation models, working condition packages, intermediate test results with reproducible value, not suitable for unrestricted public release | Stored after de-identification. Visible inside the repository, permitted only for sandbox reproduction on this platform. Commercial redistribution or direct use for official engineering approval is prohibited | Standardized simulation input packages, calibrated material constitutive models, non-confidential experimental datasets |
| **Tier C (Fully Open Assets)** | Teaching scripts, assertion libraries, test cases, documentation, SV‑001 teaching packages, issue discussions, DevLog contribution records | Fully open-source under Apache 2.0; freely viewable, forked and redeveloped | Sandbox framework, assertion templates, sample working conditions, tutorials, demo simulation cases |

> 
> Labeling requirement: When submitting a dataset or PR, specify `asset_level: A / B / C` in `metadata.yaml`, together with a de-identification statement.
> Tier A plaintext uploads are forbidden; use the blind hash channel only.

## 4. What You May Submit

- Tier C: verification assertion scripts, benchmark test cases, documentation revisions, tutorial improvements, sandbox bug fixes
- Tier B: de-identified simulation packages, material performance datasets, AI Agent test suites (after de-identification review)
- Tier A: blind hash attestation application only, no original file upload
- Issues: reproduction failure reports, assertion logic defects, sandbox environment bugs, documentation errata, new working condition proposals
- DevLog: your engineering iteration records and reproducibility logs (permanently attested as contribution proof)

## 5. Prohibited Submissions

- Unde-identified Tier A confidential drawings, formulas, source code and trade secrets
- Illegal data, private information, third-party datasets without proper authorization
- Scripts that hardcode PASS markers or tamper with exit codes
- Unsubstantiated conclusions without source, documentation or reproducible workflow
- Sea trial data bound by non-disclosure agreements from classification societies or clients

## 6. Issue Guidelines & Template

### Labels to select on creation

`bug`｜`repro-failure`｜`assertion-feature`｜`doc`｜`security`｜`discussion`

### Issue Template (copy-paste)

```
## Title: Brief summary of the issue or request
### Asset Tier: A / B / C
### Related Project: SinoSFT / SinoPORT / Other
### Sandbox Version: SV-001 / Custom
### Environment
- System:
- Script version hash:
- Input package hash (if applicable):

### Description
Describe the observed behavior, expected behavior and actual result clearly.

### Reproduction Steps
1.
2.
3.

### Logs, Screenshots & Deviation Records
Paste script output, error messages and deviation data.

### Additional Notes
Is this an edge case? Does it conflict with existing assertions? What is your proposal?
```

> 
> Priority note: `repro-failure` is our highest-priority issue category. Failure reports flow into the deviation ledger to improve the assertion library.

## 7. Pull Request (PR) Guidelines

1. Open a discussion issue first for major changes (new assertions, sandbox logic changes). Reach consensus before submitting PR.
2. PR title format: `[TYPE] Short description`
Valid types: `[assert]` new assertion, `[doc]` documentation update, `[fix]` bug fix, `[sample]` new test case
3. PR description must include:
   - Asset tier
   - Purpose of change
   - Test results (whether validated in sandbox)
   - Linked issue number (e.g. #12)
4. All Tier C script submissions must include at least one PASS and one FAIL test case to prove assertion validity.
5. Review requirement: approval from at least one maintainer. PRs that bypass automated checks or hardcode PASS will be rejected.

## 8. Verification Script Development Specification

1. Preferred language: Python, with `verify_submission.py` as standard entry point
2. Exit code rule:
   - exit 0 → PASS
   - exit 1 → FAIL
   - exit 2 → BLOCKED (invalid input, malformed package, parameter out of bounds)
3. Script must output structured logs: input file hash, working condition version, assertion checklist and deviation values
4. No hardcoded conclusions or skipped checks; all judgment rules must be explicit assertions
5. New scripts are automatically added to the regression benchmark suite after merge

## 9. Attestation & Intellectual Property Statement

1. Tier C repository code: Apache 2.0 License
2. Tier B assets: submitter retains copyright. A limited license is granted for sandbox reproduction only; unauthorized commercial redistribution by third parties is prohibited.
3. Tier A blind hash: all intellectual property rights remain fully with the submitter. The platform only records timestamped hash and does not access original files.
4. All contribution records, DevLogs, Issues and PRs receive SHA‑256 attestation for contribution traceability. Attestation does **not** constitute engineering quality certification.
5. By submitting content, you confirm you hold legal rights and authorization for the uploaded asset.

## 9.1 Conventional Commits Specification

This repository follows Conventional Commits for git commit messages, enabling automatic DevLog parsing, attestation ledger indexing and clear version traceability.

Format:

```
<type>(<scope>): <short description>

[optional body]

[optional footer: linked Issue #, asset tier, attestation hash]
```

### Available types

- `assert`: Add or modify assertion logic
- `fix`: Bug fixes for sandbox, scripts or CI
- `doc`: Documentation, README and guideline updates
- `sample`: New test cases or simulation working condition packages
- `perf`: Performance optimization for verification workflow
- `refactor`: Code refactoring without behaviour change
- `test`: Add regression test cases
- `chore`: Configuration, pipeline and metadata maintenance
- `security`: Security fixes (**no high-risk vulnerability details in public commits**)

### Scope options for this project

`sandbox` / `assert-lib` / `metadata` / `doc` / `ci` / `blind-attest`

### Example commit message

```
assert(offshore-structure): add vortex-induced vibration assertion
Add VIV amplitude check for submerged floating tunnel.
Relates #47, asset_level: C
```

> 
> Rule: Critical security vulnerabilities must NOT be described in public commit messages. Use the dedicated security reporting workflow below.

## 9.2 Security Reporting Process

For critical risks including sandbox escape, verification bypass, assertion logic flaw, unauthorized disclosure of Tier A confidential assets and other high-impact defects:
**DO NOT disclose full technical details in public Issues, PRs or discussions.**

1. Recipient: Repository maintainers
2. Reporting channel: [Insert your security contact email / confidential form link]
3. Suggested email subject: `[SINOSHOP-SECURITY] Vulnerability Category - Brief Summary`
4. Recommended information to include:
   - Vulnerability category (sandbox bypass / assertion flaw / sensitive data leak / others)
   - Affected sandbox / software version
   - Minimal reproduction steps (de-identified; do NOT attach full confidential datasets)
   - Risk severity (Low / Medium / High / Critical)
   - Reporter contact and attestation hash (if available)
5. Response workflow:
   - Maintainers will acknowledge receipt within 72 hours
   - Internal assessment, patch development and validation
   - After patch release, credit the reporter in security advisory (opt-in)
   - Full technical details may be published after the fix is widely available
6. Prohibited: Publicly share screenshots, exploit details or Tier A confidential assets in vulnerability reports.

## 10. Code of Conduct

- Stay focused on reproducibility, assertion logic, boundary conditions and documentation defects. Avoid unqualified statements such as “this design is absolutely safe”.
- Divergent opinions and failure reports are highly encouraged; reproduction failure reports are among the most valuable contributions.
- No spam, irrelevant advertising or personal attacks.

---

## 11. Engineer's Note Column · Content Standards and Contribution Covenant

> Core creed: **We do not have to share everything, but everything we share is true.**

We do not disclose every engineering detail (protecting Tier-A confidential technical assets), but everything we publish is traceable, verifiable engineering record. Fabricated conditions, forged test results and invented conclusions are strictly prohibited.

We follow the “do no harm” principle: do not harm others, and do not harm ourselves — no disclosure for attention, no unverified conclusion dressed up as fact, and no exposure of core technology to misuse or attack.

### 11.1 Content Red Lines

1. No fabricated experiments, simulation data or engineering conclusions; no exaggerated performance claims.
2. No Tier-A confidential designs, unpublished core parameters or internal confidential discussion records.
3. No internal code names or internal organizational titles. All contributions use “we / the engineer team” as the subject.
4. No presentation that suggests whitewashed or fictional packaging. If inaccurate content is found, we will retract and correct it proactively.

### 11.2 Three-Value Self-Check (mandatory before publication; withhold if unmet)

- ✅ **Cognitive value**: reusable pitfall guides, mechanism breakdowns and boundary notes. Examples: floating-body stability criteria, CI guardrail rules, simulation boundary limits, test error analysis.
- ✅ **Reusable value**: de-identified resources attached — code snippets, metadata templates, log templates, simulation config samples or verification scripts.
- ✅ **Philosophical value**: universal engineering insight beyond a single project, useful to other engineering domains.

### 11.3 Review Mechanism

Every submission passes two gates: the automated context audit script (`_audit_core_secrets.py`) and human review, checking confidential keywords, exaggerated claims and data-provenance markers. Internal-title hits raise an immediate alert and block publication.

### 11.4 Column Entry Points

- Column preface and first note: `manuscripts/001/README.md`
- Reusable code and metadata: `manuscripts/001/assets/`

---

All technical statements and boundary conditions in this document are based on the SINOSHOP official verification sandbox (SV-001) and engineer-team measurements.
