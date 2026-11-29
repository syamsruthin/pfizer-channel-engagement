# 01 — Project overview: what this is about and why it matters

Labels and source keys: see [README](README.md).

---

## 1. The project in three sentences

1. A pharmaceutical company's Indian business that sells everyday prescription medicines (antibiotics, vitamins,
   pain-killers, acidity tablets and so on) through wholesalers is **losing money at both ends of its supply
   chain at once**: too much stock comes back to it as expired goods, and at the same time it cannot supply
   orders in some regions. **FACT** [PB p.1, p.3; D1 App. A p.5]
2. The CFO has already decided what he thinks the fix is — "an AI demand forecasting tool" — but our job is to
   first find out **what is really happening and how much it costs**, then build the tool that recovers the
   most money. **FACT** [RG p.2; PB p.2–3]
3. We hand in a discovery note, an architecture note, a code repository, a **live, working pilot**, and a short
   deck, and defend them to a panel playing the client's steering group. **FACT** [PB p.4, p.7]

---

## 2. Who the client is (in plain words)

| What | Plain meaning | Source |
|---|---|---|
| "Pfizer Limited", domestic supply chain | The Indian arm of a drug company, specifically the team that moves medicines from factories to the market inside India | FACT [RG p.2; PB p.1] |
| General Medicines (GM) portfolio, also called Primary Care | Common prescription medicines a family doctor writes — not hospital-only drugs, vaccines or exports | FACT [D1 §2.1 p.1; D2 §1 p.1] |
| 36 SKUs in 7 therapy areas | 36 distinct products-in-a-pack (an "SKU" is one sellable item, e.g. "Azithromycin 500 mg, strip of 3"), grouped into 7 disease areas | FACT [D1 §2.1 p.1; DATA `sku_master.csv`, 36 rows] |
| 6 C&F agents | Six contracted regional warehouses (Gurugram, Lucknow, Kolkata, Bhiwandi, Chennai, Hyderabad) | FACT [D1 §3.2 p.2] |
| 156 stockists | 156 wholesalers who buy from those warehouses and sell on to pharmacies | FACT [PB p.3; DATA `stockist_master.csv`, 156 rows] |
| About ₹200 crore of sales a year | About ₹2,000 million (≈ ₹2 billion). Q1 FY27 alone was ₹51.36 crore. | FACT [PB p.3; D6 §1 p.1] |

**Indian number words you will hear all the time:** 1 lakh = 100,000. 1 crore = 100 lakh = 10,000,000.
So "₹8 lakh" = ₹800,000 and "₹5.2 cr" = ₹52 million. **BACKGROUND** (standard Indian usage)

---

## 3. The business problem, as the client sees it

### 3.1 The CFO's two numbers

Rohan Mehta, the CFO, wrote on 12 Oct 2026: **FACT** [D1 App. A p.5]

- "Expiry returns in GM were under 1% of primary two years ago and are about 3% this half."
- "In the same period fill rate fell, and the North is short on SKUs we are destroying elsewhere."
- "If we are short and long at the same time, our forecast is wrong."
- "I want an AI forecasting tool in place before the Q4 scheme cycle starts in January."

**In plain words:**

- **Expiry returns** — wholesalers send back medicine that has expired or is about to, and the company gives them
  their money back (as a "credit note"). That used to cost under 1 rupee in every 100 rupees of sales; now it
  costs about 3. **INTERP** of the quote above.
- **Fill rate** — of everything wholesalers ordered, how much the company actually delivered. It fell from about
  99.5% to about 91%. **FACT** [D6 §1 p.1]
- **"Short and long at the same time"** — one region has no stock ("short") while another has too much and is
  destroying it ("long"). The CFO concludes the forecast is wrong.

### 3.2 What the client's own scorecard shows

From the quarterly review pack **FACT** [D6 §1 p.1]:

| Quarter | Q1 FY26 | Q2 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 |
|---|---|---|---|---|---|
| Expiry claims as % of sales | 1.18% | 1.64% | 2.41% | 2.33% | 2.75% |
| Fill rate to stockists | 99.5% | 94.6% | 91.5% | 90.3% | 90.9% |
| Days from claim to credit note (policy: 30) | 47 | 46 | 44 | 45 | 46 |
| Free goods under schemes, % of sales (cap: 3%) | 4.68% | 3.75% | 3.47% | 3.19% | 3.69% |
| Primary sales, ₹ cr (gross, at PTS) | 52.52 | 51.84 | 50.42 | 49.37 | 51.36 |
| Growth on same quarter last year ("Below IPM") | 13.5% | 5.7% | −10.8% | −7.2% | −2.2% |
| C&F inventory at quarter end, ₹ cr ("Lower") | 17.49 | 15.35 | 13.89 | 13.14 | 14.05 |

Q1 FY27 expiry claims by therapy area, ₹ lakh [D6 §3.1 p.2]: vitamins 46.6, anti-infectives 39.1, respiratory 36.6,
gastro 11.2, pain 7.0, cardio-metabolic and CNS 1.0; total 141.5.

(Indian companies use an April–March financial year. "Q1 FY27" = April–June 2026. **FACT** [D6 header p.1])

### 3.3 Why it matters (why the money is real)

- **The auditors already forced a bigger provision.** The company had to set aside ₹0.9 crore more for future
  returns at the half-year, and the CFO "does not want to do that again at year end". **FACT** [D6 §2 p.2; D4 §1 p.1]
- **A credit note is a tax document.** If a claim is approved on the wrong batch or quantity, the company pays
  money it never gets back, and the GST paperwork is wrong too. **FACT** [PB p.3]
- **Lost customers.** Wholesalers in Uttar Pradesh are buying the same molecules from competitors because the
  Lucknow warehouse is empty. **FACT (said, not verified)** [D4 §3 p.2; VN1]; the data confirms Lucknow's stock-outs [F01 Problem 2]
- **Cash held hostage.** A wholesaler is holding back payment of current invoices until its old credit note
  arrives. **FACT (written by the stockist)** [D5 IB-19 p.5; VN4]

---

## 4. What we are actually asked to do

### 4.1 The charter (agreed 20 Oct 2026) **FACT** [D1 §6 p.4]

1. Diagnose the drivers of expiry returns and short supply, with evidence, and quantify each in rupees.
2. Propose an AI-enabled solution **owned by a named function and used routinely**.
3. Build a working pilot on the extracts in the pack.
4. Present to the steering committee: CFO, Head of Supply Chain, National Sales Manager.

**Constraints** **FACT** [D1 §6 p.4]: read-only on the data; no writing back into SAP; credit notes, write-offs,
returns to the central warehouse and scheme approvals **stay with their current owners — the pilot only
recommends or drafts**; every figure shown must trace to source records; no patient or doctor data.

### 4.2 The brief's goal: recover as much money as possible **FACT** [PB p.3]

- **Money first:** judged on rupees a year saved or protected, with the method shown.
- **Breadth counts:** the more of the company's problems the solution addresses (each working and evidenced), the better.
- **One system:** one LangGraph workflow can serve more than one problem and more than one user.

### 4.3 The accuracy bar (applies on the live URL) **FACT** [PB p.5–6]

1. Every number has a source (file and row, or policy clause).
2. Nothing is invented: if the data cannot answer, say "not found" or "needs a person". A guess is a failure even
   when it happens to be right.
3. Show a check set of 10–20 real records with hand-agreed answers, and how many the pilot gets right.

### 4.4 What we hand in and how it is scored **FACT** [PB p.4, p.7]

Five deliverables: 2-page discovery note, 2-page architecture note, private repository (LangGraph, README,
AGENTS.md, tests for every rule), a deployed pilot, a deck of at most 12 slides with a live demo. Deadline
Sun 22 Nov 2026 (revised submission date: 29 Nov 2026). Scoring: problem discovery 20, research and reasoning 20, design choices 15, money and
coverage 15, working pilot 15, accuracy 15.

**INTERP:** 40 of 100 marks are for understanding the business and the trade (discovery + research). That is why
this onboarding guide exists: the panel will test whether you understand *why* the problems happen.

---

## 5. The twist: the CFO's answer is probably not the right one

The reader's guide warns: "No page says 'the problem is X'". **FACT** [RG p.3]. The brief lists "a tool built
because someone asked for it, with no evidence that it fixes anything" as **not rewarded**. **FACT** [PB p.8]

What the evidence says (details in files 08 and 10):

| CFO's belief | What the evidence shows | Label |
|---|---|---|
| "Our forecast is wrong" | The planner says forecast error has stayed around 14% "same band as always" while both KPIs got worse [VN5] | FACT (said by planner) + INTERP |
| Being short in one place and long in another means the forecast is wrong | Head of Supply Chain: "national stock is sufficient" [D6 §2 p.2, §5 Item 3 p.4]. Our data: Lucknow's share of sales rose while its share of stock fell to 3.4%; Kolkata's share of stock rose to 30.2% [F01 Problem 2] | FACT + DATA |
| Returns come from bad forecasting | about two-thirds of the last year's expiry claims (₹3.6 cr of ₹5.41 cr) are the extra that goes with scheme buying: about ₹10 back for every ₹100 supplied on a scheme [F01, 29 Nov; `discovery/13_scheme_dose_response.py`; decisions D483–D484, which replace the earlier 91% lead] | DATA |

**INTERP (our view on the CFO's ask, decision D1):** a better national forecast would not fix how stock is
*split* between warehouses, how quarter-end schemes push stock into the trade, how one warehouse picks the wrong
batches, or how claims are checked. Those are where the money is. The vendor he met also offers a **12-month**
pilot [D5 IB-22 p.5], which cannot be in place before the January scheme cycle he named.

---

## 6. The proposed solution in one paragraph

**REQ (decision D35):** one LangGraph system with a shared data layer and **three views, each with a named owner
who decides**: (1) a **claim check** for the Commercial Finance claims team — approve, reject or needs a person,
before a credit note is raised; (2) a **scheme outlook** for the National Sales Manager and CFO before each
quarter-end scheme — which product and warehouse pairs to leave out, how much stock is expected back, and free
goods against the 3% cap; (3) a **stock-at-risk** view for the Regional Distribution Manager and Head of Supply
Chain each month — lots not being picked, products at zero, where spare stock sits. [`pilot/AGENTS.md`; decisions D35–D37]
Details and the requirement-to-evidence chain are in [file 10](10_problems_requirements_and_solution.md).

**Where it stands (added 16 Nov 2026).** The pilot is live at https://pfizer-channel-engagement.vercel.app. It is
presented as a **production simulation**, with React screens and one-tap demo sign-in by role. Sign-in and mail
arrival are simulated and labelled as such; decision storage is not built and the screens say so; the rules, evidence and graph are real
(decisions D124, D125, D127, D187).

The discovery note, architecture note and deck are in `artifacts/` (decision D130). How to use and explain each
screen is in [`notes/05_app_guide/`](../05_app_guide/README.md).

---

## 7. Traceability for this file

| Statement | Type | Source |
|---|---|---|
| Client is the domestic supply chain of a pharma company | FACT | RG p.2; PB p.1 |
| Scope: GM portfolio, 36 SKUs, 7 TAs, 6 CFAs, 156 stockists, ~₹200 cr | FACT | D1 §2.1, §3.2; PB p.3 |
| Expiry returns under 1% → about 3%; fill rate fell | FACT | D1 App. A p.5; D6 §1 p.1 |
| CFO wants AI forecasting before January | FACT | D1 App. A p.5; D4 §1 p.1 |
| Provision raised ₹0.9 cr on auditors' advice | FACT | D6 §2 p.2 |
| Charter and constraints | FACT | D1 §6 p.4 |
| Accuracy bar, deliverables, scoring | FACT | PB p.4–7 |
| Forecast error flat at ~14% | FACT (spoken) | VN5 |
| About two-thirds of last year's expiry claims (₹3.6 cr of ₹5.41 cr) are the extra on scheme buying, about ₹10 per ₹100 supplied on scheme (replaces the earlier "91% on batches bought at least partly on a scheme", decision D484) | DATA | F01, 29 Nov; `discovery/13_scheme_dose_response.py` |
| Forecasting tool would recover little | INTERP | decision log D1; F01 §3 |
| Three-view solution | REQ (decided) | decisions D35–D37; `pilot/AGENTS.md` |
