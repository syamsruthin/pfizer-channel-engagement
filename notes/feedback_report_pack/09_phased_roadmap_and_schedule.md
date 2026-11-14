# Phased roadmap and schedule

> **Fictional-case disclaimer.** The dates and roles derive from a fictional case timetable. Reconfirm real delivery dates/authority before using the plan elsewhere.

## Delivery logic

The case source references an eight-day submission sprint ending 22 Nov 2026. The plan below uses that sprint for a demo-ready outcome and then a relative controlled-pilot roadmap. Nothing should proceed to live operational use until P0/P1 gates in report 08 are closed.

## Case sprint: 14–22 Nov 2026

| Date / phase | Goal | Accountable | Required outputs | Exit condition |
|---|---|---|---|---|
| 14 Nov - security/repro | Stop unsafe sharing; establish clean runtime | Delivery owner / coding | rotated key, clean environment plan, source manifest | no known secret in release path. |
| 15 Nov - revalidation | Prove core data/rules | Analyst / QA | QBR reconciliation, independently labelled check set, test matrix | headline numbers and expected outcomes reviewed. |
| 16 Nov - decision scope | Freeze real-user workflows | CFO delegate, Controller, Head SC, NSM | scope statement, human decision states, open-data request | claims is selected as demo backbone. |
| 17 Nov - hardening slice 1 | Correct claim semantics | Coding agent | explicit eligibility/verification state, tests | deterministic suite passes. |
| 18 Nov - hardening slice 2 | Correct scheme/stock labels | Coding + analyst | policy completeness labels, analytical assumption disclosure | no implied scheme approval. |
| 19 Nov - evaluation | Test on holdout/failure cases | QA / reviewer | check-set report, adversarial fixtures, test output | no unacceptable false approval. |
| 20 Nov - steering artefacts | Convert proof into a decision story | Owner / analyst | discovery note, architecture note, evidence appendix, deck draft | every slide number traceable. |
| 21 Nov - deployment/rehearsal | Private demo reliability | Deploy owner / presenter | live URL/health check, phone test, runbook, timed rehearsal | demo works and has manual fallback. |
| 22 Nov - submit | Submit early | Owner | final private repository/URL/deck/notes | release manifest and known limits included. |

**If time is short:** finish a correct claims vertical slice and a transparent stock/scheme walkthrough. Do not trade policy correctness for broader but untested functionality.

## Controlled-pilot roadmap: relative timing

| Phase | Typical duration | Objective | Deliverables | Decision gate |
|---|---:|---|---|---|
| 0. Mobilize | 0–2 weeks | Scope, sponsor, security, data agreements | charter, RACI, DPIA/security review, benefits definitions | Sponsor approves read-only controlled pilot. |
| 1. Evidence foundation | 2–6 weeks | Reconcile source data and close priority gaps | data contracts, allocation/credit/WMS/claims evidence, rule matrix | Finance/operations sign off on baseline and limitations. |
| 2. Claims pilot | 4–8 weeks | Human-in-loop claim triage | intake integration, queue/audit, evaluation, user training | Controller accepts decision quality/SLA gates. |
| 3. Stock/FEFO pilot | 4–8 weeks | Exception management before write-off | WMS/ERP evidence, frozen-lot worklist, action/closure tracking | Head SC validates operational usefulness and safety. |
| 4. Scheme/allocation advisory | 1–2 quarters | Prospectively test commercial/allocation decisions | scenario/override register, monthly allocation review, benefits cohort | CFO/NSM approve prospective benefits measurement. |
| 5. Scale decision | after evidence | Expand, redesign, or stop | independent outcome review, operating model, budget case | Steering group confirms scale only on realized benefit. |

## RACI highlights

| Workstream | R | A | C | I |
|---|---|---|---|---|
| Claim decision policy | Claims executive | Controller | CFA, Finance, Legal | CFO |
| Scheme recommendation | Commercial analyst | NSM / CFO for exception | Controller, Planning | Head SC |
| Allocation/stock action | Planning/RDM | Head SC | CFA, NSM | CFO |
| Data quality | Data engineering | Data owner | Finance/Operations | Steering group |
| Security/architecture | Platform/security | CTO-equivalent | Product, Legal | Steering group |
| Benefits realization | Finance analyst | CFO | All owners | Steering group |

## Milestones and evidence packs

1. **M1 - baseline accepted:** source-data hashes, QBR reconciliation, limitation log.
2. **M2 - rule engine accepted:** policy matrix, deterministic tests, independently agreed check set.
3. **M3 - human workflow accepted:** reviewer sign-off/override and audit evidence demonstrated.
4. **M4 - operational advisory accepted:** WMS/stock/allocations inputs verified, with no claimed write-back.
5. **M5 - business outcome assessed:** pre-registered benefit method, actual outcomes, Finance reconciliation.

## Stop / pivot triggers

- Unable to rotate a leaked key or establish private/controlled deployment.
- Unable to reproduce core numbers or check-set labels.
- Missing source data makes required decisions unsafe and cannot be remediated with a human evidence path.
- False-approval rate exceeds agreed threshold.
- Stakeholders cannot assign a named accountable owner or agree decision rights.
- Measured pilot impact does not exceed operating/change cost after the agreed observation period.

