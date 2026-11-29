# 02 — Pharma domain fundamentals: how this business works

Labels and source keys: see [README](README.md). Terms in **bold** are in the [glossary](03_glossary.md).

---

## The short version (read this first)

A medicine is made in a factory, released in **batches** that each carry an **expiry date**. The company keeps it
in one central warehouse, sends it once a month to six regional warehouses run by contractors (**C&F agents**),
and sells it from there to **stockists** (wholesalers). That sale — company to stockist — is called **primary
sales**, and it is the only sale the company can see. Stockists sell on to pharmacies (**chemists**), who sell to
patients; that onward sale is **secondary sales**, and the company cannot see it.

To push sales at the end of each quarter, the company offers **schemes** ("buy 10, get 2 free"). Because the
company traditionally **takes back expired stock** from stockists and refunds them with a **credit note**, the
stockist carries little risk in over-buying. Stock bought on a scheme that patients never needed ages on shelves
and comes back months later as an **expiry claim** — a cost to the company. Meanwhile, because stock is split
between warehouses using shares fixed two years ago, one region runs dry while another overflows.

That is the whole project in one paragraph. The rest of this file explains each piece.

---

## 1. The cast: who is in the chain

Think of it like a newspaper supply chain: printing press → central depot → regional distributors → newsagents
→ readers. The difference: medicines expire, are tightly regulated, and the end buyer (the patient) does not
choose the product — the doctor does.

```
 FACTORY            CENTRAL WAREHOUSE        REGIONAL WAREHOUSE        WHOLESALER          SHOP           END USER
 Plant or      ──►  CDC Bhiwandi       ──►   C&F agent (6)       ──►   Stockist (156) ──►  Chemist   ──►  Patient
 contract site      (central hub)      STN   (contractor, stock   Pfizer   (independent   stockist  (retail     (on a
 3 plants +         monthly allocation       still Pfizer's)     invoice   business,      invoice   pharmacy)   doctor's
 18 partners                                                    = PRIMARY  owns stock)  = SECONDARY             prescription)
                                                                  SALE                      SALE
          ◄────────────── expiry, breakage and short-supply CLAIMS flow back this way ──────────────
```
Source: **FACT** [RG p.2; PB p.3; D1 §3 p.2]

| Player | Who they are | Plain-language analogy | Source |
|---|---|---|---|
| **Plant / loan-licence site** | Where medicines are made. 3 own plants (Goa, Visakhapatnam, Ahmedabad JV) and 18 contract sites | The bakery | FACT [D1 §2 p.1] |
| **CDC (Central Distribution Centre), Bhiwandi** | The company's single central warehouse near Mumbai. Receives released batches, ships to the six C&Fs once a month | The main depot | FACT [D1 §3 p.2; D3 Sch 2 §2.2 p.3] |
| **C&F agent / CFA** (Carrying and Forwarding agent) | A contracted warehouse operator for a territory. Stores, picks, packs, dispatches, processes returns and claims. **It never owns the stock** — "Title in the products remains with the Company until they are invoiced to a stockist." Paid fees. | A third-party logistics provider, like a fulfilment centre that stores goods for a brand | FACT [D3 §1.1–1.2 p.1; §5.1 p.2] |
| **Stockist** | An independent licensed wholesaler. Buys from the C&F (the C&F issues a *Pfizer* invoice), owns that stock, sells to chemists in its area. Needs drug licences (Forms 20B/21B). | A wholesale distributor | FACT [D1 §3 p.2; D2 §8.2 p.4] |
| **Sub-stockist** | A smaller wholesaler who buys from a stockist, usually in remoter towns (e.g. Agartala buying from a Guwahati stockist) | A sub-distributor | FACT (named in D1 §3: "Retail / sub-stockist"); example in [D5 IB-25 p.6] |
| **Chemist / retailer** | The pharmacy shop. About 500,000 points of sale nationally | The corner shop | FACT [RG p.2; D1 §2 p.1] |
| **Doctor (HCP — healthcare professional)** | Writes the prescription that creates demand. The pack excludes HCP data. | The person who decides what is bought, though they never pay for it | FACT [D1 §6 p.4: "No HCP data"]; INTERP on role |
| **MR (medical representative) / field force** | Company salespeople who visit doctors and also take orders from stockists. 412 people in Primary Care. | Brand ambassadors who also act as order-takers | FACT [D6 §4 p.2: field force 412]; BACKGROUND on what MRs do |
| **Transporter** | Trucking company moving goods from C&F to stockist (freight arranged by the C&F, reimbursed by the company) | Courier | FACT [D3 §5.2 p.2] |

### Why the chain looks like this — BACKGROUND

- Indian pharma typically sells through this multi-tier trade channel because there are hundreds of thousands of
  small pharmacies; no company can deliver to each one. Stockists consolidate many companies' products for a
  local area.
- C&F agents are common in India partly for tax and logistics reasons: a regional warehouse lets the company bill
  from inside each region. The pack confirms the C&F holds "a GST registration as an additional place of business
  of the Company where required" **FACT** [D3 §3.1 p.1].

---

## 2. Primary vs secondary sales — the company's blind spot

| | Primary sales | Secondary sales |
|---|---|---|
| Who sells to whom | Company (via C&F) → stockist | Stockist → chemist |
| Document | Pfizer invoice | Stockist's own invoice |
| Can the company see it? | **Yes**, in SAP | **No** |
| Source | FACT [RG p.2; D1 §3 p.2] | FACT [D1 §3 p.2: "Secondary visibility for GM is nil. No SSS; DMS pilot (2023) discontinued. AWACS gives IPM-level secondary only, not by stockist."] |

**Why this matters (INTERP):** the company knows what it *shipped* to each stockist, but not what the stockist
*sold* to pharmacies, nor how much stock is sitting in the stockist's godown (warehouse). So:

- It cannot tell if a stockist is overloaded before offering a scheme (policy §4.5 requires this check, but it
  relies on data the company does not receive — see scenario S1).
- A big quarter-end "sale" may simply be stock moved from the company's shelf to the stockist's shelf — not
  medicine reaching patients.

**Analogy:** a publisher that knows how many books it shipped to bookshops but has no idea how many were sold to
readers. If it judges success by books shipped, it can look great right up to the moment the unsold books come
back.

The pack itself says: "The company cannot see what stockists sell to chemists. You infer it." **FACT** [RG p.3]

**Things that would give visibility, and why they do not:**

| Tool | What it is | Status here | Source |
|---|---|---|---|
| SSS (secondary sales statement) | A monthly report from each stockist of what it sold and holds | Not received for this portfolio | FACT [D1 §3 p.2; D2 §4.5 note p.3] |
| DMS (distributor management system) | Software at stockists that uploads their sales and stock | 2023 pilot stopped "because stockists did not upload data" | FACT [D4 §3 p.2] |
| AWACS | A market-research audit of pharmacy sales across India | Gives only market-level figures ("IPM-level"), not by stockist | FACT [D1 §3 p.2]; BACKGROUND: AWACS is a commercial pharmacy-audit service |

---

## 3. How a medicine is identified: SKU, batch, expiry, shelf life

| Concept | Plain meaning | Example from the data | Source |
|---|---|---|---|
| **SKU** | One sellable product in one pack size | PFL1002 = "Amoxicillin 500 mg + Clavulanic acid 125 mg tablets", strip of 6 | FACT [DATA `sku_master.csv` row 3] |
| **Batch (lot)** | One production run. Every pack in a batch has the same batch number, manufacture date and expiry date | Batch E2540483 of PFL1404 (Ondansetron) | FACT [D5 IB-01 p.1] |
| **Expiry date** | Last date the medicine may be sold or used. In this company expiry is the month-end. | "Expiry is month-end." | FACT [D1 §5.2 p.3] |
| **Shelf life** | Total life from manufacture to expiry: 18, 24 or 36 months here | Vitamins 18–24 m; CNS 36 m | FACT [D1 §2.1 p.1; `sku_master.csv`] |
| **RSL (residual shelf life)** | How much life is *left* on a pack on a given date, often as a % of total shelf life | A 24-month product with 10 months left has 42% RSL | INTERP (worked example); rule in D2 §7.1 |

**Why the batch is the heart of everything (INTERP):** every claim, credit note, pick and destruction is per
batch. A claim is only valid if the stockist really received *that batch* from the company (D2 §5.3, §5.5), and
only within a time window counted from *that batch's* expiry (D2 §5.2). Get the batch wrong and the money and the
tax document are wrong. The reader's guide: "a claim approved on the wrong batch becomes a credit note, which is real money
and a tax document." **FACT** [RG p.3]

**Reading a batch number (DATA, our observation, not a client rule):** every one of the 663 batches follows the
pattern month letter + 2-digit year + last 3 digits of the SKU + serial, e.g. `E2540483` = May 2025, SKU …404,
serial 83 [N00 §5]. Handy for spotting typos, but the batch master is the only source of truth.

---

## 4. Prices: MRP, PTR, PTS — the margin ladder

Each layer of the chain earns a margin. The company works backwards from the printed retail price.

| Price | Who pays it | Rule | Source |
|---|---|---|---|
| **MRP** (maximum retail price) | Patient, at the pharmacy | Printed on every pack, includes all taxes. For price-controlled medicines it cannot exceed the government ceiling plus GST | FACT [D2 §2.1 p.1] |
| **PTR** (price to retailer) | Chemist, to the stockist | Gives the chemist a 20% margin worked back from MRP excluding GST | FACT [D2 §2.2 p.1] |
| **PTS** (price to stockist) | Stockist, to the company | Gives the stockist a 10% margin on PTS, worked back from PTR. **PTS is the taxable value on the invoice and the basis on which free goods, returns and credit notes are valued.** | FACT [D2 §2.3 p.2] |

**Worked example (the policy's own Annexure A)** **FACT** [D2 Ann. A p.5]: MRP ₹100, GST 12%

```
MRP net of GST  = 100 / 1.12 = ₹89.29
PTR             = 89.29 / 1.20 = ₹74.40   (chemist keeps ~₹14.89)
PTS             = 74.40 / 1.10 = ₹67.64   (stockist keeps ~₹6.76)
```

**Practical meaning:** when anyone in this project says "₹5 crore of claims", they mean valued at **PTS** — what
the company charges the stockist. The overview insists: "All valuation for Project Sankalp uses these PTS and MRP
values" from `sku_master.csv`. **FACT** [D1 §5.1 p.3]

**Price control in brief (BACKGROUND, to verify at source):** India regulates prices of essential medicines.
The **NLEM** lists essential medicines; the **DPCO 2013** (Drugs Price Control Order) lets the regulator **NPPA**
fix ceiling prices for them ("scheduled formulations") and revises them each April in line with the wholesale
price index (WPI). Non-scheduled medicines may raise MRP by only a limited percentage a year (para 20). The pack
cites these by paragraph number only **FACT** [D1 §3.1 p.2; D2 §2.1, §6 p.1, p.4]. In our data, 19 of 36 SKUs are
marked `nlem_scheduled = Y` **FACT** [DATA `sku_master.csv`].

**Price revisions** **FACT** [D2 §6 p.4]: if MRP goes down, stockists get a price-difference (PD) credit note for
stock they hold (claimed within 30 days with a batch-wise stock statement); if MRP goes up, old packs are sold at the old printed MRP and the company takes nothing back.

---

## 5. Credit terms — how the stockist pays

**FACT** [D2 §3 p.2]

- Standard credit: **30 days** from invoice. 1% cash discount (CD) if paid within 7 days.
- Each stockist has a **credit limit** in SAP. Orders over the limit go on **credit block** until paid (the
  regional sales manager may release once, up to 20%).
- **Credit notes are adjusted against the stockist's outstanding balance** in the month issued.

**Why this matters (INTERP):** a stockist waiting for a refund (credit note) may stop paying current invoices
(this happens — [D5 IB-19; VN4; EML-024]). Unpaid balances can push the stockist into credit block, which stops
new orders. So slow credit notes can show up as *lower fill rate*. Our notes flag this as a possible cause the
data cannot separate (OPEN Q17) [N00 §19.1 item 5].

---

## 6. Trade schemes — "10 + 2 free"

### 6.1 What a scheme is

A **trade scheme** is a bonus offer to the stockist: order at least a minimum quantity, get free packs.
"10 + 2" means for every 10 packs bought, 2 more free. The free packs are called **FOC** (free of cost) or bonus.
**FACT** [D2 §4.1 p.2]

**Analogy:** a supermarket supplier offering a shop "buy 10 crates, get 2 free" in the last week of the quarter so
the supplier's quarterly sales look good. The shop's shelves fill up; whether shoppers buy more is another matter.

### 6.2 The rules on paper **FACT** [D2 §4 p.2–3; Ann. B p.5–6]

| Rule | Detail | Source |
|---|---|---|
| Types | Quarter-end scheme Tier A (main products), Tier B (second-tier, lower free ratio), season launch, new stockist | D2 §4.2 p.2 |
| Only QS since Nov 2024 | "Since 15 November 2024 the quarter-end schemes are the only schemes that have been issued" | D2 §4.2 p.2 |
| Timing | Valid from the **22nd of the last month of the quarter to month-end** (about 9 days) | D2 Ann. B p.5 |
| Minimum order (MOQ) | **1.5 × the stockist's average monthly purchase** of that SKU over the previous 3 months | D2 Ann. B p.5; §4.2 p.2 |
| Approval | Sales proposes → Commercial Finance checks cost accrual → **NSM approves**. Above the cap also needs **the CFO** | D2 §4.3 p.2 |
| **Cap** | Free goods at PTS in a quarter **≤ 3% of the quarter's primary sales** | D2 §4.4 p.2 |
| **Stock norm** | No scheme to a stockist whose stock of that SKU exceeds **2.5 months of average secondary sales**; the RSM confirms from the SSS | D2 §4.5 p.3 |
| …but | "SSS is not received for this portfolio… Section 4.5 is confirmed by the RSM on the basis of discussion with the stockist." | D2 §4.5 note p.3 |
| Accounting | Free lines billed at zero value; cost accrued at PTS as trade spend in "GTN" | D2 §4.6 p.3 |

**Tier A products (10+2 since Dec 2024):** PFL1001 Azithromycin, 1002 Amoxicillin-Clavulanate, 1003 Cefixime,
1101 B-complex, 1102 Calcium+D3, 1103 Methylcobalamin, 1105 Multivitamin syrup, 1202 Aceclofenac+Paracetamol,
1301 Montelukast+Levocetirizine, 1303 Ambroxol syrup. **Tier B (10+1):** PFL1004, 1104, 1201, 1302, 1401.
**FACT** [D2 Ann. B p.5]. **DATA observation:** all five 18-month (shortest-life) SKUs are Tier A [N00 §6.1].

### 6.3 Why companies run schemes, and why they backfire — BACKGROUND + INTERP

- Sales teams have **quarterly targets**. Here the incentive plan is "linked to quarterly primary sales targets"
  since Q3 FY25 **FACT** [D6 §4 p.2], and a rep says it pays "only on 100% primary… At 96%, it's zero" **FACT
  (spoken)** [VN3].
- The quickest way to hit a primary target is to get stockists to buy more in the last days of the quarter —
  **push billing** or **channel stuffing**. In FY26, 30% of each quarter's sales were invoiced in the last 9 days
  **FACT** [D6 §1.1 p.1].
- Because the company takes back expired stock, the stockist's risk is low: a rep told a stockist "don't worry
  about expiry. The company takes it back. Just put a claim." **FACT (spoken)** [VN3].
- So scheme stock that patients do not need sits in the trade, ages, and returns as expiry claims later.
  **DATA:** about ₹10 of every ₹100 supplied on a scheme comes back as extra expiry; Tier A batches with no scheme packs return 1.8%, mostly-scheme batches 10.1% [F01, 29 Nov; D483 replaces the earlier "7.0% vs 1.8%"].

---

## 7. Returns and claims — how stock and money flow backwards

### 7.1 Kinds of return **FACT** [D2 §1 p.1; §5.1–5.2 p.3]

| Kind | Meaning | Accepted? | Window |
|---|---|---|---|
| **SR** — saleable return | Good stock sent back because the stockist doesn't want it | **Never** | — |
| **NE** — near expiry | Stock that will expire within 90 days | Yes | From 90 days before expiry to the expiry date |
| **Expired** | Stock past expiry | Yes | From expiry to 90 days after; **never after 90 days** |
| **Breakage in transit** — part of what the pack calls **BED** (the pack never expands BED; "breakage, expiry, damage" is the usual trade reading — BACKGROUND) | Damage found on receipt | Yes | Within 7 days of invoice |
| **Short supply** | Fewer packs received than invoiced | Yes | Within 7 days of invoice |
| **LBE** | Claims raised by members of AIOCD (BACKGROUND: the national chemists' and druggists' association); settled like NE | Yes | Same as NE |

(LBE's exact expansion is not given in the pack — OPEN/BACKGROUND, decision log §K item 1.)

**Analogy:** a bookshop that can send back unsold books for a refund, but only books that are about to go out of
date, only within a fixed window, and only books the publisher can prove it sold to that shop.

**Why the company takes back expired stock at all — BACKGROUND:** in Indian pharma, taking back expired goods
from the trade is a long-standing trade norm negotiated with chemist associations. The pack confirms the norm
exists ("LBE claims raised by AIOCD members are settled on the same terms as NE" [D2 §5.1 p.3]); its history is
background.

### 7.2 What a valid claim must contain **FACT** [D2 §5.3–5.5 p.3]

1. A signed claim form listing **SKU, batch, expiry and quantity** per line.
2. The **original Pfizer invoice number** on which the stock was supplied.
3. The physical stock, sent to the C&F in sealed cartons with a delivery challan and LR (lorry receipt).
- **No invoice?** Since v4.2 (01 Apr 2025) the C&F may verify against the stockist's purchase ledger "with
  written approval from the Area Manager" (§5.4).
- **Quantity limit (§5.5):** claimed quantity for a batch ≤ packs of that batch invoiced to that stockist,
  free packs included.
- Returns are accepted **only at the C&F that billed the stock** (§5.1).

### 7.3 The claim lifecycle (who does what) **FACT** [D2 §5.6 p.4; D3 Sch 2 §2.6–2.7 p.3–4]

```
Stockist                 C&F agent                                    Commercial Finance          C&F + company
────────                 ─────────                                    ──────────────────          ─────────────
Sends claim form ──►  1. Log in claims register (CLM-yymm-nnnnn)
+ invoice no.         2. Check window, invoice ref, quantity limit
+ goods               3. Search register for earlier claim on same
                         stockist + batch  (duplicate check)
                      4. Physical verification within 10 working days
                      5. Send verified claim to Finance        ──►  Approve, raise CREDIT
                      6. Hold stock in quarantine                   NOTE in SAP within 30 days
                                                                    (IRN, GSTR-1)            ──► Monthly witnessed
                                                                                                 destruction by SPCB-
◄──────────── credit note adjusted against stockist's balance ─────                              authorised incinerator
```

- Valued at **PTS in force on the claim date**; the credit note references the original supply (§5.7).
- C&F earns **₹45 per claim line** processed [D3 §5.1 p.2] — **INTERP:** a resubmitted claim earns the C&F another fee.
- In practice the register is "a spreadsheet that each C&F sends monthly" and Finance's team of **two** consolidates;
  they "do not have time to check each claim against the billing history" **FACT** [D4 §4 p.2].

**Credit note (CN) in plain words:** a document that says "we owe you this much", reducing what the stockist owes
the company. It is a **tax document** under GST and is reported to the government invoice portal (IRP) **FACT**
[D1 §5 p.3; PB p.3]. So a wrong CN is wrong on paper, not just in a spreadsheet.

---

## 8. Getting stock to the right place: allocation, replenishment, FEFO

### 8.1 Monthly replenishment **FACT** [D3 Sch 2 §2.2 p.3]

1. Demand Planning forecasts each SKU **nationally**.
2. The **allocation plan** splits that national number between the six C&Fs using each C&F's **allocation
   share**, set in the **annual planning review**.
3. Each C&F is topped up to **2 months of its allocated volume**; one shipment may not exceed **1.2 months**.
4. Mid-year share changes go through the Regional Distribution Manager.

**Analogy:** a pizza chain that forecasts total pizzas for the country, then gives each store a fixed percentage
set last year. If one neighbourhood grows and another shrinks, the shares stay frozen until someone reviews them —
so one store runs out and the other throws pizzas away.

**What went wrong:** the shares are still the FY25 split; the FY26 review "never got done properly" because the
team was pulled into the Cipla brand transition **FACT** [D4 §2 p.1; VN5].

### 8.2 Short supply: no back orders **FACT** [D3 Sch 2 §2.4 p.3]

If the C&F cannot fill an order line in full, it invoices what it has and **cancels the rest**; the stockist must
reorder. **INTERP:** lost demand is invisible except as cancelled lines in the sales extract (blank batch, zero
invoiced) [D1 §5.4 p.3].

### 8.3 No direct transfers between C&Fs **FACT** [D3 §6.4 p.2; Sch 2 §2.5 p.3]

Stock cannot go from Kolkata straight to Lucknow. The only route is **return to CDC**: requested by the RDM,
approved by the Head of Supply Chain, company pays freight, takes **10–14 days**. Kavita: "two weeks, three
approvals, an STO, an e-way bill each way, and the CFA that has the stock always says it needs it. We did two
returns to CDC last year." **FACT** [D4 §2 p.2]

### 8.4 FEFO and the 60-day block **FACT** [D3 §6.3 p.2; Sch 2 §2.3 p.3; D2 §7 p.4]

- **FEFO — first expiry, first out:** always pick the batch that expires soonest. The warehouse system (WMS)
  proposes the batch; picking another needs a logged supervisor override.
- **60-day block:** stock with under 60 days to expiry is blocked and must not be picked; it is destroyed and
  **written off** against the inventory provision (a loss that is **not** a trade claim).
- **60% RSL rule:** stock billed to a stockist must have at least **60% of its total shelf life** left; the
  stockist may refuse anything less.

**Analogy:** a supermarket putting the milk that expires first at the front. If staff always grab from the front
and new milk is loaded at the front, the old milk at the back expires unsold.

**INTERP — the tension between the two rules:** FEFO pushes the oldest stock out first, but the oldest stock may
have less than 60% shelf life — so a FEFO-correct pick can still breach the 60% rule. Between "60 days left" and
"60% of life left" (for a 24-month product, 2 to 14.4 months left) stock is legal to pick but refusable by the
stockist [N00 §13 item 11].

---

## 9. Seasonality — demand is not flat **FACT** [D1 §2.1 p.1]

| Therapy area | Season |
|---|---|
| Anti-infectives (antibiotics) | Monsoon, Jul–Sep |
| Respiratory | Winter, Nov–Feb |
| Gastro | Mild summer lift |
| Vitamins, pain, cardio-metabolic, CNS | Flat / chronic |

**INTERP:** being out of antibiotics in July–September (as Lucknow and Gurugram were — [D5 IB-02; VN1; VN2]) loses
the best months of the year.

---

## 10. Regulation and tax — what you need to know (mostly BACKGROUND)

The pack cites these only by number **FACT** [D1 §3.1 p.2; D2 §2, §6, §8 p.1–4; D3 §3 p.1]. The brief says to read
them at source and note the version date **FACT** [PB p.6]. That research has **not been done yet**. Plain
meanings below are general knowledge to verify.

| Instrument | Plain meaning (BACKGROUND) | Where it bites in this project |
|---|---|---|
| Drugs and Cosmetics Act 1940, Drugs Rules 1945 | The law governing making, selling and storing medicines | Stockists and C&Fs need wholesale licences (Forms **20B/21B**); billing is blocked if a licence lapses (D2 §8.2); records under **Rule 65** (D3 §3.1) |
| **Schedule H1** | A list of drugs (many antibiotics among them) whose sales must be recorded in a register | "Schedule H1 sale records are the stockist's responsibility" (D2 §8.2) |
| CDSCO GDP guidance, company standard WS-02 | Good distribution practice: storage temperature, records, pest control | C&F premises rules (D3 §3.2); QA self-inspection 2–20 Nov (IB-20) |
| DPCO 2013, NLEM 2022, NPPA | Price control (see §4) | MRP ceilings and April revisions |
| GST: tax invoice, **IRN**, e-way bill, **GSTR-1** | Every invoice and credit note is registered with the government e-invoice system and reported in the monthly sales return | A wrong credit note is a wrong tax filing (PB p.3; D1 §5) |
| **Ind AS 115** refund liability | Accounting standard: if customers can return goods, the company must set aside a provision for expected returns | The auditors raised it by ₹0.9 cr (D6 §2) |
| **SPCB** | State Pollution Control Board — authorises the incinerators that destroy expired medicine | Monthly destruction (D3 Sch 2 §2.7) |
| **UCPMP 2024** | Code limiting what pharma companies may give doctors | Out of scope: "Benefits to HCPs are outside this policy and governed by UCPMP 2024" (D2 §4.1) |

---

## 11. The finance view — where expiry shows up in the accounts

| Item | Meaning | Source |
|---|---|---|
| **Returns provision** | Money set aside now for expected future returns. Q1 FY27: opened at ₹2.10 cr, charged ₹1.62 cr, utilised ₹1.27 cr against credit notes, closed at ₹2.45 cr. | FACT [D6 §3.2 p.2] |
| **GTN (gross-to-net)** | Everything that reduces gross sales to net: free goods, returns, discounts. "GTN leakage from returns and FOC together is now above 6% of gross." | FACT [D6 §2 p.2] |
| **Inventory write-off** | Stock destroyed at the C&F (60-day block) — a separate loss from trade claims, not in the CFO's "expiry returns %" KPI | FACT rule [D2 §7.2]; INTERP that the KPI misses it [N00 §13 item 4] |
| **Claim-to-CN TAT** | Turnaround time from claim to credit note: 44–47 days vs a 30-day policy | FACT [D6 §1 p.1] |

---

## 12. Traceability for this file

| Concept | Type | Primary source(s) |
|---|---|---|
| Channel: plant → CDC → C&F → stockist → chemist; claims flow back | FACT | RG p.2; D1 §3 p.2 |
| C&F is a service provider, title stays with company | FACT | D3 §1.2 p.1; D1 §3 p.2 |
| Secondary sales not visible; no SSS; DMS stopped | FACT | D1 §3 p.2; D2 §4.5 note p.3; D4 §3 p.2 |
| Expiry is month-end; shelf lives by TA | FACT | D1 §5.2 p.3, §2.1 p.1 |
| MRP/PTR/PTS ladder and PTS as valuation basis | FACT | D2 §2 p.1–2; Ann. A p.5; D1 §5.1 p.3 |
| Credit terms, credit block, CN adjustment | FACT | D2 §3 p.2 |
| Scheme types, timing, MOQ, cap, stock norm, approval | FACT | D2 §4 p.2–3; Ann. B p.5–6 |
| Incentive tied to quarterly primary | FACT | D6 §4 p.2; VN3 (spoken) |
| Return kinds, windows, valid-claim content, quantity limit | FACT | D2 §5.1–5.5 p.3 |
| Claim lifecycle, ₹45 per line, destruction | FACT | D2 §5.6 p.4; D3 §5.1 p.2, Sch 2 §2.6–2.7 p.3–4 |
| Allocation shares, 2-month top-up, 1.2-month cap | FACT | D3 Sch 2 §2.2 p.3 |
| No back orders; no CFA-to-CFA; return to CDC 10–14 days | FACT | D3 Sch 2 §2.4–2.5 p.3; D4 §2 p.2 |
| FEFO, 60-day block, 60% RSL | FACT | D3 §6.3 p.2, Sch 2 §2.3 p.3; D2 §7 p.4 |
| FEFO vs 60% RSL tension | INTERP | N00 §13 item 11 |
| Why the trade takes back expiry; regulator meanings | BACKGROUND | to verify at source (decision log §K item 1) |
