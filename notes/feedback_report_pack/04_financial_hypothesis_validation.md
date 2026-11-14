# Financial hypothesis validation

> **Fictional-case disclaimer.** Financial figures in this report apply only to the fictional teaching case. They are not Pfizer financial information or forecasts.

## Financial discipline: do not make a single total

**[INDEPENDENT REVIEW]** The case contains five different money concepts. They must not be summed as ROI:

| Category | Example | What it means | Can it be booked as savings now? |
|---|---|---|---|
| Direct paid leakage | duplicate/late/out-of-policy credits | Historic cash/credit issued | Only after confirming policy, recovery route, and no overlap. |
| Preventable future exposure | rules that should stop an ineligible claim | Potential avoided credit | Needs measured intervention/control group. |
| FOC/trade spend | free-goods value/cap breach | Gross-to-net cost | Only the avoidable portion is a benefit. |
| Revenue/service opportunity | cancelled or unsupplied order value | PTS order value, not margin | Needs re-order/conversion and cost-to-serve evidence. |
| Inventory-at-risk | frozen/short-dated stock | Potential write-off / recovery risk | Requires sell-through, destruction, and contractual recovery evidence. |

## Recomputed core control metrics

| Metric | Result | Evidence label | Interpretation |
|---|---:|---|---|
| Q1 FY27 primary sales | ₹51.3572 crore | **[INDEPENDENT REVIEW]** | Reconciles to QBR’s ₹51.36 crore after rounding. |
| Q1 FY27 FOC % | 3.690% | **[INDEPENDENT REVIEW]** | Reconciles to QBR. Exceeds 3% policy cap for that quarter. |
| Q1 FY27 fill | 90.848% | **[INDEPENDENT REVIEW]** | Uses order-line formula that accounts for free packs. |
| FY27 Q2 primary | ₹50.2791 crore | **[INDEPENDENT REVIEW]** | Current data through 30 Sep 2026. |
| FY27 Q2 FOC % | 2.817% | **[INDEPENDENT REVIEW]** | Actual is below cap; distinguish it from the 4.1% draft forecast in the inbox. |
| Last-12-month unsupplied line value | ₹33.3096 crore | **[INDEPENDENT REVIEW]** | Gross PTS order-value opportunity, not lost profit. |
| Of that, outside scheme windows | ₹5.1485 crore | **[INDEPENDENT REVIEW]** | Better service/allocation exposure candidate, still not confirmed lost sales. |
| Latest N02 zero-SKU count | 23 of 36 | **[INDEPENDENT REVIEW]** | Strong placement/service signal. |
| Latest N02 vs E01 cover | 0.32 vs 3.31 months | **[INDEPENDENT REVIEW]** | Value-weighted on latest snapshot. |
| Pending claims | 360; ₹94.37 lakh stated-claim value | **[INDEPENDENT REVIEW]** | Backlog/working-capital exposure, not a confirmed saving. |
| Mean credited TAT | 45.18 days; 75.75% over 30 | **[INDEPENDENT REVIEW]** | Breaches the case policy/service expectation. |

## Review of the project’s financial hypotheses

### H1 - claims leakage

**[PRIOR ANALYSIS]** The discovery notes estimate about ₹21–23 lakh/year of “clear-cut” leakage and about ₹66 lakh/year requiring a person, based on policy-rule failures. The source notes correctly warn that many no-invoice cases and archived batches cannot be automatically rejected.

**[INDEPENDENT REVIEW]** The direction is credible because the case has 360 pending claims, resubmission evidence, weak approvals, and a documented duplicate. But the direct benefit must be broken into:

1. **Historic recovery opportunity** - already credited items with an agreed recovery mechanism.
2. **Prevented future ineligible credit** - only the share caught because the tool changed a decision.
3. **Productivity/service benefit** - faster correct handling, reduced rework/resubmission, and cash-release proxy.

Do not count the same claim under duplicate, quantity, and window categories; apply a first-failing-rule hierarchy and keep claim IDs for de-duplication. Do not call no-invoice claims “leakage”: policy permits a ledger + written AM approval route after 1 Apr 2025.

### H2 - scheme-driven returns and FOC

**[PRIOR ANALYSIS]** The project’s strongest number is ₹3.79 crore/year excess expiry returns based on scheme vs non-scheme return rates, tier-by-tier. It also identifies ₹6.63 crore FOC in the last four quarters and ₹1.60 crore above-cap FOC in FY26.

**[INDEPENDENT REVIEW]** This is a valuable historical risk estimate, not a causal effect. Scheme and non-scheme purchases may differ by SKU, shelf life, season, location, customer, and demand. The discovery itself helps by showing shelf life is also predictive; that means “scheme effect” should be reported after stratifying or matching by SKU, shelf-life band, territory, and cohort, not only as an unadjusted rate gap.

**Minimum validation design:**

- Define a cohort at stockist×SKU×batch with known scheme exposure.
- Restrict to maturities whose full claim window is observable.
- Compare within SKU/tier, shelf-life band, CFA, and quarter.
- Cap returns at supplied quantity and remove export duplicates.
- Show count, supplied value, return value, and confidence/sensitivity range.
- Call the result “incremental exposure under historical association,” then prove benefit prospectively through a controlled circular/override log.

### H3 - allocation / short supply

**[PRIOR ANALYSIS]** The project calls ₹5.15 crore of unsupplied lines outside scheme windows “cleaner” than the ₹33.3 crore all-window value.

**[INDEPENDENT REVIEW]** That is a good narrowing, but still represents PTS order value. It can include credit blocks, partial substitution, reorders, and delayed fulfillment. A defensible benefit model needs:

`benefit = cancelled PTS × observed non-reorder rate × gross-margin/ contribution factor - transfer / handling / service costs`

The pack lacks re-order linkage, credit blocks, CDC inventory, transfer cost, and margin. Until obtained, report only service/value exposure. The data does strongly justify an allocation-review experiment because latest cover is sharply uneven and the FY25 allocation-review gap is directly reported.

### H4/H5 - frozen stock and short residual shelf life

**[PRIOR ANALYSIS]** The discovery identifies about ₹60 lakh frozen stock in Kolkata and estimates short-RSL-associated extra returns, while also saying these categories overlap with scheme returns.

**[INDEPENDENT REVIEW]** Use inventory-at-risk, not savings, until physical/WMS validation. A stock lot can be frozen in snapshots for a benign reason, and a later-expiry dispatch can have a logged, permissible override. The defensible future measure is:

`avoidance = baseline write-offs for matched risk cohort - write-offs after FEFO-control intervention`

Require WMS pick/override evidence, physical stock confirmation, blocked date, and actual destruction/write-off record. Do not claim a contractual recovery without legal/contract-owner confirmation.

### H6 - claims backlog

**[SOURCE FACT]** Policy says CN within 30 days; source/QBR and recomputation show roughly 45 days mean TAT. A stockist describes holding payments because a CN is pending.

**[INDEPENDENT REVIEW]** This is principally a working-capital, relationship, and operational-risk hypothesis. To quantify it, request accounts-receivable aging, payment-hold flags, credit blocks, collection cashflows, and actual claim handling time. Avoid treating the pending-claim balance as a saving: valid claims must still be paid.

## Financial validation gates

| Gate | Required evidence | Pass condition |
|---|---|---|
| Reconciliation | Raw-to-clean row counts, QBR crosswalk, source rows | Key metrics reconcile within stated rounding. |
| Causality | Cohort specification and confounder treatment | Association is not described as causal unless study supports it. |
| Recoverability | Claim IDs, status, recovery mechanism, owner sign-off | Historic recovery is separated from future prevention. |
| No double counting | Benefits ledger keys and exclusion hierarchy | One financial event maps to one primary benefit category. |
| Unit economics | Margin, re-order rate, return/transfer/destruction cost | Revenue/inventory values are not called profit/savings without inputs. |
| Intervention measurement | Before/after or treatment/control cohort | Benefits tracked after decision change, not inferred from model output. |

## Recommended benefits ledger fields

`benefit_id, category, event_id/claim_id/batch_id, baseline_period, intervention, gross_value, deduction_assumption, net_benefit_range, evidence_rows, owner, approval_status, overlap_group, realization_date`

## CFO-ready statement

“The data establishes significant channel exposure and shows that the case’s original forecast hypothesis is incomplete. The first pilot should prevent unsupported claim decisions and make scheme/allocation/FEFO exceptions visible. We will report prevented leakage, service opportunity, and inventory risk separately; a savings commitment follows only after the required operational data and an intervention measurement are in place.”

