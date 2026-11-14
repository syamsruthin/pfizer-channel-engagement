# Detailed pilot and code review

> **Fictional-case disclaimer.** The reviewed code is a case-study pilot, not a production system for Pfizer Limited.

## Review method and boundary

All pilot source files, tests, checks, configuration, frontend, and cleaned data were read. All 25 Python source files were syntax-compiled successfully with Python 3.9.6. The target is Python 3.12, but dependencies were absent; no runtime, pytest, API, LLM, or deployment test was executed in this review. Line references below are archive source line numbers.

## Architecture verdict

**[INDEPENDENT REVIEW]** The design is unusually good for a small demo: deterministic code owns policy checks, joins, routing, and recommendations; the LLM is limited to reading a messy email into a schema and explaining already-determined results. Evidence is returned alongside decisions. This is exactly the right bias for a high-consequence case.

The gaps are mostly the predictable transition from demonstration to controlled product: secrets, runtime proof, policy completeness in the scheme view, persistent audit/approval, auth, input/resource limits, and broader test coverage.

## File/function review

| File / reference | What it does | Review finding |
|---|---|---|
| `pilot/config.py:1-41` | Central policy constants and clauses | Good single source for most hard thresholds. Verify every reference against the source policy. Some analytics dates/bands remain in `views.py`; document these as analytical choices rather than policy. |
| `pilot/scripts/prepare_data.py:22-133` | Normalize/parse/dedupe raw data and preserve `src_row` | Good reproducibility intent. It removes exact duplicates and copies raw untrusted email intact. Add a machine-readable cleaning report/hash and test every data quality rule. |
| `pilot/agent/data.py:17-84` | Cached CSV lookup and evidence helper | Good path-safe load and evidence shape. `ev()` caps displayed rows at 12; retain full IDs in persistent audit output, not just UI. |
| `pilot/agent/rules.py:25-192` | Deterministic claims checks | Strong core implementation: invoice normalisation, stockist/batch/window/quantity/repeat/invoice/value checks, and conservative `NEEDS A PERSON` routing. Add assertions for policy status/date/claim-type variations and explicit approval prerequisites. |
| `pilot/agent/graph.py:41-252` | LangGraph routing, form verification, aggregation, guarded explanation | Strong code/model separation and fallback. Form verification is not sufficient evidence for every field-to-line mapping; improve per-line anchoring and structured provenance. |
| `pilot/agent/llm.py:18-57` | Typed LLM schema/provider calls | Typed output/temperature zero are appropriate. Provider key and external model make this nondeterministic; add model/version capture, response schema validation, retries/circuit breaker, and offline fixtures. |
| `pilot/agent/prompts.py:3-28` | Extract/explain prompts | Clear, compact prompts; direct data instructions are good. The model maps product text to SKU from a provided list, which needs a stronger code-side match/evidence model. |
| `pilot/agent/views.py:22-157` | Scheme outlook and stock-risk logic | Useful business demo but important policy/assumption gaps are discussed below. It is analytical decision support, not a complete scheme/compliance engine. |
| `pilot/app.py:19-61` | HTTP API and static frontend | Appropriate thin layer. No request validation constraints, auth, rate limits, correlation IDs, or safe operational error mapping. |
| `pilot/public/*` | Plain three-view UI | Clear decision/evidence-first layout and escaped dynamic text. Add accessibility testing, data timestamp/version, owner-override capture, and explicit “recommendation only” warning on every result. |
| `pilot/checks/*` | 20-record check set and full-mailbox runner | Good idea and domain-relevant examples. Stored output is not an independently reproducible test result; score/mismatch handling and deterministic fixtures are missing. |
| `pilot/tests/test_rules.py`, `test_graph.py` | 29 unit/graph/API tests | Valuable foundation; insufficient for all policies/views and no evidence of a clean run in this review. |

## Strong implementation choices

1. **Deterministic recommendation precedence.** `rules.decide()` (`rules.py:146-153`) chooses `REJECT` over `NEEDS A PERSON` over `APPROVE`; it does not let a model decide money movement.
2. **Email-as-untrusted-data guard.** `graph.verify_form()` (`graph.py:57-80`) drops model-extracted batch/invoice/quantity/claim values not found in email text, and `check_lines()` flags AI-directed text (`graph.py:125-131`).
3. **Fail safely on model failure.** `read_email_safe()` / `reader_failed()` (`graph.py:219-232`) route unreadable mail to a person; explanation failure uses a deterministic template (`graph.py:200-216`).
4. **Source-row evidence.** Cleaning inserts raw `src_row` (`prepare_data.py:22-25`) and results expose file/rows/value evidence (`data.py:27-30`).
5. **Appropriate small stack.** FastAPI + LangGraph + pandas + plain static frontend is better suited to this case than unnecessary microservices, RAG, or a vector store.

## Issues and required corrections

### P0 - revoke exposed secret and eliminate secret-bearing artifacts

**Evidence [SOURCE FACT]:** `pilot/.env` is present in the ZIP with a populated `OPENROUTER_API_KEY`, despite `.gitignore` listing `.env`.

**Risk:** credential compromise, unexpected provider cost, and failure of private-repo hygiene.

**Required fix:** revoke/rotate immediately; remove the file and all secret-bearing generated artifacts from the shareable package/repo; use secret scanning in CI; retain only `.env.example`. Do not merely add another ignore rule because the value has already been packaged.

### P1 - a claim “APPROVE” lacks an explicit final-control state

**Evidence:** `rules.check_claim_line()` can return `APPROVE` (`rules.py:156-181`); policy also requires physical verification and, for certain cases, ledger/AM evidence.

**Risk:** a user may interpret the UI as authority to issue a CN.

**Required fix:** rename to `POLICY ELIGIBLE - PENDING VERIFICATION` or add a state machine: `intake -> evidence pending -> policy eligible -> reviewer approved -> CN raised`. Record the named reviewer, timestamp, reason, and all attachments.

### P1 - scheme view is not a complete policy/commercial approval engine

**Evidence:** `views.scheme_outlook()` (`views.py:49-105`) leaves out pairs mainly for no stock or first-batch RSL under 60%, calculates historic expected return, and reports portfolio FOC. It does not calculate/verify the SKU×stockist 1.5x MOQ or 2.5-month SSS norm, a prospective FOC-cap scenario, circular terms, approval/override, or CDC supply.

**Risk:** `CAN RUN` could be understood as compliant/commercially approved when it is only a limited risk signal.

**Required fix:** change labels to `NO STOCK - EXCLUDE`, `RSL RISK - REVIEW`, `DATA INSUFFICIENT`, and `CANDIDATE FOR COMMERCIAL REVIEW`. Keep a separate decision record for cap, MOQ, available SSS, and NSM/CFO approval.

### P1 - policy coverage and traceability need an explicit matrix

**Evidence:** source notes already identify missing tests for transit timing, PTS valuation, and most `views.py` thresholds. `config.py:5` says no policy number appears elsewhere, but analytical/static thresholds such as `MATURED` and bands live in `views.py:12-14`.

**Required fix:** build a policy-to-code-to-test table. Classify every number as policy, data-window, analytical assumption, or display setting. Any new value requires business owner approval plus a test.

### P1 - no persistent audit, override, or benefits record

**Evidence:** the app returns JSON and frontend renders it; no database/log sink/state workflow exists. `checks/last_run_emails.json` is a generated result, not an authoritative audit trail.

**Required fix:** for a production path, persist immutable decision events with input hash, data version/hash, code/rule version, model/provider/version, extracted form, evidence IDs, human outcome, override reason, and later benefit realization. Do not use an LLM explanation as the official record.

### P2 - LLM extraction can misassociate valid text values

**Evidence:** quantity verification (`graph.py:66-67`) checks that a number appears somewhere in the email, not that it belongs to that exact product/batch line. SKU validation (`graph.py:68-69`) checks only whether the LLM-selected SKU exists in the master.

**Risk:** a valid number/product elsewhere in a multi-line email could be matched to the wrong line. Current downstream batch mismatch rules are conservative, but this is not a proof of correct extraction.

**Required fix:** retain character spans/quoted evidence for each extracted field; enforce per-line matching; use rule-based regex candidates as a second reader; route disagreement or multi-line ambiguity to a person.

### P2 - API controls are demo-only

**Evidence:** `app.py:38-50` takes arbitrary pasted email dictionaries and returns exception type/detail. No auth/RBAC/rate limit/request size/structured security log appears.

**Required fix:** validate with bounded Pydantic types, cap body length, authenticate/authorize roles, remove internal exception details from user responses, add request IDs, rate limiting, and encrypted audit logging.

### P2 - source/package hygiene and reproducibility are incomplete

**Evidence:** README refers to an absent `starter/`; CLAUDE refers to absent `.claude/agents/`; archive includes cache/bytecode/macOS artifacts; source notes state pilot is not under Git and not deployed.

**Required fix:** publish a clean reproducible repository: lockfile or pinned environment verified on Python 3.12, CI, deployment config, provenance manifest, clean archive, private history, and a release tag containing test/check results.

## Policy-to-function map for the coding agent

| Policy area | Current function(s) | Required test additions |
|---|---|---|
| Identity / billed party | `check_stockist`, `_resolve_stockist` | duplicate names, missing/mismatched CFA, pasted email with no trusted mailbox ID. |
| Batch/SKU/expiry | `check_batch` | case/format variants, archived batch, wrong product, claimed date formats. |
| NE/expired window | `check_window` | every boundary, leap/month-end, policy-version applicability. |
| Transit/short supply | `check_transit` | day 7/day 8, missing invoice, invoice from incorrect party/batch. |
| Quantity | `check_quantity`, `_earlier` | split invoices, FOC, rejected prior claim, concurrent duplicate claim. |
| Duplicate | `check_repeat`, graph intra-email check | resubmission with partial quantity, same request in two channels, ordering/equal dates. |
| Invoice/ledger | `check_invoice` | pre/post 1 Apr 2025, written approval/ledger attachment state, normalized formats. |
| Value | `value_at_pts` | price/version basis, missing SKU, rounding. |
| Scheme | `scheme_outlook`, `return_rates` | RSL/no stock, zero historical cohort, cap simulation, all missing data cases. |
| Stock | `stock_risk` | multi-row lot aggregation, different snapshot cadence, donor selection, lead-time/block-date boundaries. |

## Definition of done for the next code release

- P0 secret rotation/removal verified by repository and archive scan.
- Clean Python 3.12 environment installs exact dependencies and runs `pytest -q` successfully.
- 20-record check set is run against a pinned/fake deterministic reader and actual result is recorded; any live-LLM evaluation reports model/version/prompt and is supplementary.
- Every displayed decision says it is a recommendation and identifies required human actions.
- Scheme labels no longer imply complete policy approval.
- New test matrix covers every rule/threshold and key negative/failure path.
- Release manifest contains source-data hashes, code version, dependency lock, run timestamp, and known limitations.

