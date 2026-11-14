# 03 — Glossary: every term, its practical meaning, and how to use it

Labels and source keys: see [README](README.md).

**How to read this table.** "Where it appears" tells you which source uses the term, so you can see it in
context. "Def. source" says whether the *definition* comes from the pack (**FACT**), from our analysis (**INTERP**),
or from general industry knowledge that has not been checked at source (**BACKGROUND**). Many terms are deliberately
**not** defined in the pack — the reader's guide says "No glossary… Research it." [RG p.3]; the brief lists CFA,
PTS, NE returns, CN, DPCO, SLOB, OTIF and Schedule H1 as terms you must find out yourself [PB p.6].

---

## A. The players and places

| Term | Plain meaning | Use it like this | Where it appears | Def. source |
|---|---|---|---|---|
| **C&F / CFA** (Carrying and Forwarding agent) | Contracted regional warehouse that stores, dispatches and processes claims for the company, but never owns the stock | "Lucknow C&F had zero stock on 20 SKUs at July month-end." | D1 §3, D3 throughout | FACT [D3 §1.1–1.2] |
| **CDC** | Central Distribution Centre, Bhiwandi — the company's one central warehouse | "Kolkata could return excess to the CDC, but it takes 10–14 days." | D1 §3; D3 Sch 2 §2.1, §2.5 | FACT |
| **Stockist** | Licensed independent wholesaler buying from the C&F | "156 stockists, coded STK0001–STK0156." | Everywhere | FACT [D1 §3] |
| **Sub-stockist** | Smaller wholesaler buying from a stockist | "Om Distributors' Agartala sub-stockist still holds half the B-complex." | D1 §3; IB-25 | FACT (named), BACKGROUND (role) |
| **Party / parties** | Trade slang for a customer (a stockist or chemist) | "Keep your parties ready" = prepare your stockists to buy | VN2, VN3, VN4 | INTERP from usage |
| **Chemist / retailer** | Pharmacy shop | "500,000 points of sale" | RG p.2; D1 §2 | FACT |
| **Godown** | Warehouse / storeroom (Indian English) | "Our godown and our parties are full." | IB-25; VN6; D4 §3 | BACKGROUND |
| **Plant / LL (loan-licence) site** | Company factory / contract manufacturer making product under the company's licence | "3 plants, 18 partners" | D1 §2, §3 | FACT (counts); BACKGROUND (LL meaning) |
| **Territory** | Area a C&F serves, e.g. CF-E01 Kolkata = WB, OD, BR, AS, NE states | | D1 §3.2 | FACT |
| **North / East / South / West** | Regions: N01 Gurugram, N02 Lucknow, E01 Kolkata, W01 Bhiwandi, S01 Chennai, S02 Hyderabad | | D1 §3.2 | FACT |
| **Hooghly / Deccan / Awadh / Arvind / Konkan / Coromandel** | Names of the C&F firms (Kolkata / Hyderabad / Lucknow / Gurugram / Bhiwandi / Chennai) | "Deccan C&F had no Amox-Clav" = Hyderabad | D1 §3.2; VN3 | FACT |

## B. The people and roles

| Term | Plain meaning | Where | Def. source |
|---|---|---|---|
| **CFO** | Chief Financial Officer — Rohan Mehta, project sponsor | D1 §4 | FACT |
| **NSM** | National Sales Manager, Primary Care — Arjun Sethi; owns targets and schemes | D1 §4; D2 §4.3 | FACT |
| **Head SC** | Head of Supply Chain — Kavita Rao; planning, CDC, C&F contracts | D1 §4 | FACT |
| **Controller, Commercial Finance** | Neha Bansal — credit notes, claims accounting, scheme accruals | D1 §4 | FACT |
| **Demand Planning lead** | Vaishali Kapoor — national forecast and allocation | D1 §4 | FACT |
| **RDM** | Regional Distribution Manager — Subhajit Banerjee for the East; C&F and transporter performance | D1 §4; D3 Sch 2 §2.2, §2.5 | FACT |
| **RSM** | Regional Sales Manager — confirms stock norms before schemes; can release credit block once | D2 §3.2, §4.5 | FACT (role), BACKGROUND (expansion) |
| **AM** | Area Manager — sales manager below the RSM; approves no-invoice claims (§5.4) | D2 §5.4; IB-15 | FACT |
| **MR** | Medical Representative — field salesperson | VN2 | BACKGROUND |
| **Field force** | All MRs and their managers; 412 people in Primary Care | D6 §4 | FACT |
| **SteerCo** | Steering committee: CFO, Head SC, NSM — our panel | D1 §6; PB p.7 | FACT |
| **Commercial Excellence** | Internal team running Project Sankalp (Anita Desai, Priya Nair) | D1 §4; D4 | FACT |
| **Sales Ops** | Team that drafts and issues scheme circulars | D1 §5; IB-11 | FACT |
| **"Sharma ji", "Sandeep ji"** | Pfizer staff addressed in voice notes; role unknown ("ji" is a respectful suffix) | VN1, VN2 | OPEN (who they are); BACKGROUND ("ji") |
| **"da", "dada"** | Bengali "elder brother", a respectful address | IB-03; VN6 | BACKGROUND |

## C. Products and stock

| Term | Plain meaning | Use it like this | Where | Def. source |
|---|---|---|---|---|
| **SKU** | One sellable product-pack (code PFL1001–PFL1603) | "36 SKUs in scope" | D1 §2.1 | FACT |
| **GM portfolio / Primary Care** | General Medicines — everyday prescription products sold through the trade | | D1 §2.1 | FACT |
| **TA** | Therapy area (anti-infectives, vitamins, respiratory…) | "Vitamins, anti-infectives and respiratory were 87% of Q1 FY27 claims" | D1 §2.1; D6 §3.1 | FACT (list; 33% + 28% + 26% in D6 §3.1) |
| **Molecule** | The active ingredient (e.g. azithromycin), regardless of brand | "some UP stockists now buy the same molecules from other companies" | D4 §3 | BACKGROUND |
| **Brand vs generic description** | Trade names like "Monte-LC" vs generic "Montelukast + Levocetirizine". Analysis files must use generic descriptions and SKU codes. | | D1 §2.1 | FACT |
| **Trade shorthand** | Amox-Clav = PFL1002; Azithro = PFL1001; Monte-LC = PFL1301; B-complex = PFL1101; Panto 40 = PFL1401; Telmi 40 = PFL1504; Atorva 10 = PFL1501; Amlo 5 = PFL1503 | | VN1–VN3; EMLs | INTERP (mapped to `sku_master.csv`) |
| **Rx** | Prescription | "Rx support on the Tier A brands" = doctors are prescribing them | D4 §3; D6 §2 | BACKGROUND |
| **Batch / lot** | One production run with one expiry | | Everywhere | FACT |
| **Expiry** | Last valid date; month-end here | | D1 §5.2 | FACT |
| **Shelf life** | Manufacture to expiry: 18/24/36 months | | D1 §2.1 | FACT |
| **RSL** | Residual shelf life — life left at a date | "Annapurna got a batch with 43% RSL" | D2 §7.1; F01 Problem 3 | FACT (rule); DATA (43%) |
| **FEFO** | First expiry, first out — pick the soonest-expiring batch first | "Kolkata stopped picking FEFO in Feb." | D3 §6.3 | FACT |
| **FIFO** | First in, first out — not the rule here (the VN6 analysis wrongly says FIFO) | | VN6 analysis | INTERP |
| **Blocked / restricted stock** | Stock under 60 days to expiry; cannot be picked, will be destroyed | | D2 §7.2; D3 Sch 2 §2.3 | FACT |
| **Write-off** | Booking destroyed stock as a loss | | D2 §7.2; D1 §4 | FACT |
| **Quarantine** | Area holding verified claim stock until destruction | | D3 Sch 2 §2.6 | FACT |
| **Pallet position** | One storage slot for a pallet; C&F storage fee is per pallet position | "Hooghly took three extra pallet positions" | D3 §5.1; D4 §5 | FACT |
| **Bin / rack** | Storage location; WMS proposes bin and batch | "Old lots behind rack I-14" | D3 §4.1; VN6 | FACT |
| **Strip / pack / box** | A strip of tablets is one pack here; a "box" of 10 strips is an outer unit | "43 boxes (10 strips each)" — needs a person | `sku_master.csv`; EML-008 | FACT (packs); INTERP |
| **SLOB** | Slow-moving and obsolete stock | | PB p.6 (listed term only) | BACKGROUND |

## D. Sales, prices and money

| Term | Plain meaning | Use it like this | Where | Def. source |
|---|---|---|---|---|
| **Primary sales** | Company → stockist invoices; visible | "Primary was ₹51.36 cr in Q1 FY27." | RG p.2; D6 | FACT |
| **Secondary sales** | Stockist → chemist; invisible here | | RG p.2; D1 §3 | FACT |
| **Tertiary / offtake** | Chemist → patient sales (consumption) | "Bengal offtake is down" | IB-04 | BACKGROUND |
| **MRP** | Maximum retail price, printed, tax-inclusive | | D2 §2.1 | FACT |
| **PTR** | Price to retailer (chemist) | | D2 §2.2 | FACT |
| **PTS** | Price to stockist; taxable value; the valuation basis for everything | "Claims are valued at PTS." | D2 §2.3 | FACT |
| **GST** | Goods and Services Tax | | D2 Ann. A; §8.1 | FACT (12% used in example); BACKGROUND (current rate to verify) |
| **Credit note (CN)** | Document reducing what the stockist owes; a tax document | "Raise the CN within 30 days." | D2 §5.6; PB p.3 | FACT |
| **PD (price difference) CN** | Credit for stockist stock when MRP is cut | | D2 §6.2 | FACT |
| **CD** | Cash discount, 1% for payment in 7 days | | D2 §3.1 | FACT |
| **Credit limit / credit block** | Max outstanding balance; orders over it are held | | D2 §3.2 | FACT |
| **DSO** | Days sales outstanding — how long customers take to pay | | D2 §3.2 | BACKGROUND |
| **PDC** | Post-dated cheque — not accepted | | D2 §3.2 | BACKGROUND |
| **GTN** | Gross-to-net — deductions from gross sales | "GTN leakage above 6%" | D6 §2 | FACT (usage); BACKGROUND (term) |
| **P&L** | Profit and loss statement | "That claim loss won't come in our P&L" | VN3 | BACKGROUND |
| **Provision / refund liability** | Money set aside for expected returns (Ind AS 115) | | D6 §2, §3.2 | FACT |
| **Lakh / crore** | 100,000 / 10,000,000 | | Everywhere | BACKGROUND |
| **FY, Q1–Q4** | Financial year Apr–Mar; Q1 = Apr–Jun. FY27 = Apr 2026–Mar 2027 | | D6 header | FACT |
| **IPM** | Indian Pharmaceutical Market (whole market) | "Below IPM" | D1 §3; D6 §1 | BACKGROUND |
| **MAT** | Moving annual total — last 12 months | "AWACS MAT" | D6 §1 | BACKGROUND |
| **PCPM** | Sales per field rep per month | Noise for us | D6 §1 | BACKGROUND |
| **Target / incentive** | Sales quota and bonus; here linked to quarterly primary | | D6 §4; VN3 | FACT |

## E. Schemes

| Term | Plain meaning | Use it like this | Where | Def. source |
|---|---|---|---|---|
| **Trade scheme** | Quantity bonus offer to stockists | | D2 §4 | FACT |
| **QS** | Quarter-end scheme | "QS-FY27Q2-A" = Q2 FY27 Tier A | D2 §4.2; Ann. B | FACT |
| **Tier A / Tier B** | Main / second-tier scheme products; 10+2 / 10+1 | | D2 Ann. B | FACT |
| **10 + 2** | 2 free for every 10 bought | | D2 Ann. B; VN1–VN3 | FACT |
| **FOC / bonus / free goods** | Free packs under a scheme | | D2 §4.1, §4.6 | FACT |
| **MOQ** | Minimum order quantity — 1.5× average monthly purchase | | D2 §4.1; Ann. B | FACT |
| **Scheme cap** | Free goods ≤ 3% of quarter primary | "Above the cap 7 of the last 8 quarters" | D2 §4.4; F01 | FACT; DATA |
| **Cap exception** | CFO approval to exceed the cap | | D2 §4.3; IB-12–13 | FACT |
| **Stock norm** | No scheme if stockist holds > 2.5 months' secondary | | D2 §4.5 | FACT |
| **Circular** | Sales Ops document announcing a scheme (e.g. SC/26/09) | | D2 Ann. B; IB-11 | FACT |
| **Scheme overlay** | Extra volume Sales expects from a scheme, added to the forecast | "One number per SKU two weeks before quarter-end" | D4 §6; VN5 | FACT |
| **POB** | Order booked by the field rep with the stockist (pack does not expand it; "personal order booking" is our reading) | "The field's POB numbers prove it" | D2 §4.5; D4 §3 | BACKGROUND |
| **Push billing / channel stuffing** | Loading stock into the trade at quarter-end to hit targets | "Push billing in the last 10 days" | VN3 | FACT (phrase spoken); BACKGROUND (term) |
| **Season-launch, new-stockist schemes** | Other scheme types; none issued since Nov 2024 | | D2 §4.2 | FACT |

## F. Returns and claims

| Term | Plain meaning | Where | Def. source |
|---|---|---|---|
| **NE** | Near expiry: within 90 days of expiry | D2 §5.2 | FACT |
| **Expired claim** | After expiry, up to 90 days | D2 §5.2 | FACT |
| **BED** | Breakage-type non-saleable return (not expanded in pack) | D1 §5; D2 §1 | BACKGROUND (expansion) |
| **Breakage in transit / short supply claim** | Damage or missing packs on receipt; 7-day window | D2 §5.2 | FACT |
| **LBE** | Claims by AIOCD members, settled as NE (not expanded in pack) | D2 §5.1 | OPEN / BACKGROUND |
| **SR** | Saleable return — never accepted | D2 §1, §5.1 | FACT |
| **Claims register** | Monthly Excel of all claims, consolidated by Finance | D1 §5; D4 §4 | FACT |
| **Claim number** | Format CLM-yymm-nnnnn | D3 Sch 2 §2.6 | FACT |
| **Physical verification** | C&F counts and inspects the returned goods within 10 working days | D2 §5.6 | FACT |
| **Duplicate claim** | Same goods claimed twice | IB-06; F01 Problem 5 | FACT; DATA |
| **Resubmission** | Stockist sends a claim again (often because the CN is late) | IB-07, IB-08; VN4; EML-019–022 | FACT |
| **TAT** | Turnaround time — claim to CN | D6 §1 | FACT (usage) |
| **Delivery challan** | Document accompanying goods that are not a sale (e.g. returns) | D2 §5.3 | BACKGROUND |
| **LR** | Lorry receipt — transporter's consignment note | D2 §5.3; D3 Sch 2 §2.3 | BACKGROUND |
| **POD** | Proof of delivery | D3 Sch 2 §2.3 | BACKGROUND |
| **Destruction certificate** | Proof of incineration listing batches and quantities | D3 Sch 2 §2.7 | FACT |

## G. Supply chain and systems

| Term | Plain meaning | Where | Def. source |
|---|---|---|---|
| **Fill rate** | Quantity delivered ÷ quantity ordered | D6 §1 | FACT (usage); DATA (our definition: ordered − invoiced − free; decision D15) |
| **OTIF / OTD** | On time in full / on-time delivery (transporter OTD = LR to POD) | PB p.6; D6 §1 | BACKGROUND; FACT (OTD definition in D6) |
| **Forecast / demand planning** | Predicting sales; here national SKU × month | D4 §6 | FACT |
| **MAPE** | Mean absolute percentage error — forecast error; ~14% here | VN5 | BACKGROUND (term); FACT (spoken figure) |
| **Demand sensing** | Vendor AI forecasting product | IB-22; D4 §1 | FACT (offered) |
| **S&OP** | Sales and operations planning — monthly process aligning sales and supply | D4 §2 | BACKGROUND |
| **Allocation share** | Each C&F's % of the national forecast | D3 Sch 2 §2.2 | FACT |
| **Annual planning review** | Where shares are reset; FY26's never completed | D3 Sch 2 §2.2; D4 §2 | FACT |
| **Top-up** | Manual extra shipment outside the plan | IB-17; VN5 | FACT |
| **STN / STO** | Stock transfer note / stock transport order — moving stock between company locations | D1 §3; D3 Sch 2 §2.1 | BACKGROUND |
| **IDT** | Inter-depot transfer (C&F to C&F) — not allowed | D1 §6; D4 §2 | BACKGROUND (expansion); FACT (not allowed) |
| **Return to CDC** | Only way to move excess between C&Fs, via the CDC | D3 Sch 2 §2.5 | FACT |
| **SAP (SD/MM/FI)** | The company's ERP: sales, stock, finance | D1 §5 | FACT |
| **WMS** | Warehouse management system at each C&F; company has no access | D1 §5; D3 §4 | FACT |
| **GRN / PGI** | Goods receipt note / post goods issue | D3 §4.1–4.2, Sch 2 §2.1 | BACKGROUND |
| **MKT** | Mean kinetic temperature — temperature-exposure measure | D3 §3.2 | BACKGROUND |
| **IRN / IRP** | Invoice reference number / invoice registration portal (GST e-invoicing) | D1 §5; D2 §8.1 | BACKGROUND |
| **GSTR-1** | Monthly GST return of outward supplies | D4 §4 | BACKGROUND |
| **HSN** | Tax classification code on invoices | D2 §8.1 | BACKGROUND |
| **E-way bill** | Government document for moving goods by road | D2 §8.1; D3 §4.2 | BACKGROUND |
| **SSS / DMS / AWACS** | Secondary sales statement / distributor management system / market audit | D1 §3 | FACT (status); BACKGROUND (what they are) |

## H. Regulation

See [file 02 §10](02_pharma_domain_fundamentals.md). Terms: Drugs and Cosmetics Act 1940, Drugs Rules 1945,
Forms 20B/21B, Rule 65, Schedule H1, CDSCO, GDP, WS-02, DPCO 2013 (paras 14, 16, 20), NLEM 2022, NPPA, WPI,
UCPMP 2024, Ind AS 115, SPCB, AIOCD. All cited by number in the pack [D1 §3.1; D2; D3 §3]; plain meanings are
**BACKGROUND** until researched.

## I. Project words

| Term | Meaning | Source |
|---|---|---|
| **Project Sankalp** | The client's name for this engagement | D1 cover |
| **Charter** | The agreed scope and constraints, 20 Oct 2026 | D1 §6 |
| **QBR** | Quarterly business review | D6 |
| **FDE** | Forward deployed engineer — you | RG p.2 |
| **Accuracy bar** | The three rules every on-screen number must meet | PB p.5–6 |
| **Check set** | 10–20 real records with hand-agreed answers | PB p.6 |
| **"Needs a person"** | The tool's honest answer when the data cannot decide | PB p.6 |
| **LangGraph** | The workflow framework the pilot must use | PB p.4 |
