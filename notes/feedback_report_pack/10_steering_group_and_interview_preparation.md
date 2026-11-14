# Steering-group and interview preparation

> **Fictional-case disclaimer.** The panel members and scenario are fictional teaching-case constructs.

## Recommended 12-minute narrative

| Time | Slide | Message | Evidence to show |
|---:|---|---|---|
| 0:00–1:00 | 1. Decision ask | Approve a controlled decision-support pilot, not a generic forecast replacement. | Scope, named owners, “recommendation only.” |
| 1:00–2:30 | 2. Case symptom | Claims up, fill down, local short/long condition. | QBR + independently reconciled Q1 numbers. |
| 2:30–4:00 | 3. What discovery changed | Schemes/allocation/FEFO/claims controls are stronger drivers than stable national MAPE. | Evidence hierarchy; state data gaps. |
| 4:00–5:00 | 4. Money correctly classified | Separate leakage, FOC, service opportunity, inventory risk, and backlog. | Benefits ledger / no-double-count graphic. |
| 5:00–6:00 | 5. Users and decisions | Controller, NSM/CFO, Head SC/RDM; each keeps decision rights. | Decision matrix. |
| 6:00–7:00 | 6. Architecture | Code rules; model only extracts/explains; evidence and safe fallback. | Small graph diagram. |
| 7:00–10:00 | 7–9. Live demo | One reject, one needs-person, one eligible recommendation, then stock/scheme limitation. | File rows, clause, owner, limitation. |
| 10:00–11:00 | 10. Risks and controls | Secret remediated; tests/check-set; missing WMS/allocation data; no write-back. | Release gates. |
| 11:00–12:00 | 11–12. Ask and roadmap | Approve data/owners for 90-day controlled pilot. | Specific asks, dates, success measures. |

## The one-sentence thesis

“The case does not yet prove that national forecasting is the main problem; it does show that policy-governed claims, scheme risk, allocation exceptions, and FEFO execution can be made visible and safer through a human-owned, evidence-first decision-support pilot.”

## Demo script

1. Start with the data-as-of date and “fictional case / recommendation only” banner.
2. Run a late/out-of-window claim. Show original source/evidence, policy clause, `REJECT`, and the named human owner.
3. Run an ambiguous/no-invoice or archived-batch claim. Highlight that the correct result is `NEEDS A PERSON`, not an invented answer.
4. Run a policy-eligible claim. Say it is not an auto-credit: physical verification/ledger/approval still occurs.
5. Show stock at risk. Explain frozen/zero-stock signal and direct-transfer/CDC constraints.
6. Show scheme view. Explicitly say it is a SKU×CFA risk view, not a stockist-level compliance or circular approval engine.
7. End on evidence, limits, and asks—not an inflated ROI figure.

## Likely panel challenges and concise answers

| Persona | Challenge | Suggested response |
|---|---|---|
| CFO | “Why did you not build my forecast tool?” | “Forecast accuracy is reported stable in the supplied case while service/returns worsen; the strongest current levers are allocation, scheme exposure, FEFO and claim controls. We preserve a forecast evaluation once CDC/allocation data is available.” |
| CFO | “How much will this save?” | “We separate exposure from realized savings. The proposed pilot tracks prevented unsupported credits, service recovery, and at-risk inventory without double counting; Finance validates realized benefit.” |
| NSM | “You are asking me to stop schemes?” | “No. The product identifies evidence-backed risk and preserves a documented commercial override. It does not claim stockist-level 2.5-month compliance without SSS.” |
| Head SC | “Why should I trust a static snapshot?” | “You should not act on it alone. It is a prioritisation signal; the controlled pilot needs WMS/physical evidence, current allocation, and the existing approval workflow.” |
| Controller | “Can this approve a CN?” | “No. It produces a policy recommendation plus evidence. Physical verification, ledger/AM evidence, and the named Finance approver remain mandatory.” |
| CTO | “Why an LLM at all?” | “Only to turn messy multilingual email into a schema and explain an already-determined result. Rules, joins, values, and routing remain deterministic; model failure safely routes to a person.” |
| CTO | “Is it secure?” | “The current code is a demo and was not ready to deploy as supplied; the packaged secret must be rotated. Auth, audit, input controls, data governance, and release gates are prerequisites for a controlled pilot.” |

## Evidence discipline in the room

- Say “the supplied discovery estimates” for project-note calculations not independently re-executed.
- Say “PTS value of unsupplied lines” rather than “lost revenue/profit.”
- Say “at-risk inventory” rather than “avoided write-off” until movement/destruction evidence exists.
- Say “association” rather than “scheme-caused,” unless a controlled/prospective study supports causality.
- Be explicit that actual FY27 Q2 FOC (2.817% in cleaned data) differs from the August draft’s expected 4.1%.
- Never show the actual API key or claim actual Pfizer involvement.

## Interview questions for analysis/coding agents

### Ask the analyst

1. Show how Q1 FY27 fill reconciles and why free packs are subtracted.
2. Which figures are raw facts, prior analysis, and inference?
3. What overlaps exist among schemes, short RSL, claims, and frozen stock?
4. Which missing source changes the allocation conclusion most?

### Ask the coding agent

1. Walk the email through `read_email -> verify_form -> check_lines -> explain` and name where the model loses authority.
2. Explain a batch typo, a valid-but-unmatched invoice, and a no-invoice post-policy claim.
3. Explain why the app does not automatically raise a credit note.
4. Identify which thresholds are policy versus analytical assumptions and show their tests.
5. Describe behavior if the provider is unavailable or prompt-injected.

## Presentation readiness checklist

- [ ] Key rotated and package clean.
- [ ] Exact test/check-set results verified, recorded, and reproducible.
- [ ] All monetary statements use correct category and evidence label.
- [ ] One awkward `NEEDS A PERSON` case rehearsed.
- [ ] Scheme limitation and data gaps presented proactively.
- [ ] Demo is private, mobile-tested, and has an offline/recorded contingency.
- [ ] Every presenter can explain source, rule, owner, and limitation for each screen.

