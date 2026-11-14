# Project Sankalp / Pfizer Channel Engagement - independent review pack

> **Fictional-case disclaimer.** This pack analyses a fictional FDE Academy teaching case that uses Pfizer branding. Pfizer Limited is not involved, did not provide, review, or endorse this material, and none of the findings describe Pfizer's real operations.

## What this pack is

This is an actionable review of the supplied `pfizer-fde-use-case.zip`, created after reopening, integrity-testing, extracting, and reviewing the archive rather than relying on the earlier conversation. It is for the case owner plus analysis and coding agents.

The review separates three kinds of statements:

| Label | Meaning |
|---|---|
| **[SOURCE FACT]** | Directly stated in the supplied archive or directly calculated from its supplied extracts. |
| **[PRIOR ANALYSIS]** | A claim in the project’s own notes or discovery scripts; useful but not automatically independently validated. |
| **[INDEPENDENT REVIEW]** | This review’s calculation, inference, critique, or recommendation. |

Do not promote a recommendation or a prior-analysis estimate to a case fact. In particular, figures labelled “recoverable,” “lost sales,” or “scheme-attributable” are hypotheses with assumptions, not booked savings.

## Read in this order

1. [Executive assessment](01_executive_assessment.md) - decision-ready verdict and immediate asks.
2. [Evidence traceability](02_source_inventory_and_traceability.md) - review boundary, manifest, and limitations.
3. [Discovery and stakeholders](03_business_discovery_and_stakeholders.md) and [financial validation](04_financial_hypothesis_validation.md) - why the work should not become a generic forecasting project.
4. [Pilot code review](05_pilot_code_review.md), [architecture/security/governance](06_architecture_security_and_governance.md), and [testing/evaluation](07_testing_and_evaluation.md) - what is sound, unsafe, incomplete, or unproven.
5. [Remediation backlog](08_prioritized_remediation_backlog.md) and [roadmap](09_phased_roadmap_and_schedule.md) - give these directly to agents.
6. [Steering preparation](10_steering_group_and_interview_preparation.md) and [decision register](11_decision_register_assumptions_and_open_questions.md) - prepare the case defence and unblock decisions.

## Review-at-a-glance

| Area | Assessment | What to do next |
|---|---|---|
| Discovery | Strong direction; good use of contradictory evidence | Reproduce headline figures and close causal/financial caveats. |
| Business thesis | Directionally compelling | Position the work as channel-leakage and allocation decision support, not demand-forecast replacement. |
| Pilot design | Good demonstration architecture | Preserve deterministic rules and named human owners. |
| Pilot readiness | Not production-ready; not independently runtime-tested in this review | Revoke exposed key, run clean tests, prove the check set, then deploy privately. |
| Governance | Material gaps | Add auth, audit retention, approvals, data/version controls, and change governance before any real deployment. |

## Exact archive and review record

- Supplied archive: `pfizer-fde-use-case.zip`
- SHA-256: `7dbcbe81d0a67a67e7fbc5a4c676f3625405952f3c21cb722bcc0bd027cbbc9d`
- Archive integrity: `unzip -t` completed with no compressed-data errors.
- Entries: 251 total; 108 substantive files after excluding macOS resource-fork metadata.
- Archive scope inspected: guides, six client PDFs, source notes, six text transcripts, seven raw CSVs, cleaned pilot CSVs, all Python/HTML/JS/CSS/config/test/check files, generated CSV outputs, generated JSON, three supplied PNGs, and file metadata for audio/pickle/cache artifacts.
- Static validation: all 25 Python source files compiled successfully with Python 3.9.6. This is only a syntax check, **not** a runtime or test-suite result.

## Important limits

- The six original audio recordings were identified by file format and their supplied companion transcripts were read. The audio was **not independently replayed or transcribed** in this review; only the translated spoken text, not the transcripts’ embedded analyst commentary, should be treated as case evidence.
- Eight `discovery/out/*.pkl` files were identified as pandas/Python pickle artifacts but were **not deserialised**, because unpickling an untrusted archive can execute code. Their generating scripts and the two generated CSV outputs were inspected instead.
- Dependencies needed for FastAPI, LangGraph, LangChain, pandas, pytest, and the provider were absent in this review environment. `pytest`, the API, the live graph, `checks/run_checks.py`, and `checks/run_emails.py` were **not rerun**. No network/API key calls were made.
- The archive contains a populated `pilot/.env`. Its value is intentionally not reproduced. Treat it as exposed, revoke/rotate it, and remove it from any distributable artifact.

## Agent hand-off protocol

1. Start every change with a backlog ID from report 08 and a brief definition of done.
2. Analysis agent: add source references, method, assumptions, and an independent recomputation before using a monetary figure.
3. Coding agent: make one vertical change, add or update tests, run the specified checks in a clean Python 3.12 environment, and record the exact results.
4. Reviewer: verify the changed rule against the policy clause and raw rows; do not accept screenshots or cached outputs as evidence.
5. Owner: approve the resulting decision-log entry, especially any threshold, status, or decision owner.

## Package contents

| File | Primary reader | Purpose |
|---|---|---|
| `01_executive_assessment.md` | Sponsor / owner | Decision-grade overview and choices. |
| `02_source_inventory_and_traceability.md` | Analysts / reviewers | File-level manifest and evidence rules. |
| `03_business_discovery_and_stakeholders.md` | Business analysts | Problem framing and stakeholder lenses. |
| `04_financial_hypothesis_validation.md` | CFO / finance analyst | Economic logic, validation, and caveats. |
| `05_pilot_code_review.md` | Coding agents | File/function-level implementation review. |
| `06_architecture_security_and_governance.md` | CTO / risk owner | Target controls and deployment boundaries. |
| `07_testing_and_evaluation.md` | QA / coding agents | What was and was not proven; test gates. |
| `08_prioritized_remediation_backlog.md` | Analysis and coding agents | Ordered, acceptance-criteria-driven work items. |
| `09_phased_roadmap_and_schedule.md` | Delivery owner | Phases, milestones, owners, and exit criteria. |
| `10_steering_group_and_interview_preparation.md` | Presenter | Steering narrative, demo, and challenge questions. |
| `11_decision_register_assumptions_and_open_questions.md` | Owner / analysts | Decisions, assumptions, and client questions. |

