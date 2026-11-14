# Business discovery and stakeholder perspectives

> **Fictional-case disclaimer.** This report analyses a fictional teaching case. Names, figures, policies, and records are invented for the exercise.

## Problem framing

**[SOURCE FACT]** The CFO’s stated ask is an AI demand-forecasting tool before the Q4 scheme cycle. The source materials also show declining fill, rising expiry/near-expiry claims, national stock described as sufficient, and simultaneous local shortage/excess.

**[INDEPENDENT REVIEW]** The correct framing is not “forecast better.” It is:

> **How can named owners prevent commercially induced, misallocated, or badly executed channel stock from becoming expiry claims, write-offs, service failures, and avoidable claim leakage—using only evidence they can trust?**

This preserves the forecasting question as one hypothesis, but does not let the initial sponsor request decide the answer before discovery.

## Root-cause map

```text
Quarter-end target / FOC incentives
  -> scheme loading on shorter-life Tier A products
  -> trade inventory / later expiry exposure

FY25 allocation shares not reviewed + limited return-to-CDC process
  -> Lucknow shortages while Kolkata holds excess
  -> cancellations / possible competitive substitution / storage pressure

Kolkata WMS/picking-control failure
  -> older batches remain while later-expiry batches move
  -> blocked stock / potential write-off

Claims consolidated monthly + slow CN process + weak documentary control
  -> resubmissions / duplicate and policy-risk claims / withheld payments
```

**[INDEPENDENT REVIEW]** These mechanisms may interact. A single cancelled order can be attributable to stock, credit block, order administration, or data extraction conventions. A single later claim can reflect scheme loading, shelf-life breach, actual off-take, or other conditions. The case should therefore use a benefits ledger and not claim a one-to-one causal chain without a controlled cohort or intervention.

## What the supplied evidence supports

| Hypothesis | Evidence in the archive | Review conclusion |
|---|---|---|
| Scheme loading is associated with later returns | Project discovery calculates materially higher return rates for scheme-bought mature stock; policy/QBR/voice notes document 10+2 schemes, cap pressure, and incentive behaviour. | **[PRIOR ANALYSIS] Strong association; causal and recoverable amount unproven.** |
| Allocation shares are stale/misaligned | Interviews/voice note say FY25 split remains; Lucknow is short while Kolkata is long; latest snapshots show 0.32 vs 3.31 months’ cover. | **[SOURCE FACT] + [INDEPENDENT REVIEW] Strong placement signal.** |
| FEFO is failing in Kolkata | Contract requires FEFO; transcript describes front-rack picking; source notes identify stagnant lots/newer dispatches; E01 self-assesses FEFO “Yes.” | **[PRIOR ANALYSIS] Strong exception hypothesis; needs WMS picks/overrides to prove operational breach.** |
| Claims controls are weak | Policy requires invoice/quantity/window/repeat checks; backlog, resubmissions, a duplicate example, no-ref claims, and one-word AM approval appear in sources. | **[SOURCE FACT] Strong control-gap case.** |
| National forecast accuracy is the main driver | Planner says MAPE is ~14% and stable; delivery/claims worsened; no CDC stock/forecast data is provided. | **[INDEPENDENT REVIEW] Not supported as the primary explanation; cannot be fully ruled out.** |

## Stakeholder lenses

### CFO - Rohan Mehta

**Stated need [SOURCE FACT]:** expiry returns toward 1%, no further provision pressure, a working answer rather than a root-cause deck, and evidence on scheme impact.

**Likely questions [INDEPENDENT REVIEW]:** “How much is recoverable next quarter?”, “Which claim is cash versus accounting?”, “Why not buy the demand-sensing tool?”, “Who owns benefit realisation?”

**Recommended response:** show a separated economic stack: direct policy leakage, claims/control work in progress, FOC spend, sales opportunity, at-risk inventory, and forecast liability. Ask for a modest decision: sponsor an evidence-controlled pilot, not accept a ₹-savings promise.

### Head of Supply Chain - Kavita Rao

**Stated need [SOURCE FACT]:** batch-level risk visibility before destruction; national stock is sufficient; direct transfer is not allowed and return-to-CDC is slow.

**Tension:** contract/control data, voice transcript, and project analysis challenge the perception that Kolkata’s operational KPIs are healthy.

**Recommended response:** give a dated exception queue plus a decision path. Require RDM request and Head SC approval for return-to-CDC. Explicitly distinguish “manual pick now,” “hold allocation,” “seek return,” and “investigate data.”

### NSM - Arjun Sethi

**Stated need [SOURCE FACT]:** trade schemes to defend share and meet targets; a way to identify excess stock before the next scheme; North service recovery.

**Tension:** source materials describe a policy stock norm that cannot be audited with available SSS, while the QBR says primary runs ahead of Rx read on Tier A and the transcript suggests incentive-driven pushing.

**Recommended response:** do not accuse Sales of fraud or demand an immediate scheme ban. Present SKU×CFA risk and opportunity cost; require documented override reasons for commercial exceptions; separate a policy test that needs SSS from an early-warning signal that uses only available data.

### Controller / Commercial Finance - Neha Bansal

**Stated need [SOURCE FACT]:** two people handle high claim volume; billing-history checks are not feasible manually; TAT misses policy; duplicate/resubmission risk exists.

**Recommended response:** make claims the first vertical slice. It is daily/weekly, deterministic, policy-governed, and auditable. The outcome should be “recommend approve/reject/needs person”; a named executive must record final disposition and required evidence.

### Lead Demand Planning - Vaishali Kapoor

**Stated need [SOURCE FACT]:** national forecast, allocation tab, scheme overlay; FY26 review not closed; forecast MAPE ~14%; overlay is late/aggregate.

**Recommended response:** request the allocation workbook, allocation-change history, CDC shipments, and customer/territory events. The proposal should augment—not replace—planning: compare service demand/stock cover to allocation shares and generate an auditable exception list.

### RDM East - Subhajit Banerjee and CFA operators

**Stated need [SOURCE FACT]:** avert batches that will be destroyed; warehouse capacity/picking problems and slower East offtake are described.

**Recommended response:** create a local operating rhythm: weekly batch-exception review, supervisor override log, block-date calendar, and closure evidence. This is a process/control change, not an LLM task.

## Stakeholder decision matrix

| Decision | Accountable owner | Input cadence | Pilot output | Human evidence required |
|---|---|---|---|---|
| Raise/reject/hold a credit note | Commercial Finance executive | Per claim | rule results, rows, policy clause | physical verification; ledger/AM approval if no invoice. |
| Approve/trim/override scheme circular | NSM; CFO for cap exception | Before quarter-end window | SKU×CFA risk and expected-return scenario | commercial rationale, cap/forecast record, approval. |
| Hold/rebalance allocation | Head SC / Demand Planning | Monthly | stock cover, zero-SKU, short/replenishment exceptions | allocation plan, CDC availability, credit status. |
| Pick old stock / investigate FEFO | CFA supervisor / RDM | Weekly | frozen lots, newer-batch movement, block date | WMS pick/override log, physical stock confirmation. |
| Return to CDC | Head SC after RDM request | Exception | donor/recipient/lead-time context | approved STN/STO/e-way-bill workflow. |

## Business decisions that were good

- **[PRIOR ANALYSIS]** Rejecting a stockist-level “overstock” predictor built only from primary sales was intellectually honest. The supplied back-test says it did not predict returns; the absence of secondary data is a constraint, not an invitation to invent precision.
- **[PRIOR ANALYSIS]** Using a single graph with three owner views is defensible for a case: it demonstrates shared data/rules while keeping decisions distinct.
- **[INDEPENDENT REVIEW]** Treating “needs a person” as a desirable controlled outcome is appropriate in a domain where an incorrect credit note has commercial/tax consequences.

## Business decisions that need reframing

| Current/project framing | Why it is risky | Better wording |
|---|---|---|
| “₹3.8 crore scheme loss” | Implies causality and recoverability. | “Historical association suggests up to ₹3.79 crore/year of excess expiry exposure under stated counterfactual assumptions.” |
| “₹5.15 crore lost sales” | Cancelled orders may be re-ordered or credit-blocked. | “₹5.15 crore PTS value of unsupplied lines outside scheme windows; permanent loss not yet measured.” |
| “Kolkata FEFO breach proves liability” | WMS logs/change-control evidence are absent. | “High-priority FEFO-control exception requiring WMS/contract evidence.” |
| “Approve” claim result | Can be misunderstood as an automatic CN. | “Policy recommendation: eligible subject to named-person verification and approval.” |

## Immediate discovery actions

1. Recompute three headline monetary figures from raw records with a second method and preserve row samples.
2. Obtain the 18 requested source sets/questions in report 11, prioritising allocation, WMS, credit blocks, claims approvals, and destruction/write-off evidence.
3. Run a facilitated decision workshop with CFO/NSM/Head SC/Controller: agree category definitions and no-double-count rules before any ROI claim.
4. Define the live demo around a claim that safely ends in `NEEDS A PERSON`, a claim that is deterministically rejected, and one approved/eligible recommendation with evidence.

