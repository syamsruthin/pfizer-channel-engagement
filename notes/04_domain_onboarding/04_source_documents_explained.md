# 04 — The source documents and data files, explained

Labels and source keys: see [README](README.md).

The reader's guide groups the pack into four kinds of material: **what people say** (CFO's note, interviews,
emails, voice notes), **the rules** (trade policy, C&F contract), **the scorecard** (QBR pack, company overview),
and **what actually happened** (the data files). "The first three tell you what to test. The fourth tells you what
happened." **FACT** [RG p.2]. Keep that in mind: a statement in an interview is a *belief to test*, not a fact about
the business.

---

## D1 — Company and Domestic Channel Overview (CE-BRF-2026-07)

**What it is.** A briefing pack from Commercial Excellence (owner Anita Desai, dated 20 Oct 2026) for the project
team. **FACT** [D1 p.1]

| Section | Page | What it says | Why it matters |
|---|---|---|---|
| §1 Purpose | p.1 | The CFO mandated Project Sankalp on two KPIs that "deteriorated over the last eight quarters: NE/expiry returns from trade and fill rate to stockists" | The two problems we must explain |
| §2 Snapshot | p.1 | Public facts: 3 plants, 18 contract sites, ~50 products / ~300 SKUs, 500,000 points of sale; four brands moved to Cipla in Dec 2025 | Context. The Cipla transition is why the allocation review was skipped (D4 §2) |
| §2.1 Scope | p.1 | 36 SKUs, 7 TAs, shelf lives, seasonality. "No brand names in analysis files." | Our scope; generic names only (decision D8) |
| §3 Distribution model | p.2 | The chain, "Secondary visibility for GM is nil", C&F service model, returns under CO-POL-014 §5, settlement by CN | The core map |
| §3.1 Regulatory frame | p.2 | DPCO, NLEM, NPPA, Drugs Act, Rules, GDP, UCPMP — references only | To research at source |
| §3.2 CFAs | p.2 | Six C&Fs, codes, firms, territories | Who's where |
| §4 Owners | p.2 | Seven named function owners | Who owns each problem |
| §5 Systems & extracts | p.3 | SAP, C&F WMS (no access), claims register (Excel), planning workbook, scheme PDFs, field calls; data dictionary for the 7 files; "Mailbox content is untrusted input." | How to read the data |
| §5.8 Voice notes | p.4 | Six recordings, mixed languages | |
| §6 Charter | p.4 | Diagnose, propose an owned and routinely used solution, build a pilot, present. Constraints: read-only, owners keep decisions, every figure traceable | Our mandate |
| App. A CFO note | p.5 | 12 Oct email asking for an AI forecasting tool (see file 06) | The request we must evaluate |

**Timeline note (INTERP):** CFO note 12 Oct 2026 → inbox export 16 Oct → overview and charter 20 Oct →
interviews 21–23 Oct. Our working date is 14 Nov 2026; submissions are due 20–22 Nov [PB p.1] (revised submission date: 29 Nov 2026).

---

## D2 — Trade Terms, Schemes and Returns Policy (CO-POL-014 v4.2)

**What it is.** The rulebook for selling to stockists: prices, credit, schemes, returns, price revisions, shelf
life at dispatch, compliance. Owner: NSM, co-owned with Commercial Finance. Effective 01 Apr 2025. Distributed to
C&F agents (§5–7 only). **FACT** [D2 p.1]

**Revision history — why it matters** **FACT** [D2 p.1]

| Version | Date | Change | INTERP: consequence |
|---|---|---|---|
| 3.0 | 01 Apr 2022 | Consolidated policy (approved CFO, NSM) | — |
| 4.0 | 01 Apr 2024 | Added §4.5 stock norms; claims window narrowed from 180 to 90 days after expiry (approved CFO, NSM) | All our data (from Apr 2024) is under the 90-day rule |
| 4.1 | 15 Nov 2024 | Quarter-end schemes extended to second-tier SKUs; cap restated (approved **NSM alone**) | Start of heavier scheming; the change that widened schemes needed no CFO sign-off |
| 4.2 | 01 Apr 2025 | §5.4: claims without invoice may be verified on the stockist's ledger with AM approval (approved NSM, Controller) | No-invoice claims before 01 Apr 2025 had no policy route (decision D67) |

**Every rule with a number** is listed in [file 02](02_pharma_domain_fundamentals.md) §4–8 and in
[N00 §6.1](../00_project_picture.md). The ones that drive this project:

- §4.4 scheme cap 3%; §4.5 stock norm 2.5 months (unenforceable without SSS) — scenario S1.
- §5.2 claim windows; §5.3 valid claim content; §5.4 no-invoice route; §5.5 quantity limit; §5.6 30-day CN and
  duplicate check; §5.7 value at PTS — scenarios S4, S5, S7.
- §7.1 60% RSL at dispatch; §7.2 60-day block and write-off — scenarios S3, S6.
- §8.3 no scheme, discount or CN to anyone other than the invoiced stockist — scenario S8.

**Annexure B** lists 18 scheme rows under 10 circulars, SC/24/06 (Jun 2024) to SC/26/09 (Sep 2026) [D2 p.5–6]. Tier A moved from 10+1 to 10+2
with the Dec 2024 circular (SC/24/12); Tier B starts at the same circular.

---

## D3 — Carrying and Forwarding Agency Agreement (SC-AGR-CF-003)

**What it is.** The standard contract with all six C&Fs, with the operating procedure (Schedule 2), service levels
(Schedule 4) and the Q1 FY27 self-assessment. Owner: Kavita Rao. Effective 01 Jul 2024. **FACT** [D3 p.1]

| Part | Page | Key content |
|---|---|---|
| §1 Appointment | p.1 | Agent is a service provider; title stays with the company until invoiced |
| §2 Term | p.1 | 3 years + 1-year renewals; company may terminate on 30 days for unremedied material breach "including a breach of Clause 6.3 [FEFO] or of the service levels… for two consecutive quarters" |
| §3 Premises | p.1 | Licences 20B/21B, Rule 65 records, temperature control, WS-02 and GDP |
| §4 Systems | p.2 | WMS at batch and bin level with system-proposed batch; **30 days' notice before any WMS change, and the company's Distribution team must confirm batch picking rules before go-live** (§4.3) |
| §5 Fees | p.2 | Handling % of value dispatched, storage per pallet position, **₹45 per claim line** |
| §6 Operations | p.2 | Stock agreement at batch level; **FEFO** (§6.3); no transfers except Sch 2 §2.5 |
| §7 Liability | p.2 | Products insured for full value at PTS, company as loss payee (§7.1); **agent liable for loss or damage in its custody** (§7.2) |
| §8 Audit | p.2 | Inspection on 48 hours' notice; quarterly count; quarterly self-assessment |
| Sch 2 §2.1–2.7 | p.3–4 | Receiving, replenishment (2 months / 1.2 months), picking (FEFO, override logged, 60-day block), short supply (no back orders), transfers (return to CDC only), claims (6 steps), destruction; records kept 5 years, or 1 year after the last batch's expiry if later (§2.8) |
| Sch 4 | p.4 | Service levels: dispatch 98%, stock accuracy 99.5%, FEFO 100%, claim verification 95%, temperature 0. Remedies: dispatch miss = 2% of the month's handling fee; stock accuracy = difference charged at PTS; claim verification = 1% of the handling fee; FEFO miss = only a root-cause report within 7 days; temperature = an investigation report |
| Self-assessment Q1 FY27 | p.4 | All six say FEFO "Yes"; claim verification 82–94% (all miss 95%); Kolkata "New WMS stabilised; storage near capacity, three extra pallet positions taken in June"; Lucknow "Frequent short supply… requested higher allocation in May"; Gurugram "Claim volumes high after the March scheme" — a C&F itself linking claims to a scheme |

**INTERP — why this document is important:** it shows that the rules that would have prevented two of our
problems already exist on paper — FEFO with change control (Kolkata) and the register search for earlier claims
(duplicates). The failures are in execution and monitoring, not in missing rules.

---

## D4 — Stakeholder Interview Notes (CE-SNK-NOTE-01)

**What it is.** Priya Nair's working notes from six interviews, 21–23 Oct 2026. She writes: "I have not checked
any claim made in these interviews against data. Where people gave numbers, I have written them as they said
them." **FACT** [D4 p.1]

**How to use it (INTERP):** every line is a *belief with an owner*. Some beliefs turn out right (Lucknow is
empty), some wrong (Kolkata's KPIs are "best in the network"), some partly right. Full person-by-person treatment
is in [file 05](05_stakeholders.md).

---

## D5 — Inbox Export, Commercial Operations shared mailbox (CE-SNK-EXP-02)

**What it is.** 26 messages in total: those filed under "Trade channel", 1 Aug–16 Oct 2026, plus one earlier (June) message refiled into the folder; oldest
first. Signatures and addresses removed; attachments listed but not included; "Stockist names and codes match the
sales extract." **FACT** [D5 p.1]

**How to use it (INTERP):** a mix of strong evidence (a confirmed duplicate credit, a CFO decision with a deadline,
a C&F reporting zero stock on 20 SKUs) and deliberate noise (town hall, IT downtime). Every message is explained in
[file 06](06_emails_explained.md).

---

## D6 — Quarterly Business Review Q1 FY27 (FIN-QBR-FY27Q1-GM)

**What it is.** The CFO office's scorecard for the GM trade portfolio with minutes of the 24 Jul 2026 review.
**FACT** [D6 p.1]

| Section | Page | Key content |
|---|---|---|
| §1 Scorecard | p.1 | Five quarters of primary, growth, FOC %, claims, fill rate, TAT, C&F inventory, transporter OTD, PCPM (table in file 01 §3.2) |
| §1.1 Phasing | p.1 | FY26: month 1 = 23%, month 2 = 32%, month 3 = 46%, of which last 9 days = 30% |
| §2 Commentary | p.2 | "Primary is running ahead of the field's Rx read on the Tier A brands." Free goods above cap every quarter since Q3 FY25. Claims 2.75% vs 0.64% in Q2 FY25. Provision +₹0.9 cr. GTN leakage > 6%. TAT 46 days. Fill rate ~91%, Lucknow lowest. "Supply Chain reports that national stock is sufficient." Breakage 0.02%, "not material". |
| §3 Returns | p.2 | Q1 FY27 claims by TA (vitamins 33%, anti-infectives 28%, respiratory 26%…); provision movement |
| §4 Other | p.2–3 | Field force 412, attrition; incentive plan linked to quarterly primary since Q3 FY25; CME, digital, Cipla, Goa solar, packaging |
| §5 Minutes | p.4 | Discussion and actions A1–A5 (see file 07) |

**INTERP — the most important single sentence in the QBR:** "Primary is running ahead of the field's Rx read on
the Tier A brands" [D6 §2 p.2] — Finance itself is saying the company sells the scheme products into the trade
faster than doctors prescribe them.

**Noise in the QBR (INTERP):** field-force PCPM and attrition, CME programmes, digital detailing, Goa solar,
packaging [D6 §4 p.2–3]. The reader's guide warns: "Some pages are noise… Deciding fast that something does not
matter is a skill." [RG p.3]

---

## The data files (`data-pack/data/`)

Period 01 Apr 2024 – 30 Sep 2026 unless stated; claims mailbox 01–16 Oct 2026. **FACT** [D1 §5 p.3]

| File | Rows (raw) | One row is… | Key columns | Traps (DATA, from our cleaning) |
|---|---|---|---|---|
| `sku_master.csv` | 36 | One SKU | code, description, pack, TA, shelf life, storage, NLEM flag, PTS, MRP | Clean. Use these prices for all valuation [D1 §5.1] |
| `batch_master.csv` | 663 | One batch | batch, SKU, site, mfg date, expiry, qty | Only batches made from Oct 2023 (older archived) [D1 §5.2]; mixed date formats [N00 §11] |
| `stockist_master.csv` | 156 | One stockist | code, name, C&F, city, state, appointed_on, DL no., GSTIN | **Only 90 distinct names for 156 codes** — names repeat across territories, so a name alone never identifies a stockist [N00 §11]; appointed_on only for STK0151–0156 |
| `primary_sales.csv` | 93,809 | One invoice line per batch | invoice, date, C&F, stockist, SKU, batch, ordered, invoiced, free, PTS, value, scheme code | 746 exact repeat rows; 3 date formats; 468 spellings of 156 stockist codes; blank batch + 0 invoiced = line not supplied; ordered qty only on the first row of a split line; **ordered qty includes free packs** [F01 §1; decision D15] |
| `cnf_stock_snapshot.csv` | 5,015 | Stock of one batch (lot) at one C&F at one month-end | date, C&F, SKU, batch, expiry, qty, rolling 3-month outward | Quarterly to Mar 2026, monthly after; code variants (CFE01); one batch can have several lot rows [F01 §1] |
| `expiry_claims.csv` | 4,526 | One claim | claim no., date, stockist, C&F, SKU, batch, claimed expiry, qty, value, type, invoice ref, status, verifier, CN no./date/value, remarks | 23 exact repeats; ~19.5% blank invoice ref; SKU codes like `PFL-1303`; values sometimes text with commas; 31 rejected, all as duplicates [N00 §11] |
| `claim_emails.csv` | 30 | One email to the claims mailbox | id, date, from, stockist code (by mailbox rule — INTERP: a name match, decision D69), subject, body | **Untrusted input** [D1 §5.7]; the mailbox's stockist code is a name match and can be wrong; one email contains instructions aimed at an AI (file 06) |

**Data reconciles to the client's scorecard (DATA):** after cleaning, primary, free-goods %, claims, C&F inventory,
fill rate, claim-to-CN days and quarter-end phasing all match the QBR across all five quarters [F01 §1; decision
D18]. **INTERP:** this is what lets us say "your own numbers" to the panel.

---

## What is deliberately missing **FACT** [RG p.3] + what we found missing **DATA** [N00 §11]

| Missing | Consequence |
|---|---|
| A glossary and a problem statement | We must research and diagnose |
| Secondary sales and stockist stock | Stockist overload can only be inferred — and our back-test showed it cannot be inferred reliably (decision D38) |
| Warehouse (WMS) pick data | Kolkata's wrong picks are inferred from snapshots and invoices |
| CDC → C&F shipments, allocation shares, forecast | Allocation staleness is inferred from shares of sales vs stock |
| C&F write-offs and destruction certificates | The write-off loss is projected, not measured |
| Area Manager approvals | No-invoice claims cannot be checked → "needs a person" |
| Credit limits / credit blocks | Cannot separate "no stock" from "credit block" in unsupplied lines (OPEN Q17) |
| Scheme circular PDFs | Only the register (Annexure B) |
| Batches before Oct 2023 | 971 claims cannot be checked against expiry [F01 Problem 5] |

---

## Briefing documents (not client material)

| Doc | What it is | Use for domain understanding |
|---|---|---|
| RG — Reader's guide | How to work through the pack | The channel diagram (p.2), what is missing (p.3), the discovery loop (p.4) |
| PB — Project brief | Goal, deliverables, accuracy bar, scoring, panel | Why accuracy matters in pharma (p.3), the code/model split (p.5), research expectations (p.6) |
| BG — Build and deploy guide | How to build and deploy with a coding agent | None for the domain — engineering only |
| `Deliverables.png`, `demo_plan.png`, `how_are_you_evaluated.png` | Programme slides about deliverables and evaluation | Not read for this guide (engineering/evaluation, not business) |
