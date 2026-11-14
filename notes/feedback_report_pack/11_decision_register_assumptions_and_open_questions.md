# Decision register, assumptions, and open questions

> **Fictional-case disclaimer.** This register records decisions for a fictional case only. It does not authorize real financial, supply-chain, or customer action.

## Decision register

| ID | Decision | Status | Evidence basis | Owner | Next action |
|---|---|---|---|---|---|
| DR-01 | Position the product as evidence-first decision support, not forecast replacement. | Recommended | Stable MAPE claim + allocation/scheme/FEFO/control evidence; CDC/forecast data missing. | Sponsor | Approve scoped pilot charter. |
| DR-02 | Claims triage is the primary demo vertical slice. | Recommended | Frequent named user, deterministic policy, strong check-set fit. | Controller | Confirm final decision states and evidence workflow. |
| DR-03 | Stock and scheme views remain advisory only. | Required | Static data, incomplete SSS/MOQ/cap/CDC/WMS information. | Head SC / NSM | Relabel UI and define required inputs. |
| DR-04 | Human owner retains CN, scheme, return-to-CDC, and write-off authority. | Required by case | Charter/policy/contract. | Functional owners | Implement approval/override record. |
| DR-05 | Do not make an aggregate ROI claim. | Required | Different benefit categories overlap and have different recovery bases. | CFO/Finance | Adopt benefits ledger. |
| DR-06 | Rotate exposed API key before any further use/share. | Required | Populated `.env` exists in archive. | Delivery owner | Complete SEC-01. |
| DR-07 | Do not deserialize supplied pickle artifacts. | Required for review safety | Untrusted serialized inputs. | Technical owner | Recompute from source/scripts in controlled environment. |
| DR-08 | Do not claim policy compliance from `CAN RUN`. | Required | Current scheme view does not establish all policy inputs/approvals. | NSM/Product owner | Complete COD-01. |
| DR-09 | Use a data-versioned, independently labelled check set as release gate. | Required | Current stored output/self-report is not independently reproducible evidence. | QA/Controller | Complete REL-02. |

## Assumption register

| ID | Assumption | Current status | Risk if wrong | Validation needed |
|---|---|---|---|---|
| A-01 | Cancelled/unsupplied lines represent stock shortage. | Open | Overstates allocation opportunity if credit blocks/reorders explain cases. | Credit-block flags, stock-at-order time, re-order linkage. |
| A-02 | Scheme/non-scheme rate gap estimates incremental scheme effect. | Open | Confounding and overstated savings. | Stratified/matched cohort and prospective intervention. |
| A-03 | Frozen snapshot quantities indicate FEFO breach/at-risk loss. | Open | May miss legitimate holds/location aggregation. | WMS pick/override and physical stock/destruction evidence. |
| A-04 | Master PTS is proper valuation for historic claims. | Open | Policy says PTS on claim date; source prices may be restated. | Historical price/change records. |
| A-05 | Case transcript translations accurately represent audio. | Open | Misstates stakeholder evidence. | Replay/transcribe relevant recordings independently. |
| A-06 | No-invoice claims since Apr 2025 had ledger + written AM approval. | Not evidenced | Incorrectly labels valid claims as leakage. | Approval/ledger records and workflow sample. |
| A-07 | Historical cached email outputs reflect current code/model/data. | Unproven | Misleading demo/test claim. | Re-run under clean pinned release. |
| A-08 | Existing 20 labels are independently hand-agreed. | Unproven | Evaluation is circular. | Blind second reviewer label process. |

## Priority source requests / open questions

| # | Question / artifact | Why it matters | Owner to ask |
|---:|---|---|---|
| 1 | FY25/current allocation shares and change history | Proves/matures allocation hypothesis. | Demand Planning |
| 2 | CDC-to-CFA shipment history and CDC availability | Separates allocation/receipt constraint from demand. | Supply Chain |
| 3 | WMS go-live/change-control, batch-pick/override logs | Proves/repairs FEFO exception. | CFA/Distribution/IT |
| 4 | Physical stock, destruction certificates, write-offs by batch | Converts risk into actual inventory financial outcome. | CFA/Finance |
| 5 | Pre-Oct-2023 batch archive | Enables validation of archived-batch claims. | ERP/Data owner |
| 6 | Historical PTS/price revision evidence | Correct valuation on claim date. | Commercial Finance |
| 7 | Meaning/reasons for pending and partial credits | Avoids false leakage/recovery claims. | Controller |
| 8 | Resubmission identity/linking rules | Enhances duplicate controls. | Claims/CFA |
| 9 | Ledger + written AM approval evidence | Validates policy route for no-invoice claims. | Controller / Area Management |
| 10 | Incentive-plan terms and target mechanics | Tests channel-stuffing mechanism. | Sales HR/NSM |
| 11 | December circular/approval timing | Defines decision moment and prospective experiment. | Sales Ops/CFO |
| 12 | Sub-stockist claim/right-to-return handling | Resolves policy/ownership issue. | Commercial Finance/Legal |
| 13 | QBR fill-rate/cancellation definition | Confirms calculation scope. | Finance/Operations |
| 14 | Identify “Sandeep ji” and “Sharma ji” | Clarifies accountability in voice evidence. | Field leadership |
| 15 | Return-to-CDC cost and two historical cases | Supports transfer-versus-destroy evaluation. | Head SC |
| 16 | C&F handling fee and remedy history | Sizes contractual service remedies. | Supply Chain/Legal |
| 17 | Credit-block flags in unsupplied lines | Critical confounder for service claims. | Credit/Operations |
| 18 | Wrong-credit recovery mechanism | Separates recovered cash from prevention. | Controller |

## Decision log template for future changes

```markdown
### DR-XXX - <short decision>
- Date / owner:
- Status: proposed | accepted | rejected | replaced
- Problem and decision:
- Source facts (file/section/rows):
- Prior analysis used, if any:
- Assumptions / inferences:
- Alternatives considered:
- Risk and rollback:
- Implementation locations / test IDs:
- Approval / review evidence:
- Outcome / next review date:
```

## Required decision gates before scaling

1. **Data gate:** owners supply/reconcile priority source data or formally accept the resulting scope limitation.
2. **Policy gate:** Controller/NSM/Head SC approve every implemented rule, analytic threshold, and human state.
3. **Security gate:** secret hygiene, access model, audit/retention, vendor/model review, and incident runbook approved.
4. **Evaluation gate:** independent check-set results and false-approval threshold accepted.
5. **Benefit gate:** Finance agrees baseline, counterfactual, attribution, no-double-count, and realization review.

