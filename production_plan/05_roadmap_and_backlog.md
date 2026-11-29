# 05. Roadmap and backlog

> **Superseded for the submission by [07_production_simulation_plan.md](07_production_simulation_plan.md).**
> This file describes a real production programme and is kept as reference. Two items in it are
> wrong for the submission: P0-01 (the brief requires a URL with no log-in) and P0-16 (route
> tests already exist).

## 1. Phases

Durations are estimates for a team of two engineers, one designer part-time and a product
owner on the client side. They are not commitments and depend on the decisions in file 06,
above all on how quickly the client grants access to the mailbox and the ERP.

| Phase | Outcome | Estimate |
|---|---|---|
| 0. Harden the pilot | The existing app is safe to leave online and its known defects are fixed. No new infrastructure. | 1 week |
| 1. Foundation | Database, sign-in, roles, audit, CI, deploys. The pilot's rules run against SQL. | 4 to 5 weeks |
| 2. Claims workplace | Queue, review screen, decisions, maker-checker, on loaded extracts. First real users. | 5 to 6 weeks |
| 3. Live data | Mailbox and ERP feeds, background reading, credit note handoff. | 5 to 7 weeks |
| 4. Scheme planner and stock board | The two larger-rupee tools, on the same foundation. | 5 to 6 weeks |
| 5. Rollout | Penetration test, user acceptance, training, one region then all. | 3 to 4 weeks |

Phases 2 and 4 can overlap if a third engineer joins. Design work for each phase starts one
phase ahead.

### Why this order

- Claims come first although they are the smallest in rupees. They force the foundations
  (identity, audit, workflow, live data) that the other two reuse, they have daily users who
  give fast feedback, and they carry the control risk a finance function will ask about first.
- The scheme planner carries the most money (₹3.6 cr a year of extra expiry per the discovery notes, D483; was ₹3.8 cr) and has a
  hard calendar: it is only useful before a quarter-end circular. Phase 4 should be timed to
  land at least three weeks before one. If the next circular falls earlier, bring the planner's
  read-only matrix forward into phase 2; it needs no new data.
- Live data comes after the workplace so that users shape the screens on stable extracts before
  feeds add moving parts.

## 2. Phase 0: harden the pilot

Small changes to the existing code. Each is one commit.

| ID | Item | Acceptance | Ref |
|---|---|---|---|
| P0-01 | Protect the live URL. | Unauthenticated requests get 401. | S-01 |
| P0-02 | Rotate the key if not done; set a provider spend cap. | Confirmed in the provider console. | S-02 |
| P0-03 | Typed request model: `view` as an enumeration, a typed email schema with required `received_date`, length limits. | Malformed requests return 422; test added. | S-05, C4 |
| P0-04 | Errors return a reference ID; detail goes to a log. Add basic structured logging. | No exception text in responses. | S-06, O-05 |
| P0-05 | Fix the quarter-start arithmetic with a calendar helper. | Tests for all twelve months. | D-05, C2 |
| P0-06 | Exact-token number guard in `explain`. | Test with an invented "20" where "2026" is allowed. | M-07, C3 |
| P0-07 | Skip the model for not-found and not-a-claim results. | Zero model calls for those results; test added. | C8 |
| P0-08 | One money formatter (Indian grouping) used by server text and client. | The Kolkata card shows one format. | C9 |
| P0-09 | Wording: "Recommended: …" and "Decision owner: …". Move model telemetry to a details line. | Seen on all three views. | U3 |
| P0-10 | Claim value in the header card. | Seen on the claim view. | U4 |
| P0-11 | Scheme view: filter by recommendation and C&F, sortable columns, CSV download. | 90 rows reducible to the LEAVE OUT set in one click. | U5 |
| P0-12 | Stock view at phone width: card layout below 640 px. | No horizontal scroll; row height sensible at 375 px. | U6 |
| P0-13 | Plain check names and a readable evidence line. | No code identifiers on screen. | U7 |
| P0-14 | Disable the button while running; keep the selected tab and result in the URL. | Double click starts one run; a result link reopens it. | U8 |
| P0-15 | Serve the C&F list from the API. | No hard-coded map in `app.js`. | C7 |
| P0-16 | Route tests with the test client. | Each route covered for success and failure. | E5 |
| P0-17 | Lockfile, lint, type check, and a CI workflow running tests. | Green pipeline on a clean clone. | O-01, O-02 |
| P0-18 | Remove the stale run output from the repository. | File gone; produced as an artefact instead. | O-12 |

Phase 0 touches only the pilot and keeps its "plain HTML, no database" rule, so it is
compatible with the case submission if you choose to do part of it before 22 Nov (revised submission date: 29 Nov 2026). P0-01 to
P0-07 are the ones a reviewer of the live URL is most likely to notice.

## 3. Phase 1: foundation

| ID | Item | Acceptance | Ref |
|---|---|---|---|
| P1-01 | Repository restructure into the modules in file 02 section 3; split `graph.py`. | Tests unchanged and passing. | O-11 |
| P1-02 | PostgreSQL schema and migrations for reference data. | Forward and back in CI. | D-01 |
| P1-03 | Loader with load records and the reconciliation gate. | Counts match the pilot's; a bad file is quarantined. | D-02, D-03 |
| P1-04 | Repository interface; SQL and in-memory implementations. | Rule tests pass against both. | D-04 |
| P1-05 | As-of parameter and fiscal calendar throughout. | No date constant left in `domain/`. | D-05 |
| P1-06 | Policy tables with effective dates. | Old claim judged by old value. | D-06 |
| P1-07 | Sign-in and roles. | Per-role route tests. | S-03, S-04 |
| P1-08 | Audit event log. | Insert-only, verified. | W-04 |
| P1-09 | Containers, infrastructure as code, staging, deploy pipeline. | Staging built from code; rollback rehearsed. | O-03, O-04 |
| P1-10 | Logging, tracing, metrics, alerts. | One ID traces a request end to end. | O-05, O-06 |
| P1-11 | Frontend shell: build, routing, design tokens, the shared components in file 03 section 8, sign-in. | The shell deploys to staging with a styled empty state per area. | file 03 |
| P1-12 | Clickable prototype of the claims queue and review screen; five usability sessions. | Findings written up; design revised. | file 03 §10 |
| P1-13 | Model provider decision and gateway. | Comparison done; gateway passes outage test. | M-05, M-06, S-09 |
| P1-14 | Evaluation set, first 100 records, and the CI gate. | Baseline report; gate blocks a seeded regression. | M-01 to M-04 |

## 4. Phase 2: claims workplace

| ID | Item | Acceptance | Ref |
|---|---|---|---|
| P2-01 | Case, line, extraction, rule run, check and decision storage. | Reopen next day, identical. | W-01 |
| P2-02 | Queue with sort, filters, saved views, search. | Usable with 500 open cases. | file 03 §5.1 |
| P2-03 | Review screen: email with highlighted source spans, folded checks, evidence drawer, clause links. | Usability target met. | file 03 §5.2 |
| P2-04 | Decision capture with reasons; override rules. | Enforced server-side. | W-02 |
| P2-05 | Quantity reservation. | Concurrency test passes. | W-03 |
| P2-06 | Maker-checker and value limits. | Per-role tests. | W-06 |
| P2-07 | Field correction and immediate re-check. | Correction recorded and queued for the evaluation set. | M-09 |
| P2-08 | 30-day clock, waiting states, reminders. | Ageing visible in queue and Controller view. | W-07 |
| P2-09 | Controller view and audit export. | An auditor can export the full record of one credit note. | file 03 §5.3, D-07 |
| P2-10 | Bulk approval of all-checks-met claims. | Each recorded individually. | file 03 §5.1 |
| P2-11 | Keyboard flow and accessibility pass. | No AA failures. | file 03 §3 |
| P2-12 | Pilot with two claims executives on loaded extracts, in parallel with their current process. | Two weeks of use; every disagreement with the tool reviewed. | new |

## 5. Phase 3: live data

| ID | Item | Acceptance | Ref |
|---|---|---|---|
| P3-01 | Mailbox connector. | A replayed day creates no duplicates. | D-09 |
| P3-02 | Background pipeline from message to ready case. | Median under one minute. | W-05 |
| P3-03 | ERP feeds for invoices, batches, stockists; stock feed. | Seven nights unattended; reconciliation passes. | D-08 |
| P3-04 | Data freshness indicator and load history screen. | A failed load is visible to every user. | file 03 §8 |
| P3-05 | Credit note request and reconciliation. | Round trip in staging. | W-09 |
| P3-06 | Drafted replies to stockists. | Person edits and sends; draft cites the clause. | file 03 §5.2 |
| P3-07 | Attachments stored and viewable. | Linked from the case. | new |
| P3-08 | Evaluation set grown to 300 with real corrections. | Report shows the mix. | M-01 |
| P3-09 | Retention jobs and privacy sign-off. | Signed. | S-10, D-11 |

## 6. Phase 4: scheme planner and stock board

| ID | Item | Acceptance | Ref |
|---|---|---|---|
| P4-01 | Scheme matrix with cell detail. | Pattern across C&Fs visible without scrolling. | file 03 §6 |
| P4-02 | Toggle and live totals. | Recalculation under 300 ms. | file 03 §6 |
| P4-03 | Drafts, comparison, approval record, export of the annexure. | Approved draft reproducible later. | file 03 §6 |
| P4-04 | Recorded confirmations for the checks the tool cannot make. | Named owner and date stored per item. | file 03 §6 |
| P4-05 | Return rates as a nightly versioned table; predicted against actual. | Last circular's prediction shown beside its outcome. | C6 |
| P4-06 | Stock board by time left, all C&Fs. | Works at 375 px. | file 03 §7 |
| P4-07 | Transfer planning with both ends and a tracked request. *(Note added 24 Nov 2026: "transfer" here means a return of spare stock to the CDC, which then supplies the C&F at zero; the C&F agreement allows no C&F-to-C&F transfer, SC-AGR-CF-003 §6.4 and Sch 2 §2.5. See D356.)* | Request status visible until closed. | file 03 §7 |
| P4-08 | Alerts for lots entering the 60-day band and products at zero. | Delivered to the named owner; can be muted with a reason. | file 03 §7 |
| P4-09 | Secondary sales and stockist stock, if the client can supply them. | The §4.5 check moves from "not checked" to checked. | D4 |

## 7. Phase 5: rollout

| ID | Item | Acceptance |
|---|---|---|
| P5-01 | Penetration test and fixes. | No open high findings. |
| P5-02 | Load, recovery and failover drills. | Targets in file 04 met. |
| P5-03 | User acceptance by each role against written scenarios. | Signed by the Controller, NSM and Head of Supply Chain. |
| P5-04 | Training material and in-app help. | Each role completes its tasks unaided. |
| P5-05 | One region live in parallel with the current process for one month. | Disagreements reviewed weekly; wrong approvals zero. |
| P5-06 | All regions; old process retired. | Decision by the steering group. |
| P5-07 | Benefit measurement: rejected and recovered claim value, credit note cycle time, returns on scheme stock, stock written off. | Baseline taken before go-live; reported quarterly. |

## 8. Gates

| To pass into | Must be true |
|---|---|
| Phase 1 | Live URL protected; decisions P-01 to P-04 in file 06 made. |
| Phase 2 | Rule tests pass against SQL; sign-in and audit working in staging; prototype tested. |
| Phase 3 | Two-week claims pilot complete; zero wrong approvals on the evaluation set; client access to mailbox and ERP granted. |
| Phase 4 | Seven nights of unattended loads. |
| Phase 5 | All three areas accepted in staging; privacy and security reviews signed. |
| All regions | One month in one region with no wrong approval. |

## 9. What not to do

- Do not rewrite the rules while moving them. Move first with tests green, then improve.
- Do not connect the mailbox before decisions are stored. Reading mail nobody can act on in
  the tool creates a second inbox.
- Do not build the scheme planner on the list view. The matrix is the design.
- Do not add automatic approval, even for claims that pass every check, until a year of
  sampled decisions shows it is safe and the Controller asks for it.
