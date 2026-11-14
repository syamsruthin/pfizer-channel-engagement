# Executive assessment

> **Fictional-case disclaimer.** This is an assessment of a fictional FDE Academy case, not Pfizer Limited or its actual operations.

## Bottom line

**[INDEPENDENT REVIEW]** Project Sankalp has a strong discovery premise and a sensible, deliberately constrained pilot architecture. Its most valuable insight is that the case’s “short and long at the same time” condition is better explained by commercial scheme incentives, stale allocation shares, warehouse FEFO execution, and claim-control failures than by national forecast accuracy alone.

The work should be presented as a **decision-support pilot for channel leakage and inventory execution**, not as a validated business solution or a replacement for demand forecasting. The pilot is not ready to handle real money or stock: it has an exposed secret in the archive, no demonstrated clean runtime/test result in this review, no authentication/audit/approval workflow, and incomplete policy/test coverage.

## Executive decision

| Decision | Recommendation | Why |
|---|---|---|
| Continue the case direction | **Yes, with a hardening gate** | The discovery tracks the supplied evidence and answers real owner decisions. |
| Replace the pilot with a forecast tool | **No** | The supplied evidence points to allocation, schemes, FEFO, and controls; it does not prove forecast accuracy is the principal driver. |
| Let the pilot approve money or stock | **No** | The case charter itself keeps CNs, write-offs, returns-to-CDC, and scheme approvals with named owners. |
| Deploy the current archive | **No** | A populated API key is packaged and test/deploy evidence is incomplete. |
| Use the existing implementation as a demo foundation | **Yes** | It has a clear code/model boundary, traceable evidence fields, and appropriately limited model roles. |

## The business thesis, carefully stated

| Finding | Evidence state | Executive meaning |
|---|---|---|
| Q1 FY27 primary sales were ₹51.36 crore, FOC was 3.69% of primary, and fill rate was about 90.9%. | **[SOURCE FACT]**, reconciled by the project notes and independently recomputed from cleaned extracts as ₹51.3572 crore, 3.690%, and 90.848%. | The case has a material service/GTN problem, not merely a model-accuracy problem. |
| FY27 Q2 actual FOC was 2.817% (₹1.4164 crore) of ₹50.2791 crore primary. | **[INDEPENDENT REVIEW]** from supplied cleaned data. | The 21 Aug draft circular’s expected 4.1% is a forecast, not the final outcome. Do not claim a cap breach for that quarter without distinguishing forecast from actual. |
| Lucknow ended 30 Sep with 23 zero-stock SKUs and 0.32 months’ value-weighted cover; Kolkata had 3.31 months. | **[INDEPENDENT REVIEW]** from cleaned snapshots; direction also appears in project discovery. | This supports a placement/allocation diagnosis. It does not prove every cancelled line was a stock shortage; credit-block cancellations remain an open question. |
| The supplied discovery estimates ₹3.79 crore/year of scheme-attributable excess returns. | **[PRIOR ANALYSIS]** from `notes/01` and `discovery/09_final_sizing.py`. | Strong hypothesis and useful decision input; association is not causal proof or booked savings. |
| Claims have 360 pending records, mean credited TAT about 45 days, and a 30-day policy target. | **[SOURCE FACT]** / **[INDEPENDENT REVIEW]** (45.18 mean days, 75.75% over 30 days). | Claims control and service recovery are credible near-term vertical slices. |

## What each sponsor should hear

### CFO / economic sponsor

**[SOURCE FACT]** The QBR says returns plus FOC exceed 6% of gross, returns provision increased, and claims/fill performance deteriorated. The CFO asked for forecast tooling and specifically wanted the expiry impact before December.

**[INDEPENDENT REVIEW]** Approve a decision-support pilot only if it reports each monetary number as one of: gross exposure, preventable outflow, cash/working-capital friction, inventory at risk, or revenue opportunity. Do not add these categories into one “ROI.” Demand a benefits ledger with baseline, owner, intervention, counterfactual, and no-double-count rule.

### Head of Supply Chain / operating sponsor

**[SOURCE FACT]** The contract requires FEFO, a two-month allocation norm, and a 10–14 day return-to-CDC process; it also says direct CFA-to-CFA transfer is not allowed. The voice/transcript evidence and project analysis indicate a conflict between Kolkata self-declared FEFO compliance and stagnant old lots.

**[INDEPENDENT REVIEW]** Make the first operating output a dated exception queue: `PICK FIRST`, `HOLD REPLENISHMENT`, `REQUEST RETURN TO CDC`, or `NEEDS OWNER DECISION`. It must carry the current stock snapshot date, source rows, block date, and named approver. Do not represent a suggested return as an executable transfer.

### NSM / commercial sponsor

**[SOURCE FACT]** Policy caps FOC at 3%, requires a 1.5x MOQ for quarter-end schemes, and says schemes should not be offered over 2.5 months of secondary stock. But the case does not provide usable secondary sales/stockist stock.

**[INDEPENDENT REVIEW]** The current pilot can responsibly flag SKU×CFA risk based on on-hand stock, shelf life, historic return patterns, and observed FOC. It cannot truthfully certify stockist-level compliance with the 2.5-month norm. Make that limitation a visible feature, not a hidden weakness.

### Controller / claims owner

**[SOURCE FACT]** The case has a clear policy workflow, resubmission behaviour, and a backlog. The implementation uses deterministic checks for identity, batch, window, quantity, duplicate, invoice, and value-at-PTS evidence.

**[INDEPENDENT REVIEW]** This is the best first vertical slice because it has a named frequent user and can be checked record by record. However, an “APPROVE” must remain a recommendation pending physical verification, ledger/AM documentation where required, and the human decision/credit-note process.

### CTO / technology and risk owner

**[INDEPENDENT REVIEW]** The pilot is well sized for a case demo (FastAPI, LangGraph, pandas, plain frontend, two LLM tasks). It is not enterprise-ready: static extracts, no identity/access control, exposed secret, no persistent audit trail, no data-quality monitoring, no production interfaces, and no approval state management. The right response is a controlled hardening path, not premature microservices or additional AI agents.

## The next three decisions

1. **Security/credibility gate:** rotate the exposed provider key; remove `pilot/.env` and generated/cache artifacts from any shareable repository; reproduce clean test and check-set evidence.
2. **Business scope gate:** nominate the claims-check vertical slice as the live-demo backbone; retain stock-at-risk and scheme outlook as decision-support views with stated limits.
3. **Benefits gate:** obtain the allocation plan, CDC movement data, credit-block flags, WMS pick/override data, claim approval evidence, and destruction/write-off records before making savings or causality claims.

## Success measures that are safe to use

| Measure | Baseline source | Pilot measure | Owner | Guardrail |
|---|---|---|---|---|
| Claim decision quality | 20-record hand-agreed check set | Precision/recall by outcome; unknowns routed to person | Controller | Never reward false approval. |
| Claim service | Mean/median TAT; pending count/value | % within 30 days; oldest pending | Controller/CFA | Separate resolution speed from correctness. |
| Scheme control | FOC% and expected return exposure | Circular recommendations accepted/overridden with reason | NSM/CFO | Do not claim avoided claims until maturities are observed. |
| Allocation/service | Fill rate and cancellations by CFA/SKU | Zero-stock SKUs, exception lead time, order recovery | Head SC/Planning | Flag credit-block confounding. |
| Warehouse execution | Frozen-lot value and block dates | FEFO exception closure and write-off avoidance | RDM/Head SC | Need WMS pick data for a conclusive FEFO KPI. |

## Overall rating

| Dimension | Rating | Rationale |
|---|---|---|
| Discovery direction | Strong | Multiple evidence types, reconciled core scorecard, and useful contradictions. |
| Financial certainty | Moderate-low | Strong exposure signals; causality, recoverability, and overlaps need controlled validation. |
| Demonstration architecture | Strong | Clear deterministic-rule/model-extraction split and evidence intent. |
| Code completeness | Moderate | Good core slice; scheme/stock policy coverage and test coverage are incomplete. |
| Operational/production readiness | Low | Essential security, audit, access, integration, and control mechanisms are absent. |
| Presentation readiness | Moderate | Good material exists, but no independently verified run/deploy score or final steering artefacts in the archive. |

Use report 08 as the definition of “ready to demonstrate,” and report 09 as the staged path beyond that point.

