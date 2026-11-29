# 06. Decisions, assumptions and risks

> Written for a real production programme. For the submission, P-01 is settled (a simulation,
> see [07_production_simulation_plan.md](07_production_simulation_plan.md)), P-03 is "stay with
> plain HTML", and P-02 to P-09 become asks to the steering group.

## 1. Decisions that need a person

Each has a recommendation. None has been made.

| ID | Decision | Recommendation | Why | Needed by |
|---|---|---|---|---|
| P-01 | Is this plan for the case submission (22 Nov 2026; revised to 29 Nov 2026) or for after it? | Phase 0 only before the deadline; the rest after. | Phases 1 onward break the pilot's stated rules (no database, plain HTML) that the submission describes. | Now |
| P-02 | Where is it hosted? | The client's cloud account, India region. | Stockist and financial data; the client's security team will ask for it. | Phase 1 |
| P-03 | Frontend: stay with plain HTML or move to React and TypeScript? | Move. | The queue, split view, matrix and keyboard flow are not practical in string templates, and escaping by hand is a standing risk. | Phase 1 |
| P-04 | Model provider. | Decide by evaluation (M-06) among providers that offer an enterprise agreement and a suitable region. | Today's route through an aggregator has no recorded data terms. | Phase 1 |
| P-05 | Value limit for second approval, and whether every override needs one. | Every override, plus a limit the Controller sets. | Segregation of duties is the first thing an auditor will test. | Phase 2 |
| P-06 | Does the tool write to the ERP, or produce a request a person keys in? | Start with a request file; integrate once trusted. | Lowers integration risk and keeps a human step at the money boundary. | Phase 3 |
| P-07 | Who owns the policy tables and approves changes? | The Controller for claims, the NSM for scheme circulars, the Head of Supply Chain for stock norms. | Matches the decision owners already named in the pilot. | Phase 1 |
| P-08 | Who owns the evaluation set and signs the labels? | A named person in Commercial Finance, with a second labeller. | Without an owner it decays, and with it the safety gate. | Phase 1 |
| P-09 | Retention periods for emails, cases and audit events. | Follow the client's finance record policy; not known here. | Legal and audit requirement. | Phase 3 |
| P-10 | Keep LangGraph? | Yes, for the pipeline inside the worker. | It is working, tested, and its checkpointing suits a background job. The human step lives in the database instead. | Phase 1 |

## 2. Assumptions made in this plan

Stated so they can be corrected.

- The client uses a standard identity provider that supports OIDC. Not confirmed.
- The claims mailbox can be read by a service account. Not confirmed.
- The ERP can supply nightly extracts of invoices, batches and stockists, and accept credit
  note requests. The pack does not say which ERP or what interfaces exist.
- Claim volume is about 150 a month, from 4,503 claims in the 30-month register. Email volume
  and its split between claims, queries and noise are not known beyond the 30-message extract.
- The rupee sizes quoted are those in `notes/01_discovery_findings.md`. They were not
  re-derived for this plan.
- Team size and durations in file 05 are estimates.
- Service targets in file 04 are proposals.
- No regulated-system validation requirement applies (the tool handles commercial claims, not
  product quality records). If the client classifies it otherwise, add a validation workstream.

## 3. Things that could not be checked

- The deployed URL. Only the local app was run; the claim that the live site is open comes from
  the code having no authentication, not from a request to the deployed address.
- Whether the API key reported as exposed in the feedback pack has been rotated.
- Behaviour with a real identity provider, mailbox or ERP. None is available.
- Performance beyond one user on a laptop.
- Screen-reader behaviour. The accessibility findings come from reading the markup.

## 4. Risks

| Risk | Likelihood | Effect | Response |
|---|---|---|---|
| The client cannot provide ERP or mailbox access in time. | High | Phase 3 stalls. | Phase 2 runs on loaded extracts; ask for access at the start of phase 1; a manual upload screen as a stopgap. |
| Users keep working from the mailbox and ignore the tool. | Medium | No benefit. | Design with them from the prototype; make the tool faster than the mailbox for the common case; the Controller's view depends on decisions being recorded in it. |
| A wrong approval reaches a credit note. | Low | Loss of trust, financial error. | Human decision on every claim, zero-wrong-approval gate, sampling in production, an incident runbook. |
| Live data is dirtier than the extract. | High | Rules send many more claims to a person. | Data quality report per load; measure the needs-a-person share from day one; fix at source with the data owners. |
| The model provider changes a model or has an outage. | Medium | Reading quality shifts or stops. | Pinned versions, evaluation gate, fallback model, a "could not read" route. |
| Policy changes mid-quarter. | Medium | Rules out of date. | Effective-dated policy tables with a named approver. |
| Scope grows into a general claims system. | Medium | Delivery slips. | The three decision owners and their questions define scope; other needs go to a list, not the backlog. |
| The scheme planner's predictions are read as forecasts with more certainty than they have. | Medium | Poor scheme decisions, lost credibility. | Show the rate's sample size, show predicted against actual each quarter, keep the "not checked" panel. |
| Rewriting the frontend loses the pilot's transparency. | Low | Users trust it less. | The evidence drawer and clause links are acceptance criteria, not polish. |
| Key-person dependency on whoever knows the rules. | Medium | Slow change, errors. | The policy matrix in CI maps each clause to its rule and test. |

## 5. Relation to the earlier review

`notes/feedback_report_pack/08_prioritized_remediation_backlog.md` lists remediation for the
pilot as a case submission. This plan covers the same ground where they overlap (secret
handling, clean install, decision wording, audit store, secure API, usability sessions,
controlled deployment) and goes further in three directions the pack does not: a full workflow
and data model, a redesigned interface, and live data. Where the pack asks for evidence from
client staff (warehouse records, ledger samples), that remains analysis work outside this plan.

## 6. Not recorded in the project notes

On your instruction this plan was written without following the project's working agreement,
so nothing was added to `notes/02_decision_log.md` or `notes/03_work_log.md`, and no figure
here was passed through the verifier. If the plan is adopted, those entries should be made.
