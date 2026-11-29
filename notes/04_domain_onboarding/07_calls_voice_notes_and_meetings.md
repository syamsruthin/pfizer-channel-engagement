# 07 — Calls, voice notes, interviews and meetings

Labels and source keys: see [README](README.md).

The pack has three kinds of spoken or meeting evidence:

- **Part A** — six voice notes and call recordings (audio, mixed Indian languages) [D1 §5.8 p.4; RG p.3].
- **Part B** — the six stakeholder interviews, treated here as conversations (D4).
- **Part C** — the Q1 FY27 QBR meeting of 24 Jul 2026 (D6 §5).

---

## Part A — The six voice notes and call recordings

### How to treat this evidence

- **What the pack gives:** six audio files and a README listing them **FACT** [`data-pack/voice-notes/README.md`].
- **What we added:** a `.md` beside each file with an original-language transcript, an English translation and an
  "analysis" section. Who made them and how is **not recorded** (OPEN). They have **not** been spot-checked
  against the audio (N00 §9 asked for it; not yet done) — OPEN.
- **Rule (decision D20):** quote only the translated speech. The analysis sections contain inferences and some
  errors, listed under each note.
- **Dates:** taken from the file names (e.g. `…_20260930` = 30 Sep 2026). **ASSUME** the file-name date is the
  recording date.
- **Numbering here (VN1–VN6) is by date**, not the order in the README.

| Key | File | Date | Speaker → listener | Language |
|---|---|---|---|---|
| VN1 | `CALL_REC_9935xxxx_20260930.m4a` | 30 Sep | Gupta, Royal Pharma, Gorakhpur → "Sharma ji" | Hindi |
| VN2 | `AUD-20261001-WA0004.ogg` | 1 Oct | Gurpreet, Ganesh Pharma, Ludhiana → "Sandeep ji" | Punjabi |
| VN3 | `AUD-20261003-WA0011.ogg` | 3 Oct | Kiran → Naveen (Pfizer field sales) | Telugu / Hindi / English |
| VN4 | `CALL_REC_8662xxxx_20261007.m4a` | 7 Oct | Srinivas, Matrix Medicos, Vijayawada → Pfizer claims desk | Telugu |
| VN5 | `AUD-20261013-WA0003.ogg` | 13 Oct | Vaishali (Demand Planning) → Kavita (Head SC) | English (the transcript has no separate translation) |
| VN6 | `AUD-20261014-WA0007.ogg` | 14 Oct | Tapasi, Hooghly godown → Subhajit (RDM East) | Bengali |

("WA" in the file names suggests WhatsApp audio; "CALL_REC" a phone call recording — **ASSUME**, not stated.)

---

### VN1 — Gupta, Royal Pharma Traders, Gorakhpur → "Sharma ji" · 30 Sep 2026 · Hindi

**Who (INTERP):** Royal Pharma Traders in Gorakhpur is STK0152, one of the six new UP stockists (appointed
21-11-2025) [DATA `stockist_master.csv` row 153]. Same firm as IB-26. "Sharma ji" is Pfizer staff, role unknown (OPEN Q14).

**What he says (FACT, translated speech):**
- "It has been almost three weeks now, Amox Clav and Azithro are just not coming. The Lucknow C&F… people say there
  is no stock. Every time the order gets cancelled."
- "A new 200-bed hospital has opened here. They have placed an order for your products. 6 items are short in this.
  Should I take the order or not."
- "Last month, we gave the September anti-infective order to another company. What to do, the patient doesn't wait."
- "you keep sending circulars for schemes like 10+2, but when there is no stock, what do we do with the scheme?
  We need stock, not schemes."
- "The new parties from Prayagraj and Varanasi are also saying the same thing. Please talk to Lucknow, or whoever
  decides in Mumbai."

**What he means (INTERP):** the company is losing a growing customer to competitors in peak antibiotic season, while
its sales team keeps promoting schemes for products it cannot deliver. "Whoever decides in Mumbai" = central planning
(the CDC is at Bhiwandi, near Mumbai).

**Issues raised:** stock-outs at Lucknow; lost hospital business; sales lost to competitors; schemes disconnected from
supply.
**Decisions / dependencies:** he needs an answer on the hospital order (IB-26 asks the same in writing on 16 Oct).
**Implied requirements (REQ):** show C&F stock-outs early and where spare stock is (R-SC-2); do not run schemes where
there is no stock (decision D73 leaves out SKU × C&F pairs with no stock).

**Data check (DATA):** Royal Pharma had eight unsupplied lines in September, but on other SKUs than Amox-Clav and
Azithro [F01 §4]. **Partly reinforced** — the stock-out is real; the specific products named do not match the data.

**Transcript file issue (FACT):** the `.md` for this recording names its source as
`CALL_REC_8662xxxx_20261007_2.m4a` — a **different file name** from the audio it sits beside. Either a copy-paste
slip or the transcript belongs to another file. Its content (Gorakhpur, Lucknow) matches IB-26 and fits this file;
the VN4 transcript (Vijayawada) fits the 8662 file. **OPEN:** confirm against the audio.

**Analysis-section issues:** "Mumbai headquarters" is an inference; the "inferred action" to halt schemes in UP is the
transcriber's suggestion, not the speaker's request.

---

### VN2 — Gurpreet, Ganesh Pharma, Ludhiana → "Sandeep ji" · 1 Oct 2026 · Punjabi

**Who (INTERP):** Ganesh Pharma Traders, Ludhiana = STK0007, served by Gurugram (CF-N01) — the code is given in IB-08;
the master leaves its city blank [DATA `stockist_master.csv` row 8]. "Sandeep ji" — role unknown (OPEN Q14).

**What he says (FACT, translated speech):**
- "at the end of September. What your MR… did to us, for Monte LC there was your 10+2… scheme, and on about 1,000
  strips, he made us pick up around 150 extra strips. Now our normal monthly sales are five to six hundred. Anyway, it
  was a target, so we fulfilled it."
- "Amox Clav. We have absolutely none in stock. We ordered it on the 22nd, then… on the 30th as well. Both times, our
  Gurugram CF… cancelled the order. They say there is no stock at all." Also in July.
- "the monsoon is going on… doctors are writing prescriptions for… Amox Clav. And I am giving my parties… other
  companies' medicine, selling their brands."
- "he is telling me again that there is another scheme coming for Monte LC… I already have two to three months of
  Monte LC stock lying with me. First, please send me this Amox Clav."

**What he means (INTERP):** the company is **long on the wrong product and short on the right one at the same
stockist**. The MR pushed Monte-LC (a Tier A scheme product) to hit a target; Gurpreet now holds 2–3 months of it —
above the 2.5-month stock norm [D2 §4.5] — while the product doctors are actually prescribing (Amox-Clav) is missing.

**Data check (DATA):** row 92742 of `primary_sales.csv`: 27 Sep 2026, 739 + 148 free of PFL1301 on `QS-FY27Q2-A`;
his other months run 226 to 686 packs. Three cancelled Amox-Clav orders: rows 85559, 91669, 93564 [F01 Problem 1, §4].
**Reinforced.** (He says "about 1,000… around 150 extra"; the data says 739 + 148 — the free count matches closely.)

**Implied requirements (REQ):** scheme decisions must account for stock already in the trade (R-NSM-1, with the
limits of decision D38); supply for seasonal anti-infectives (R-SC-2).

**Analysis-section issues:** it says Gurpreet "was forced to purchase approximately 1,000 strips, receiving an
additional ~150" and calls him a "pharmacy" — he is a stockist (wholesaler).

---

### VN3 — Kiran → Naveen (Pfizer field sales) · 3 Oct 2026 · Telugu / Hindi / English

**Who (INTERP):** two Pfizer field salespeople; the content (Deccan C&F = Hyderabad, Guntur) places them in Andhra
Pradesh / Telangana. Their exact role (MR, area manager) is **not stated**.

**What Kiran says (FACT, translated speech):**
- "Q2 incentives are gone, completely gone. Payout is only on 100% primary… At 96%, it's zero."
- "Remember what we did in June? Push billing in the last 10 days. Almost 1/3rd of the quarter's [sales] came in the
  last week alone. This time it didn't happen."
- "At Deccan C&F, there is no Amox Clav, no Monte LC, scheme items are not there. So what will you push?"
- "Still, in Guntur, I made New Enterprises pick up almost 8 lakhs… last week. 10+2, I told them, don't worry about
  expiry. The company takes it back. Just put a claim. That claim loss won't come in our P&L… for finance."
- "December target is already 12% up… in December too, you also keep your parties ready from now itself."

**What it means (INTERP):** this is **the root mechanism in a salesperson's own words**:
1. The incentive is all-or-nothing on quarterly primary sales (QBR confirms incentives are linked to quarterly primary
   targets since Q3 FY25 [D6 §4]).
2. So reps load stock in the last days of the quarter ("push billing").
3. They reassure stockists that expiry is free ("the company takes it back").
4. The cost lands in Finance's books, not Sales' ("won't come in our P&L").
5. And the target keeps rising, so the cycle repeats.

**Data check (DATA):** New Enterprises, Guntur = STK0140 (CF-S02); 22–30 Sep 2026: ₹11.28 lakh net over 20 lines
(rows 91720–93735) — more than the "almost 8 lakhs" he said [F01 Problem 1]. QBR: 30% of FY26 sales in the last 9
days [D6 §1.1] ≈ his "1/3rd". **Reinforced.**

**Decisions / dependencies:** "I'll call on Monday" — no decision; a plan to repeat in December.
**Implied requirements (REQ):** the scheme outlook should show the expected return cost of a scheme before it runs
(R-CFO-1); flag that incentive design is outside the tool's scope but is the root cause (N00 §14 H2).
**Sensitivity (INTERP):** this recording implicates named staff in misleading customers. Handle it with care in
front of the NSM; present the mechanism and the data, not the people.

**Analysis-section issues:** "Sales Manager" is a guess; "off-the-books promises" and "unethical" are the
transcriber's judgement.

---

### VN4 — Srinivas, Matrix Medicos, Vijayawada → Pfizer claims desk · 7 Oct 2026 · Telugu

**Who (FACT/INTERP):** Matrix Medicos, Vijayawada = STK0143 (CF-S02 Hyderabad) [DATA row 144]. Same claim as IB-19.

**What he says (FACT, translated speech):**
- "claim number CLM 260702627… Pantoprazole 40, 689 strips, 68,004 rupees… submitted… on July 29th. We haven't
  received the credit note yet. Your policy states 30 days… Our MD has asked us to hold the payment for your current
  invoices until this is cleared."
- "your Hyderabad C&F… person told us that if the credit note doesn't come, to resend the claim, as sometimes the first
  one gets missed. Many parties are doing the same, should I also resend it?"
- "for claims without an invoice copy, the area manager approved them over the phone, and they are sending a mail."

**What it means (INTERP):** three failures in one call:
1. **Slow CNs → cash held back** (a stockist withholding payment).
2. **A C&F coaching resubmissions** — the opposite of its duty to search the register for earlier claims [D3 Sch 2
   §2.6] — which creates duplicate risk ("many parties are doing the same").
3. **No-invoice approvals by phone**, against the "written approval" policy §5.4 requires.

**Data check (DATA):** claim row 4060, still pending [F01 Problem 6]; Matrix also resubmitted two other claims in the
mailbox (EML-019, EML-020).
**Implied requirements (REQ):** detect repeat claims before credit (R-FIN-1); show the wait against 30 days (R-FIN-3);
no-invoice claims to a person (R-FIN-2).
**Analysis-section issues:** none material; "retaliation" is the transcriber's word.

---

### VN5 — Vaishali (Lead, Demand Planning) → Kavita (Head of Supply Chain) · 13 Oct 2026 · English / Hindi

**What she says (FACT, translated speech):**
- "Rohan's office wants forecast accuracy for the review. So I'll put in the usual chart. MAPEs in the same band as
  always, around 14 at SKU month."
- "Tiwari from Lucknow called. That's the third time this quarter. I have done another top-up from the buffer Amox Clav
  and Azithro, so the STO is sitting with you for like sign off."
- "Hooghly on the other hand wants to hold August and September. Which also reminds the allocation tab is still on the
  FY 25 split. And we never closed the FY 26 review after the Cipla work. So can we put it on the same agenda?"
- "the sales still hasn't sent the September overlay. They said the 15th and it will be like one number again. So I'll
  spread it like last time only."
- "the vendor wants a demo slot next week."

**What it means (INTERP):**
- **Forecast accuracy has not changed** (~14% MAPE "same band as always") while both KPIs deteriorated → the forecast
  is not what got worse. This is the single strongest piece of evidence against the CFO's diagnosis.
- **Allocation is stale, confirmed by its owner, privately** — compare her interview, where she called the tab
  "standard" [D4 §6].
- **Planning is patched by hand:** buffer top-ups needing sign-off; a single-number scheme overlay "spread like last
  time".
- **Dependencies:** STO sign-off from Kavita; the allocation review needs agenda time (QBR action A3 still "to be
  confirmed" [D6 §5]).

**Analysis-section issues:** calls Vaishali a "Supply Chain / Operations Analyst" — she is Lead, Demand Planning
[D1 §4]; says "the FY26 review was never finalized after previous work with Cipla" — fine; says Hooghly wants to hold
"stock/orders" — she means hold *replenishment*.

---

### VN6 — Tapasi, Hooghly godown → Subhajit ("Subhajit da") · 14 Oct 2026 · Bengali

**What she says (FACT, translated speech):**
- "Since March or February… yes, in February, after the new software was launched, what the system calls the bin…
  the pickers lift goods from there… mostly… from the front rack."
- "towards the back of I 13 or 14… I 14… the old lots are still lying there. Mostly… Cardio and… Pain."
- "some lots haven't even moved since like February or March. Mostly haven't moved since March."
- "one or two by January, February… will go into the 60 days, 50-60 days block."
- "Pradip da… had asked the software people. They are saying that… the batch rule is supposed to come… from Phase 2…
  And Phase 2 is now… January."
- "the godown is… 95-96% completely full… And goods are continuously coming from the CDC."
- "should I manually pick and lift the old lots… or what should I do? Please let me know… otherwise later… we will have
  to completely destroy all of them."

**What it means (INTERP):** the Kolkata C&F's new warehouse software went live (about February 2026) **without the
batch (FEFO) rule**. Pickers take whatever the system's bin points to — the front rack. Older lots at the back never
move and will hit the 60-day block and be destroyed. The fix is scheduled for January — too late for some lots. This
contradicts:
- the C&F's self-assessment: FEFO compliance "Yes" [D3 p.4];
- Kavita: "it went smoothly. Their KPIs are the best in the network" [D4 §2];
- Subhajit nine days later: "I have not seen any problem on dispatch" [D4 §5] — though this note was addressed to him.

**Contract consequences (FACT rules; INTERP application):** FEFO is mandatory [D3 §6.3]; any WMS change needs 30
days' notice and company confirmation of batch picking rules before go-live [D3 §4.3]; the agent is liable for loss
in its custody [D3 §7.2]; a FEFO breach is grounds for termination if unremedied [D3 §2.2]. Whether §4.3 was followed
is **OPEN Q4**.

**Data check (DATA):** April–September 2026, a quarter to two-thirds (28–67%, depending on how it is counted; replaces "51–67%", D368, D511) of Kolkata's invoice lines shipped a later-expiry batch while an
older unblocked batch did not move; every other C&F 0%. At 31 Aug 2026, 41 frozen lots worth ₹59.9 lakh (gastro
₹18.0 lakh, cardio ₹17.4 lakh, pain ₹16.9 lakh); the first lots' last pick day is **30 Jan 2027** (blocked from the next day, decision D239), consistent with her
"by January, February" [F01 Problem 4]. **Strongly reinforced** — her "cardio and pain" matches, with gastro too.

**Decision needed (FACT):** she asks whether to pick old lots manually. **REQ:** the stock-at-risk view must list these
lots with the last day each can be picked and recommend "pick first" (decisions D74, D239).

**Analysis-section issues:** says the system lacks "a proper 'batch rule' (like First-In, First-Out or FIFO)" — the
rule is **FEFO** (first *expiry*), not FIFO; says the software "directs pickers to collect inventory only from the
front racks" — she said pickers *mostly* take from the front rack where the system's bin points; cross-references a
"Call 3" that does not exist in the pack's numbering.

---

### Voice notes: summary of what they add

| Note | Adds to the picture | Strength vs data |
|---|---|---|
| VN1 | North stock-outs; customers switching; "stock, not schemes" | Partly reinforced |
| VN2 | Same stockist long on scheme product, short on seasonal one | Reinforced |
| VN3 | Incentive → push billing → "company takes it back" → expiry | Reinforced (₹11.3 lakh vs "8 lakhs") |
| VN4 | Slow CN → payment hold; C&F coaching resubmissions; phone approvals | Reinforced |
| VN5 | MAPE flat; allocation still FY25; manual patches | Owner's own admission |
| VN6 | Kolkata FEFO broken since ~Feb; lots to be destroyed from Jan | Strongly reinforced |

The brief notes these are evidence the panel expects you to use: problem discovery must be "Found in the data, the
documents and the voice notes, not only the interviews" **FACT** [PB p.7].

---

## Part B — The six interviews as conversations (D4, 21–23 Oct 2026)

All conducted by Priya Nair, Commercial Excellence. Weekdays are as printed in D4; they do not fit the 2026 calendar (21–23 Oct 2026 are Wed–Fri) — see file 12, C21. Notes "are working notes, not minutes"; quotes "as close to
verbatim as I could write them"; nothing checked against data **FACT** [D4 p.1]. Person-by-person detail is in
[file 05](05_stakeholders.md); here is the conversation record.

| # | Who | When, how long, where | Main issues raised | Decisions made | Dependencies | Implied requirement |
|---|---|---|---|---|---|---|
| 1 | Rohan Mehta, CFO | Tue 21 Oct, 30 min, his office | Returns ~3%; provision; vendor; schemes "show me"; success = one number | None | Data from the team | Working tool fast; scheme impact evidence |
| 2 | Kavita Rao, Head SC | Tue 21 Oct, 45 min, video | QS spikes not demand; shares rolled forward; return-to-CDC painful; Hooghly fine | None | Vaishali for planning | Early warning of expiry at C&Fs |
| 3 | Arjun Sethi, NSM (+ North RSM part) | Wed 22 Oct, 40 min, his office | Schemes necessary; expiry is supply chain; Lucknow empty; no secondary data | None | Subhajit for Bengal | Stockist overstock list (not feasible honestly — decision D38) |
| 4 | Neha Bansal, Controller (+ a claims executive) | Wed 22 Oct, 50 min, Finance floor | 2 people, no history check; ~45 days; duplicates; "approved" emails; cap breaches; breakage | None | C&F verification | Claim check before her team |
| 5 | Subhajit Banerjee, RDM East | Thu 23 Oct, 35 min, phone | East demand down; CDC keeps sending; Hooghly fine; transport | None | Planning | Batches he will have to destroy |
| 6 | Vaishali Kapoor, Demand Planning | Thu 23 Oct, 40 min, video, screen shared | National forecast only; tab "standard"; overlay one number; AI for spike | None | Sales overlay | Spike prediction (we argue against) |

**INTERP — what the interviews show as a set:** every function blames another (Sales → Supply Chain; Supply Chain →
Sales' schemes; Finance → transporters; CFO → forecasting). Each is partly right about something they *see* and
blind to what they don't. The data is what settles it (file 10).

---

## Part C — The QBR meeting, Fri 24 Jul 2026 (D6 §5 p.4)

**Present (FACT):** Rohan Mehta (chair), Arjun Sethi, Kavita Rao, Neha Bansal, Anita Desai, Vaishali Kapoor (item 3 only).

| Item | What was said (FACT) | INTERP |
|---|---|---|
| 1. Sales and schemes | NSM: the quarter "was saved by the June scheme"; North would grow if supplied. CFO asked how much of June's sales would come back as returns — "Nobody had an estimate." NSM: schemes are needed to meet the quarterly target the incentive plan is built on. | The leadership cannot see the future cost of a scheme. DATA answer: ~₹9.8 cr still to come back on stock already bought partly on scheme (an extrapolation; was ₹8.5 cr, replaced by D487) [F01 Problem 1]. |
| 2. Returns | Controller presented the claims trend; two people cannot check claims against sales history; raised duplicate risk "but did not have a figure". CFO asked for a monthly report of claims by stockist. | The control gap is known at the top. DATA: 58 same-quantity repeats, ₹9.6 lakh credited over 30 months [F01 Problem 5]. |
| 3. Supply | Head SC: national stock is sufficient. CFO (as minuted): "short in one place and long in another cannot have an accurate forecast." Demand Planning: allocation shares reviewed "when capacity allows". Head SC: Kolkata asked to hold, Lucknow to increase. | Everyone sees the split problem; nobody owns fixing it this year. |
| 4. AI | CFO met a demand-sensing vendor; asked Commercial Excellence to set up a short engagement "on returns and supply before committing to a tool." | The origin of this project. Note: the CFO himself asked for an engagement *before* committing to a tool. |

**Actions (FACT):**

| # | Action | Owner | Due | Status we can see (INTERP) |
|---|---|---|---|---|
| A1 | Short engagement on returns and short supply, with a working pilot | Anita Desai | Kick-off in October | This project |
| A2 | Monthly report of expiry claims by stockist | Neha Bansal | From August | Not visible in the pack |
| A3 | Schedule the allocation share review | Kavita Rao, Vaishali Kapoor | To be confirmed | Still open in VN5 (13 Oct) |
| A4 | Evaluate the demand-sensing vendor's proposal | CFO office | Q3 | Vendor chasing (IB-22, VN5) |
| A5 | Agree a plan to clear the claims backlog | Neha Bansal | August | Backlog still 360 on 1 Oct (IB-21) |
