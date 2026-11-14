# Testing and evaluation assessment

> **Fictional-case disclaimer.** This concerns testing of the fictional case pilot only.

## What is proven in this review

| Check | Result | Meaning |
|---|---|---|
| Archive integrity | Passed | ZIP compressed data is readable; not a functional endorsement. |
| Python syntax | 25 source files compiled with Python 3.9.6 | No syntax errors under that interpreter. Target runtime is Python 3.12. |
| Test source inventory | 29 test functions: 17 rule tests, 12 graph/API tests | Tests exist and cover meaningful cases. |
| Check-set inventory | 20 manually labelled records: 18 emails, 2 register claims | Appropriate evaluation artefact, but answers not independently re-agreed here. |
| Stored full-mailbox output | 30 records: 10 needs-person, 9 reject, 7 approve, 3 not-a-claim, 1 not-found | Historical generated artifact only; not rerun/verified. It records 63,520 tokens and 117.85 seconds total. |

## What is not proven in this review

- `pytest -q` was not run: FastAPI, LangGraph, LangChain, pandas, pytest, dotenv, and related dependencies were unavailable.
- The full check set was not run; no honest pass/fail score can be asserted.
- No live provider/model call, API request, frontend browser test, performance test, security test, deployment, or Vercel health check was run.
- Audio transcripts were not independently validated against recordings.
- Discovery scripts and pickle outputs were not executed/deserialised.

## Current coverage assessment

| Area | Existing evidence | Gap | Required evaluation |
|---|---|---|---|
| Claim windows | Boundary tests exist | transit 7-day rule lacks dedicated boundaries | dates at 6/7/8 days; missing/mismatched invoice. |
| Batch/identity/invoice | Good negative examples | multilingual/name/line-association coverage weak | fixture set with repeated names, wrong CFA, typo, tables. |
| Quantity/repeats | Core tests exist | concurrency, split rows, resubmissions vary | property/data-driven tests against raw row cohorts. |
| Model resilience | Fake model failure/invented number tested | real extraction precision not measured | blind hand-labelled holdout, by language/format/outcome. |
| Scheme view | One broad test | policy completeness, empty cohort/cap scenario | deterministic goldens and analytical-assumption tests. |
| Stock view | Frozen lots/zero stock tested | multi-location aggregation, snapshot cadence, transfer assumptions | snapshot-level goldens and integration tests. |
| Data pipeline | Cleaning code exists | no tested data contract/report | malformed date/code/number, duplicate, missing master, reconciliation tests. |
| API/UI | basic route test | auth/input limits/a11y/mobile/error behavior | contract, security, accessibility, browser tests. |

## Evaluation protocol

### 1. Establish the controlled environment

- Use a clean Python 3.12 virtual environment and pinned/locked dependencies.
- Confirm no `.env` from source is used; provision a rotated key only if a live model evaluation is approved.
- Record git commit, dependency hashes, raw/clean data hashes, platform, date/time, and evaluator.

### 2. Deterministic regression suite

Run unit/graph/API tests with fake reader/explainer. Gate release on 100% pass. Add coverage report and retain JUnit/JSON output. The test result must name the exact tests and versions, not say merely “29 passed.”

### 3. Independently re-agree the check set

For all 20 records, an independent Finance/operations reviewer should label:

`expected outcome, policy clause, evidence required, uncertainty, why a human is/is not needed`.

Freeze the set before running. Report a confusion matrix, not just accuracy. For this case, a false `APPROVE` is worse than a conservative `NEEDS A PERSON`; show both rates.

### 4. Model extraction evaluation

Create a separate labelled set containing English, Hindi, Punjabi, Telugu, typo, table, multi-line, no-invoice, prompt-injection, ambiguous-stockist, and outer-unit examples. Measure:

- document kind accuracy;
- exact field precision/recall by batch, invoice, quantity, product, expiry, claim number;
- line association accuracy;
- safe-fallback rate;
- prompt-injection robustness;
- latency/token/cost distribution.

Never tune against the final locked check set alone.

### 5. Business logic and data evaluation

- Reconcile all headline measures to QBR across reported quarters.
- Independently sample at least 10 source rows behind each displayed monetary figure.
- Test analytical views on fixed snapshot/circular dates with golden outputs.
- Run sensitivity analyses for scheme-return rate, re-order probability, and frozen-stock sell-through before making economic claims.

### 6. Controlled user acceptance

Role-play Controller, NSM, Head SC, RDM, and analyst journeys. Verify that each user can understand the recommendation, evidence, uncertainty, owner, required approval, and escalation. Capture override reasons and task completion time.

## Release gates

| Gate | Exit criterion |
|---|---|
| G0 - secret/package hygiene | Secret rotated; repository/archive scan clean; no generated cache/credentials shipped. |
| G1 - reproducible build | Clean Python 3.12 install and full deterministic suite pass. |
| G2 - logic acceptance | Independent 20-record check set results approved; no unacceptable false approve. |
| G3 - model safety | Extraction/adversarial suite passes stated safe-fallback thresholds. |
| G4 - financial traceability | Every demo number has source/calculation reference and finance review. |
| G5 - usability/ops | Human owner can complete decision and audit/override capture; failure modes tested. |
| G6 - controlled deployment | Private deployment health/UI/security/runbook checks passed. |

## Suggested acceptance thresholds for the case demo

- 100% deterministic tests pass.
- 100% check-set records produce either the independently agreed outcome or a safer `NEEDS A PERSON`; zero false `APPROVE` on records labelled reject/person.
- 100% monetary/dated/batch facts on the demo screen show an evidence reference.
- 100% model/provider failure fixtures produce no automatic approval and a comprehensible fallback.
- Recorded p95 elapsed time, token use, and model cost, with no claim that results are production SLAs.

