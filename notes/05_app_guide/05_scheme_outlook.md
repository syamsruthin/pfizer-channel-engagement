# 05 · Scheme outlook (`#/schemes`)

Code: `pilot/web/src/Schemes.tsx`; logic `pilot/agent/views.py` (`scheme_outlook`, `return_rates`); thresholds
`pilot/config.py`. Request: `POST /api/run {view: "scheme"}`; no model call (note by template).
Seen by: Arjun Sethi (National Sales Manager), Rohan Mehta (CFO).
Decision owner (on screen): **"National Sales Manager approves the circular; the CFO approves any cap exception (CO-POL-014 §4.3)"**.

## How to read it in one minute

Before the next quarter-end scheme circular, it answers three questions for the 15 scheme products at each of the six
C&Fs (90 product–C&F pairs):
1. **Which pairs should be left out of the scheme?** No stock to fill it, or the stock that would ship is too short-dated.
2. **How much is expected to come back as expiry claims**, and how much of that is above the off-scheme rate?
3. **Are free goods inside the 3% cap?** The cap is national; a card further down shows how the free goods split by C&F.

Green ✓ = no objection on stock or shelf life. Red ✕ = leave out. Click a cell for the reason and its rows.

## Header

"Data to 30 Sep 2026 · for the next quarter-end circular. Decision owner: …". 30 Sep 2026 is the latest stock snapshot.

## The three headline figures (KPI tiles)

Values below are the pilot's output on the extracts to 30 Sep 2026, checked by the verifier on 15 Nov 2026 and again on 16 Nov 2026 with the return-rate table and the cell examples (`notes/03_work_log.md`). The 6 short-shelf-life leave-outs are all at Kolkata: PFL1103, PFL1004, PFL1104, PFL1201, PFL1302, PFL1401.

### 1. "55 of 90 product and C&F pairs to leave out"

- 90 = 15 scheme products (Tier A: 10, Tier B: 5, from CO-POL-014 Annexure B, in `config.TIER_A/TIER_B`) × 6 C&Fs.
- 55 leave out = **49 with no stock** at the C&F on 30 Sep 2026 + **6 where the batch that would ship first has under 60% of its shelf life left**.
- Say: "More than half the pairs cannot carry a scheme this quarter-end, mostly because the C&F has nothing to ship."

### 2. "₹24.3 L expected back across every pair with stock, including those to leave out for short shelf life; ₹18.8 L of it above the off-scheme rate (an association; on the low side, see "Return rates used")"

*(Wording changed 29 Nov 2026, D503: it said "₹18.8 L of it because of the scheme". Same figures.)*

(Hover for exact: ₹24,30,719 and ₹18,80,655.)
- **What it is:** if each pair with stock shipped the same volume as in the last scheme window, how much of that (at PTS) history says will come back later as expiry claims.
- **Covers every pair with stock** — the no-objection pairs (₹19,52,005) **and** the 6 short-shelf-life leave-outs (₹4,78,714). It is not "the rest after leaving out". Pairs with no stock ship nothing and add nothing.
- **"Above the off-scheme rate"** = the same shipment priced at the on-scheme return rate minus the no-scheme rate. It is an association, not a proven cause (earlier wording "the extra return the scheme itself causes" replaced 29 Nov, D503). It is **on the low side**: the rates are by invoice line, which blurs the scheme gap (2 to 5 points), while counted per stockist and batch scheme stock returns about ₹10 extra per ₹100 (discovery note, D483). The pilot uses these rates only for the expected-back figures; no leave-out depends on them.
- Assumption to state if asked: each pair ships last window's volume (minimum 1 pack), oldest expiry first.

### 3. "2.82% free goods as a share of primary, 01 Jul 2026 – 30 Sep 2026, cap 3% (CO-POL-014 §4.4)", with a bar

- Free packs × PTS ÷ net primary sales value, whole portfolio, **Jul–Sep 2026** (₹1,41,64,302.50 ÷ ₹50,27,91,448.30; shown to the paisa since 29 Nov 2026, D520, was ₹1,41,64,302 ÷ ₹50,27,91,448). The dates come from the API (`free_goods_window_from` / `_to`), not typed in.
- **The cap is national.** Policy §4.4: "3% of the quarter's primary sales value of the portfolio". Above 3% needs the CFO's approval (§4.3).
- **The bar (changed 27 Nov 2026, D440):** it runs from 0 to 4.5% (1.5 × the cap), with a dark mark at 3%. 2.82% fills about 63% of the bar and stops just short of the mark. Before 27 Nov the bar ran 0–3% and showed "2.82 of 3 ≈ 94%". It was changed so that this bar and the by-C&F bars below use one scale.
- Under the bar: *"Line = 3% cap · bar runs to 4.5% · By C&F below"* (caption added 27 Nov 2026, D447; both numbers come from `cap_pct`). "By C&F below" points to the card further down.
- Say: "Last quarter free goods were 2.82% against a 3% cap, just under the line, so there is little room for a bigger scheme without the CFO."

## The grid: "By product and C&F"

- **Rows**: the 15 scheme products, name, code and tier. **Columns**: Gurugram CF-N01, Lucknow CF-N02, Kolkata CF-E01, Bhiwandi CF-W01, Chennai CF-S01, Hyderabad CF-S02.
- **Each cell**: icon + either **"No stock"** or a **percentage** = the share of total shelf life left on the batch that would ship first (months left ÷ the product's shelf life).
- **Legend**: ✓ No objection on stock or shelf life · ✕ Leave out · % = shelf life left on the batch that ships first · Select a cell for the reason and its evidence.
- A "–" cell means no row for that pair (should not occur with the current data).

### How each cell is decided (`views.scheme_outlook`)

```
stock on hand at the C&F on 30 Sep 2026 = 0 ?  → ✕ LEAVE OUT  (no stock)                         SC-AGR-CF-003 Sch 2 §2.4
otherwise: take last scheme window's volume from the oldest-expiry batches first (FEFO, contract §6.3)
batch that ships first has < 60% shelf life left?  → ✕ LEAVE OUT (stockist may refuse it)          CO-POL-014 §7.1
otherwise                                         → ✓ NO OBJECTION ON STOCK OR SHELF LIFE         CO-POL-014 §7.1
```

- "Last scheme window" = invoices with a scheme code from **22 Sep 2026** (the window opens on the 22nd of the quarter's last month, Annexure B).
- Months left = (expiry − 30 Sep 2026) ÷ 30.44.
- 60% is the minimum shelf life at invoice in CO-POL-014 §7.1.

## Cell detail (after clicking a cell)

Title "Product at City (SKU · C&F)", **Close** to hide it.

| Field | Meaning |
|---|---|
| Badge (+ full wording) | Leave out / No objection (on stock or shelf life) |
| Reason + clause | The sentence the rule produced |
| **Stock on hand** | Packs at that C&F on 30 Sep 2026, all batches |
| **Last scheme window** | Packs (billed + free) invoiced from that C&F in the last window: the volume assumed to ship |
| **Ships first** | The oldest batch, months left, and % of shelf life |
| **Expected back** | ₹ at PTS expected to return, and as % of what ships, using the on-scheme rate |
| Evidence | `cnf_stock_snapshot.csv` rows; `primary_sales.csv` rows of the last window; for no-stock cells, the cancelled order rows |

The two kinds of reason you will read:
- No stock: *"No stock at this C&F on 30 Sep 2026. In the last scheme window orders worth INR 956,831 were cancelled unsupplied."* (Kolkata, Azithromycin; INR 956,831 = ₹9,56,831, see the note on server sentences in 02). The cancelled value is the sales lost last time for lack of stock.
- Short-dated: *"The batch that ships first (H2500465) has 10.0 months left, 42% of shelf life. Below 60% a stockist may refuse it, and stock sold on a scheme with this much shelf life left has come back at 10.5%."* (Kolkata, Cefpodoxime; 10.5% is the 9–12 months, on-scheme rate in the table below)
- *(Wording changed 29 Nov 2026, D522: "stock sold this short-dated on a scheme" became "stock sold on a scheme with this much shelf life left"; for a long-shelf-life product such as PFL1201 at Kolkata the first batch has 21.0 months left, so "short-dated" was wrong.)*
- No objection: *"Stock on hand, first batch has 13.0 months left (72% of shelf life). Expected back: 6.2% of what ships."* (Kolkata, Vitamin B-complex with zinc: 42,557 packs on hand, 33,991 in the last window.)

## "Free goods by C&F, 01 Jul 2026 – 30 Sep 2026" (added 27 Nov 2026, D417–D446)

**What it is:** the national 2.82% split across the six C&Fs, for information only. The cap is national, so this card gives no ✓/✕ and changes no recommendation. It shows **where** the free goods went.

| C&F (grid order) | Primary | Free goods | % | Marker |
|---|---|---|---|---|
| Gurugram CF-N01 | ₹9,31,61,910.60 | ₹28,47,307.70 | 3.06% | above 3% on its own |
| Lucknow CF-N02 | ₹9,43,81,798.00 | ₹22,62,645.90 | 2.40% | |
| Kolkata CF-E01 | ₹7,48,89,525.10 | ₹26,19,616.60 | 3.50% | above 3% on its own |
| Bhiwandi CF-W01 | ₹8,01,40,327.20 | ₹27,28,293.20 | 3.40% | above 3% on its own |
| Chennai CF-S01 | ₹8,73,85,320.50 | ₹22,65,076.20 | 2.59% | |
| Hyderabad CF-S02 | ₹7,28,32,566.90 | ₹14,41,362.90 | 1.98% | |
| All India | ₹50,27,91,448.30 | ₹1,41,64,302.50 | 2.82% | (never marked) |

*(29 Nov 2026, D520: the card's exact values are now to the paisa. Before, they were whole rupees: ₹9,31,61,911 / ₹28,47,308, ₹9,43,81,798 / ₹22,62,646, ₹7,48,89,525 / ₹26,19,617, ₹8,01,40,327 / ₹27,28,293, ₹8,73,85,320 / ₹22,65,076, ₹7,28,32,567 / ₹14,41,363, All India ₹50,27,91,448 / ₹1,41,64,302.)*

The screen shows these figures in short form (₹9.3 cr, ₹28.5 L and so on); hover for the exact value. The verifier re-derived them from the raw CSV on 27 Nov 2026 (`notes/01`, "Added 27 Nov 2026: free goods by C&F").

- **Same formula and window as the national figure**, so the six C&Fs add up to All India **exactly** (fixed 29 Nov 2026, D520). Before, the whole-rupee free goods were ₹1 apart: the exact total is ₹1,41,64,302.50, the computer's sum stored it a hair below .50 and it rounded down to ₹…302, while the six parts rounded to ₹…303. free goods are whole packs × PTS (one decimal) and net sales have at most two decimals, so every figure here is exact at paise: showing paise makes them add up by plain arithmetic, nothing forced. On screen the short form (₹28.5 L) is unchanged and is rounded, so the short forms need not add (free goods 141.7 L against ₹1.4 cr; primary ₹50.2 cr against ₹50.3 cr); hover shows the exact paise, which do add. If asked, hover the figures. The evidence drawer shows the raw number (e.g. 2619616.6).
- If asked *"why not just round everything correctly?"*: rounded parts never have to add to a rounded total. Half-up rounding everywhere was tried and dropped: it moved the ₹1 to the primary column and changed Kolkata's ₹48,29,770 to ₹48,29,773.
- **Marker "above 3% on its own":** shown when the C&F's rounded % is strictly above `config.SCHEME_CAP_PCT`. It uses a neutral grey-blue badge, deliberately not amber or red: it is not a breach and asks no one to act.
- **Bar:** the same scale as the KPI (0–4.5%, dark mark at 3%).
- **Rows (two drawers per C&F):** "Rows with free goods" (for example 139 rows for Gurugram) and "All rows in the window" (1,554 for Gurugram), both in `primary_sales.csv`. All India says "All six C&Fs together".
- Line under the table: *"Line = 3% cap · bar runs to 4.5%. The 3% cap applies to the whole portfolio (CO-POL-014 §4.4), not to each C&F. A C&F above it is not a breach; this shows where the free goods went."*
- **Facts behind it:** every free-goods row in the quarter is on the September scheme (QS-FY27Q2-A or B), dated 24–30 Sep 2026.
- **Likely questions:**
  - *"Is Kolkata breaking the rule?"* No. The rule is one national budget. Kolkata simply got more than its share.
  - *"So what?"* Kolkata also holds the stock that is not moving (Stock at risk tab). Free goods concentrated there are worth a look. But we have **not** shown that a C&F's share of free goods predicts its returns, so we do not claim it (D38).
  - *"Why was the quarter under 3% when the draft circular planned ~4.1%?"* Most scheme orders could not be filled (₹9.78 cr of Tier A/B lines cancelled 22–30 Sep), so their free packs never shipped. This is our reading, not a measured cause.
  - *"What if the cap were 2.5%?"* Chennai would also be above it on its own; at 3.1%, Gurugram would drop off (from the test that changes the cap).

## "Not checked by this tool"

Two scheme rules the screen says, by name, it does **not** test:

| Rule | Clause | Why not |
|---|---|---|
| No scheme to a stockist holding over 2.5 months of average secondary sales | CO-POL-014 §4.5 | The extracts hold no secondary sales or stockist stock; the policy itself notes stock statements are not received, and the Regional Sales Manager confirms by talking to the stockist |
| Minimum scheme order = 1.5 × the stockist's average monthly purchase over the previous 3 months | CO-POL-014 Annexure B | It applies to each stockist's order; this view is by product and C&F before any order exists |

That is why the green badge says "No objection **on stock or shelf life**", not "approve".

## "Return rates used"

The lookup table behind "expected back", from `primary_sales.csv` + `expiry_claims.csv`, batches with expiry up to
30 Jun 2026 (their whole claim window is inside the data).

Under the source line the card now says (added 29 Nov 2026, D503): *"These rates are by invoice line, which blurs the scheme gap: counted per stockist and batch, where returns are recorded, stock bought on a scheme comes back about ₹10 extra per ₹100 (discovery note). The pilot uses these rates only for the expected-back figures, which are therefore on the low side; no leave-out depends on them."* (The first version, "only to rank pairs", was not true — the pilot ranks nothing — and was replaced the same day, D506.) Rate = share of supplied value later claimed back as near-expiry or expired (rejected claims excluded).

**How a rate is worked out — now on the card (added 29 Nov 2026, D521; from `views.RATE_METHOD`, also on `/classic`):** *"How each rate is worked out: every invoice line, all products, on a batch that expired by 30 Jun 2026 (so its whole claim window is in the data), valued at PTS with free packs counted. Near-expiry and expired claims that were not rejected are added up for each stockist and batch, capped at the packs supplied, and shared across that stockist's invoice lines of the batch in proportion to packs. Rate = value claimed back ÷ value supplied, for each band of months left at invoice (expiry date − invoice date, in months of 30.44 days) and for lines with and without a scheme code. The same rates are used for every product and C&F; "Invoice lines" shows how much history each rate rests on."*

Worked through in plain words, for one rate:
1. Take every sales line on a batch that expired by 30 Jun 2026 (2,628 lines with no batch number drop out; they are cancelled orders with 0 packs).
2. Value it: (billed + free packs) × PTS.
3. For that stockist and batch, add up the near-expiry and expired claims not rejected; cap at the packs supplied.
4. Share those claimed packs across that stockist's lines of the batch, in proportion to packs.
5. Put each line in a band by months between its invoice date and the batch expiry (days ÷ 30.44), and in "scheme" if it carries a scheme code.
6. Rate for a cell = value claimed back ÷ value supplied, over all lines in that cell. One table for all 36 products and six C&Fs (pooled; D416).

| Months left at invoice | On scheme | Came back | Invoice lines |
|---|---|---|---|
| 6 to 9 | No | 13.4% | 226 |
| 6 to 9 | Yes | 15.6% | 28 |
| 9 to 12 | No | 6.6% | 4,923 |
| 9 to 12 | Yes | 10.5% | 1,163 |
| 12 to 15 | No | 3.3% | 2,115 |
| 12 to 15 | Yes | 6.8% | 783 |
| 15 to 18 | No | 1.5% | 13,233 |
| 15 to 18 | Yes | 5.8% | 1,261 |
| over 18 | No | 0.7% | 1,119 |
| over 18 | Yes | 5.6% | 284 |

How to read it: **shorter shelf life → more comes back; on a scheme → more comes back at every band**. The gap is
widest with long shelf life (over 18 months: 5.6% vs 0.7%), which is the "stock pushed on a scheme comes back" story.
"Invoice lines" shows how much history each rate rests on: the 6–9 on-scheme rate rests on only 28 lines, so treat it as weak.
It is a lookup table, not a forecasting model.

Limits to know (verifier, 16 Nov 2026):
- There is **no "under 6 months" row**: no matured invoice line falls in that band. If a batch that would ship had under
  6 months left, the code would use 0% expected back silently. Not checked whether any does today.
- The bands and the 30 Jun 2026 "matured" cut-off are analysis choices in `pilot/agent/views.py` (`BANDS`, `MATURED`),
  not policy numbers, so they are not in `config.py`.
- The figures are after removing 746 repeated sales rows (cleaning choice). Without it: free goods 2.826%, expected back
  ₹24,38,600, from the scheme ₹18,88,223; rates move by up to 0.15 points.

## How to explain it

> "Before you sign the circular: 55 of the 90 product–C&F pairs should not be on it, 49 because the C&F has no stock and
> 6 because what would ship is too short-dated. If the remaining stock ships like last quarter, about ₹24 lakh is expected
> back as expiry claims, ₹18.8 lakh of it above the off-scheme rate — on the low side, because the table works by invoice line. Free goods are at 2.82% against a 3% cap. The cap is
> national, but three C&Fs — Kolkata, Bhiwandi and Gurugram — are above 3% on their own. Two scheme rules
> we cannot check from these extracts are listed on the screen."

**Do not mix ₹18.8 lakh and ₹19.5 lakh** (added 29 Nov 2026, D511; replaces "₹19 lakh" in the "Say" line above). ₹18.8 lakh is the part of the ₹24.3 lakh that is above the off-scheme rate, on all 41 pairs with stock. ₹19.5 lakh (deck slide 10) is the expected-back figure on the 35 pairs kept; the other ₹4.8 lakh is on the 6 short-dated pairs.
