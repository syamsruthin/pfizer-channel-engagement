# Prioritized remediation backlog

> **Fictional-case disclaimer.** This backlog is for advancing a fictional teaching-case pilot safely. It authorizes no real-world system or financial action.

## How to use this backlog

Each item has one accountable role and an objective acceptance criterion. Do not start lower-priority delivery while P0/P1 gates are open. “Analysis” work is evidence/decision work; “Coding” work changes implementation; “Joint” needs both.

| ID | Priority | Type | Owner | Backlog item | Acceptance criteria |
|---|---|---|---|---|---|
| SEC-01 | P0 | Joint | Delivery owner + security | Revoke the exposed provider key and purge secret-bearing artifacts. | Provider confirms old key inactive; `.env` absent from repository/release ZIP; secret scan clean; only `.env.example` remains. |
| REL-01 | P0 | Coding | Coding agent | Build/run in clean Python 3.12 with exact dependencies. | Fresh environment installs; `pytest -q` output retained; no local cached packages/data assumed. |
| REL-02 | P0 | Joint | QA/reviewer | Re-run and independently approve the 20-record check set. | Frozen expected labels/evidence; confusion matrix; zero false approve; result/version/date recorded. |
| DAT-01 | P1 | Analysis | Data analyst | Create raw-to-clean data manifest and reconciliation notebook. | Input SHA-256s, row deltas, parse/normalization rules, control-total reconciliation, and exception list checked in. |
| FIN-01 | P1 | Analysis | Finance analyst | Create no-double-count benefits ledger and validate headline economic claims. | Every benefit has event key/category/assumption; direct leakage, revenue, inventory, and FOC separated; Finance signs off on wording. |
| GOV-01 | P1 | Joint | Product owner/Controller | Add explicit human decision workflow wording/state. | UI/API say “recommendation”; policy eligible requires verifier/approver state; override/reason/evidence schema documented. |
| COD-01 | P1 | Coding | Coding agent | Re-label scheme results to prevent false compliance/approval implication. | No `CAN RUN`/equivalent approval claim without explicit commercial review; missing SSS/MOQ/cap evidence causes data-insufficient/review state. |
| TST-01 | P1 | Coding | Coding agent | Implement policy-to-code-to-test matrix. | Every policy/analytical threshold maps to config/owner/test; transit, value, scheme, and stock gaps covered. |
| LLM-01 | P1 | Joint | ML/QA agent | Build field-level extraction and prompt-injection evaluation suite. | Multilingual/table/typo/ambiguous fixtures; per-field results, safe fallback, model/prompt/version captured. |
| DAT-02 | P1 | Analysis | Business analyst | Obtain and assess allocation/CDC/credit-block data. | Source owners respond; data gap registered; service claims revised to distinguish stock vs credit block/reorder. |
| OPS-01 | P1 | Analysis | Head SC delegate | Validate Kolkata FEFO exception with WMS/physical evidence. | WMS pick/override samples, change-control documents, physical count, and closure owner/date; no liability claim without evidence. |
| CLA-01 | P1 | Analysis | Controller delegate | Validate claims workflow and historic recovery route. | Ledger/AM approval sample, verification records, duplicate/recovery process, and benefit classification completed. |
| AUD-01 | P2 | Coding | Platform agent | Design immutable decision/audit-event store. | Event schema has input/data/rules/model versions, evidence, reviewer/override and retention; threat model reviewed. |
| API-01 | P2 | Coding | Platform agent | Add secure API contracts. | Auth/RBAC design, bounded inputs, safe errors, request IDs, logs, rate limits, and tests. |
| UX-01 | P2 | Joint | Product/UX | Conduct five role-based usability sessions. | Findings/recordings; each role identifies recommendation, evidence, limitation, owner, and next action without coaching. |
| DEP-01 | P2 | Coding | Deploy owner | Private controlled deployment with runbook. | Health check/UI smoke, environment vars, data manifest, owner-only deployment, rollback and incident steps verified. |
| BEN-01 | P2 | Finance | Finance owner | Run prospective intervention measurement. | Baseline/cohort, approved control/override log, realized impact and no-double-count reconciliation. |

## Agent-ready task cards

### SEC-01 / REL-01 - package and runtime gate

**Definition of done:** no secret in the project/release archive; dependencies install under Python 3.12; deterministic suite runs.  
**Do not:** use the old key, publish the repository, or “fix” by hiding the existing key value.  
**Evidence:** secret scanner output, dependency lock/hash, exact test command/output, git commit.

### COD-01 / GOV-01 - decision semantics

**Definition of done:** an on-screen “eligible” claim and a `CAN RUN` scheme result cannot be mistaken for an automatic transaction/approval; system captures required human evidence.  
**Tests:** UI/API snapshot for every final state; no final automatic `APPROVE` without verification-state fields.

### TST-01 / LLM-01 - accuracy gate

**Definition of done:** policy matrix reviewed by Controller/Head SC/NSM; deterministic and LLM-specific test suites separate; holdout labels independently agreed.  
**Tests:** boundary/property cases, adversarial fixtures, field-level scoring, provider outage/malformed schema fallback.

### DAT-02 / OPS-01 / CLA-01 - evidence closure

**Definition of done:** the top financial/operational claims either obtain required source evidence or are permanently labelled “unvalidated hypothesis.”  
**Do not:** replace unavailable records with model inference or source-note repetition.

## Sequencing rule

`SEC-01 -> REL-01 -> REL-02 -> DAT-01/FIN-01 -> GOV-01/COD-01/TST-01 -> LLM-01 -> DAT-02/OPS-01/CLA-01 -> deployment/benefits work`

## Backlog completion dashboard

| Exit condition | Required completed IDs |
|---|---|
| Safe case demo | SEC-01, REL-01, REL-02, GOV-01, COD-01, TST-01 |
| Evidence-based steering ask | DAT-01, FIN-01, DAT-02, OPS-01, CLA-01 plus safe demo gates |
| Controlled pilot deployment | All P0/P1 plus AUD-01, API-01, UX-01, DEP-01 |
| Benefits claim | BEN-01 plus Finance approval |

