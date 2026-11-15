# 04. Engineering workstreams

> Reference only. These workstreams are for a real production system, which is not being built.
> Use them for the "risks and asks" slide. S-01 does not apply to the submission: the brief
> requires a URL with no log-in. The plan to build from is
> [07_production_simulation_plan.md](07_production_simulation_plan.md).

Six workstreams. Each lists what to build and how to know it is done. IDs are used in the
backlog in file 05. Finding numbers refer to file 01.

## S. Security and privacy

| ID | Work | Done when | Fixes |
|---|---|---|---|
| S-01 | Put the live pilot behind access control now (platform password protection or an identity-aware proxy). | An unauthenticated request to any route gets 401. | S1, S2, S3 |
| S-02 | Rotate the model API key if not already done; set a spend cap at the provider. | Old key rejected; cap visible in the provider console. | S7 |
| S-03 | Single sign-on through OIDC; server-side sessions; no local accounts. | Sign-in works with the client's identity provider in staging. | S1 |
| S-04 | Role-based access on every route and every query; scope by C&F or region. | A test per role per route proves allow and deny. | S1 |
| S-05 | Typed request and response schemas with size limits; reject unknown fields. | Fuzz tests return 422, never 500. | C4, S3 |
| S-06 | Safe errors: a reference ID to the user, detail to the log. | No exception text in any response body. | S4 |
| S-07 | Rate limits per user and a daily model budget with an alert. | Load test shows limits hold; budget breach pages the owner. | S3 |
| S-08 | Security headers and a strict content security policy; framework-escaped rendering. | Header scan passes; no `innerHTML` with data in the codebase. | S6 |
| S-09 | Model provider under contract: region, no training on inputs, retention stated. Record a data-flow diagram. | Signed terms on file; diagram reviewed by the client's security team. | S5 |
| S-10 | Privacy review under the Digital Personal Data Protection Act: what personal data the emails hold, lawful basis, retention, deletion. | Review signed off; retention job implemented. | S5 |
| S-11 | Prompt-injection test suite: emails that instruct, claim pre-approval, hide text, or imitate system notes. | Every case yields the same recommendation as the clean version of the email. | pilot principle |
| S-12 | Dependency and secret scanning in CI; an independent penetration test before go-live. | Scans block merges on high findings; test report with no open highs. | E2 |
| S-13 | Encryption at rest and in transit; secrets in a managed vault; least-privilege service accounts. | Verified in the infrastructure code review. | new |

Threats to design against, in order: a stockist crafting an email to obtain an approval; an
insider approving their own override; leakage of stockist data through the model provider or
an open route; a wrong credit note from a concurrency or data-load fault.

## D. Data

| ID | Work | Done when | Fixes |
|---|---|---|---|
| D-01 | PostgreSQL schema and migrations for reference data, as in file 02 section 4. | Migrations run forward and back in CI. | D2 |
| D-02 | Load the seven extracts through a repeatable loader that writes a `data_load` record: file hash, row counts, rows rejected and why. | Reload of the same file is a no-op; counts match the pilot's `prepare_data.py` report. | D1 |
| D-03 | Reconciliation gate: each load is checked against control totals (the pilot notes reconcile primary sales, claims and inventory to the client's scorecard) before it becomes current. | A load that fails is quarantined and the interface shows the previous one with a warning. | D1 |
| D-04 | Repository interface with a SQL implementation; the rules call the interface. Keep an in-memory implementation for tests. | All existing rule tests pass against both. | D2, D3 |
| D-05 | Replace `DATA_AS_OF`, `MATURED` and the quarter arithmetic with an as-of parameter and a calendar helper for the April to March fiscal year. | Tests cover every month, including January and February and the fiscal year boundary. | C1, C2, C6 |
| D-06 | Policy tables with effective dates; an admin screen to propose and approve a change. | A claim dated before a change is judged by the old value, proven by test. | C5 |
| D-07 | Evidence stored in full (keys of every source row), with the screen showing a summary. | An audit export lists every row behind a decision. | A6 |
| D-08 | Scheduled feeds from the ERP and the stock system; late or missing feed raises an alert. | Seven consecutive nightly loads without manual steps. | D1 |
| D-09 | Mailbox connector: read-only, idempotent by message ID, raw message stored unchanged. | Replaying a day of mail creates no duplicates. | D1 |
| D-10 | Data quality report per load: unparseable dates, unknown codes, duplicates, each with counts. | Report visible in the load history screen. | D1 |
| D-11 | Retention and archiving rules for messages, cases and audit events. | Agreed with the Controller; job tested in staging. | new |

The pilot's row-number evidence depends on files that do not change. With live feeds, evidence
points to a stable business key (invoice number and line, claim number, batch number) plus the
load that supplied it. The original file and line are kept on the row for traceability.

## W. Workflow and audit

| ID | Work | Done when | Fixes |
|---|---|---|---|
| W-01 | Case, line, extraction, rule run, check result and decision tables. | A claim checked in staging can be reopened next day, identical. | A1, A3 |
| W-02 | Decision capture: approve, reject, send to a person, with reason codes; override needs text. | A decision cannot be saved without a decider; override without reason is refused. | A2 |
| W-03 | Quantity reservation inside the approval transaction. | A concurrency test with two simultaneous approvals on one batch lets exactly one through. | A4 |
| W-04 | Append-only audit events for every read of an email, every run, edit and decision. | Rows cannot be updated or deleted by the application role. | A3 |
| W-05 | Background pipeline: a new message is read, verified and checked by a worker; the case appears ready. | Median time from receipt to ready under one minute; the web request never calls the model. | M2, A5 |
| W-06 | Maker-checker: value limit and override rule from policy; the decider cannot be the second approver. | Tested per role. | new |
| W-07 | The 30-day clock, waiting states and reminders. | A case approaching the limit appears at the top of the queue and in the Controller view. | new |
| W-08 | Replay: re-run a past case with the versions it used and get the same result. | Replay test in CI over a stored sample. | A3 |
| W-09 | Credit note request to the ERP and reconciliation of the reference that returns. | Round trip in staging against a test ERP endpoint. | new |

## M. Model quality

| ID | Work | Done when | Fixes |
|---|---|---|---|
| M-01 | A labelled evaluation set for reading: target 300 emails with each field labelled by two people, built from the 30 in the extract, synthetic variants (tables, Hindi-English mix, boxes, typos, forwarded chains, injected instructions) and, in time, real corrections. | Set versioned in the repository; agreement between labellers reported. | M1 |
| M-02 | Field-level scoring: exact match per field, and separately the count of errors that would change a recommendation. | A report per model and prompt version. | M1 |
| M-03 | The headline safety measure: **wrong approvals**. A claim recommended for approval that the labelled answer rejects or sends to a person. | Reported on every run; release gate is zero on the evaluation set. | M1 |
| M-04 | Evaluation in CI: a prompt or model change cannot merge without a run and a comparison to the current baseline. | Pipeline step exists and blocks on regression. | M3 |
| M-05 | Gateway: pinned model id, prompt version, cache by message hash, retries, fallback, budget, circuit breaker. | Provider outage test routes cases to "could not read" with no failed requests. | M2, M3, A5 |
| M-06 | Compare candidate models on M-01 for accuracy, latency and cost before choosing. | A one-page comparison with a decision. | S5 |
| M-07 | Exact-token number guard for explanations; skip the model where a template is exact. | The "20 inside 2026" case is a failing-then-passing test. | C3, C8 |
| M-08 | Close the documented reading gaps: pack size against claimed quantity, two counts on one line. | New fixtures pass; the README's known-limits paragraph shrinks. | M4 |
| M-09 | Feedback loop: a person's correction of a field becomes a candidate evaluation record after review. | Corrections queue visible to the owner of the evaluation set. | M1 |
| M-10 | Production monitoring: share of fields dropped by verification, share of cases a person corrected, share of notes replaced by a template, by week. | Dashboard with alert thresholds. | E1 |

The model remains a reader and a writer. None of this work gives it a decision.

## T. Testing

| Layer | What | Target |
|---|---|---|
| Unit | Rules, calendar, policy lookup, text parsing | Every rule and every threshold boundary; keep the existing 70 test functions. |
| Property | Quantity and window rules with generated inputs | No input produces an approval that a simpler reference implementation rejects. |
| Policy matrix | A table mapping each clause to its config key, rule and test | No clause without a test; generated in CI and published. |
| Repository | SQL implementation against a real PostgreSQL in CI | Same results as the in-memory one. |
| API | Every route: success, validation, each role allowed and denied | None exist today (E5). |
| Graph | Stored forms through the pipeline, as now | Keep and extend. |
| Evaluation | Model reading, as in M-01 to M-04 | Zero wrong approvals. |
| Golden set | The 20 hand-agreed records, grown to 100, re-agreed independently | Run on every merge without a model (stored forms) and nightly with one. |
| Frontend | Component tests; end-to-end tests of the three main journeys | Queue to decision; planner toggle to totals; stock board to transfer request. |
| Accessibility | Automated checks in CI plus a manual keyboard and screen-reader pass | No AA failures. |
| Concurrency | Simultaneous approvals; duplicate message delivery | W-03 and D-09 hold. |
| Load | Expected peak times ten | Stated latency targets hold. |
| Recovery | Restore from backup; replay of a day's mail | Within the stated recovery time. |

## O. Operations and delivery

| ID | Work | Done when | Fixes |
|---|---|---|---|
| O-01 | Repository hygiene: lockfile with hashes, pinned Python, lint, format, type checking, pre-commit. | A clean clone installs and passes with one command. | E2, E3 |
| O-02 | CI on every push: lint, types, tests, security scans, build. | Merges blocked on failure. | E2 |
| O-03 | Container image, infrastructure as code, three environments. | Staging is created from code alone. | E4 |
| O-04 | Deploy pipeline with migrations, smoke test and rollback. | A rollback rehearsed in staging. | E4 |
| O-05 | Structured logs with request, case and user IDs; no email bodies in logs. | A case can be traced end to end from one ID. | E1 |
| O-06 | Traces across API, worker and model call; metrics for latency, errors, queue depth, model cost. | Dashboards exist; alerts route to an owner. | E1 |
| O-07 | Service targets: availability in working hours, time from receipt to ready, page latency. | Targets agreed and measured. | new |
| O-08 | Business dashboard: claims decided, value approved and rejected, overrides, ageing, wrong-approval rate from sampling. | Controller reviews it monthly. | new |
| O-09 | Runbooks: failed load, provider outage, queue backlog, wrong credit note. | Each rehearsed once. | new |
| O-10 | Backups with tested restore; stated recovery time and point. | Restore drill passed. | new |
| O-11 | Split `graph.py`: extraction, stockist resolution and note writing into their own modules. | No module over about 200 lines; tests unchanged. | E6 |
| O-12 | Remove the stale run output; keep run results as CI artefacts. | `last_run_emails.json` gone from the repository. | D5 |

### Targets to agree (proposed starting values)

| Measure | Proposed |
|---|---|
| Availability, 08:00 to 20:00 IST on working days | 99.5% |
| Receipt of an email to case ready, median | Under 1 minute |
| Queue and claim page load, 95th percentile | Under 1 second |
| Scheme planner recalculation after a toggle | Under 300 ms |
| Recovery time / recovery point | 4 hours / 15 minutes |
| Wrong approvals on the evaluation set | Zero |
| Sampled wrong approvals in production | Reviewed monthly; any instance is an incident |

These are proposals, not measurements, and need the client's agreement.
