# 06 · Stock at risk (`#/stock`)

Code: `pilot/web/src/Stock.tsx`; logic `pilot/agent/views.py` (`stock_risk`); thresholds `pilot/config.py`.
Request: one `POST /api/run {view: "stock", cnf_code}` per C&F shown; no model call (note by template).
Seen by: Kavita Rao (Head of Supply Chain), Subhajit Banerjee (Regional Distribution Manager, East; opens on Kolkata), Rohan Mehta (CFO).
Decision owner (on screen): **"Regional Distribution Manager requests; Head of Supply Chain approves a return to the CDC (SC-AGR-CF-003 Sch 2 §2.5)"**.

## How to read it in one minute

Monthly, for each C&F warehouse:
1. **Lots not moving**: batches whose quantity has not changed for three month-ends while newer batches of the same
   product were shipped. The C&F is not picking oldest-first. If nothing is done they fall under 60 days to expiry, are blocked and then destroyed. Action: **Pick first**.
2. **Products at zero**: the C&F has none. If another C&F holds more than two months' cover, the spare can come back via
   the CDC. Action: **Request return to CDC**, or **Needs a person** if nobody has spare.
3. **Where stock sits**: value and months of cover per C&F.

## The C&F chips

**All C&Fs · Gurugram · Lucknow · Kolkata · Bhiwandi · Chennai · Hyderabad**. The highlighted chip is what is shown.
"All C&Fs" runs the check for all six and merges the lists. Subhajit Banerjee opens on Kolkata; everyone else on All.

Under the chips: "Data to 30 Sep 2026. Decision owner: …".

## The C&F cards (one per C&F shown)

| Field | Meaning | How it is worked out |
|---|---|---|
| **Stock at PTS** | Value of everything the C&F holds on 30 Sep 2026 | Σ packs on hand × PTS |
| **Months of cover** | How many months that stock lasts at the usual rate of dispatch | Stock value ÷ monthly outward value (Σ average monthly outward packs × PTS). The contract norm is to top up to **2 months** (AGR Sch 2 §2.2). Well above 2 = stock piling up; well below = running short |
| **In lots not moving** | Value and count of lots in the list below | Σ packs × PTS of those lots |
| **Products at zero** | "7 of 36" = 7 of the 36 products this C&F stocks have zero packs | count |

The six cards on the extracts to 30 Sep 2026 (pilot output; see the verifier note in `notes/03_work_log.md`, 16 Nov "App guide"):

| C&F | Stock at PTS | Months of cover | Lots not moving | Products at zero |
|---|---|---|---|---|
| Gurugram CF-N01 | ₹1.7 cr (₹1,70,45,106) | 1.3 | 0 | 7 of 36 |
| Lucknow CF-N02 | ₹43.5 L (₹43,51,333) | 0.3 | 0 | 23 of 36 |
| Kolkata CF-E01 | ₹3.9 cr (₹3,90,77,520) | 3.3 | 37 lots, ₹48.3 L (₹48,29,770) | 7 of 36 |
| Bhiwandi CF-W01 | ₹2.4 cr (₹2,38,14,389) | 1.9 | 0 | 5 of 36 |
| Chennai CF-S01 | ₹2.3 cr (₹2,33,32,769) | 1.8 | 0 | 9 of 36 |
| Hyderabad CF-S02 | ₹2.2 cr (₹2,18,75,986) | 2.2 | 0 | 7 of 36 |

How to read it: Kolkata is overstocked (3.3 months against a 2-month norm) **and** is the only C&F with lots not
being picked. Lucknow has a third of a month and 23 products at zero. Same company, stock in the wrong place.

## "Lots not moving, soonest last pick day first"

One card per lot, the lot whose last pick day comes soonest first. The first 20 are shown; **"Show all N lots"** shows the rest.

| Part of the card | Meaning |
|---|---|
| Product and badge **! Pick first** | The action recommended |
| City · batch · packs · ₹ value | Where it is, which lot, how many packs, value at PTS |
| **Last day it can be picked: [date] · N days after the data date** and the tag `CO-POL-014 §7.1–7.2; SC-AGR-CF-003 Sch 2 §2.3` | Expiry minus 60 days: the last day with 60 days still left. From the next day the lot has less than 60 days to expiry, so it is blocked and must not be picked, then destroyed (CO-POL-014 §7.1–7.2, AGR Sch 2 §2.3). N = days from 30 Sep 2026 to that date: the time left to sell it |
| Reason + clause `SC-AGR-CF-003 §6.3` | e.g. "Same quantity at 4 month-ends while 3 other batch(es) of this product were invoiced. It can be picked until 01 Mar 2027; after that it is blocked and then destroyed." §6.3 is the contract's first-expiry-first-out (FEFO) picking rule |
| Evidence | The `cnf_stock_snapshot.csv` rows showing the same quantity at each month-end, with the lot's **expiry** (the date the 60 days are counted back from), and the `primary_sales.csv` rows where other batches were invoiced |

**How a lot gets on the list**: its packs on hand are exactly the same at the latest snapshot and at least the two
month-end snapshots before it (three or more month-ends unchanged). "Other batches invoiced" counts batches of the same
product invoiced from that C&F **after the month-end two snapshots back** (on this data: after 31 Jul 2026), which is the proof that the product is selling but this lot is skipped. Note the period is shorter than the time the lot has been unchanged (for the example lot, unchanged since 30 Jun 2026); the count is 3 on either period for that lot, not checked for the other 36.

Worked example (Kolkata): Etoricoxib 90 mg tablets, batch E2520531, 3,705 packs (₹5,26,480), unchanged at 4
month-ends (snapshot rows 3476, 3884, 4304, 4738) while 3 other batches were invoiced (M2520535, K2520534, H2520533:
22 `primary_sales.csv` lines in rows 87833–92961); expiry 30 Apr 2027, so 60 days before expiry is 01 Mar 2027, shown as
"Last day it can be picked: 01 Mar 2027", 152 days after the data date. PTS 142.1 (`sku_master.csv` row 19).

**The boundary:** all three clauses block stock with *less than* 60 days to expiry (POL §7.1, §7.2, AGR Sch 2 §2.3). On
expiry − 60 exactly 60 days remain, so that is the last pickable day and the first blocked day is the next one (02 Mar 2027
here). Until 16 Nov 2026 the screen called this date "Blocked from", one day early; it now says "Last day it can be picked"
(D239), and `pilot/tests/test_views.py` pins it. Open with the client: whether SAP itself blocks at "< 60" or "≤ 60"
(client question 19 in `notes/00_project_picture.md`).

**Pick, not ship:** the date is the last day under the *picking* clause (AGR Sch 2 §2.3 item 4). Dispatch may follow
within 24 hours (item 5), so a lot picked on its last pick day could leave with 59 days, which POL §7.1 forbids for
dispatch. In practice: pick it before that date, not on it. The card shows two clauses: the 60-day clauses beside the date
(why it is that date) and the FEFO clause on the reason (why the lot is flagged) (D260).

"None found. Every lot changed quantity in the last two month-ends." appears for C&Fs with no such lots (all but Kolkata on this data).

## "Products at zero stock"

One card per product at zero at a C&F. First 20, then **"Show all N products at zero"**.

| Part of the card | Meaning |
|---|---|
| Product and badge | **i Request return to CDC** or **! Needs a person** |
| "Zero at City · average outward N packs a month" | How much this C&F normally dispatches per month: the size of the gap |
| "spare at City: N packs" (only with Request return) | The C&F with the most stock above its own 2-month norm, and how many packs are above it |
| Reason + clause `SC-AGR-CF-003 Sch 2 §2.5` | Request: "CF-… holds X months of cover; N packs are above the 2-month norm. A return to the CDC takes up to 14 days." Needs a person: "No other C&F holds more than two months of cover. Ask Demand Planning about CDC stock." |
| Evidence | The zero row at this C&F, and the source C&F's rows |

**Why "return to CDC" and not "transfer"**: the contract allows no C&F-to-C&F transfers; the only route is back to the
Central Distribution Centre at Bhiwandi (Sch 2 §2.5), which takes 10–14 days. Spare = packs on hand − 2 × average monthly outward, at each other C&F.

Example (Kolkata): Azithromycin 500 mg at zero, average outward 7,203 packs a month; no other C&F has more than two
months' cover, so **Needs a person**: ask Demand Planning about CDC stock.

## How to explain it

> "Kolkata holds 3.3 months of stock against a 2-month norm, and 37 lots worth ₹48 lakh have not moved in three
> month-ends while newer lots of the same products shipped. Each card says the last day it can be picked; after
> that it is blocked and destroyed. Meanwhile Lucknow is at zero on 23 products. The only legal fix is a return through the CDC,
> which the Head of Supply Chain approves."

Verified 16 Nov 2026 (verifier, from the raw extracts, snapshot rows 4592–5016): all six cards, the 37 Kolkata lots
(17 unchanged at 3 month-ends, 14 at 4, 3 at 5, 3 at 7), the example lot and the Azithromycin example match.
