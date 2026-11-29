# 11 — Central Source-to-Understanding Traceability Matrix

Labels and source keys: see [README](README.md).

Use this file to challenge any statement in the guide. Find the concept or claim, read its type, follow the
sources. "Relation" says whether multiple sources **reinforce**, **contradict** or **add context** to each other.
"Guide" points to where it is explained. Brought up to date on 16 Nov 2026 (rows A24, B7, B10, B11, B24, B25 and
table D); the pack-based rows did not need changing.

---

## A. Business facts (the channel, rules and scale)

| # | Statement | Type | Primary source | Corroborating source(s) | Relation | Guide |
|---|---|---|---|---|---|---|
| A1 | Channel: plant → CDC Bhiwandi → 6 C&Fs → 156 stockists → chemists → patient; claims flow back | FACT | D1 §3 p.2 | RG p.2; PB p.3 | Reinforce | 02 §1 |
| A2 | Scope: GM, 36 SKUs, 7 TAs; hospital, tenders, vaccines, exports excluded | FACT | D1 §2.1 p.1 | D2 §1 p.1; `sku_master.csv` | Reinforce | 01 §2 |
| A3 | ~₹200 cr primary a year | FACT | PB p.3 | D6 §1 (₹51.36 cr Q1 FY27); F01 (₹204.1 cr FY26) | Reinforce | 01 §2 |
| A4 | Secondary sales invisible; no SSS; DMS stopped; AWACS market-level only | FACT | D1 §3 p.2 | D2 §4.5 note; D4 §3; RG p.3 | Reinforce | 02 §2 |
| A5 | C&F is a service provider; title stays with company until invoiced | FACT | D3 §1.2 p.1 | D1 §3 p.2 | Reinforce | 02 §1 |
| A6 | MRP → PTR (20%) → PTS (10%); PTS is valuation basis | FACT | D2 §2.2–2.3 p.1–2; Ann. A p.5 | D1 §5.1 p.3 | Reinforce | 02 §4 |
| A7 | Credit 30 days; credit block; CN adjusted against balance | FACT | D2 §3 p.2 | — | — | 02 §5 |
| A8 | Schemes: QS Tier A 10+2, Tier B 10+1, 22nd to month-end, MOQ 1.5×, cap 3%, stock norm 2.5 months | FACT | D2 §4 p.2–3; Ann. B p.5–6 | IB-11; D4 §3 | Reinforce | 02 §6 |
| A9 | Only QS issued since 15 Nov 2024 | FACT | D2 §4.2 p.2 | D2 rev. 4.1 | Reinforce | 02 §6 |
| A10 | Return kinds and windows (NE −90 to 0 days; expired 0 to +90; breakage/short 7 days from invoice) | FACT | D2 §5.2 p.3 | D3 Sch 2 §2.6 | Reinforce | 02 §7 |
| A11 | Valid claim: signed form, original invoice, goods with challan + LR; no-invoice route since 01 Apr 2025 | FACT | D2 §5.3–5.4 p.3 | D2 rev. 4.2 p.1 | Reinforce | 02 §7 |
| A12 | Quantity ≤ invoiced to that stockist incl. free | FACT | D2 §5.5 p.3 | — | — | 02 §7 |
| A13 | Claim process: log, check, search register, verify in 10 days, CN in 30 days, destroy monthly | FACT | D2 §5.6 p.4 | D3 Sch 2 §2.6–2.7 p.3–4 | Reinforce | 02 §7 |
| A14 | ₹45 fee per claim line to C&F | FACT | D3 §5.1 p.2 | — | — | 02 §7 |
| A15 | Monthly replenishment: national forecast × allocation share; 2 months cover; ≤ 1.2 per shipment | FACT | D3 Sch 2 §2.2 p.3 | D4 §6 | Reinforce | 02 §8 |
| A16 | No back orders; short lines cancelled | FACT | D3 Sch 2 §2.4 p.3 | D1 §5.4 (blank batch = not supplied) | Reinforce | 02 §8 |
| A17 | No C&F-to-C&F transfer; return to CDC 10–14 days, Head SC approval | FACT | D3 §6.4 p.2; Sch 2 §2.5 p.3 | D4 §2 ("two weeks, three approvals") | Reinforce | 02 §8 |
| A18 | FEFO mandatory; < 60 days blocked; ≥ 60% RSL at invoice | FACT | D3 §6.3 p.2; Sch 2 §2.3; D2 §7 p.4 | — | Add context (tension, B14) | 02 §8 |
| A19 | WMS change needs 30 days' notice + company confirmation of batch rules | FACT | D3 §4.3 p.2 | — | — | 07 VN6 |
| A20 | Seasonality by TA | FACT | D1 §2.1 p.1 | VN1, VN2 (monsoon) | Reinforce | 02 §9 |
| A21 | Incentive plan linked to quarterly primary since Q3 FY25 | FACT | D6 §4 p.2 | VN3 ("only on 100% primary"); D6 §5 Item 1 | Reinforce | 02 §6 |
| A22 | CN is a tax document reported to IRP | FACT | D1 §5 p.3; PB p.3 | D4 §4 ("IRN, GSTR-1") | Reinforce | 02 §7 |
| A23 | Charter: read-only; owners decide; tool recommends; every figure traceable | FACT | D1 §6 p.4 | PB p.6 | Reinforce | 01 §4 |
| A24 | Regulatory meanings (DPCO, Schedule H1, Ind AS 115, GST) | BACKGROUND | — (cited by number in D1 §3.1, D2) | — | Unverified, except two rules read at source on 15 Nov 2026: Drugs Rules 1945 r.65(17) and CBIC Circular 72/46/2018-GST (decision D133). CGST s.34(2), the GST rate on medicines, DPCO and AIOCD norms are still not read at source | 02 §10 |

## B. Findings and interpretations

| # | Statement | Type | Sources | Relation | Guide |
|---|---|---|---|---|---|
| B1 | Expiry claims rose from 0.64% (Q2 FY25) to 2.75% (Q1 FY27); 3.34% in Q2 FY27 | FACT + DATA | D6 §1–2; F01 §2 | Reinforce (CFO's "about 3%") | 01 §3 |
| B2 | Fill rate fell 99.5% → ~91% | FACT + DATA | D6 §1; F01 §1 (90.85%) | Reinforce | 01 §3 |
| B3 | Data reconciles to QBR on 7 measures, all 5 quarters | DATA | F01 §1; decision D18 | — | 04 |
| B4 | The more of a batch is bought on scheme, the more returns: about ₹10 per ₹100 supplied on scheme (Tier A 1.8% → 10.1%); replaces "~4× (Tier A 7.0% vs 1.8%)", D483 | DATA | F01 Problem 1 and 29 Nov; `discovery/13_scheme_dose_response.py` | Reinforced by D6 §2, IB-25, VN2, VN3 | 08 S1 |
| B5 | About two-thirds of last year's expiry claims (₹3.6 cr of ₹5.41 cr) are the extra on scheme buying (replaces 91%, D484) | DATA | F01, 29 Nov; `discovery/13_scheme_dose_response.py` | — | 08 S10 |
| B6 | Free goods above cap 7 of last 8 quarters; FY27 Q2 2.817% | DATA | F01 §7.1 | Reinforces D6 §2, IB-12; corrects IB-11 reading (4.1% was a forecast) | 06 IB-11 |
| B7 | ~₹9.8 cr still to come back on stock bought partly on scheme (extrapolation): a possible exposure, not a booked liability (was ₹8.5 cr; re-based by D487) | DATA | F01 Problem 1; decisions D25, D210, D487 | Adds to D6 §5 Item 1 ("Nobody had an estimate") | 05 §1 |
| B8 | Lucknow 20 of 36 SKUs at zero, 31 Jul 2026 | FACT + DATA | IB-16; F01 Problem 2 | Exact match | 06 IB-16 |
| B9 | Lucknow share of stock 15.5% → 3.4%; Kolkata 18.7% → 30.2% | DATA | F01 Problem 2 | Reinforces D4 §2, VN5, IB-03 | 08 S2 |
| B10 | ₹5.15 cr/yr unsupplied outside scheme windows: an opportunity, not a confirmed loss | DATA | F01 Problem 2; decisions D26, D211 | — | 08 S2 |
| B11 | Kolkata wrong-batch lines a quarter to two-thirds (28–67%, depending on how it is counted; replaces "51–67%", D368, D511); 41 frozen lots ₹59.9 lakh (an exposure at full PTS value; ₹6.0 lakh blocked by Mar 2027, ₹43.0 lakh by Sep 2027); the first lots' last pick day is 30 Jan 2027 (expiry − 60; blocked from the next day, decision D239) | DATA | F01 Problem 4; decision D212 | Reinforces VN6; contradicts D3 p.4 (FEFO Yes), D4 §2, D4 §5 | 08 S3 |
| B12 | Short-dated dispatch: 4,866 lines (₹23.9 cr) under 60% RSL | DATA | F01 Problem 3 | Reinforces IB-01; context to D4 §3 | 08 S6 |
| B13 | Stockist-level overstock estimate does not predict returns | DATA | F01 §6; decision D38 | Contradicts the premise of Arjun's ask [D4 §3] | 05 §3 |
| B14 | FEFO and 60% RSL rules can conflict | INTERP | D3 §6.3 vs D2 §7.1; N00 §13 item 11 | — | 02 §8 |
| B15 | Confirmed duplicate CLM-2605-04488 (rows 3269, 3596) | FACT + DATA | IB-06, IB-07; F01 Problem 5 | Reinforce | 08 S4 |
| B16 | Clear-cut leakage ₹21–23 lakh/yr; no-invoice ₹66 lakh/yr | DATA | F01 Problem 5 | Adds size to D4 §4, IB-15, IB-21 | 08 S4–S5 |
| B17 | CN mean 45.2 days; 360 pending ₹95.95 lakh | DATA | F01 Problem 6, §7.4 | Reinforces D6 §1, D4 §4, IB-21 | 08 S7 |
| B18 | Breakage ₹8 lakh in 30 months — not material | FACT + DATA | D6 §2; F01 Problem 7 | Contradicts D4 §4, D4 §5 emphasis | 08 S9 |
| B19 | Forecast error flat ~14% | FACT (spoken) | VN5 | Contradicts D1 App. A diagnosis | 08 S10 |
| B20 | Forecasting tool would recover little | INTERP | decision D1; F01 §3 | — | 01 §5 |
| B21 | Primary ahead of prescriptions on Tier A | FACT | D6 §2 p.2 | Contradicts D4 §3 ("Rx support… is there") | 05 §3 |
| B22 | "Company takes it back" used to sell schemes | FACT (spoken / written) | VN3; IB-25 | Reinforce each other | 07 VN3 |
| B23 | Root-cause chain: incentive → push billing → take-back → expiry | INTERP | D6 §4, §1.1; VN3; IB-25; F01 Problem 1 | — | 09 §3 |
| B24 | Scheme stock returns ₹3.6 cr/yr (₹3.4–3.9 cr) above the normal rate: about ₹10 per ₹100 supplied on scheme, one method (rate against share bought on scheme, per stockist-batch), an association, not proof of cause. Quarter-end buying without a scheme adds about a quarter as much. Replaces ₹2.1–3.8 cr (D207–D209), which replaced the single ₹3.8 cr | DATA + INTERP | F01 Problem 1 and its 29 Nov sections; `discovery/13_scheme_dose_response.py`; decisions D483–D487 | Adds a caveat to B4 | 10 §2 |
| B25 | Free goods ₹6.63 cr in the last four quarters is their value at PTS, not their cost to the company | DATA | F01 Problem 1 ("Free goods"); decision D230 | — | 10 §2 |

## C. Stakeholder statements (who said what, where)

| # | Who | Statement (short) | Source | Type | Meaning (INTERP) | Implication |
|---|---|---|---|---|---|---|
| C1 | Rohan | "short and long at the same time" = forecast wrong | D1 App. A; D4 §1; D6 §5 | FACT | His diagnosis | Must be answered with evidence (R-CFO-3) |
| C2 | Rohan | "If the data says they are hurting us, show me" | D4 §1 | FACT | Open to scheme change | Lead with scheme evidence |
| C3 | Rohan | "Approved, last time… expiry impact before December" | IB-13 | FACT | Decision deadline | R-CFO-1 |
| C4 | Rohan | Success = claims % back towards 1% | D4 §1 | FACT | His KPI | R-CFO-2 |
| C5 | Kavita | QS spike "is not demand" | D4 §2 | FACT | Schemes distort planning | Ally on S1 |
| C6 | Kavita | "I think we rolled them forward" | D4 §2 | FACT | Allocation stale | S2 |
| C7 | Kavita | Hooghly "KPIs are the best" | D4 §2 | FACT | Trusts self-report | Contradicted (B11) |
| C8 | Kavita | "not another forecast… where the stock is going to expire" | D4 §2 | FACT | Her ask | R-SC-1 |
| C9 | Arjun | "Schemes are not the problem" | D4 §3 | FACT | Defensive | Contradicted (B4, B21, B22) |
| C10 | Arjun | "Expiry is a supply chain problem" | D4 §3 | FACT | Deflection, partly true | B12; contradicted by B5 |
| C11 | Arjun | Lucknow "always empty" | D4 §3 | FACT | Real grievance | Reinforced (B8) |
| C12 | Arjun | Show RSMs overstocked stockists | D4 §3 | FACT | His ask | Not feasible honestly (B13) |
| C13 | Neha | No time to check billing history | D4 §4 | FACT | Control gap | R-FIN-1 |
| C14 | Neha | Approvals = email saying "approved" | D4 §4 | FACT | §5.4 rubber stamp | Reinforced by IB-15 |
| C15 | Neha | Breakage = transporter problem | D4 §4 | FACT | — | Contradicted on size (B18) |
| C16 | Neha | "checks a claim before it reaches my team" | D4 §4 | FACT | Her ask | Claim check |
| C17 | Subhajit | East demand down since ~Oct 2025 | D4 §5 | FACT | — | Reinforced by D6 §2, F01 |
| C18 | Subhajit | "not seen any problem on dispatch" | D4 §5 | FACT | Unaware | Contradicted by VN6 (addressed to him) |
| C19 | Subhajit | "which batches I will have to destroy" | D4 §5 | FACT | His ask | R-SC-1 |
| C20 | Vaishali | Allocation tab "standard" | D4 §6 | FACT | Public line | Contradicted by her own VN5 |
| C21 | Vaishali | MAPE ~14%, same band; tab still FY25 | VN5 | FACT (spoken) | Private candour | B19, C6 |
| C22 | Vaishali | "If AI can predict the scheme spike, I am happy" | D4 §6 | FACT | — | INTERP: plans for stuffing |
| C23 | Tiwari | 20 of 36 at zero; third request | IB-16 | FACT | — | Exact (B8) |
| C24 | Malhotra | Re-verified physically; "advise how to recover" | IB-07 | FACT | Register search skipped | S4; OPEN Q18 |
| C25 | Kiran | 100% or zero; push billing; "company takes it back" | VN3 | FACT (spoken) | Root mechanism | B22, B23 |
| C26 | Tapasi | Front rack; old lots since March; block by Jan–Feb; Phase 2 in January | VN6 | FACT (spoken) | FEFO broken | B11 |
| C27 | Gupta | "We need stock, not schemes" | VN1 | FACT (spoken) | — | S1, S2 |
| C28 | Gurpreet | 2–3 months of Monte-LC; no Amox-Clav | VN2 | FACT (spoken) | Long and short at once at one stockist | S1, S2 |
| C29 | Srinivas | C&F told them to resend; AM approves by phone | VN4 | FACT (spoken) | Duplicate risk; weak §5.4 | S4, S5 |
| C30 | Om Distributors | "do not put B-complex in our December offer" | IB-25 | FACT | Stockist refuses scheme | S1, S8 |

## D. Requirements → evidence → solution

| Req | Evidence | Solution element | Decision |
|---|---|---|---|
| R-G1–R-G3 | PB p.6 | Evidence rows on every result; `config.py` clauses; check set (20 case records, 20/20 on 16 Nov; 3 of 20 re-agreed independently at that date, replaced by 10 of 20 in the deliverables and 11 of 20 recorded in notes/01 (g) on 29 Nov, D511) | D10, D51, D75, D216, D233 |
| R-G4 | D1 §6 | Recommend only; decision owner named on each result; closing note may not say "decided" | D36, D41, D204, D217 |
| R-G10 | BG p.8 ("no log-in"); PB p.4, p.6 (corrected from "PB per D127", decision D319) | Live URL, demo sign-in with no password | D127, D187, D191 |
| R-G5, R-G6 | PB p.3–5 | One graph; model reads/explains only | D35, D43, D44 |
| R-G7 | D1 §5.7; EML-017 | Untrusted text handling | D50 |
| R-CFO-1, R-NSM-1 | IB-13; D4 §1, §3 | Scheme outlook | D73, D85–D87 |
| R-NSM-3 | F01 §6 | "Not checked" list; deck explanation | D38, D39, D86 |
| R-SC-1–R-SC-3 | D4 §2, §5; VN6; D3 Sch 2 §2.5 | Stock at risk; last pick day (expiry − 60) with its clauses | D29, D74, D239, D260 |
| R-FIN-1–R-FIN-3 | D2 §5; D4 §4; IB-06–08, IB-15, IB-19, IB-21; VN4 | Claim check; claims inbox with credit-note due date and status-query answers | D59–D72, D79, D81, D240–D257, D300–D303 |
| R-FIN-4 | IB-07; VN4; EML-019–022 | Resubmission matched to its original in the register (`rules.check_resubmitted_line`); built 14 Nov 2026, replacing "not built (gap)" | D113–D122 (client confirmation still OPEN Q8; F2 open, D120) |

## E. Assumptions (not confirmed by any source)

| # | Assumption | Why we make it | What would confirm it |
|---|---|---|---|
| E1 | Voice-note file-name date = recording date | Only date available | Client / metadata |
| E2 | `.md` translations are faithful to the audio | Not spot-checked | Native-speaker check of the audio |
| E3 | "WA" = WhatsApp audio, "CALL_REC" = phone recording | File naming convention | Client |
| E4 | Kiran and Naveen are field sales in AP/Telangana | Content (Deccan C&F, Guntur) | Client |
| E5 | A blank batch on a sales line means "no stock", not "credit block" | Pack says "line not supplied" only | OPEN Q17 |
| E6 | PTS in the extract is the PTS "in force" for valuation | PTS constant for 30 months | OPEN Q6 |
| E7 | Return rates measured on matured batches apply to stock still in trade | Needed for the ₹9.8 cr extrapolation (was ₹8.5 cr; D487) | Time (decision D25 calls it an extrapolation) |
| E8 | Share of unsupplied orders permanently lost | Not knowable from data | OPEN; stated openly (decision D27) |

## F. Open questions — see [file 12](12_conflicts_gaps_and_open_questions.md) §3 (Q1–Q24).
