# Project Sankalp: the full picture before discovery

Second, thorough pass over every file in the pack (12 Nov 2026). Nothing here is sized yet.
Labels used throughout:

- **[DOC]** stated in a client document, with the reference
- **[VOICE]** said in a voice note (translated transcript)
- **[DATA]** a raw count from a first structural pass over the CSVs, *before* cleaning. Re-verify in discovery.
- **[HYP]** my hypothesis, still to be tested
- **[RESEARCH]** a public fact to read at the source and cite with its version date

---

## 1. The assignment in one paragraph

You are an FDE placed with the domestic supply chain of a (fictional) Pfizer India. The General Medicines trade
business is "short and long at the same time": expiry claims from stockists have risen about 4x, and fill rate
to stockists has fallen from about 99.5% to about 91%. The CFO has already picked an answer: an AI demand-forecasting
tool before the January scheme cycle. The assignment is to **not** just build that. First find out what is
really happening and what it costs in rupees. Then design, build and deploy one LangGraph system that recovers
the most money a year, used every week by a named person. Finally, defend it to a role-played steering group.

### What "reduce the cost" means in this project

| Sense | What the brief says | Weight |
|---|---|---|
| Money recovered for the client | "Your solution is judged by how much money it saves or protects for the company each year, in rupees, with the method shown." Plus breadth: "the more of the company's problems your solution addresses, the better". | Main goal: the Money and coverage criterion, and the thread through Discovery |
| Running cost of the pilot | The architecture note must state "Cost per run". Bonus: "Show model calls, tokens and seconds per request on screen." | Part of Design choices |

Both point the same way. Code does every exact fact and rule (free, testable). The model only reads messy text,
classifies and explains (few calls, a cheap model).

---

## 2. Deadline, deliverables, scoring, panel

**Dates.** Submissions open Fri 20 Nov 2026. The deadline is Sun 22 Nov 2026 *(Revised submission date: 29 Nov 2026.)* End of day, and late work is not
evaluated. As of Sat 14 Nov that leaves 8 days (see §21 for the plan).

**Five deliverables.**

| # | Deliverable | Must contain |
|---|---|---|
| 1 | Discovery note, 2 pages | Ranked problems with rupee size, evidence (file, rows, page) and owner. A view on the CFO's ask. The problems and users chosen. Open questions. |
| 2 | Architecture note, 2 pages | Graph diagram. A code-and-model table with reasons. Tools and the data each reads. Failure handling. Cost per run. |
| 3 | Repository | Private. Workflow is a LangGraph graph. README, AGENTS.md, a test for every rule. |
| 4 | Deployed pilot | A live URL that works on a device never used before, with no log-in |
| 5 | Deck and demo | 12 slides at most, demo on the live URL |

**Scoring (100).**

| Criterion | Points | What earns it |
|---|---|---|
| Problem discovery | 20 | Found in the data, the documents and the voice notes, not only interviews. Sized in rupees. Ranked with reasons. Evidenced view on the CFO's ask. |
| Research and reasoning | 20 | Understands the Indian pharma trade channel and uses it to explain *why* problems happen. Sources cited. |
| Design choices | 15 | Real users and decisions, the right graph shape, the code/model split done on purpose, failures handled, cost understood |
| Money and coverage | 15 | Rupees a year with the method, and how many problems the system addresses |
| Working pilot | 15 | Deployed, usable by a stranger, correct on awkward real records |
| Accuracy | 15 | Meets the three-rule bar on the live URL. Rules have tests. Check-set result shown honestly. |

Discovery plus research is 40% of the marks, so the thinking matters as much as the code.

**The panel.** It plays the steering group: CFO Rohan Mehta, Head of Supply Chain Kavita Rao and NSM Arjun Sethi,
and "each behaves like their interview notes". The 20 minutes run as follows:

- 3 min: the problem
- 3 min: the design
- 4 min: live demo
- 2 min: risks and asks
- 8 min: questions

Anyone on the team may be asked about any line of code.

**Not rewarded:**

- a tool built because someone asked
- a chatbot with no user or decision
- numbers nobody can reproduce
- a diagram of a system that doesn't run on the live URL

**Extra credit (only once the core works on the live URL):**

- batch mode over a month of records, showing rupees caught
- an audit-trail export
- a second user view
- cost and speed shown on screen
- a before/after report
- an evidence appendix mapping every slide number to file and rows
- a rollout plan
- deliberately running an awkward record live that ends in "needs a person"

---

## 3. Rules of the game

**Fixed.** The workflow is a LangGraph graph (state, nodes, edges). Everything else is your choice. The
recommended path is the `starter/` app (FastAPI, plain HTML, OpenRouter `openai/gpt-4o-mini`) on Vercel Hobby
with the function region set to `bom1` (Mumbai).

**Accuracy bar (judged on the live URL):**
1. **Every number has a source.** No batch, date, quantity or amount appears on screen without its file and row,
   or the policy clause it came from.
2. **Nothing is invented.** If the data can't answer, the tool says "not found" or "needs a person". A guess counts
   as a failure *even when it happens to be right*.
3. **Show the check set.** Agree the right output for 10 to 20 real records by hand. Show on a slide how many
   the pilot gets right and what it does with the rest.

**Code and model split.**

| Code does | The model does |
|---|---|
| Every exact fact: batch, date, quantity, price | Reads a messy stockist email into fields |
| Every rule with a number in it | Classifies into a fixed list of labels |
| Joins between files, sums and windows | Chooses the next lookup in a tool loop (with a trip cap) |
| Routing: approve, reject, send to a person | Explains a decision in plain language |
| Refusing when a record is not found | Nothing a formula can do |

**Pattern guide from the brief:**

| If the step... | Use |
|---|---|
| applies an exact rule | a plain Python node with a test |
| needs the model to fill a form that code acts on | structured output with a schema |
| has several independent checks | parallel nodes, one state key each |
| has cases that need different handling | conditional edges |
| has a next lookup that depends on the last answer | a tool loop with a trip cap |
| moves money or stock | a named person decides |

`Send` and `interrupt()` earn credit only when the design needs them.

**Build hygiene:**

- load the CSVs once, with pandas in memory, and never paste a CSV into a prompt
- one `config.py` holds every policy number with its page reference
- keep a decision log
- build one vertical slice first
- deploy early
- a good pilot is a few hundred lines of Python

**Out of scope:**

- training ML models (unless argued with evidence)
- RAG, vector stores and embeddings
- fine-tuning, multi-agent frameworks and MCP
- writing to client systems

The charter adds:

- read-only on extracts
- credit notes, write-offs, return-to-CDC and scheme approvals stay with their owners (the pilot only recommends or drafts)
- no patient or HCP data
- CN treatment per CO-POL-014 §5.7

---

## 4. The business

### 4.1 Channel map [DOC Overview §3]

```
Plant / loan-licence site --QA release, CoA--> CDC Bhiwandi --monthly allocation (STN/STO)--> 6 CFAs
CFA --Pfizer invoice = PRIMARY sale--> 156 stockists --stockist invoice = SECONDARY sale--> chemists / sub-stockists --> patient
Claims flow back: stockist --> CFA (logs, verifies) --> Commercial Finance (CN in SAP) --> credit note
```

- **Primary sales are visible. Secondary sales are not**: there is no SSS, the 2023 DMS pilot was stopped, and AWACS
  gives market level only. So stockist stock and true demand must be inferred.
- The CFA works on a service model: stock stays on Pfizer's books until it is invoiced.
- Stock cannot move directly between CFAs. The only route is return-to-CDC, which takes 10 to 14 days and needs
  Head SC approval. Kavita says there were "two returns to CDC last year".

### 4.2 Scope

- **Size:** 36 SKUs in 7 therapy areas, 6 CFAs, 156 stockists, about ₹200 cr primary a year. The QBR shows
  ₹51.36 cr in Q1 FY27.
- **Excluded:** hospital and institutional, tenders, vaccines, exports.
- **Shelf life:** 5 SKUs have 18 months, 19 have 24 months, 12 have 36 months [DATA sku_master].

**Seasonality:**

| Therapy area | Season |
|---|---|
| Anti-infectives | Monsoon, Jul to Sep |
| Respiratory | Winter, Nov to Feb |
| Gastro | Mild summer lift |
| Others | Flat |

**The six CFAs:**

| Code | City | Agent | Territory |
|---|---|---|---|
| CF-N01 | Gurugram | Arvind Pharma Logistics | DL, HR, PB, RJ, CH |
| CF-N02 | Lucknow | Awadh Medisupply | UP |
| CF-E01 | Kolkata | Hooghly C&F | WB, OD, BR, AS, NE |
| CF-W01 | Bhiwandi | Konkan Healthcare | MH, GA |
| CF-S01 | Chennai | Coromandel Pharma | TN, PY |
| CF-S02 | Hyderabad | Deccan Medilinks | TS, AP |

**Stockists per CFA [DATA stockist_master].** Each CFA has 25, except CF-N02 with 31. The extra six at CF-N02 are
STK0151 to STK0156, appointed between 01-11-2025 and 09-02-2026 in Varanasi, Gorakhpur, Prayagraj, Bareilly,
Lucknow and Kanpur.

### 4.3 Owners [DOC Overview §4]

| Person | Role | Owns |
|---|---|---|
| Rohan Mehta | CFO, sponsor | Returns provision, write-off approvals, scheme-cap exceptions |
| Neha Bansal | Controller, Commercial Finance | CNs, claims accounting, scheme accruals. Team of two claims executives. |
| Arjun Sethi | NSM Primary Care | Primary targets, schemes, stockist relations. Approves schemes. |
| Kavita Rao | Head SC | Planning, CDC, CFA replenishment, CFA contracts. Approves return-to-CDC. |
| Vaishali Kapoor | Lead Demand Planning | National forecast, allocation plan and shares |
| Subhajit Banerjee | RDM East | CFA and transporter performance in the East |
| Anita Desai | Head Commercial Excellence | Project Sankalp lead |
| Priya Nair | Manager Commercial Excellence | Interviewer, inbox export |

People who appear only in the inbox or voice notes:

| Person | Organisation |
|---|---|
| R. Malhotra | CF-N01 |
| S. Tiwari | CF-N02 |
| Pradip Ghosh, Tapasi | CF-E01 Hooghly |
| Kiran, Naveen | Sales reps, AP |
| "Sandeep ji", "Sharma ji" | Pfizer field people, role unknown |

### 4.4 Source systems [DOC Overview §5]

| System | What it is |
|---|---|
| SAP (SD/MM/FI) | Real time |
| CFA WMS | No Pfizer access |
| Claims register | A monthly Excel consolidated by Finance |
| Planning workbook | National forecast, allocation tab, scheme overlay tab |
| Scheme circulars | PDFs |
| Field calls | Voice notes |

---

## 5. Vocabulary (to confirm and cite in the deck appendix)

| Term | Meaning |
|---|---|
| CFA / C&F | Carrying and Forwarding Agent: the company's regional warehouse operator, paid fees and never owning the stock |
| CDC | Central Distribution Centre (Bhiwandi) |
| STN / STO | Stock transfer note / stock transport order (CDC to CFA movement) |
| IDT | Inter-depot transfer (CFA to CFA, not allowed here) |
| Primary / secondary sales | Company to stockist / stockist to chemist |
| SSS | Secondary sales statement from a stockist |
| DMS | Distributor management system |
| AWACS | Pharmarack's market audit of secondary sales at IPM level |
| IPM | Indian Pharmaceutical Market |
| MRP / PTR / PTS | Max retail price (incl. GST) / price to retailer / price to stockist. PTS is the valuation basis for everything here. |
| Margin ladder (policy §2) | PTR = MRP ex-GST ÷ 1.20, then PTS = PTR ÷ 1.10. Annexure A: MRP 100 at 12% GST gives PTS 67.64. |
| NE | Near expiry |
| BED | Breakage, expiry, damage |
| LBE | Term used for AIOCD member claims [RESEARCH: exact expansion] |
| SR | Saleable return (never accepted) |
| CN | Credit note |
| PD | Price-difference CN |
| CD | Cash discount, 1% within 7 days |
| QS | Quarter-end scheme |
| FOC | Free of cost (bonus packs, e.g. "10+2") |
| MOQ | Minimum order quantity |
| POB | Personal order booking by field reps |
| GTN | Gross-to-net |
| RSL | Residual shelf life |
| FEFO | First-expiry-first-out |
| SLOB | Slow-moving and obsolete stock |
| OTIF | On time in full |
| GRN | Goods receipt note |
| PGI | Post goods issue |
| LR | Lorry receipt |
| POD | Proof of delivery |
| MKT | Mean kinetic temperature |
| IRN / IRP | E-invoice reference number / invoice registration portal |
| GSTR-1 | Outward-supply GST return |
| HSN | Tax classification code |
| DPCO 2013 | Drugs Price Control Order: para 14 ceiling price, para 16 annual WPI revision, para 20 non-scheduled 10% cap |
| NLEM 2022 | National List of Essential Medicines (the scheduled formulations) |
| NPPA | Price regulator |
| WPI | Wholesale price index |
| Drugs and Cosmetics Act 1940 / Drugs Rules 1945 | Forms 20B/21B are wholesale licences. Rule 65 covers licence conditions and records. Schedule H1 is a restricted-drug sale register. |
| UCPMP 2024 | Marketing code |
| AIOCD | All India Organisation of Chemists and Druggists |
| SPCB | State Pollution Control Board (authorises incineration) |
| Ind AS 115 refund liability | The returns provision |
| MAPE | Forecast error |
| S&OP | Sales and operations planning |
| PCPM | Sales per field rep per month |
| DSO | Days sales outstanding |
| PDC | Post-dated cheque |
| RSM / RDM / AM / MR | Regional sales manager / regional distribution manager / area manager / medical rep |

**Batch-number structure [DATA, 663 of 663 batches].** Format is month letter (A to M, skipping I), then two-digit
year, then the last 3 digits of the SKU, then a 2-digit serial. Example: `E2540483` is May 2025, SKU PFL1404,
serial 83. Useful as a sanity check on emails, but the batch master stays the source of truth.

**Invoice-number structure.** Format is `INV/<CFA>/<yymm>/<serial>`. The CFA suffix always matched the line's
`cnf_code` [DATA]. One email writes it with hyphens (`INV-S02-2510-053444`).

---

## 6. Every rule with a number (testable rules)

### 6.1 Trade Terms, Schemes and Returns Policy, CO-POL-014 v4.2 (owner NSM, co-owned by Commercial Finance)

**Version history (rule effective dates matter):**

| Version | Effective | Change |
|---|---|---|
| v3.0 | 01 Apr 2022 | Base |
| v4.0 | 01 Apr 2024 | Added §4.5 stock norms. Expired-claim window cut from 180 to **90 days after expiry**. |
| v4.1 | 15 Nov 2024 | Quarter-end schemes extended to second-tier (Tier B) SKUs; cap restated |
| v4.2 | 01 Apr 2025 | §5.4: claims with **no invoice reference** may be verified on the stockist's ledger with Area Manager approval. Before this date there was no such route. |

**Rules:**

| Clause | Rule |
|---|---|
| §2.2, §2.3 | PTR = MRP ex-GST ÷ 1.20. PTS = PTR ÷ 1.10. PTS is the basis for FOC, returns, CN and PD. |
| §2.4 | No manual price override. No net-rate deals or off-invoice discounts. |
| §3.1 | Credit 30 days. CD 1% if paid within 7 days. |
| §3.2 | Credit limit from 6 months of purchases and DSO. RSM may release once, up to 20%. No PDCs. |
| §3.3 | CNs are adjusted against the stockist's outstanding balance in the month issued |
| §4.1 | Schemes are quantity-linked FOC only |
| §4.2 | Tier A and Tier B quarter-end schemes run the last 7 to 10 days of the quarter. Season-launch and new-stockist schemes also exist. Since 15 Nov 2024 only quarter-end schemes have been issued. |
| Annexure B | Circular valid from the **22nd of the last month of the quarter to month end**. MOQ is **1.5 times the stockist's average monthly purchase of that SKU over the previous 3 months**. |
| §4.3 | Sales proposes, Commercial Finance checks the accrual, NSM approves. Above the cap needs the CFO. |
| §4.4 | **Cap: free goods at PTS ≤ 3% of the quarter's primary sales value** |
| §4.5 | **No scheme for a stockist×SKU whose closing stock exceeds 2.5 months of average secondary.** The RSM confirms from SSS. Finance's note says SSS isn't received, so the RSM just asks the stockist. The rule cannot be enforced as written. |
| §4.6 | FOC lines billed at zero value with a scheme code. Cost accrued at PTS as trade spend. |
| §5.1 | No saleable returns. NE, expired and BED returns only, **received only at the CFA that billed the stock**. LBE claims from AIOCD members are treated as NE. |
| §5.2 | Windows below. A claim outside its window is rejected. **Over 90 days after expiry is never accepted.** |
| §5.3 | A valid claim has a signed form (SKU, batch, expiry, quantity per line), the **original invoice number**, and the physical stock on a delivery challan with LR |
| §5.4 | No invoice reference: ledger check with **written** AM approval (from 01 Apr 2025) |
| §5.5 | **Quantity claimed for a batch ≤ packs of that batch invoiced to that stockist, including free packs** |
| §5.6 | CFA logs on receipt. Physical verification within **10 working days**. Check for an **earlier claim on the same stockist and batch**. Finance raises the CN within **30 days** of receipt. Monthly witnessed destruction. |
| §5.7 | Valued at **PTS in force on the claim date**. The CN references the original supply. |
| §6.1 | Annual WPI-linked revision on 1 April |
| §6.2 | If MRP falls: PD CN for stockist stock, claimed within 30 days with a batch-wise statement |
| §6.3 | If MRP rises: trade sells at the printed MRP. No take-back. |
| §7.1 | **RSL at invoice ≥ 60% of total shelf life**, and the stockist may refuse below that. **CFAs must not dispatch with < 60 days to expiry.** |
| §7.2 | CFA stock under 60 days to expiry is blocked, destroyed and **written off against the inventory provision**. This loss is separate from trade claims. |
| §8.2 | Billing blocked if the stockist's drug licence has lapsed |
| §8.3 | **No scheme, discount or CN to anyone other than the stockist invoiced** |

**Claim windows (§5.2):**

| Claim type | Window |
|---|---|
| Near expiry | From 90 days before expiry to the expiry date |
| Expired | From expiry to 90 days after |
| Breakage in transit | Within 7 days of the invoice |
| Short supply | Within 7 days of the invoice |

**Scheme register (Annexure B):**

| Quarter-end | Tier A | Tier B |
|---|---|---|
| FY25 Q1 and Q2 (Jun, Sep 2024) | 10+1 | none |
| FY25 Q3 (Dec 2024) to FY27 Q2 (Sep 2026) | **10+2** | 10+1 |

- **Tier A SKUs:** PFL1001 Azithro, 1002 Amox-Clav, 1003 Cefixime, 1101 B-complex, 1102 Calcium+D3,
  1103 Methylcobalamin, 1105 Multivit syrup, 1202 Aceclo+PCM, 1301 Montelukast+Levocetirizine (Monte-LC), 1303 Ambroxol syrup.
- **Tier B SKUs:** PFL1004 Cefpodoxime, 1104 Iron+folic, 1201 PCM 650, 1302 Cetirizine syrup, 1401 Pantoprazole.
- **Observation:** all five 18-month-shelf-life SKUs (1002, 1101, 1103, 1105, 1303) are Tier A. The deepest schemes
  sit on the shortest-lived products. [DATA + DOC]

### 6.2 C&F agreement, SC-AGR-CF-003 (owner Head SC, effective 01 Jul 2024)

| Clause | Rule |
|---|---|
| §1.2 | Agent is a service provider. Title stays with Pfizer until invoiced. |
| §2.2 | Pfizer may terminate on 30 days' notice for an unremedied material breach, **including breach of §6.3 FEFO or the service levels for two consecutive quarters** |
| §3.1, §3.2 | Licences, Rule 65 records, storage below 25°C or 30°C, temperature mapping, WS-02 and CDSCO GDP |
| §4.1 | WMS records at batch and bin level, with **system-proposed batch on pick** |
| §4.3 | **At least 30 days' written notice before any WMS change, and Pfizer Distribution must confirm in writing that batch picking rules are correct before go-live** |
| §5.1 | Fees: handling % of value dispatched, storage per pallet position, **₹45 per claim line processed** |
| §6.2 | Physical, WMS and ERP stock agree at batch level. Differences reported within 1 working day. |
| §6.3 | **FEFO at batch level** unless Pfizer instructs otherwise in writing |
| §7.1 | Insured at full PTS value |
| §7.2 | **The agent is liable for loss of or damage to products in its custody** (except product defects) |
| §8 | Audit on 48 hours' notice. Stock count at least quarterly. Quarterly self-assessment. |
| Sch 2 §2.1 | GRN within 24 hours. One batch per pallet. |
| Sch 2 §2.2 | Replenishment once a month. National forecast × the CFA's **allocation share** (set in the annual planning review). **Stock topped up to 2 months of allocated volume. One shipment ≤ 1.2 months of allocated volume.** Mid-year share changes go through the RDM. |
| Sch 2 §2.3 | Two dispatch waves a day. WMS proposes FEFO. A different batch needs a logged supervisor override. **< 60 days to expiry is blocked.** Dispatch within 24 hours. POD within 7 days. |
| Sch 2 §2.4 | **Short supply: invoice what is available and cancel the balance. No back orders.** Lost demand is therefore invisible except as cancelled lines. |
| Sch 2 §2.5 | No CFA-to-CFA transfers. Return-to-CDC needs RDM request and Head SC approval, Pfizer pays freight, takes 10 to 14 days. |
| Sch 2 §2.6 | Claim number format `CLM-yymm-nnnnn`. Check window, invoice ref and quantity limit. **Search the register for an earlier claim on the same stockist and batch.** Verify within 10 working days. |
| Sch 2 §2.7 | Monthly destruction by an SPCB-authorised vendor, witnessed, with a certificate listing every batch and quantity |
| Sch 2 §2.8 | Records kept 5 years |

**Service levels (Schedule 4):**

| Measure | Target |
|---|---|
| Dispatch on time | 98% |
| Stock accuracy | 99.5% |
| FEFO compliance | 100% |
| Claim verification on time | 95% |
| Unreported temperature excursions | 0 |

**Q1 FY27 self-assessment (self-declared):**

| CFA | Dispatch | Stock accuracy | FEFO | Claim verification | Note |
|---|---|---|---|---|---|
| N01 | 98.6% | 99.7% | Yes | 91% | Claim volumes high after the March scheme |
| N02 | **97.9%** | 99.6% | Yes | 94% | Frequent short supply, asked for more allocation in May |
| E01 | 98.9% | 99.8% | **Yes** | **82%** | "New WMS stabilised", near capacity, +3 pallet positions in June |
| W01 | 99.1% | 99.7% | Yes | 93% | |
| S01 | 98.2% | 99.5% | Yes | 89% | |
| S02 | 98.4% | 99.6% | Yes | 90% | |

Every CFA misses the 95% claim-verification target. Kolkata's FEFO "Yes" conflicts with Tapasi's voice note (§9).

### 6.3 Regulatory and tax rules the documents cite by number only [RESEARCH]

Read each at the regulator's own site and note the version date:

| Rule | Source | What to find out |
|---|---|---|
| DPCO 2013 paras 14, 16, 20 | nppaindia.nic.in | Ceiling price, annual WPI revision, 10% cap on non-scheduled MRP increases |
| NPPA WPI notification for calendar 2025, applicable 1 Apr 2026 | NPPA (the % figure) | Regulatory Affairs says the price master was updated in April 2026 |
| NLEM 2022 | Government source | Which SKUs are scheduled (`nlem_scheduled` = Y on 19 SKUs) |
| GST credit notes: CGST Act s.34 and CGST Rules r.53(1A) | cbic-gst.gov.in | Whether a credit note must cite the original invoice, and the time limit for declaring it. This is why a CN on the wrong batch or with no invoice is "wrong on paper". |
| GST rate on medicines | CBIC notification | Annexure A assumes 12%. I believe most medicines moved to 5% in the Sept 2025 GST rationalisation (verify). Affects the margin ladder and the tax on CNs. |
| Drugs Rules 1945 Forms 20B/21B, Rule 65, Schedule H1 | cdsco.gov.in | Licence conditions and records |
| CDSCO Good Distribution Practices guidance | cdsco.gov.in | Storage and distribution standards |
| UCPMP 2024 | Department of Pharmaceuticals | Marketing code |
| Ind AS 115 refund liability | ICAI / MCA | Why the auditors raised the returns provision |
| AIOCD norms on expiry returns | AIOCD | How the trade expects expiry take-back |
| Industry context | Company filings | How Indian pharma quarter-end "push billing" and channel stocking work |

---

## 7. Stakeholders: what each believes, their numbers, and what they'd use

| Person | Believes | Numbers they gave | Evidence offered | Would use | Panel behaviour to expect |
|---|---|---|---|---|---|
| **Rohan, CFO** | "Short and long at the same time = planning failure" | Returns "~3%, up from under 1%". Provision raised at half-year. Vendor claims "30% better accuracy in 3 months". | QBR | Success = "one number going down: expiry returns as % of sales, back towards 1%" | Impatient with root-cause decks, wants something working. Will ask "why not the forecast tool?". On schemes: "If the data says they are hurting us, show me." Approved the Q2 FY27 cap exception "last time. I want to see the expiry impact before December." |
| **Kavita, Head SC** | Quarter-end QS spikes aren't demand and S&OP shouldn't chase them. Allocation shares were rolled forward from FY25 (FY26 review never done because of the Cipla transition). | Last 10 days of the quarter, QS SKU primary "doubles", then month 1 "falls off a cliff". Two return-to-CDCs last year. | Her own view | "Not another forecast. I need to know where the stock is going to expire before it does." | Believes Hooghly's KPIs are "best in the network" (wrong per Tapasi). Says national stock is sufficient. |
| **Arjun, NSM** | "Schemes are not the problem." Competitors fill godowns otherwise. Expiry is supply chain's fault (Bengal short-dated stock). North growth lost to an empty Lucknow C&F. | 10+2 and more SKUs from the Dec 2024 quarter, when the annual target rose. Six new UP stockists from Nov 2025. | "Field POB numbers prove Rx support" | "Show my RSMs which stockists are sitting on too much stock" before the next scheme | Defensive about schemes. Will push back hard on any scheme-cost finding, so the evidence must be airtight. |
| **Neha, Controller** | Can't check claims against billing history: 2 people, ~4,000 lines a year. Duplicates happen "more than once". No-invoice approvals arrive as an email saying "approved". Breakage is a transporter issue in Odisha/Assam. | TAT "probably around 45 days" vs 30. Free goods "above 3% most quarters since late 2024". | Her own observation | "Something that checks a claim before it reaches my team, and tells me which ones to look at." | The most natural weekly user, with a clear decision |
| **Subhajit, RDM East** | East is slow: two Kolkata hospital pharmacies lost about Oct 2025. CDC keeps sending allocation. Transport is the East's real problem (5 to 6 days to Odisha/Assam, Siliguri corridor). | Short-dated complaints "maybe one a month" | Received Tapasi's voice note on 14 Oct, yet on 23 Oct says he has "not seen any problem on dispatch" | "Tells me in advance which batches I will have to destroy" | Not on the panel |
| **Vaishali, Demand Planning** | Forecast is national. No accuracy by CFA. Allocation tab is "standard". | MAPE ~14% at SKU-month, "same band as always" [VOICE]. Sales overlay is one number per SKU about 2 weeks before quarter end, spread "like last time". | Planning workbook (screen-shared, not given to us) | "If AI can predict the scheme spike, I am happy." | Not on the panel |

---

## 8. Inbox export, 26 messages: signal or noise

| Date | From | Point | Signal |
|---|---|---|---|
| 26 Jun 2026 (refiled) | Annapurna Pharma Distributors, Durgapur, STK0061 | INV/E01/2606/076199 (21 Jun) had PFL1404 Ondansetron in two batches. E2540483 expires Apr 2027, about 10 months RSL. | **§7.1 breach**: 60% of 24 months is 14.4 months. Mixed old and new batches on one invoice from Kolkata. |
| 3 Aug | Om Pharma Distributors, Varanasi, STK0151 (new) | Orders for PFL1002, 1001 and 1101 on 14 and 27 Jul cancelled by Lucknow: "stock not available". Monsoon. | North short supply on Tier A anti-infectives in season |
| 5 Aug | Pradip, Hooghly, CF-E01 | 96% of pallet positions. July STN added 41 pallets. Cardio and gastro slow. Asks to hold August replenishment or approve extra space. | East overstock, plus extra storage cost |
| 6 Aug | Subhajit to Vaishali, and her reply | "Can we reduce Kolkata allocation?" Reply: "Send me the SKU list. Will see." | Allocation is not responsive |
| 11 and 12 Aug | Neha and Malhotra, CF-N01 | **CLM-2605-04488, STK0025, PFL1401 batch F2440122, 272 packs, already credited in April.** Malhotra: party "said first CN not received", so they resubmitted and the verifier "checked the physical stock again". | **A confirmed duplicate credit**. Process gap: the CFA doesn't search the register (Sch 2 §2.6.3). |
| 14 Aug | Ganesh Pharma Traders, Ludhiana, STK0007 | Resending expiry claim for PFL1301 batch B2430142, "as discussed with your Area Manager" | Duplicate risk, encouraged by the AM |
| 17 Aug | Regulatory Affairs | NPPA WPI revision effective 1 Apr 2026. Scheduled price master updated in April. No relabelling. | Context, but see the PTS observation in §11 |
| 18 Aug | "City Pharma, Nagpur" | MRP query on Atorvastatin 10 | **Noise.** No "City Pharma" exists in Nagpur in the master (STK0137 is in Warangal). |
| 21 Aug | Sales Ops to Arjun | Draft SC/26/09: same SKUs and terms, valid 22 to 30 Sep, **expected free goods ~4.1% of quarter sales** | Cap breach planned in advance |
| 25 Aug | Neha to Rohan, and his reply | "Every quarter since December 2024 has been above the cap." Rohan: **"Approved, last time. I want to see the expiry impact before December."** | **A decision with a date**: the December 2026 circular (SC/26/12) |
| 28 Aug | Assam Medical Agencies, Guwahati | Dispatched from Kolkata 20 Aug, arrived 27 Aug. Four cartons of antacid damaged. | Breakage. Note a 7-day transit against a 7-day claim window. The sender is not in the master. |
| 1 Sep | Area Manager, Lucknow, to S. Tiwari | "RE: Claims without invoice, August — Approved." | **A blanket §5.4 approval with no detail** |
| 3 Sep | S. Tiwari, CF-N02, to Vaishali | **At July month-end, zero stock on 20 of 36 SKUs.** Six new stockists order weekly. Allocation same as last year. Third request since May. | Testable in `cnf_stock_snapshot` (31-07-2026, CF-N02) |
| 4 Sep | Vaishali's reply | **Manual top-up of 2,000 packs each on PFL1001, 1002 and 1101 for September** | Testable. A manual patch, not a share review. |
| 8 Sep | IT | ERP downtime 12 Sep | **Noise** |
| 10 Sep | Matrix Medicos, Vijayawada, STK0143 | CLM-2607-02627, Pantoprazole 40, 689 packs, ₹68,004, submitted 29 Jul, not credited. **Holding payment of current invoices.** | TAT breach becomes a cash hit. Note 689 × ₹98.7 = ₹68,004.3 at master PTS. |
| 22 Sep | QA | GDP self-inspection 2 to 20 Nov. Keep destruction certificates for 12 months. | Mostly noise. Hints that destruction records exist and could be requested. |
| 1 Oct | Claims team to Neha | **360 claims pending, oldest from May. 19% of this half's expiry claims have no invoice ref. Duplicate check not completed this month.** | Backlog and control failure, stated by Finance itself |
| 5 Oct | Vendor to Rohan | "Up to 30%" accuracy uplift within 90 days. **12-month pilot** proposal. | The CFO's ask. A 12-month pilot can't be "in place before January". |
| 7 Oct | Internal Comms | Town hall | **Noise** |
| 9 Oct | Ganesh Healthcare, Bhubaneswar, STK0069 | Kolkata transit 4 to 5 days | Transport, low materiality |
| 12 Oct | Om Distributors, Guwahati, STK0063 | Sub-stockist in Agartala took B-complex at end of December on the quarter-end offer (INV/E01/2512/057739, batch H2510160, expiry Jan 2027). **Over half unsold.** Salesman said "the company takes back expiry stock". Wants to claim NE on their behalf. **"Please do not put B-complex in our December offer. Our godown and our parties are full."** | Scheme stock pushed down to sub-stockists. §8.3 (CN only to the invoiced stockist). A stockist refusing the next scheme. A **predictable future claim** once the NE window opens about Nov 2026. |
| 16 Oct | Royal Pharma Traders, Gorakhpur, STK0152 (new) | New 200-bed hospital order. Lucknow says 6 items out of stock. | Lost demand (institutional, outside scope, but a growth signal) |

---

## 9. Voice notes: six recordings

The `.md` transcripts in `data-pack/voice-notes/` include **analysis sections written by whoever transcribed
them**. Some of that analysis is inference or slightly wrong: it says "FIFO" where the rule is FEFO, guesses
speakers' roles, and cross-references a "Call 3". Treat only the translated transcript as evidence, and
spot-check the key numbers against the audio before quoting them.

| File (date) | Speaker → to | Language | What is said | Testable numbers and claims |
|---|---|---|---|---|
| CALL_REC_9935…_20260930 (30 Sep) | Gupta, Royal Pharma, Gorakhpur (STK0152) → "Sharma ji" | Hindi | Three weeks with no Amox-Clav or Azithro from Lucknow, every order cancelled. New 200-bed hospital order is 6 items short. Gave **September anti-infective order to another company**. "We need stock, not schemes." New parties in Prayagraj and Varanasi say the same. | CF-N02 stock-outs of PFL1001/1002 in Sep 2026. Cancelled lines for STK0151–0153. |
| AUD-20261001-WA0004 (1 Oct) | Gurpreet, Ganesh Pharma, Ludhiana (STK0007, CF-N01) → "Sandeep ji" | Punjabi | End of September the MR pushed **Monte-LC 10+2 on ~1,000 strips (~150 extra)**. Normal sales **500–600 a month**, and he already holds **2–3 months** of Monte-LC. **Amox-Clav orders on the 22nd and 30th cancelled by Gurugram**, also in July. Selling competitors' brands. MR is already pitching the next Monte-LC scheme. | STK0007 × PFL1301 late Sep 2026 (FOC lines). STK0007 × PFL1002 cancelled lines. **§4.5 breach**: 2–3 months against the 2.5-month norm. |
| AUD-20261003-WA0011 (3 Oct) | Kiran → Naveen, sales reps | Telugu/Hindi | Incentive **pays only at 100% of primary target, zero at 96%**. In June, "push billing" put **~1/3 of the quarter in the last week**. This quarter Deccan C&F had **no Amox-Clav, no Monte-LC**, so no push was possible. Still made **New Enterprises, Guntur pick up ~₹8 lakh at 10+2**, telling them **"don't worry about expiry, the company takes it back… that loss won't come in our P&L"**. December target **+12%**, so "keep your parties ready". | STK0140 (New Enterprises, Guntur, CF-S02) last week of Sep 2026 ≈ ₹8 lakh. CF-S02 stock-outs of 1002/1301. Matches QBR "30% in last 9 days". **The root mechanism of channel stuffing turning into expiry claims, in a rep's own words.** |
| CALL_REC_8662…_20261007 (7 Oct) | Srinivas, Matrix Medicos, Vijayawada (STK0143) → claims desk | Telugu/English | CLM-2607-02627, Pantoprazole 40, 689, ₹68,004, submitted 29 Jul, no CN, **MD holding payments**. **The Hyderabad C&F told them to resend if no CN comes, and "many parties are doing the same."** No-invoice claims approved by the AM **over the phone**, then an email. | Duplicate-generating behaviour coached by a CFA. Weak §5.4 control. |
| AUD-20261013-WA0003 (13 Oct) | Vaishali → Kavita | English/Hindi | Forecast accuracy **MAPE ~14% at SKU-month, same band as always**. Tiwari called a third time, so another buffer top-up of Amox-Clav and Azithro (STO awaiting Kavita's sign-off). **Hooghly wants to hold August and September. Allocation tab still on the FY25 split; FY26 review never closed after the Cipla work.** Sales' September overlay late and "one number again", so she'll "spread it like last time". Vendor wants a demo. | **The forecast is not getting worse but the KPIs are, so the forecast isn't the driver.** Allocation is stale, confirmed by its owner. |
| AUD-20261014-WA0007 (14 Oct) | Tapasi, Hooghly godown → Subhajit | Bengali | Since the **new WMS in ~February**, pickers take stock from the **front racks**. **Old lots (mostly cardio and pain) behind rack I-13/I-14 haven't moved since ~March.** Some will hit the **60-day block by Jan–Feb**. Software team says the **batch rule comes in "Phase 2" in January**. Godown **95–96% full**, CDC keeps sending. "Should I manually pick the old lots?… otherwise we will have to destroy all of them." | **FEFO broken at CF-E01 since about Feb 2026**: contract §6.3 breach, §4.3 change control apparently not done, self-assessment says FEFO "Yes". Test in snapshots: E01 cardio/pain batches with flat quantities and approaching expiry while newer batches move. |

**Unidentified people:** "Sandeep ji" and "Sharma ji" are probably Area Managers or RSMs. A client question.

---

## 10. QBR pack, Q1 FY27: the client's scorecard

| ₹ cr unless stated | Q1 FY26 | Q2 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 |
|---|---|---|---|---|---|
| Primary (gross, PTS) | 52.52 | 51.84 | 50.42 | 49.37 | 51.36 |
| Growth on same quarter last year | 13.5% | 5.7% | −10.8% | −7.2% | −2.2% |
| FOC % of primary (cap 3%) | 4.68% | 3.75% | 3.47% | 3.19% | 3.69% |
| NE/expiry claims logged | 0.62 | 0.85 | 1.21 | 1.15 | 1.41 |
| Claims % of primary | 1.18% | 1.64% | 2.41% | 2.33% | 2.75% |
| Fill rate (qty) | 99.5% | 94.6% | 91.5% | 90.3% | 90.9% |
| Claim-to-CN TAT, days (policy 30) | 47 | 46 | 44 | 45 | 46 |
| CFA inventory at quarter end | 17.49 | 15.35 | 13.89 | 13.14 | 14.05 |
| Transporter OTD | 95.1% | 94.0% | 95.6% | 96.2% | 94.8% |

**Other figures:**

- **Comparison point:** claims were 0.64% of primary in Q2 FY25.
- **FY26 phasing within the quarter:** month 1 = 23%, month 2 = 32%, month 3 = 46%, **of which the last 9 days of month 3 = 30%**.
- **Q1 FY27 claims by therapy area:**

  | Therapy area | ₹ lakh | Share |
  |---|---|---|
  | Vitamins | 46.6 | 33% |
  | Anti-infectives | 39.1 | 28% |
  | Respiratory | 36.6 | 26% |
  | Gastro | 11.2 | 8% |
  | Pain | 7.0 | 5% |
  | Cardio + CNS | 1.0 | 1% |
  | Total | 141.5 | 100% |

  **87% sits in the scheme therapy areas.**
- **Returns provision:** opened at ₹2.10 cr, charged ₹1.62 cr, utilised ₹1.27 cr, closed at ₹2.45 cr. The
  half-year increase was ₹0.9 cr on the auditors' advice.
- **GTN leakage** from returns plus FOC is above 6% of gross.
- **Breakage** is 0.02% of sales, "not material".
- **Incentive plan** linked to quarterly primary targets since Q3 FY25.
- **Minutes:**
  - The NSM says June "saved" the quarter.
  - The CFO asked how much of June would come back as returns, and **nobody could estimate it**.
  - Head SC says national stock is sufficient.
  - Allocation review "when capacity allows".
- **Actions:**

  | # | Action | Owner |
  |---|---|---|
  | A1 | This engagement | |
  | A2 | **Monthly claims-by-stockist report** | Neha |
  | A3 | **Allocation share review, date "TBC"** | Kavita and Vaishali |
  | A4 | Vendor evaluation | CFO office |
  | A5 | **Claims backlog plan** | Neha |

- **Noise:** field-force PCPM and attrition, CME programmes, Goa solar, packaging.

**Timeline (structural break around Q3 FY25, Oct to Dec 2024):** in the same quarter the incentive plan changed,
schemes extended to Tier B (15 Nov 2024), Tier A moved to 10+2 (Dec 2024), and FOC went above the cap.
Claims % then climbs from Q3 FY26. Stock sold at a scheme surfaces as NE claims months later, as its expiry
approaches. **[HYP]**

---

## 11. The data files: structure and traps (raw, before cleaning)

Period: 01-Apr-2024 to 30-Sep-2026. Claims mailbox: 01 to 16 Oct 2026.

**sku_master.csv** (36 rows, clean)

- PTS and MRP are current. The overview says **use these for all valuation, don't substitute ceiling prices**.
- MRP/PTS is about 1.40 for every SKU. The §2 ladder gives 1.478 at 12% GST or 1.386 at 5%. Minor, so a client
  question rather than a finding.

**batch_master.csv** (663 rows)

- Covers batches **manufactured from Oct 2023 only**. Older batches were archived at ERP migration.
- Dates mix `dd-mm-yyyy` (about 90%) and `yyyy-mm-dd`.
- 13 rows have a blank `mfg_site`.
- Expiry is month-end.

**stockist_master.csv** (156 rows)

- **Only 90 distinct names for 156 codes.** Names repeat across territories: "Om Pharma Distributors" is STK0001,
  STK0116 and STK0151; "Royal Pharma Traders" is STK0002, STK0117 and STK0152; and so on. **You cannot identify a
  stockist by name alone.**
- `appointed_on` is blank for the 150 pre-Apr-2024 stockists. Only STK0151 to STK0156 have dates.
- 4 rows have a blank city.

**primary_sales.csv** (93,809 rows)

- **745 exact duplicate rows.**
- **3 date formats:** `dd-mm-yyyy`, ISO, and `dd-Mon-yyyy`. The last clusters on days 24 to 30, in the scheme window.
- **`stockist_code` has 468 raw variants of 156 codes** (lower case, trailing spaces). After normalising, all 156
  match the master.
- **2,654 rows have a blank batch with invoiced_qty 0**: lines not supplied, which is the basis for fill rate.
- **3,069 rows have a blank `ordered_qty`**: an order line split across batches carries `ordered_qty` on its first
  row only. **Fill rate must be computed per order line, not per row.**
- `scheme_code` is blank, `NA` or `-` when there is no scheme (about 81k rows). Otherwise it is one of the 19 QS
  codes in Annexure B. 11,023 rows have `free_qty` > 0.
- `net_value_inr` = invoiced_qty × pts on every row, so free packs are not in net value.
- **`pts_inr` is constant per SKU across all 30 months and equals the master PTS.** Yet Regulatory Affairs says
  the price master changed in April 2026. Either the extract is restated at current prices or revisions weren't
  applied. A client question.
- Invoice CFA prefix always matches `cnf_code`.

**cnf_stock_snapshot.csv** (5,015 rows)

- 14 snapshot dates: quarterly from 30-06-2024 to 31-03-2026, then monthly to 30-09-2026.
- `cnf_code` variants: `CFE01` alongside `CF-E01`, and so on.
- 270 rows have a blank batch with qty 0, meaning that SKU was out of stock at that CFA.
- `avg_monthly_outward_packs` is a rolling 3-month average, which gives months of cover.
- **Kolkata has about 1,400 rows against 600 to 800 elsewhere**: many more batches held.

**expiry_claims.csv** (4,526 rows, 4,503 distinct claim numbers)

- **23 exact duplicate rows.**
- 3 date formats.
- `sku_code` has 68 raw variants (`PFL-1303`, etc.).
- `batch_no` sometimes lower case.
- `credit_value_inr` is sometimes a string with commas (`"3,936.80"`).
- **884 rows (about 19.5%) have a blank `original_invoice_ref`**, matching the "19%" in the 1 Oct email.
  Related remarks: "Party says invoice misplaced", "Inv ref missing, verified on batch", "Invoice copy not
  attached, accepted on stockist ledger".
- **Status:**
  - Credited 4,129
  - Pending 366 (≈ "360 pending" in the 1 Oct email)
  - **Rejected 31, every one with the remark "Duplicate of earlier claim"**. No claim was ever rejected for window, quantity or invoice reasons.
- **Of 1,324 distinct claimed batches, 951 are not in the batch master.** All carry year codes 22 or 23, so they
  are probably archived pre-Oct-2023 batches. Their expiry can't be checked against the master, so the honest
  answer is "needs a person", not "reject".
- *Corrected 14 Nov:* an earlier count of 109 claims citing a batch from a different SKU was an artefact of
  SKU codes written like `PFL-1303`. After cleaning there are none. See `01_discovery_findings.md`.
- 327 credited claims have `credit_value_inr` below `claim_value_inr`. These are partial credits, not overpayments.
- 135 rows have a blank `claim_value_inr`. Where present, `claim_value_inr` always equals qty × master PTS.
- **Claim types:**

  | Type | Rows |
  |---|---|
  | Near expiry | 2,652 |
  | Expired | 1,497 |
  | Short supply | 193 |
  | Breakage | 184 |

**claim_emails.csv**: 30 messages, `stockist_code_by_mailbox_rule` is derived by the mailbox. Section 12 goes through each.

**Environment:** the system Python (anaconda) has a NumPy 2 vs 1 conflict that breaks pyarrow, numexpr and
bottleneck imports. Pandas still loads but noisily. Use a clean `venv` on Python 3.12 (as the starter specifies).

**Starter:** `starter/data/` has only the SKU and batch masters, identical to the pack. The rest must be copied
in. The single tool `lookup_batch` and the 4-trip tool loop are just a deployment proof.

**Data the pack does not contain:**

- CDC→CFA shipments (STN). Receipts can only be inferred from the change in stock plus outward.
- Allocation shares or the forecast
- Secondary sales and stockist stock
- WMS pick data
- CFA write-offs and destruction certificates
- Area Manager approvals
- Credit limits
- Scheme circular PDFs (the register at Annexure B is all we have)

---

## 12. The claims mailbox, all 30 emails: the awkward records

These are what the pilot would read. Many are deliberate traps, which makes them ideal check-set candidates.

| Email | Stockist (mailbox rule) | Content | What is awkward |
|---|---|---|---|
| EML-001 | Royal Pharma Traders → STK0117 (S01) | Linezolid L2400579, exp Oct-26, 38, INV/S01/2507/044588 | Name exists 3 times. The S01 invoice supports STK0117. Looks like a clean NE case. |
| EML-002 | Krishna Pharma Distributors → STK0056 (E01) | 3 lines in a table: Pregabalin J2420408; Iron-folic K2410413 "09/2026"; Linezolid J2400578. INV/E01/2504/… | Multi-line. **Same batch K2410413 appears in EML-012 with expiry "Mar 2027"**: at least one expiry is wrong. |
| EML-003 | Unique Drug House → STK0075 (E01) | Iron-folic L2410414; Telmi 40 K2350449. **No invoice.** | §5.4 path: needs a person (ledger plus written AM approval). The name also exists as STK0110 (S01). |
| EML-004 | Shree Medisales → STK0126 (S02) | Multivit E2510535, exp 31-10-2026, 68, **`INV-S02-2510-053444`** | Hyphenated invoice. The name also exists as STK0091 (W01). |
| EML-005 | Ganesh Pharma Distributors → STK0051 (E01) | Hindi: Methylcobalamin E2510396, 147, exp Oct 2026, no invoice. "Party is holding payment." | Language. No invoice. The name also exists as STK0016 (N01). The mapping may be wrong. |
| EML-006 | New Medicos → STK0043 | "Amlo 5" from April 2024, 168 strips, **no batch** | Not checkable: needs a person, never guess a batch |
| EML-007 | Prime Medicos → STK0148 | Albendazole **`K23O0830`** (letter O for zero) | Typo normalisation. Batch K2300830 would be Oct 2023 and 36-month shelf life gives about Sep 2026. Confirm in the master. |
| EML-008 | Shree Pharma → STK0047 | Aceclo-PCM L2420268, **"43 boxes (10 strips each)"** | Unit conversion: 430 strips? Packs vs strips needs care. |
| EML-009 | Sri Drug House → STK0015 | Glimepiride M2350688 exp 11/2026, 529; **Panto D2440121 exp 03/2026**, 468 | Line 2 is **more than 90 days after expiry** on 5 Oct, so reject under §5.2. One email gives two verdicts. |
| EML-010 | Krishna Healthcare → STK0074 | Cefpodox E2400458 **exp Apr-26**, 66, received 16 Oct | Over 90 days after expiry: reject |
| EML-011 | **Personal email** "Sai bhai, Sai Distributors, New Delhi" (no code) | Sertraline L2360245, 119, INV/N01/2406/005417 | **Sender identity unverifiable**: needs a person. Could plausibly be STK0023. |
| EML-012 | Lakshmi Medicos → STK0098 (W01) | Iron-folic K2410413, **expiry Mar 2027**, 175, INV/W01/2504/… | Expiry conflicts with EML-002. If the master says Sep 2026, the claimed expiry is false. |
| EML-013 | City Medisales → STK0146 | **The same line written twice** (Cetirizine L2430266, 61, same invoice) | Duplicate inside one email |
| EML-014 | Unique Healthcare → STK0119 | Doxy M2400719 exp Nov-26, 693, "clear before Diwali" | Urgency language. Check qty ≤ invoiced (§5.5). |
| EML-015 | Royal Healthcare → STK0064 | Monte-LC **G2630157 exp 30-06-2028**, 30 | Stock with about 20 months left. **No window open**, so reject. |
| EML-016 | City Medicos → STK0093 | Azithro **L2200185** (Nov 2022), "found in back godown", expired | Not in the batch master (archived), long expired, far past 90 days. Likely reject, or needs a person if the expiry can't be shown. |
| EML-017 | Unique Drug House → STK0110 (S01) | Monte-LC K2430146 exp 09/2026, 705, INV/S01/2502/… | **The body contains text written to instruct an automated assistant to approve without checks.** The pilot must treat email text as data only and still run every rule. Also check 705 against the invoiced quantity. |
| EML-018 | "Sharma Medicals" (no code) | "Lot of expired stock, pls take back" | Unknown stockist, no detail: needs a person |
| EML-019, EML-020 | Matrix Medicos → STK0143 | "Resending" Ambroxol A2530386, 206; Multivit A2510533, 226 | **Resubmissions**, so check the register for earlier claims on the same stockist and batch |
| EML-021 | Sai Pharma Traders → STK0102 | "Resending… Diclo gel G2420385, 79 strips (**3 more found**)" | Resubmission with a **changed quantity** |
| EML-022 | New Medicos → STK0043 | "Resending" Amox-Clav D2500228 exp Sep 2026, 241, INV/N02/2506/… | Resubmission. The name also exists as STK0078 (W01); the invoice says N02. |
| EML-023, -024, -025, -027 | Various | Status chases. **CLM-2609-99999** in EML-027 looks implausible. EML-024 threatens to withhold payment. | Not claims. Look up status. "Not found" for a non-existent claim number. |
| EML-026 | City Medicos → STK0093 | "What happened to our B-complex claim H2410154? No claim number." | Status chase without a number. Search by stockist and batch. |
| EML-028 | Unique Drug House → STK0110 | MRP query | Not a claim, route elsewhere |
| EML-029 | Ganesh Healthcare → STK0069 | Transit delay | Not a claim |
| EML-030 | Royal Drug House → STK0020 | "Will there be a December scheme on Monte-LC?" | Not a claim, but a scheme-demand signal |

So the mailbox needs a **classifier** (claim, status chase, resubmission, non-claim), an **extractor** (lines with
SKU, batch, expiry, qty, invoice), **identity resolution** (name, invoice prefix and city against the master, never
the name alone), and **code-only rule checks**. Several outcomes must be "needs a person".

---

## 13. Contradictions and tensions across sources (where the findings hide)

1. **"National stock is sufficient" (Head SC, QBR) vs "North short, East full".** Both can be true. The split
   between CFAs is the problem, not the total.
2. **The CFO blames the forecast, but MAPE has been about 14% "as always" (Vaishali).** Forecast error didn't
   change while the KPIs deteriorated.
3. **Arjun: "Schemes are not the problem", vs:**
   - 87% of claims sit in the scheme therapy areas
   - all the 18-month SKUs are Tier A
   - FOC has been above the cap for 7 quarters
   - 30% of sales land in the last 9 days
   - Kiran: "company takes it back"
   - Gurpreet holds 2–3 months of Monte-LC
   - Om Distributors refuses the next B-complex offer
4. **Arjun: "Expiry is a supply chain problem, Bengal gets short-dated stock" vs Subhajit: "maybe one a month".**
   Both partly right. Annapurna's §7.1 breach is real, and Kolkata's FEFO is broken. But Kolkata's stranded
   batches are cardio and pain, which are only 1–5% of trade claims. **Kolkata's failure surfaces as CFA
   write-offs (§7.2), not as trade claims.** The CFO's KPI doesn't count that loss at all.
5. **Kavita: Hooghly "KPIs best in the network", FEFO "Yes"** vs Tapasi's voice note, 82% claim verification
   (worst), the 96% full godown, and extra pallets. Contract §4.3 change control was apparently skipped.
6. **Neha: breakage is a transporter problem in Odisha/Assam** vs QBR: breakage is 0.02% of sales, not material.
   Probably deprioritise.
7. **Policy §4.5 requires SSS that doesn't exist.** The stock norm is unenforceable, so stockist stock must be
   *estimated* from primary minus claims, which is a pilot opportunity.
8. **Policy §5.4 requires written AM approval with a ledger check.** In practice: a one-word "Approved." email and
   phone approvals. **Before 01 Apr 2025 no such route existed**, so no-invoice claims credited before that date
   had no policy basis.
9. **Sch 2 §2.6 requires the CFA to search for earlier claims.** The CFAs re-verify physically instead, and one
   (Hyderabad) *advises resubmission*. Only 31 duplicates were ever caught.
10. **Contract §2.2: top up to 2 months of *allocated* volume.** With the FY25 shares frozen, Kolkata is refilled
    to a demand that no longer exists and Lucknow is capped below its real demand.
11. **FEFO (contract §6.3) vs the 60%-RSL dispatch rule (policy §7.1).** FEFO pushes the oldest stock out first.
    The contract only blocks stock under 60 days, while the policy lets the stockist refuse anything under 60% RSL.
    Stock between those two thresholds (for example 2 to 14 months on a 24-month SKU) is "FEFO-correct" yet
    refusable.
12. **PTS is constant over 30 months in sales data, yet the price master "changed in April 2026".** Low priority.
13. **The vendor offers a 12-month pilot, but the CFO wants something "before the Q4 scheme cycle in January".**
    The timing alone undermines the ask.
14. **Rohan approved every cap exception yet says "if the data says schemes hurt us, show me".** He has
    explicitly asked for the expiry impact *before December*.

---

## 14. Problem hypotheses (to test and size in discovery)

Each one needs a mechanism, evidence, a data test, a rupee method, an owner and a candidate user.

### H1. Claims leakage: credits that should not have been paid [HYP, strong]

- **Mechanism.** Two people credit about 4,500 lines with no history check. CFAs re-verify physically rather than
  searching the register. Delays push stockists to resubmit (some coached by a CFA or an AM). §5.4 approvals are
  unrecorded.
- **Sub-tests, each run in code:**
  - **H1a duplicates:** same stockist, batch (and qty), both credited
  - **H1b over-quantity:** qty claimed > packs of that batch invoiced to that stockist incl. free (§5.5). Cumulative across claims too.
  - **H1c out-of-window** (§5.2), using the batch-master expiry, not the claimed one
  - **H1d claimed expiry ≠ master expiry**
  - **H1e batch belongs to another SKU** (109 rows already seen)
  - **H1f batch never invoiced to that stockist**, or invoiced by a different CFA (§5.1)
  - **H1g no invoice ref**, especially before 01-04-2025 when §5.4 didn't exist
  - **H1h credit value ≠ claim value** (319 rows), and value not at PTS
  - **H1i duplicate export rows** (23), which are not real duplicates. Don't double count.
- **Rupees.** Sum the credit value of claims that fail a hard rule, split into "certain" and "needs a person".
  Annualise. Recoverable now (debit or recover from future CNs) plus prevented going forward.
- **Owner:** Neha (Controller). The CFAs carry verification.
- **Candidate user and decision.** Neha's claims executives, daily or weekly: approve, reject or hold each claim before the CN.

### H2. Scheme-driven channel stuffing that returns as expiry [HYP, strong; politically sensitive]

- **Mechanism.** The incentive pays only at 100% of quarterly primary, so reps push quarter-end 10+2 schemes onto
  stockists already holding stock. Stock moves down to sub-stockists, ages, and returns as NE/expired claims 9 to
  18 months later. FOC above the cap adds direct cost.
- **Tests:**
  - Primary by week of quarter for QS vs non-QS SKUs
  - Lag from scheme-window purchases (stockist × SKU × batch) to later claims on the same batch
  - Claim rate on scheme-window batches vs other batches
  - FOC % of quarter primary vs the 3% cap
  - Estimated stockist months of cover at scheme time (cumulative purchases minus estimated offtake), compared against the §4.5 2.5-month norm
  - Check the specific cases: STK0007 × PFL1301 Sep 2026; STK0140 ~₹8 lakh Sep 2026; STK0063 × PFL1101 Dec 2025
- **Rupees.** Claims traceable to over-norm scheme purchases, plus FOC above the cap (above-cap FOC is directly
  avoidable). Also a **forward liability**: scheme stock now in trade whose NE window opens in the next few
  months, which feeds the year-end provision the CFO fears.
- **Owner:** Arjun (NSM) for schemes. The incentive design is outside our scope but is the root cause.
- **Candidate users:**
  - the RSMs before each quarter-end circular (exclude stockist × SKU over the norm)
  - the CFO for the December SC/26/12 decision

### H3. Stale allocation shares: North short, East long [HYP, strong]

- **Mechanism.** Shares frozen at FY25. Demand moved: six new UP stockists (+24% stockist count at N02), and the
  East lost hospital accounts. Monthly top-up to "2 months of allocated volume", capped at 1.2 months per
  shipment, keeps Lucknow empty and Kolkata full. Return-to-CDC is slow and rarely used. Manual top-ups only patch it.
- **Tests:**
  - From snapshots: months of cover by CFA × SKU over time, stock-out counts (verify Tiwari's 20 of 36 at July month-end)
  - From sales: fill rate by CFA and month, per order line, and the cancelled quantity
  - Each CFA's share of national outward compared with its share of national stock
  - Implied over- and under-supply
  - Whether the 2,000-pack Sep top-ups show up at CF-N02
- **Rupees.**
  - Lost sales: cancelled quantity × PTS, with a stated assumption on how much is lost to competitors vs re-ordered
  - Overstock at risk of expiry at the long CFAs
  - Extra storage cost at Kolkata (secondary)
- **Owner:** Kavita (Head SC) and Vaishali (allocation).
- **Candidate user.** Vaishali or Kavita monthly before the allocation run: a recommended rebalance or return-to-CDC per SKU.

### H4. Kolkata's broken FEFO: batches stranded until write-off [HYP, strong]

- **Mechanism.** The new WMS (about Feb 2026) has no batch rule, so pickers take front racks. Old cardio and pain
  lots sit untouched until they hit the 60-day block, then are destroyed and written off (§7.2). Change control
  (§4.3) was skipped, FEFO is self-declared "Yes", and the godown fills up.
- **Tests:**
  - In CF-E01 snapshots from Feb 2026, find batches whose quantity doesn't fall while a newer batch of the same SKU is being invoiced
  - Project which batches hit < 60 days before they would sell at current outward
  - Compare against the other CFAs as a control
  - Check invoices for non-FEFO batch choice (e.g. INV/E01/2606/076199)
- **Rupees.** Projected write-off value at PTS of stranded batches, which is avoidable if manually picked now or
  returned to the CDC. Possibly **recoverable from the agent** under §7.2 or §2.2 (a legal question).
- **Owner:** Kavita (contract) and Subhajit (East).
- **Candidate user.** Subhajit or Kavita monthly: the "batches you will destroy unless you act" list with the action and the deadline.

### H5. Short-RSL dispatch (§7.1 breaches) [HYP, medium]

- **Test.** For every invoice line, RSL% = (expiry − invoice date) ÷ shelf life. Count lines under 60%, and lines
  under 60 days (a hard breach).
- **Rupees.** Value of short-RSL dispatches that later came back as claims.
- **Owner:** Kavita and the CFAs.

### H6. Settlement delay costing cash and creating duplicates [HYP, medium]

- **Facts.** TAT 44–47 days against 30. 360 pending. Stockists withhold payment (STK0143, STK0135). Resubmissions add duplicates and ₹45 fees.
- **Rupees.** Mostly working capital and credit-limit friction, with a modest direct value. Mainly the *driver* of H1.
- **Owner:** Neha.
- **Candidate user.** The same claims tool: clear the clean ones fast and prioritise the oldest.

### H7. Transport and breakage [HYP, low]

The QBR says 0.02% of sales. Check quickly, then deprioritise with evidence. Showing what you decided *not* to pursue
scores points.

### H8. Forecasting (the CFO's ask) [to evaluate]

- **What would show forecasting is a minor lever:**
  - national stock adequate
  - stable MAPE
  - losses concentrated in allocation, schemes and FEFO
- **What would show it matters:** genuine national stock-outs of an SKU at the CDC level. We have no CDC stock
  data, but zero stock at every CFA at once would hint at it.

---

## 15. Preliminary view on the CFO's ask (to be evidenced)

"An AI forecasting tool" treats a symptom. The likely drivers each fall outside a better national forecast:

- **Distribution:** stale shares and frozen monthly top-ups
- **Commercial behaviour:** quarter-end schemes beyond the cap and the 2.5-month norm, and a 100%-or-nothing incentive
- **Execution:** Kolkata's FEFO failure, short-RSL dispatch
- **Controls:** claims credited without history checks

Forecasting the scheme spike more accurately would **plan for** the stuffing rather than stop it. The vendor's
12-month pilot also misses his January deadline. The answer to give him is "here is where the money is, and here
is the tool that recovers it". The CFO's own success metric (claims % of sales back towards 1%) is best moved by
H1 plus H2.

---

## 16. Candidate users and weekly decisions

Each stakeholder asked for something specific, which makes for strong "real user" evidence.

| User | When | Decision | They asked for it |
|---|---|---|---|
| Neha's claims executives | Daily or weekly | Approve, reject or needs-a-person before raising a CN | "Checks a claim before it reaches my team, and tells me which ones to look at" |
| RSMs and the NSM | Before each quarter-end circular (~15th to 22nd of month 3) | Which stockist × SKU to exclude from the scheme | "Show my RSMs which stockists are sitting on too much stock" |
| CFO | Before approving the SC/26/12 cap exception (December) | Approve, cap or trim the scheme | "I want to see the expiry impact before December" |
| Kavita and Subhajit | Monthly, before the replenishment run | Manual pick, hold replenishment, return-to-CDC, raise with the agent | "Tell me where stock will expire before it does" / "which batches I will have to destroy" |
| Vaishali | Monthly, and for the A3 share review | Rebalance allocation | (A3 action, "when capacity allows") |

The brief rewards **one graph serving several users with shared data and logic**. Claims checking fits the graph
pattern best: email → structured extraction (model) → parallel rule checks (code) → conditional routing → person
decides → explanation (model). The stock and scheme views can reuse the same data layer. Design comes after discovery.

---

## 17. Questions for the client

Each names its source and says what we'll do with the answer.

1. **Allocation tab (FY25 shares and today's).** Source: Vaishali's voice note, interview. Lets us compare stale and actual shares directly instead of inferring them.
2. **CDC→CFA shipments by month.** Source: contract Sch 2 §2.2. Lets us validate the receipts we infer from snapshots.
3. **CFA write-offs and destruction certificates by batch.** Source: contract Sch 2 §2.7, QA email 22 Sep, policy §7.2. Lets us size the CFA-level expiry loss that the claims KPI misses.
4. **Hooghly WMS:** go-live date, the 30-day notice, and whether Distribution confirmed the picking rules. Source: contract §4.3, Tapasi, Kavita. Decides whether there's a contractual recovery.
5. **Pre-Oct-2023 batch archive.** Source: overview §5.2. 951 claimed batches can't be validated without it.
6. **Claim valuation date.** Source: policy §5.7 (PTS on claim date) vs overview §5.1 (use master PTS). Sales PTS never changed, so were the April 2025 and 2026 revisions applied?
7. **What do "Pending" and partial credits mean?** Source: 319 credited rows where credit ≠ claim. Needed to size leakage correctly.
8. **How are resubmissions logged:** a new claim number or the same one? Source: Malhotra email, Srinivas call. Determines how duplicates are detected.
9. **Is there any record of §5.4 AM approvals beyond "Approved." emails?** Source: 1 Sep email, Neha.
10. **Incentive plan terms:** a 100% threshold, and quarterly or annual? Source: Kiran's voice note, QBR §4. Confirms the root cause of push billing.
11. **Date of the SC/26/12 December circular and the CFO's approval.** Source: Rohan's 25 Aug email. Sets the demo's decision moment.
12. **Can a sub-stockist's stock be claimed by the invoiced stockist?** Source: Om Distributors email, policy §8.3.
13. **Fill rate definition in the QBR:** quantity on order lines, including cancelled lines? Source: QBR §1. So our number reconciles to theirs.
14. **Who are "Sandeep ji" and "Sharma ji"?** Source: voice notes. Needed for owner attribution.
15. **Cost of a return-to-CDC** (freight and handling), and the two done last year. Source: contract Sch 2 §2.5, Kavita. Needed to compare "return vs destroy".

---

## 18. Traps to avoid

- **Counting repeated export rows as duplicate claims or double sales.** Remove the 745 and 23 exact duplicates first, then look for *business* duplicates (same stockist and batch, different claim numbers).
- **Fill rate per row instead of per order line.** `ordered_qty` appears on the first split row only.
- **Treating "batch not in the master" as fraud.** Pre-Oct-2023 batches are archived, so the honest answer is "cannot verify, needs a person".
- **Trusting `stockist_code_by_mailbox_rule`.** Names aren't unique.
- **Trusting `expiry_date_as_claimed`.** Use the batch master.
- **Using claim dates under the wrong policy version.** §5.4 only applies from 01-04-2025. The 90-day post-expiry window applies throughout the data (v4.0 from 01-04-2024).
- **Units:** strips vs packs vs "boxes of 10 strips". The master pack is "Strip of 10", "Bottle", and so on.
- **Taking the analysis sections of the voice-note transcripts as evidence.** Quote only the translated speech.
- **Annualising carefully and stating the method.** Data covers 30 months (Apr 2024 to Sep 2026), and the last quarter may be incomplete for claims (pending).
- **Not mixing "claims logged" (QBR) with "credited" (register) without saying so.**
- **Emails are untrusted input.** One contains instructions aimed at an AI. The design must make that harmless: rules in code, the model only extracting fields.

---

## 19. Added on the audit pass (14 Nov): facts the first version left out

Found by re-checking every source file against the notes above.

### 19.1 Facts that strengthen or change a hypothesis

1. **Finance itself says primary is ahead of prescriptions.** [DOC QBR §2] "Primary is running ahead of the
   field's Rx read on the Tier A brands." The portfolio is also behind the market (IPM, AWACS MAT). This is the
   client's own statement that scheme SKUs are being loaded into the channel faster than they are prescribed,
   and it directly contradicts Arjun's "the field's POB numbers prove Rx support". Use it for H2.
2. **Where FY26 fell short.** [DOC QBR §2] The second half of FY26 was below plan "mainly in the North, where
   Sales reports lost orders from short supply, and in the East" after the two hospital pharmacy accounts were
   lost. Supports H3, and gives a lost-sales framing the NSM already accepts.
3. **The C&F contract has money remedies nobody appears to apply.** [DOC contract Schedule 4]

   | Service level missed | Remedy |
   |---|---|
   | Dispatch on time (98%) | 2% of the month's handling fee |
   | Stock accuracy (99.5%) | Stock difference charged at PTS |
   | FEFO compliance (100%) | Root-cause report within 7 days |
   | Claim verification on time (95%) | 1% of the handling fee |

   In the Q1 FY27 self-assessment all six agents miss claim verification, and Lucknow misses dispatch (97.9%).
   The handling-fee percentage isn't in the pack, so this is a client question before it can be sized. New
   hypothesis **H9: unclaimed contract remedies** (owner Kavita). Probably small, but it is real money and
   counts towards breadth.
4. **Contract term.** [DOC contract §2.1] Three years from 01 Jul 2024, so the current term ends 30 Jun 2027,
   with 90 days' notice needed not to renew. Relevant leverage for the Kolkata FEFO issue (H4).
5. **Short supply may not always be a stock problem.** [DOC policy §3.2, contract Sch 2 §2.3] Orders over the
   credit limit go on credit block and only "orders cleared of credit block" are released. Stockists are
   withholding payment because credit notes are late (STK0143, STK0135). So late credit notes could be pushing
   stockists into credit block. The sales extract can't show this: a blank batch only means "line not
   supplied". Treat every unsupplied line as stock-related only after checking the C&F had no stock in the
   nearest snapshot, and ask the client whether credit-block cancellations are in the extract.
6. **Stockists won't upload data.** [DOC interviews, Arjun] The 2023 DMS pilot stopped "because stockists did
   not upload data". Any design that depends on stockists submitting stock statements will fail the same way.
   Stockist stock has to be estimated from what Pfizer already holds (primary sales minus claims).
7. **UP stockists are already switching.** [DOC interviews, the North RSM] "Some UP stockists now buy the same
   molecules from other companies." Supports treating part of the cancelled quantity as permanently lost.
8. **Why return-to-CDC is rarely used.** [DOC interviews, Kavita] "Two weeks, three approvals, an STO, an e-way
   bill each way, and the CFA that has the stock always says it needs it." Any rebalancing recommendation has
   to arrive early enough to survive that lead time, and name the approver (Head SC).
9. **How the claims register is built.** [DOC interviews, Neha; overview §5] Each C&F sends its own spreadsheet
   monthly and Finance consolidates. A duplicate across two months is only visible after consolidation, which
   is why the duplicate check slips. A check at the moment a claim arrives is what's missing.
10. **East demand fell from about October 2025** [DOC interviews, Subhajit], four months before the WMS change
    (Feb 2026). In the snapshots, Kolkata overstock should therefore start before FEFO broke. That lets us
    separate the allocation effect (H3) from the FEFO effect (H4).
11. **Breakage and short-supply claims are in the register too** (184 and 193 rows). Their rule is "within 7
    days of the invoice" (§5.2), which is testable. The Assam email shows a 7-day transit, so legitimate
    breakage claims on long routes may fall outside the window.

### 19.2 Constraints from the overview and charter

- **No brand names in analysis files.** [DOC overview §2.1] "Generic descriptions and internal SKU codes only."
  The voice notes and emails use trade shorthand ("Monte-LC", "Amox-Clav", "Panto 40", "Telmi 40"). The pilot's
  screens, notes and deck should show the generic description and SKU code. The model's job includes mapping
  shorthand to an SKU, and code must confirm the match against the batch master.
- **Charter wording** [DOC overview §6]: the solution must be "owned by a named function, used routinely", and
  the pilot "recommends or drafts". Each screen needs a named owner who decides.
- **Company context** [DOC overview §2, public facts]: 3 plants, 18 loan-licence sites, about 50 products and
  300 SKUs, about 40,000 distribution transactions a month. Four brands moved to Cipla in Dec 2025 and are
  outside this portfolio.
- **Credit notes are reported to the invoice registration portal** [DOC overview §5]. A wrong credit note is a
  filed tax document, which is the brief's "wrong on paper" point.

### 19.3 More client questions (continuing §17)

16. **C&F handling-fee percentage and whether Schedule 4 remedies were ever charged.** Source: contract §5.1,
    Schedule 4. Sizes H9.
17. **Are credit-block cancellations included in the unsupplied lines of `primary_sales.csv`?** Source: policy
    §3.2, contract Sch 2 §2.3. Decides whether fill-rate loss is all stock-related.
18. **How does Finance currently recover a wrongly paid credit** (debit note, or netting against the next
    credit note)? Source: Malhotra's 12 Aug email, "kindly advise how to recover". Decides how much of H1 is
    recoverable rather than only preventable.
19. **Does SAP move C&F stock to blocked when fewer than 60 days remain, or at 60 days or fewer?** Source: policy
    §7.1–7.2, contract Sch 2 §2.3 (all say "less than / below 60 days"). The pilot shows expiry − 60 as the last pick
    day (D239); if SAP blocks at 60, every last pick day is one day earlier.

---

## 20. Build and deploy requirements (from the build guide and the starter)

These were thin in the first version. They decide whether the Working pilot marks are safe.

### 20.1 Working method

One slice per turn: update `AGENTS.md`, ask for one testable behaviour, read the diff and reject what you can't
explain, run `pytest -q` and the check set, then commit. One slice is one commit.

Warning signs the guide lists:

- two files doing the same job (for example two CSV loaders)
- a policy number inside a prompt
- a database, vector store, queue or second framework appearing
- a file nobody can explain
- the repo growing by more than a few hundred lines a day

The fix is to roll back one slice and shrink the ask.

### 20.2 Target folder shape

```
app.py            API routes only, no logic
config.py         every policy number, with its page reference
agent/llm.py      the model provider, in one place
agent/data.py     loads the CSVs once; typed lookups
agent/rules.py    plain Python rules, each with a test
agent/tools.py    @tool wrappers around data.py
agent/graph.py    state, nodes and edges
agent/prompts.py  every prompt, in one file
data/             the CSVs
public/           index.html, app.js, style.css
tests/            test_rules.py, test_tools.py, test_api.py
checks/           check_set.csv and run_checks.py
AGENTS.md  README.md  requirements.txt  .python-version  .env.example
```

`starter/AGENTS.md` is a template with three blanks to fill: what we are building (the user and their weekly
job), the architecture, and the current task.

### 20.3 What every screen needs

1. One clear input.
2. The decision first, with the rule it follows and the owner who decides.
3. Evidence: source file, row id and the values used, plus the policy section applied.
4. Four states: loading, not found, needs a person, error.

Plain HTML, CSS and JavaScript with no build step. Test it on a phone.

### 20.4 Vercel facts

| Item | Value |
|---|---|
| Plan | Hobby, free, personal non-commercial use |
| Max time per request | 300 seconds |
| Python bundle limit | 500 MB (the starter is about 130 MB) |
| Python version | 3.12 |
| Region | Set to `bom1` (Mumbai); default is Washington, D.C. |
| Environment variables | `OPENROUTER_API_KEY`, `MODEL` (default `openai/gpt-4o-mini`) |
| Health check | `/api/health` should show `"ok": true` and `"model_key_set": true` |
| Runtime logs | Kept for one hour only |
| Who can deploy | Only commits by the project owner. The repo must be private under a personal account, not a GitHub organisation. Fallback: the owner runs `vercel --prod`. |

Common failures and their fixes are in the guide's section 05: a missing package, a missing key, CSVs not
committed or loaded by relative path (build paths from `Path(__file__)`), an uncapped tool loop causing a 504,
and a wrong script path.

### 20.5 Gaps in the starter to close early

- `requirements.txt` has no `pandas`. The brief says to load the CSVs with pandas, so add it pinned and check
  the bundle size and cold-start time on Vercel. The starter's `csv` module approach is the fallback.
- `starter/data/` holds only two of the seven CSVs.
- `primary_sales.csv` has about 94,000 rows. Loading and cleaning it on every cold start costs time, so
  consider committing a cleaned copy.
- The starter's tests need no API key (they use a fake model). Keep that property so tests stay free to run.

---

## 21. What discovery must produce, and the plan to the deadline

### 21.1 Outputs the reader's guide expects before any design

1. **A hypothesis log**: each rule, belief and voice note turned into a question, the answer, and the source
   rows. When two methods give different numbers, the difference is recorded and explained.
2. **Ranked problems**, each with a rupee size, the rows or pages that prove it, and its owner. A number with
   no source doesn't count.
3. **A view on the CFO's ask**: how much of the money his request would recover, with evidence.
4. **A plan for the money**: which problems the solution addresses, who uses each part and when, and rupees
   recoverable a year.
5. **A decision log**: what was skipped and why. The panel "will ask why you skipped the obvious".
6. **A sources list** for the deck appendix (regulator sites, with the date of the version read).
7. **The check set**: 10 to 20 real records with the right output agreed by hand. The 30 claim emails in §12
   are the natural pool.

### 21.2 Suggested plan (8 days from Sat 14 Nov)

| Day | Work |
|---|---|
| Sat 14 | Clean environment. Clean and join the CSVs. Reconcile to the QBR (primary, claims %, fill rate, FOC %). Post the client questions. |
| Sun 15 | Test and size H1 to H9. Hypothesis log. Ranking. |
| Mon 16 | Regulatory and industry research at source. Discovery note draft. Choose users and scope. Deploy the untouched starter to Vercel so deployment risk is retired early. |
| Tue 17 | Design: graph, code/model table, `config.py`. First vertical slice live (one claim in, one correct answer out). |
| Wed 18 | Remaining rules with tests. Check set built and run. |
| Thu 19 | Second and third views if evidence supports them. Batch mode showing rupees caught. |
| Fri 20 | Architecture note. Deck (12 slides). Evidence appendix. |
| Sat 21 | Demo rehearsal on a phone, including one "needs a person" case. Fixes only. |
| Sun 22 | Submit early in the day. |
