# Discovery findings: hypothesis log and ranking (14 Nov 2026)

Every number below is produced by a script in `discovery/` reading the raw CSVs in `data-pack/data/`.
"Row" means the line number in the raw CSV (header is line 1). Re-run any script with
`.venv/bin/python discovery/<script>.py`. Values are at the master PTS, as the overview requires.
"Last 12 months" means 01 Oct 2025 to 30 Sep 2026.

**Not done yet:** regulatory research at source, client answers, and a hand check of individual rows behind
each headline number. Treat the rupee sizes as first-pass until those are done.

---

## 1. Can the data be trusted? Reconciliation to the client's scorecard

Cleaning (`load.py`): codes normalised, three date formats parsed, exact repeated rows removed
(746 of 93,809 sales rows; 23 of 4,526 claim rows).

| Measure (QBR, Doc 6 §1) | QBR Q1 FY27 | From the data | Script |
|---|---|---|---|
| Primary sales | ₹51.36 cr | ₹51.36 cr | `01_reconcile.py` |
| Free goods % of primary | 3.69% | 3.69% | `01_reconcile.py` |
| Expiry claims logged | ₹1.41 cr, 2.75% | ₹1.41 cr, 2.75% | `01_reconcile.py` |
| C&F inventory | ₹14.05 cr | ₹14.05 cr | `01_reconcile.py` |
| Fill rate | 90.9% | 90.85% | `02_fillrate.py` |
| Claim-to-credit days | 46 | 45.5 | `01_reconcile.py` |
| FY26 share from the 22nd of month 3 | 30% | 29.6% | `01_reconcile.py` |

All five quarters in the QBR match, not just this one.

**Two traps found while reconciling:**

- **`ordered_qty` includes the free packs on scheme lines.** Fill rate only matches the QBR when unsupplied
  quantity is ordered − invoiced − free. Without that, fill rate looks 3 to 4 points worse.
- **The C&F snapshot can hold several rows for one batch at one C&F** (separate lots). Summing them matches
  the QBR inventory, but stuck stock is only visible at row level.

**One correction to the earlier notes:** the "109 claims citing a batch from a different SKU" was an artefact
of SKU codes written as `PFL-1303`. After cleaning there are none. The 327 credited claims where credit differs
from claim value are all *under*-credits (partial credits), not overpayments.

---

## 2. Ranked problems

| Rank | Problem | Size | Owner |
|---|---|---|---|
| 1 | Quarter-end schemes load stock that comes back as expiry | ₹3.8 cr a year of excess returns, on top of ₹6.6 cr a year of free goods *(Replaced 29 Nov 2026 by D483: ₹3.6 cr a year, about ₹10 per ₹100 supplied on scheme; see the 29 Nov sections below.)* | Arjun Sethi (NSM) |
| 2 | Stock is in the wrong C&F: Lucknow empty, Kolkata full | ₹5.2 cr a year of orders unsupplied outside scheme windows | Kavita Rao, Vaishali Kapoor |
| 3 | Short-dated stock dispatched to stockists | About ₹0.3–1.0 cr a year of extra returns (directional; was "about ₹0.6 cr", replaced 29 Nov 2026 by D519) | Kavita Rao, C&F agents |
| 4 | Kolkata picks the wrong batch; old lots are stranded | ₹60 lakh frozen now, first write-offs from Jan 2027 | Kavita Rao, Subhajit Banerjee |
| 5 | Claims credited against policy | ₹22 lakh a year clear-cut (was "₹21 lakh", replaced 29 Nov 2026 by D518), ₹66 lakh a year needing a person | Neha Bansal (Controller) |
| 6 | Credit notes take 45 days | ₹96 lakh pending; cash withheld by stockists | Neha Bansal |
| 7 | Breakage and transport | ₹8 lakh in 30 months | Not worth pursuing |

The CFO's own measure, expiry claims as a share of sales, was 3.34% in Q2 FY27 (₹1.68 cr), the worst quarter yet.

### Problem 1. Schemes: stock bought on a quarter-end scheme comes back four times as often

> **29 Nov 2026:** the "four times" and the size in this section are replaced by D483 (one method: about ₹10 extra per ₹100 supplied on scheme, ₹3.6 cr of last year's claims, ≈ ₹9.8 cr still to come). See "One method instead" and the 29 Nov sections near the end of this file.

**Evidence** (`06_schemes.py`, `09_final_sizing.py`):

- **Return rate on batches whose claim window has closed** (expiry up to 30 Jun 2026):

  | SKU group | Bought on a scheme line | Not on a scheme |
  |---|---|---|
  | Tier A (10+2) | 7.0% of ₹65.4 cr supplied | 1.8% of ₹24.5 cr |
  | Tier B (10+1) | 4.9% of ₹7.3 cr | 0.5% of ₹19.8 cr |
  | SKUs never on a scheme | n/a | 0.6% of ₹31.9 cr |

- **₹4.94 cr of the last 12 months' ₹5.41 cr expiry claims** sit on stock that the stockist bought on a scheme line. *(29 Nov 2026: of that, ₹3.62 cr is the extra and ₹1.32 cr normal; D484.)*
- **Excess over the non-scheme rate: ₹3.79 cr a year.** Method: claims on scheme-bought stock × (scheme rate −
  non-scheme rate) ÷ scheme rate, by tier.
- **The 18-month SKUs are worst:** 8.6% returned when bought on scheme, 3.0% otherwise.
- **Free goods:** ₹6.63 cr in the last four quarters at PTS. Above the 3% cap in 7 of the last 8 quarters;
  the amount above the cap was ₹1.60 cr in FY26.
- **Sales did not grow:** primary was ₹205.0 cr in FY25 and ₹204.1 cr in FY26, while free goods rose from
  ₹6.45 cr to ₹7.72 cr.
- **Tier A sales are bunched:** 33% to 50% of each quarter's Tier A primary is invoiced from the 22nd of the last month.

**Cases confirmed in the data:**

| Source | Claim | Data |
|---|---|---|
| Gurpreet, voice note | ~1,000 strips of Monte-LC at 10+2 at end of September, normal 500–600 a month | `primary_sales.csv` row 92742: 27 Sep 2026, 739 + 148 free, `QS-FY27Q2-A`. His other months run 226 to 686 packs. |
| Om Distributors, 12 Oct email | B-complex taken on the December offer | Row 63907: 28 Dec 2025, 3,222 + 644 free, batch H2510160 |
| Kiran, voice note | New Enterprises, Guntur took "almost ₹8 lakh" in the last week | STK0140, 22–30 Sep 2026: ₹11.28 lakh net over 20 lines (rows 91720–93735) |

**Money still to come back.** Stock already supplied on batches expiring after 30 Jun 2026 totals ₹156 cr
bought on scheme lines *(replaced 24 Nov 2026: supplied to stockist-batches bought at least partly on scheme lines; ₹88.8 cr on the scheme lines themselves; see D3 below)*. At the historical return rates above, roughly ₹8.5 cr of claims on that stock are still
to arrive over about the next two years (about ₹10 cr including stock not bought on scheme), against a returns provision of ₹2.45 cr at 30 Jun 2026 (QBR §3.2). This is an
extrapolation, not a forecast; it is the answer to the CFO's question "how much of June will come back?".

### Problem 2. Stock is in the wrong place: Lucknow starved, Kolkata overfull

**Evidence** (`03_supply.py`, `07_stock_fefo_rsl.py`):

| | Lucknow (CF-N02) | Kolkata (CF-E01) |
|---|---|---|
| Share of national primary, Apr–Jun 2024 → Jul–Sep 2026 | 15.5% → 18.8% | 18.7% → 14.9% |
| Share of C&F stock value, 31 Mar 2025 → 30 Sep 2026 | 15.5% → 3.4% | 18.7% → 30.2% |
| Months of stock cover, 30 Sep 2026 | 0.3 | 3.3 (6.2 at 31 Jul) |
| SKUs at zero stock, 31 Jul 2026 | 20 of 36 | 0 |
| Fill rate, Q2 FY27 | 76.4% | 93.8% |

- **Tiwari's "zero stock on 20 of 36 SKUs at July month-end" is exactly right.** It was 23 at 30 Sep.
- **Lucknow's orders nearly doubled:** ₹7.3 cr in Apr–Jun 2024 to ₹13.6 cr in Jul–Sep 2026, with stockists up
  from 25 to 31. Its stock fell from ₹2.8 cr to ₹0.44 cr.
- **The six new UP stockists** ordered ₹5.8 cr and had ₹1.41 cr unsupplied (82% fill).
- **Short and long at the same time:** in the six monthly snapshots from April to September 2026, there are
  93 SKU-months where one C&F had zero stock while another held more than two months of cover. Kolkata is the
  long side in nearly all of them.
- **The 2,000-pack top-ups were too small to matter:** Lucknow invoiced 20,910 packs of Amox-Clav in September
  alone and still ended every month at zero.

**Sizing.** Orders unsupplied in the last 12 months total ₹33.3 cr. That overstates lost sales, because
₹28.2 cr of it falls in the nine-day scheme windows, where stockists order at least 1.5 times their normal
month. The cleaner figure is the **₹5.15 cr unsupplied outside scheme windows**:

| C&F | ₹ cr |
|---|---|
| Lucknow | 2.39 |
| Gurugram | 1.35 |
| Chennai | 0.54 |
| Bhiwandi | 0.42 |
| Hyderabad | 0.33 |
| Kolkata | 0.14 |

This is sales value at PTS, not profit, and some of it is re-ordered later. How much is lost for good is a
judgement to state openly.

### Problem 3. Short-dated dispatch

**Evidence** (`07_stock_fefo_rsl.py`, `08_cases.py`):

- **4,866 of 90,435 dispatch lines (₹23.9 cr) left the C&F with less than 60% of shelf life remaining**
  (policy §7.1). No line was dispatched with under 60 days to expiry.
- **Short-dated stock comes back more:**

  | Shelf life left at dispatch | Not on scheme | On scheme |
  |---|---|---|
  | Under 60% | 4.2% returned | 9.9% returned |
  | 60% to 75% | 0.4% | 5.3% |

- **Annapurna's complaint is confirmed:** rows 81944–81945, invoice INV/E01/2606/076199. Batch E2540483 had
  43% of shelf life left, and the "fresh" batch J2540485 had 59.7%, also under the rule.

**Sizing (approximate).** ~~The extra four or so points of returns on ₹33.7 cr of short-dated supply is about
₹1.5 cr over the matured batches, or roughly ₹0.6 cr a year.~~ *(Replaced 29 Nov 2026 by D519: the ₹1.47 cr was divided
by 2.5 years, but the matured supply it rests on was invoiced over 17 months.)* This overlaps with Problem 1.

**Sizing (29 Nov 2026, D519, `discovery/14_short_dated_sizing.py`): about ₹0.3–1.0 cr a year, directional.**
- Base: matured stockist-batches (batches expiring by 30 Jun 2026), banded by the lowest shelf life left at any dispatch.
  Under 60% returned 4.23% (no scheme) and 9.91% (scheme) against 0.43% and 5.29% in the 60–75% band: 3.795 and 4.621
  extra points. On ₹10.00 cr and ₹23.69 cr of short-dated supply that is ₹1.474 cr.
- That supply was invoiced 1 Apr 2024–31 Aug 2025, 17.0 months. Three readings of a year:
  (a) whole short-dated stockist-batches, ₹1.474 cr over 17 months: **₹1.04 cr**;
  (b) only the 3,414 short-dated lines themselves (₹15.81 cr), each at its group's extra points: **₹0.49 cr**;
  (c) last year's short-dated dispatch (1 Oct 2025–30 Sep 2026, 1,171 lines, ₹6.28 cr) at the weighted 4.375 points: **₹0.27 cr**.
- Old basis, kept for reference: ₹1.474 cr ÷ 2.5 years = ₹0.59 cr.
- Assumptions: the 60–75% band is the comparison; the extra is an association (short-dated stock also went more often on
  scheme, so it overlaps problem 1, and stockists are not assigned at random); (c) assumes last year's batches will return
  like the matured ones. Hence a range, labelled directional.

### Problem 4. Kolkata is not picking oldest-first

**Evidence** (`07_stock_fefo_rsl.py`, `09_final_sizing.py`):

- **Wrong-batch picks:** from April to September 2026, 51% to 67% *(replaced 24 Nov 2026: 28% to 67% depending on the definition; see D7 below)* of Kolkata's invoice lines shipped a
  later-expiry batch while an older, unblocked batch of the same SKU did not move all month. **Every other C&F
  is at 0%.**
- **Frozen lots:** at 31 Aug 2026 Kolkata held 41 lots worth ₹59.9 lakh whose quantity had not changed for at
  least two earlier month-ends. No other C&F has any.

  | Therapy area | ₹ lakh |
  |---|---|
  | Gastro | 18.0 |
  | Cardio-metabolic | 17.4 |
  | Pain | 16.9 |
  | Other | 7.6 |

  This matches Tapasi's "cardio and pain". The list is in `discovery/out/kolkata_frozen_lots.csv`.
- **When they are lost:** the first lots reach the 60-day block on 30 Jan 2027, as Tapasi said. ₹42.9 lakh
  reaches it by September 2027. (Corrected 15 Nov 2026: ₹43.0 lakh, 19 lots; 42.9 was a truncation of 42.958. ₹6.0 lakh, 3 lots, by 31 Mar 2027.)
- **Batches held:** Kolkata went from 46 batches at Dec 2025 to 129 at Sep 2026. Other C&Fs hold 13 to 45.
- **It is avoidable:** with correct oldest-first picking from today, no stock at any C&F is projected to
  become unsaleable at current sales rates.

**Sizing.** ₹60 lakh at risk now and growing each month the rule stays off, plus the storage cost of the extra
pallet positions. ₹50 lakh of the August lots were still there at 30 Sep.

### Problem 5. Claims credited against policy

**Evidence** (`04_claims.py`, `05_claims_size.py`). The register holds 4,503 claims worth ₹8.24 cr, of which
₹7.16 cr was credited. Only 31 were ever rejected, all as duplicates.

| Rule broken (first match wins) | Claims | Credited, 30 months | Credited, last 12 months | Pending now |
|---|---|---|---|---|
| Repeat claim: same stockist, batch and quantity (§5.6) | 58 | ₹9.6 lakh | ₹8.7 lakh | 11 |
| Claimed more than supplied (§5.5): excess part only | 44 | ₹1.8 lakh | ₹0.7 lakh (was "under ₹1.8 lakh") | 4 |
| Expiry claim more than 90 days after expiry (§5.2) | 71 | ₹9.9 lakh | ₹9.2 lakh | 12 |
| Breakage or short supply more than 7 days after invoice (§5.2) | 232 (was 219) | ₹9.3 lakh (was ₹8.8 lakh) | ₹3.5 lakh (was ₹3.3 lakh) | 17 (was 14) |
| **Clear-cut total** | **405** (was 392) | **₹30.5 lakh** (was ₹30.1 lakh) | **₹22.1 lakh** (was "about ₹21–23 lakh") | **44** (was 41) |
| Claimed more than 90 days *before* expiry (§5.2) | 160 | ₹23.1 lakh | ₹11.2 lakh | 13 |
| No invoice reference before §5.4 existed (pre 01 Apr 2025) | 211 | ₹16.6 lakh | 0 | 0 |

- **The documented duplicate is in the data:** rows 3269 and 3596 of `expiry_claims.csv`, STK0025, batch
  F2440122, 272 packs, each credited ₹26,846.40.
- **Early claims are mostly timing.** The stock would return in-window anyway, so rejecting them delays the
  credit and saves little.
- **Needs a person, not a rule:** 509 claims with no invoice reference since April 2025 were credited ₹88 lakh
  (₹65.9 lakh in the last 12 months). 20.2% of FY27 H1 expiry claims have no reference, matching Finance's "19%".
- **Cannot be checked at all:** 971 expiry claims (₹85.4 lakh credited) are on batches made before October 2023
  that are missing from the batch master.
- **Repeat claims in general are normal:** 403 of 461 repeat claims are for a different quantity and stay
  within what was supplied.
- **Corrected 29 Nov 2026 (D517, D518):** `04_claims.py` now normalises the 216 invoice refs written half dash, half slash (217 in the raw file; one is on a duplicate row that `load.py` drops), as the pilot does (D476). Late transit gains 13 claims (7 in the last 12 months, ₹0.23 lakh credited: CLM-2603-04151, CLM-2604-04281, CLM-2604-04364, CLM-2607-04314 credited; CLM-2608-04381, CLM-2608-04240, CLM-2609-04169 pending). `05_claims_size.py` now prints the clear-cut block, so the figure is no longer added by hand: 8.70 + 0.68 + 9.19 + 3.50 = ₹22.07 lakh for claims dated 1 Oct 2025–30 Sep 2026. The old "₹21–23 lakh" was 21.16 plus up to 1.79, the over-quantity excess over 30 months, not 12. The over-quantity whole claims (₹57.66 lakh over 30 months) stay out of the total: only the packs above what was supplied break §5.5. R7c and R7d stay 0.
- **Spread, not concentrated:** 152 (was 151) of 156 stockists were credited on at least one claim that fails a rule (153 have at least one failing claim; STK0153's is still pending; 154 stockists appear in the register). Relabelled 29 Nov 2026 after the verifier: `05` counts stockists with credited hard-fail value. Across all six verifiers.

**Sizing.** The clear-cut leakage is modest, about ₹22 lakh a year (₹22.07 lakh, 12 months to 30 Sep 2026; was "about ₹21–23 lakh", replaced by D518). The larger value of a claims check is
control: ₹66 lakh a year goes out on an unrecorded "approved", and the 45-day delay (Problem 6) drives the resubmissions.

### Problem 6. Slow credit notes

Mean 45.2 days, median 42; 76% take longer than the 30-day policy. 360 claims worth ₹95.9 lakh are pending, the
oldest from 11 Jun 2026. Matrix Medicos' claim is row 4060, still pending. (`05_claims_size.py`)

### Problem 7. Breakage

Breakage claims total ₹8 lakh over 30 months (182 claims). Not pursued.

---

## 3. View on the CFO's ask

A demand-forecasting tool would recover very little of this money.

- **The fill-rate fall is mostly a scheme effect.** ₹32.7 cr of the ₹38.3 cr unsupplied over the whole period
  is on the ten Tier A scheme SKUs inside the nine-day scheme windows. Fill rate was 100% until June 2025,
  and since then it has fallen mainly in the quarter-end months (Tier A fill was 54% in September 2026 and 97%
  in August).
- **The rest is allocation.** Lucknow's share of sales rose while its share of stock fell to 3.4%. A national
  forecast does not change the split.
- **National stock is adequate.** With correct picking, nothing at any C&F is projected to expire unsold.
- **Returns follow scheme purchases, not forecast error.** *(29 Nov 2026: now stated as about two-thirds of the year's expiry claims, ₹3.6 cr of ₹5.41 cr, are the extra on scheme buying; D484.)* 91% of the last year's expiry claims are on
  scheme-bought stock *(replaced 26 Nov 2026: on batches the stockist bought at least partly on a scheme line, ₹4.94 cr of ₹5.41 cr; spread pro rata, about ₹2.78 cr is on the scheme-line packs themselves; see D4 below and D388)*.
- **Forecast accuracy did not change** (about 14%, per the planner) while both measures got worse.

"Short and long at the same time" is true, but the cause is where stock is sent and how it is sold.

---

## 4. Hypothesis log

| # | Hypothesis | Result | Evidence |
|---|---|---|---|
| H1 | Claims are credited that break policy | Confirmed, smaller than expected | Problem 5 |
| H2 | Scheme stock returns as expiry | Confirmed, the largest driver | Problem 1 |
| H3 | Allocation shares are stale | Confirmed | Problem 2 |
| H4 | Kolkata's picking is broken | Confirmed, Kolkata only | Problem 4 |
| H5 | Short-dated stock is dispatched | Confirmed, all C&Fs | Problem 3 |
| H6 | Slow credit notes | Confirmed | Problem 6 |
| H7 | Breakage matters | Rejected, ₹8 lakh in 30 months | Problem 7 |
| H8 | Forecasting is the cause | Not supported | Section 3 |
| H9 | Contract remedies unclaimed | Not sized; needs the handling-fee rate from the client | |
| — | Claims cite the wrong batch for the SKU | Rejected; artefact of code formats | Section 1 |
| — | Prices changed over time | No; PTS is constant per SKU in all 30 months | `primary_sales.csv` |

**Voice-note and email claims checked against data:** Tiwari's 20 of 36 (exact), Gurpreet's Monte-LC load and
three cancelled Amox-Clav orders (rows 85559, 91669, 93564), Om Distributors' December invoice, the STK0025
duplicate, Matrix Medicos' pending claim, Annapurna's short-dated batch. Kiran's "₹8 lakh" is ₹11.3 lakh over
nine days. Royal Pharma (Gorakhpur) had eight unsupplied lines in September, though on other SKUs than the two
named in the call.

---

## 5. What this means for the pilot (to decide next)

The money ranks schemes first, allocation second and claims a distant fifth. The claims checker is still the
best fit for a LangGraph workflow and the accuracy bar, and it has the clearest weekly user. A sensible shape is
one system with a shared data layer and three views:

1. **Scheme check before each quarter-end circular** (RSMs, NSM, CFO): which stockist and SKU pairs to exclude,
   and the expected returns from the scheme. Largest money.
2. **Stock at risk each month** (Head of Supply Chain, RDM): Kolkata's frozen lots with their block dates, and
   where to rebalance toward Lucknow.
3. **Claim check on arrival** (Commercial Finance): approve, reject or needs a person, with the rule and rows.

Which of these to build, and in what order, is the next decision.

---

## 6. Back-test before building the scheme view (added 14 Nov)

Before building "which stockists are sitting on too much stock" I tested whether it can be estimated from
primary sales and whether it predicts returns (`10_scheme_backtest.py`, `11_return_drivers.py`).

**It does not.** For 1,736 past scheme purchases (₹22.0 cr), I estimated each stockist's stock from its purchase
history and compared what later came back. The return rate is flat, between 12% and 17%, whatever the estimated
stock before or after the purchase. A stockist-level overstock flag built on primary sales would look precise
and predict nothing. Without secondary sales data it cannot be done honestly.

**What does predict a return** (batches whose claim window has closed):

| Shelf life left on the invoice date | Not on scheme | On scheme |
|---|---|---|
| 6 to 9 months | 13.4% returned | 15.6% |
| 9 to 12 months | 6.6% | 10.5% |
| 12 to 15 months | 3.4% *(replaced 24 Nov 2026 by 3.3%; see D1 below)* | 6.8% |
| 15 to 18 months | 1.5% | 5.8% |
| Over 18 months | 0.7% | 5.6% |

Two things drive returns: how much life the batch has left when it is sold, and whether it was sold on a scheme
(which adds four to five points at every level *(replaced 24 Nov 2026: two to five points, 2.2 to 4.9, and an association, not proof of cause; see D2 below)*). Both are known to Pfizer at the moment of invoicing.

**Consequence for the design.** The scheme view should work at SKU and C&F level, not stockist level:
for the next circular, show for each scheme SKU at each C&F the stock on hand, the shelf life left on the
batches that would be shipped, the expected return rate from the table above, and the free-goods cost against
the 3% cap. That answers the CFO's "show me the expiry impact before December" and tells the NSM which SKU and
C&F pairs to leave out. It does not give Arjun the stockist list he asked for, and the deck should say why.

---

## 7. Additions and corrections from the feedback-pack review (14 Nov 2026)

Found while checking an outside review (`notes/feedback_report_pack/`). Each figure was re-derived from the raw
CSVs by the verifier with its own script (plain `csv` module, not `discovery/load.py`, not `pilot/data/`).
Earlier sections are left as written.

### 7.1 Free goods by quarter: under the cap in the latest quarter only

| Quarter | Primary ₹ cr | Free goods ₹ cr | % of primary | Against the 3% cap |
|---|---|---|---|---|
| FY25 Q1 | 46.2681 | 0.5464 | 1.181 | under |
| FY25 Q2 | 49.0342 | 0.6106 | 1.245 | under |
| FY25 Q3 | 56.5187 | 2.7983 | 4.951 | over |
| FY25 Q4 | 53.2039 | 2.4930 | 4.686 | over |
| FY26 Q1 | 52.5222 | 2.4603 | 4.684 | over |
| FY26 Q2 | 51.8390 | 1.9423 | 3.747 | over |
| FY26 Q3 | 50.4178 | 1.7473 | 3.466 | over |
| FY26 Q4 | 49.3658 | 1.5746 | 3.190 | over |
| FY27 Q1 | 51.3572 | 1.8950 | 3.690 | over |
| FY27 Q2 | 50.2791 | 1.4164 | 2.817 | under |

- **Method:** sum of `free_qty × pts_inr` ÷ sum of `net_value_inr`, by April-start quarter, after removing 746
  exact repeated rows (93,809 → 93,063). Source: `data-pack/data/primary_sales.csv`. Row PTS equals master PTS on
  every row.
- **"Above the cap in 7 of the last 8 quarters" (Problem 1) holds.** The one quarter under is the latest.
- **Correction to `notes/00` §8 (21 Aug email):** the draft circular expected about 4.1% and the note reads it as
  "cap breach planned in advance". The plan was to breach; the actual FY27 Q2 figure is 2.817%.
- **Not verified:** the 3% cap was taken from `pilot/config.py`; the clause was not re-read in the PDF this run.

### 7.2 The September 2026 scheme window: free goods and unsupplied orders together

Invoice dates 22 to 30 Sep 2026, Tier A and Tier B SKUs (`pilot/config.py`; not re-checked against Annexure B).

| Tier | Order lines | Lines short | Unsupplied at PTS | Free goods at PTS |
|---|---|---|---|---|
| A | 1,115 | 525 | ₹9,43,50,918 | ₹1,08,94,767 |
| B | 589 | 47 | ₹34,13,547 | ₹32,69,535 |
| A+B | 1,704 | 572 | ₹9,77,64,464 | ₹1,41,64,303 |

- **All of FY27 Q2's free goods were given in this window.** Free quantity is zero in July, August and 1 to 21 Sep.
- **Unsupplied in the window is about 6.9 times the free goods given.**
- **Cap headroom was about ₹0.09 cr:** 3% of ₹50.2791 cr is ₹1.508 cr, against ₹1.416 cr given.
- **Reading:** being under the cap coincides with large unsupplied scheme orders. Cause is not shown; the free
  goods that full supply would have triggered were not computed.
- **Method:** group by `invoice_no` + `sku_code`, maximum ordered, sum of invoiced and free; unsupplied =
  ordered − invoiced − free. Source: `primary_sales.csv`.

### 7.3 Tier A fill rate: the basis behind "54% and 97%" (section 3)

| Tier A | Ordered | Invoiced | Free | Fill, (invoiced + free) ÷ ordered | Invoiced ÷ ordered | By PTS value |
|---|---|---|---|---|---|---|
| Aug 2026 | 856,820 | 831,972 | 0 | 97.1% | 97.1% | 96.6% |
| Sep 2026 | 2,233,143 | 1,072,978 | 131,544 | 53.9% | 48.0% | 50.0% |

- **The 54% is by quantity with free packs counted as supplied.** Say so when quoting it.
- **September splits at the window:** 80.7% on 1 to 21 Sep, 48.7% on 22 to 30 Sep.
- **July 2026 was 72.9%,** so August is the good month of the quarter, not the norm.
- **Tier A unsupplied at PTS:** ₹10.19 cr in September, ₹0.27 cr in August.
- **Method check:** 87,186 order lines, none negative, none across two dates. Of 5,787 multi-row lines, 2,959
  carry the ordered quantity on the first row only, 2,783 repeat it on every row, 45 have another pattern (not
  inspected one by one).

### 7.4 Pending claims: ₹95.95 lakh, of which 8 claims carry no value

- **360 pending claims** (366 raw rows, 6 exact repeats).
- **Sum of `claim_value_inr` as written: ₹94,36,769.30. At quantity × master PTS: ₹95,94,792.40.**
- **The gap of ₹1,58,023.10 is 8 pending claims with a blank `claim_value_inr`** (raw lines 4243, 4329, 4371,
  4482, 4484, 4488, 4493, 4524 of `expiry_claims.csv`). The other 352 equal quantity × PTS exactly.
- **Use ₹95.95 lakh** (Problem 6 says ₹95.9 lakh; the decision log's "₹96 lakh" is the same figure rounded) and
  say that 8 claims are unvalued in the register. The outside review's ₹94.37 lakh undercounts.

---

## 8. Resubmitted claims and their originals (added 14 Nov 2026)

Throwaway read-only query on raw `expiry_claims.csv` (line numbers include the header), while planning slice D113.

- **EML-019** (STK0143, A2530386, 206) resends CLM-2607-02943 (line 4010), already **credited 05 Sep 2026**.
- **EML-020** (STK0143, A2510533, 226) resends CLM-2605-02926 (line 4477), **pending** since 22 Sep 2026.
- **EML-021** (STK0102, G2420385, 79, "3 more found") resends CLM-2608-02250 (line 4212), 76 packs **credited 23 Sep 2026**.
- **EML-022** (STK0043, D2500228, 241): no earlier claim in the register.
- **Data quirks on line 4477:** the claim number says May 2026 (`2605`) but the claim date is 22 Sep 2026; and it is
  typed "Near expiry" although 22 Sep is 84 days *after* the 30 Jun 2026 expiry. Not checked across the whole
  register; worth a count before quoting.
- **Reading:** of three resubmissions with an original, two resend a claim that was already credited, which is the
  duplicate path in IB-06/IB-07 and VN4. Not verified by the verifier yet.


## Added 15 Nov 2026: the scheme return figure, tested (after the artifact feedback review)

Script: `discovery/12_scheme_excess_matched.py`. Re-derived independently by the verifier from the raw CSVs. This adds to Problem 1 above; it does not replace the method there.

- **Baseline:** ₹3.796 cr (prints as 3.79 because the script uses rates rounded to two decimals; say "₹3.8 cr"). Claim base ₹4.943 cr (Tier A 4.359, Tier B 0.584), of which ₹0.843 cr is Pending; ₹1.11 cr of the Tier A claims are on batches expiring after 30 Jun 2026, so their rate is carried over from older batches.
- **Matched at stockist-batch level** (expected scheme returns = scheme value × non-scheme rate in the same cell): tier × shelf-life band 3.89; SKU 3.72; SKU × band 3.83 (99.3% of Tier A scheme value in matched cells).
- **Other things held equal (verifier):** stockist 3.78; stockist × SKU 3.63; C&F 3.79; stockist size quartile 3.80; within batch 3.86; SKU × purchase-size quintile 3.48 (partly the scheme's own mechanism, so this over-controls).
- **Quarter-end timing:** all 12,610 scheme lines are dated on or after the 22nd of a quarter's last month. Matching on the quarter-end share of the purchase gives 3.01 (tier) and 3.11 (SKU). Non-scheme Tier A stockist-batches return 1.49% when never bought at quarter-end (₹18.96 cr), 2.48% when up to half was (₹4.54 cr) and 3.58% when over half was (₹0.97 cr). Thin base. Scheme and quarter-end pressure cannot be separated.
- **Invoice-line method:** 2.21 (tier), 2.39 (tier × band), 2.28 (SKU × band), 2.05 (SKU). It understates: returns are spread pro rata, so non-scheme lines of a scheme-bought stockist-batch carry the same rate (6.51% on ₹33.77 cr for Tier A, against 1.76% where the stockist never bought the batch on scheme). It is not a floor: applying the line share only to claims pro-rated to scheme lines gives 1.1 to 1.3 cr.
- **Why the upper reading can overstate:** 52% of Tier A value (57% Tier B) in scheme-bought stockist-batches was on non-scheme lines, and the whole stockist-batch's excess is given to the scheme.
- **Dose-response (Tier A, return rate by scheme share of the stockist-batch):** 0% 1.76; up to 25% 4.28; 25–50% 6.77; 50–75% 7.11; 75–99.9% 10.14; 100% 9.75.
- **Cannot be tested:** stockist stock and secondary sales; whether an overstocked stockist is the one who takes the scheme.
- **Wording agreed:** ₹2.1 to 3.8 cr a year, an association, not proof of cause. *(Replaced 29 Nov 2026 by D483: ₹3.6 cr, one method.)*

Also confirmed by the verifier on 15 Nov 2026: free goods ₹6.633 cr = 829,258 free packs × PTS, invoice dates 1 Oct 2025 to 30 Sep 2026 (3.29% of ₹201.42 cr primary); Kolkata 41 lots in 37 batches, ₹59.937 lakh, shelf life left 7 to 28 months (median 15 by lot, 12 by value); block value by quarter in ₹ lakh: 2027 Q1 6.00, Q2 15.13, Q3 21.83, Q4 2.64; 2028 Q1 1.21, Q2 6.58, Q3 4.12, Q4 2.43.

---

## Added 22 Nov 2026: from the EDA notebooks (`eda/`), each re-derived by the verifier from the raw CSVs

These describe the data and add no new rupee sizing. Rows are line numbers in `data-pack/data/` (header = line 1).

| # | Finding | Number | Where (notebook; file) |
|---|---|---|---|
| E1 | Scheme invoices start on the **24th**, not the 22nd. All 18 scheme codes first invoice on the 24th of the quarter's last month. The month-3 rows dated the 22nd or 23rd have no scheme code and no free packs. | 1,754 rows (1,772 before duplicates are removed), ₹7.98 cr, 165–195 rows in each of the 10 quarter-end months. FY26 share from the 24th: 28.08%, against 29.6% from the 22nd (the policy window). | `eda/02`; primary_sales.csv |
| E2 | Some claim numbers carry a year-month that differs from the claim date. The claim date is always 1–9 months **later** than the number's month. This answers the open item in §8. | 84 of 4,503 (55 credited, 29 pending), e.g. row 1785 `CLM-2505-00135` dated 21 Jul 2025; row 4477 is in the set. | `eda/04`; expiry_claims.csv |
| E3 | Some claims are typed "Near expiry" but dated after expiry. No "Expired" claim is dated before expiry. | 80 (48 credited, 22 pending, 10 rejected): 35 more than 90 days after expiry, 45 within 90 days. 49 of the 80 also have the E2 mismatch. | `eda/04` |
| E4 | Claim windows. Against the outer −90/+90-day band, 242 claims are outside: 161 early, 81 late; 212 credited (₹34.94 lakh), 29 pending, 1 rejected. This matches the pilot's `rules.py` fail set. Against the per-type windows in POL §5.2, 287 are outside: the 242, plus the 45 mistyped claims from E3, which the pilot sends to a person. | Base 4,129 expiry claims. | `eda/04` |
| E5 | Repeat claims: same stockist, batch and quantity. This counts something different from Problem 5's 58, which uses first-match-wins ordering. | 97 groups / 195 claims (96 pairs, 1 triple). 61 groups were credited twice. The 98 later claims: 61 credited (₹11.14 lakh), 25 rejected, 12 pending. | `eda/04` |
| E6 | Lower-case codes in the raw extracts. `load.py` upper-cases them, but §1 does not list this step. Without it, repeat groups fall from 97 to 87. | Raw rows: 1,323 sales stockist codes; 62 claim stockist codes; 92 claim batch codes. | `eda/00` |
| E7 | No C&F lot was ever within six months of expiry. The minimum days to expiry in any snapshot is exactly 182 (rows 4827–4828, CF-E01, D2550717, 30 Sep 2026). Short-dating at the C&F is a shelf-life-share problem only. At 30 Sep 2026, 83 lot rows are below 60% shelf life. | ₹162.9 lakh, of which Kolkata (CF-E01) ₹117.9 lakh. | `eda/03`; cnf_stock_snapshot.csv |
| E8 | Clean-structure facts. Every invoice has exactly one SKU line. Net value = invoiced × PTS on every row, and row PTS = master PTS. MRP/PTS is 1.398–1.403 on all 36 SKUs (exact 1.4 × PTS to ₹0.1 on 34; rows 2–3 rounded down), so there is no margin signal by SKU. Expiry month = manufacture month + shelf life − 1 on all 663 batches. | 87,186 invoices; 93,063 rows | `eda/01`, `eda/02` |
| E9 | Claim invoice refs. 217 raw refs (216 after duplicates are removed) are written `INV-` rather than `INV/`; `load.py` does not normalise this. Once normalised, the found refs all point to the same stockist and carry the claimed batch. The 768 refs not found all carry year-months 2302–2311, before the sales extract starts (Apr 2024). | 3,624 refs; 2,676 found as written, 2,856 after normalising | `eda/00`, `eda/05` |
| E10 | Claims on batches missing from the batch master. These are older batches; the master starts at `config.BATCH_MASTER_START`. 163 of them claim an expiry on or after the master's earliest (31 Mar 2025), so "older" does not mean "earlier expiry" for all of them. | 971 claims | `eda/00` |
| E11 | Claimed more than supplied, by stockist-batch. Problem 5 counts 44 **claims** for the same ₹1.8 lakh. | 36 stockist-batches, 2,499 packs, ₹1.82 lakh | `eda/06`, `eda/04` |
| E12 | Tier A free ratio. Annexure B set 10+1 for FY25 Q1–Q2 (QS-FY25Q1-A, QS-FY25Q2-A; the data's median is 1.0), and 10+2 from FY25 Q3. The "Tier A (10+2)" label elsewhere in this note does not cover FY25 Q1–Q2. | — | `eda/02` |
| E13 | `claim_emails.csv` holds 30 emails (EML-001 to 030). It has 101 data lines because bodies span several lines. EML-017 contains text addressed to an AI assistant claiming pre-approval: it is treated as data and classified only. EML-007 writes a batch with a letter O (`K23O0830`). EML-011 comes from a personal address with no mailbox code. | 30 | `eda/05` |
| E14 | Data-quality details. Thousands separators also appear in snapshot `qty_on_hand_packs` (265 rows; handled). 4 stockists have a blank city (rows 5, 8, 14, 100). 13 batches have a blank `mfg_site`. Stockist names are shared across codes (90 names for 156 codes), so joins must use the code. | — | `eda/00`, `eda/01` |

Not verified: GSTIN check digits; the licence register; whether the E2 claims coincide with the E5 repeats; the charts were not inspected by eye.

## Added 24 Nov 2026: deck charts, re-derived by the verifier from the raw CSVs

The verifier re-derived every figure on the redrawn slides 2, 4, 5 and 10 with its own pandas loader (same cleaning rules as `load.py`, independent code), the discovery scripts run in a scratch copy, and the pilot views called read-only. All matched except the items below. Full report: work log, 24 Nov 2026.

- **D1. 12–15 months off-scheme return rate is 3.3%, not 3.4%** (3.349% unrounded; `11_return_drivers.py` prints 3.35, which was rounded twice). The pilot shows 3.3. The gap on the slide stays +3.4, taken from unrounded rates (6.761 − 3.349).
- **D2. Scheme against non-scheme gap is 2.2 to 4.9 points** (2.15, 3.90, 3.41, 4.27, 4.89), not "four to five at every level". It is an association, not proof of cause. Long-dated stock: 5.62% on scheme against 0.73% off scheme, 7.7 times ("nearly eight times"). Thin bases: 6–9 months on scheme is 28 lines (₹0.20 cr); over 18 months has 1,119 and 284 lines.
- **D3. ₹8.5 cr still to arrive, re-derived independently:** ₹8.479 cr (₹8.43 cr on a 30 Jun 2026 basis), about ₹10.19 cr including non-scheme stock. Its base, ₹156.27 cr, is supply to stockist-batches bought at least partly on scheme; ₹88.84 cr of it was on the scheme lines themselves. Provision ₹2.45 cr (QBR §3.2).
- **D4. ₹4.94 cr of the ₹5.41 cr expiry claims** (1 Oct 2025 to 30 Sep 2026; not rejected; quantity × PTS) are on stockist-batches bought at least partly on scheme. ₹2.04 cr of it is on stockist-batches where under half the packs were on scheme; spread pro rata, ₹2.78 cr is on scheme-line packs. The rest is ₹0.463 cr.
- **D5. Unsupplied since Apr 2024:** ₹38.315 cr, of which ₹32.657 cr is Tier A in the scheme windows (85.2%); the rest is ₹5.658 cr (₹5.7 cr, not ₹5.6 cr). About ₹5.2 cr of the total is free packs at PTS, by inference (not confirmed that ordered quantity includes free packs on fully unsupplied rows); without them the share is about 83%.
- **D6. Kolkata lots not moving at 30 Sep 2026: 37 lots, 35 batches, ₹48.298 lakh** (pilot stock view; `09_final_sizing.py` also prints it). First last pick day 1 Mar 2027 (E2520531). The 31 Aug list (41 lots, ₹59.937 lakh) and the 30 Sep list are different sets: 20 lots on both (₹27.57 lakh), 21 only in Aug (₹32.37 lakh; D2520412 has left), 17 new in Sep (₹20.73 lakh). "Blocked on 30 Jan 2027" for D2520412 was its last pick day (D239, D319), not a block date.
- **D7. Kolkata FEFO share depends on the method:** 51.2% to 67.0% by `07_stock_fefo_rsl.py`'s lot join (lenient where a batch has several lots); 28% to 54% if a batch counts as not moving only when its total did not fall; 38% to 61% for a lot with exactly the same quantity at both month-ends. Every other C&F is 0% under every definition.
- **D8. Kolkata products at zero at 30 Sep 2026: 7 of 36,** all Tier A (PFL1001, 1002, 1003, 1105, 1202, 1301, 1303; `cnf_stock_snapshot.csv` rows 4670, 4671, 4672, 4713, 4721, 4739, 4744).
- **D9. Scheme outlook:** of the 55 pairs left out, 49 are for no stock at the C&F and 6 for shelf life; ₹19.52 lakh of the ₹24.31 lakh expected back is on the 35 pairs kept; ₹4.79 lakh is on the 55 left out.
- **D10. "Then" shares on slide 5** match to 0.03 points but pair Apr–Jun 2024 sales with 31 Mar 2025 stock. Same-quarter pairing (Jan–Mar 2025 against 31 Mar 2025): Lucknow 15.3 against 15.5, Kolkata 18.5 against 18.7. So "about the same share".
- **D11. Fill by C&F, Jul–Sep 2026:** 76.4% Lucknow, 93.8% Kolkata are (invoiced + free) ÷ ordered by quantity; `02_fillrate.py`'s "Fill % by CFA" prints invoiced ÷ ordered (74.6, 90.9).
- **D12. Windows:** "nine days" holds for June and September only; March and December run 22nd–31st (10 days). The FY26 29.6% covers 38 days across four windows.
- **D13. Low end of ₹2.1 to 3.8 cr:** the ₹2.05 cr behind "2.1" is the 15 Nov verifier's product-level variant and is not printed by any saved script; `12_scheme_excess_matched.py` prints 2.21 to 2.39 on invoice lines. *(Replaced 24 Nov 2026: the script now prints it. Block 2, `['tier', 'sku_code']`: Tier A excess 36.8%, Tier B 76.5%, all cells matched, Rs 2.05 cr a year. Block 2 now gives 2.21 / 2.39 / 2.05 / 2.28, so ₹2.1 to 2.4 cr on invoice lines is sourced. D372.)* *(Replaced 29 Nov 2026 by D483.)*

## Added 25 Nov 2026: deck slides 1, 3, 6–9, 11, 12, re-derived by the verifier

Own pandas code (same cleaning as `load.py`: 93,063 sales rows, 4,503 claims), all 12 discovery scripts run in a scratch copy, pytest and Vitest with keys empty, the pilot inbox and graph in-process with no model call, pdftotext on the six PDFs, one web read. Full report: work log, 25 Nov 2026.

- **F1. Unsupplied outside scheme windows:** ₹5.1485 cr, so ₹5.15 cr (₹5.1 cr at one decimal, not ₹5.2 cr). Printed by `07_stock_fefo_rsl.py` (H3 block), not `03_supply.py`; Lucknow ₹2.388 cr. The leads of both discovery notes and §2 above say "₹5.2 cr".
- **F2. Short-dated dispatch:** 4,866 of 90,435 lines (₹23.88 cr; none under 60 days to expiry), printed by 07. The ~₹0.6 cr a year is worked from `08_cases.py`: ₹33.7 cr short-dated supply, extra return points 3.8 and 4.6, about ₹1.47 cr on matured batches over about 2.5 years. The yearly basis was not written down before. *(29 Nov 2026: the ~₹0.6 cr and its 2.5-year basis are replaced by D519, ₹0.3–1.0 cr a year, directional, printed by `14_short_dated_sizing.py`; see Problem 3.)*
- **F3. Kolkata at 30 Sep 2026:** 37 lots, 35 batches, ₹48.30 lakh; first last pick day 1 Mar 2027. At 31 Aug: 41 lots, 37 batches, ₹59.94 lakh; D2520412 (snapshot row 4295) last pick day 30 Jan 2027. Kolkata cover 3.31 months at 30 Sep (6.24 at 31 Jul).
- **F4. Claims:** pending 360, ₹95.948 lakh at quantity × PTS (`05` prints ₹95.9 lakh as written); mean 45.18 days, median 42, 75.8% over 30. Breakage 182 claims, ₹7.94 lakh at PTS (₹7.41 lakh credited). ₹21–23 lakh: script rows 8.7 + 9.2 + 3.3 + up to 1.8; counting repeats the E5 way gives about ₹21.8–23.7 lakh. About 150 claims a month (4,503 ÷ 30). *(29 Nov 2026: the ₹21–23 lakh composition is replaced by D518, ₹22.07 lakh printed by `05_claims_size.py`; the "up to 1.8" was B's 30-month excess, its 12-month part is 0.68; see Problem 5.)*
- **F5. QBR settlement days** match exactly only by credit-note quarter (47.3, 45.6, 44.0, 45.2, 45.7 against 47/46/44/45/46); `01_reconcile.py` groups by claim quarter (45.47 for Q1 FY27 against 46).
- **F6. Q2 FY27 window:** free goods 2.817% (₹1.416 cr of ₹50.279 cr); Tier A and B order lines unsupplied 22–30 Sep 2026 ₹9,77,64,464, of which ₹9.51 cr on scheme-coded lines. No saved script prints the ₹9.78 cr.
- **F7. Tokens:** 63,923 tokens ÷ 30 emails = 2,130.8 (14 Nov run, older code); the 22 claim emails average 2,239.7, about 12.09 paise at the all-output-rate upper bound. OpenRouter gpt-4o-mini $0.15/M in, $0.60/M out, read 25 Nov 2026. The 15 Nov price came from LangSmith's table, not openrouter.ai.
- **F8. Pilot:** 10 nodes, 3 routing functions; pytest 196 passed, Vitest 54 passed; inbox 22 claims (5 approve, 10 needs a person, 7 reject), ₹4,83,134 over 17 with a value; only EML-017 flagged as addressed to an AI. The scheme screen has no control to drop C&Fs; pairs with no stock carry ₹0 expected return.
- **F9. Check set:** six more answers re-agreed independently from raw rows (EML-009, EML-010, EML-015, EML-017 REJECT; CLM-2607-02627 APPROVE; CLM-2605-04488 NEEDS A PERSON). With EML-019/020/021, 9 of 20 are independently agreed.
- **F10. Interview:** the Controller's words are "We do not have time to check each claim against the billing history" (04 interviews p.2), not "against policy".


## Added 26 Nov 2026 (verifier, panel deck check)
- **Latest quarter, Jul–Sep 2026 (Q2 FY27):** expiry claims 3.34% of primary sales (Q1 FY27 2.75%; Q2 FY25 0.64%); fill (invoiced + free) ÷ ordered 84.78% (Q1 FY27 90.85%; Q1 FY26 99.52%). Method: verifier's own csv loader on `primary_sales.csv` and `expiry_claims.csv` with `load.py`'s cleaning rules. Not yet in a saved script.
- **CBIC Circular 72/46/2018-GST, para 3** (re-read at source 26 Nov 2026): a return of time-expired medicines may be treated as a fresh supply with an invoice, or settled by a credit note under s.34. Pfizer's policy uses the credit note (CO-POL-014 §5.6–5.7). Replaces the shorter "each return is settled by a credit note" wording used earlier (still in both discovery notes and the steering deck, D399).
- **Check set:** 10 of 20 hand answers now independently agreed (EML-007 re-agreed by the verifier: K23O0830 not in `batch_master.csv`; the likely K2300830 was supplied to STK0148 at sales rows 459, 3891, 7211).
- **Voice notes:** six recordings, four WhatsApp voice messages and two call recordings; languages include Punjabi (AUD-20261001-WA0004).

## Added 27 Nov 2026: return rates by product (verifier, pooling check)
Question from the user: the Scheme outlook's "Expected back" uses return rates pooled over all SKUs (`views.return_rates()` groups by shelf-life band × scheme only). Does per-SKU history differ?
- **Baseline reproduced exactly:** all 10 band × scheme cells match `views.return_rates()` (rates and line counts); base 25,135 matured lines, none under 6 months. Expected back ₹24,30,719 and because of scheme ₹18,80,655 reproduced.
- **Tier A on scheme: pooling is sound.** Ratio of actual to pooled-expected (controls for band mix) 0.94–1.06 per SKU, each on 205–400 stockist-batches.
- **Tier B on scheme is thin** (78–116 stockist-batches): PFL1302 1.30× and PFL1004 1.24× are within noise; PFL1401 0.59× (90% interval 0.43–0.79) is genuinely low.
- **Off-scheme baseline is diluted by the 10 non-scheme SKUs** (the one real pooling effect). 7 of 10 return below 0.67× pooled (PFL1204 0.16, PFL1404 0.17, PFL1402 0.24, PFL1403 0.26, PFL1203 0.34, PFL1507 0.34, PFL1205 0.66), intervals exclude 1. They are 12.9% / 37.3% / 50.6% of off-scheme value in the 12–15 / 15–18 / >18 bands. Off-scheme rate for scheme SKUs alone: 12–15 3.67% (pooled 3.3%), 15–18 2.04% (pooled 1.5%), >18 0.74% (pooled 0.7%). Effect: "because of the scheme" overstated by about ₹54k (2.9%).
- **Per-SKU rates where a cell has ≥30 lines and ≥10 stockist-batches, pooled otherwise:** expected back ₹25,04,045 (+3.0%), because of scheme ₹19,74,031 (+5.0%). Driven by PFL1004 >18 on scheme (9.2% on 57 lines; interval 4.5–16.4% overlaps pooled 5.6%, 4.1–7.3%), so not shown to be real.
- **Scheme-SKU-only pooling:** expected back unchanged; because of scheme ₹18,27,044 (−₹53,611).
- **Rates with no product history behind them:** PFL1201 has no matured batch (earliest expiry 31 Oct 2026); its ₹2,38,481 expected back is pooled rates only. PFL1401 (about ₹7.0 lakh of ₹24.3 lakh) has no on-scheme lines in the >18 band, so uses pooled 5.6%; its overall on-scheme ratio of 0.59 suggests an overstatement that cannot be sized.
- **Recommendations unchanged:** leave-out / no-objection uses only stock and the 60% rule (CO-POL-014 §7.1); still 49 no stock, 6 short shelf life, 35 no objection. Only reason-text rate that would move: PFL1103 at CF-E01, 10.5% → 10.6%.
- Source: `primary_sales.csv`, `expiry_claims.csv`, `batch_master.csv` via the pilot's cleaned `D.table`. Method as `views.return_rates()`; stockist-batch cluster bootstrap, 2,000 resamples, seed 7, 5th–95th percentiles. Scripts: throwaway, session scratchpad (`pooling.py`, `pooling2.py`), not saved to the project. Not computed: per-SKU rates with a scheme-SKU-only fallback.

## Added 27 Nov 2026: free goods by C&F, Jul–Sep 2026 (verifier, re-derived from the raw CSV)

The policy cap (CO-POL-014 §4.4, PDF p.2) is national: "3% of the quarter's primary sales value of the portfolio". A C&F above 3% on its own breaks no rule; the split shows where the free goods went.

| C&F | Primary ₹ | Free goods ₹ | % | Rows with free goods | Rows in window |
|---|---|---|---|---|---|
| CF-E01 Kolkata | 7,48,89,525 | 26,19,617 | 3.4980 | 174 | 1,515 |
| CF-N01 Gurugram | 9,31,61,911 | 28,47,308 | 3.0563 | 139 | 1,554 |
| CF-N02 Lucknow | 9,43,81,798 | 22,62,646 | 2.3973 | 124 | 1,844 |
| CF-S01 Chennai | 8,73,85,320 | 22,65,076 | 2.5921 | 126 | 1,479 |
| CF-S02 Hyderabad | 7,28,32,567 | 14,41,363 | 1.9790 | 129 | 1,561 |
| CF-W01 Bhiwandi | 8,01,40,327 | 27,28,293 | 3.4044 | 168 | 1,581 |
| National | 50,27,91,448 | 1,41,64,302 | 2.8171 | 860 | 9,534 |

*(29 Nov 2026, D520: exact values are ₹50,27,91,448.30 primary and ₹1,41,64,302.50 free goods; the pilot now shows the card to the paisa, so the six C&Fs add up. In whole rupees the free goods total rounds to …302 or …303 depending on the rounding rule, which was the ₹1.)*

- **Method:**
  - Source: `data-pack/data/primary_sales.csv`, lines 84211–93810, invoice dates 1 Jul – 30 Sep 2026.
  - Formula: Σ free_qty × pts_inr ÷ Σ net_value_inr.
  - Exact repeated rows removed: 66 in the window, 9,600 → 9,534.
  - Three day-first date formats; commas removed from 468 net values in the window.
  - Verifier's own pandas code, matching the pilot to the rupee.
- **Three C&Fs are above 3% on their own** (Kolkata, Bhiwandi, Gurugram). Without removing repeats the figures are E01 3.48, N01 3.09, N02 2.40, S01 2.59, S02 2.00, W01 3.43, national 2.83; the same three are above.
- **When the free goods were given:** all 860 free-goods rows carry QS-FY27Q2-A or QS-FY27Q2-B (430 each) and are dated 24–30 Sep 2026.
- **Cancelled lines:** 960 rows in the window have net value 0. All are cancelled lines (no batch, 0 invoiced).
- **Duplicate count:** the verifier's exact-text count is 745, the pilot's 746. The extra is line 25052, a twin of 25051 that differs only in scheme_code "-" against blank. It is dated 23-12-2024, outside the window.
- **Context:** the national figure was 3.19% (Jan–Mar 2026) and 3.69% (Apr–Jun 2026), above the cap (§7.1 above).
- Script: verifier scratch `fg.py` (session scratchpad, not saved to `discovery/`).

## 29 Nov 2026 — added from verifier part A (pre-submission)
- (a) The extracts repeat `ordered_qty` on split invoice lines (2,828 invoice + product groups have more than one row, all with equal ordered values), against the overview PDF §5.4 ("first row only"). Group by invoice + product and take the maximum: ₹38.3149 cr unsupplied since Apr 2024; grouping by adjacency gives ₹60.2 cr (wrong). Method: verifier's own loader, `primary_sales.csv`.
- (b) The scheme-excess low reading falls to ₹1.13–1.32 cr when the invoice-line excess shares are applied only to the ₹2.775 cr spread to scheme-line packs (Tier A 2.506, Tier B 0.269). ₹2.1 cr is the lower of two methods, not a floor. Confirms the 15 Nov "not a floor" finding.
- (c) Lucknow (CF-N02) September 2026 invoicing: PFL1002 20,910 packs, PFL1101 61,989, PFL1001 0.
- (d) Claims: 150 a month over 30 months (4,503 ÷ 30), 193 a month over the last 12.
- (e) Free packs inside the unsupplied scheme orders: ₹5.34 cr by inference (2/12, or 1/11 before Dec 2024, of the scheme-line shortfall); share without them 82.8%. The deck's "about ₹5.2 cr" method is not recorded.
- (f) S. Tiwari's "zero stock on 20 of 36 SKUs at July month-end" is from the email of Thu 3 Sep 2026 (`05_inbox_export.pdf` p.4), not a voice note; it matches the 31 Jul 2026 snapshot exactly (20 of 36).
- (g) Check-set answers agreed independently: 11 of 20 (verifier part B added EML-027).
- (h) **Invoice refs written half dash, half slash (found by verifier part C, 29 Nov 2026).** In `expiry_claims.csv`, 217 refs use the form `INV-X99/9999/nnnnnn` (N 70, S 67, E 52, W 28); other forms: 3,425 all slash, 884 blank, 0 all dash. `rules.normalise_invoice` handles only the all-dash form, so these 217 are not normalised. 181 of them exist in `primary_sales.csv` once dashes become slashes, but the pilot says not found: 162 via `check_invoice` ("not in the sales extract"), 19 transit claims via `check_transit` ("No invoice found"). Result: 204 NEEDS A PERSON, 13 REJECT. Example: CLM-2608-02250 (claims line 4212, ref INV-S01/2502/029606) vs primary_sales line 30072 (INV/S01/2502/029606, STK0102, G2420385, 533 packs); every other check passes, so it would otherwise be APPROVE. Method: verifier's own regex count and match against raw sales. It errs toward a person, never toward an approval, but it breaks "nothing invented" on 181 register claims. Not yet fixed.
- (h) update: **fixed in the pilot by D476** (29 Nov 2026; verifier part D: 180 claims changed, all agree with an independent raw-row derivation).
- (i) **Problem 5 late-transit row is understated (verifier part D, 29 Nov 2026).** `discovery/04_claims.py` (rule R9) does not normalise mixed refs either. Current row: 219 claims, ₹8,84,803 credited, 14 pending (reproduced). With mixed refs normalised: 232 claims, 215 credited for ₹9,25,232, 17 pending (+13 claims, +₹40,429 credited, +3 pending). The 13 extra trigger no earlier first-match rule, so the clear-cut total would be about 405 claims, about ₹30.5 lakh, 44 pending. Last-12-month effect about +₹0.23 lakh (Oct 2025–Sep 2026: CLM-2603-04151, CLM-2604-04281, CLM-2604-04364, CLM-2607-04314), so the "₹21–23 lakh a year" range very likely still holds. Could not be re-run exactly (04/05 write `discovery/out/claims_checked.pkl`; read-only review). R7c (invoice not found) also leaves mixed refs out by accident: its period test compares `split("/")[2]`, which is "029606" for a mixed ref. Not fixed before submission; open. **Update 29 Nov 2026: fixed (D517); figures above in Problem 5.** Measured: 216 refs rewritten, 219 → 232, ₹8,84,803 → ₹9,25,232 credited, 14 → 17 pending, as the verifier predicted.

## Added 29 Nov 2026: one method for the scheme return figure (dose-response at stockist-batch level)

Throwaway scripts by the main session (read-only, not saved to `discovery/`): scratchpad `excess/a.py`–`d.py`. Inputs: `discovery/out/mature.pkl` (stockist-batches on batches expiring by 30 Jun 2026, so every claim window has closed), `claims_checked.pkl`, `stockist_batch.pkl`, `load.sales()`/`batches()`. **Not yet verified by the verifier.**

**Why the two old methods disagree.** A return is recorded per stockist and batch, not per invoice line.
- ₹3.8 cr (upper): calls a stockist-batch "scheme-bought" if any packs came on a scheme line and gives the scheme the whole gap to non-scheme stockist-batches. Tier A scheme-bought value is ₹65.38 cr, but only ₹31.61 cr (48%) of it was on scheme lines, and stockist-batches with a small scheme share already return far more (≤25% share: 4.28% against 1.76% at 0%). That jump is given to the scheme in full.
- ₹2.1–2.4 cr (lower): spreads each stockist-batch's returns over its invoice lines pro rata and compares scheme with non-scheme lines. The non-scheme lines of scheme-bought batches carry the raised rate, so the control group is contaminated (biased low). It then applies a line-level share to a stockist-batch claim base (mixed units). Applied with consistent units it gives ₹1.1–1.3 cr, still contaminated. It is not a valid estimate, and not a floor.

**One method instead: return rate against the share bought on scheme.** For each matured stockist-batch, scheme share s = scheme-line packs ÷ all packs (free packs counted). Return rate (value claimed ÷ value supplied, at PTS) fitted as a + b·s, weighted by value, per tier. Then b is the extra returned per rupee sold on a scheme line. The return is still measured where it is recorded (the stockist-batch), and each batch's excess is tied to how much of it came on scheme.
- Tier A: base 2.12%, b = +9.86 per ₹100 of scheme-line sales. Tier B: base 0.53%, b = +9.60. Pooled: +9.82; 95% interval 8.70 to 10.89 (bootstrap over stockists, 1,000 draws).
- Dose bins (Tier A, % returned): 0% share 1.76; ≤25% 4.28; 25–50% 6.77; 50–75% 7.11; 75–99.9% 10.14; 100% 9.75. Roughly linear above zero.
- Same slope under every comparison: within SKU × shelf-life band +10.07 (A) / +9.53 (B); within stockist +9.74; within stockist × SKU +9.04; within SKU × expiry date +10.78. By expiry half-year: 2025H1 9.87, 2025H2 13.89, 2026H1 9.90.
- **Quarter-end timing is not the driver.** All 10,931 scheme lines fall in the quarter-end windows, but stock bought in those windows without a scheme carries little extra: rate = 1.91% + 10.11·scheme share + 2.38·non-scheme quarter-end share (Tier A); Tier B −0.24 for the quarter-end term. This weakens the 15 Nov caveat that scheme and quarter-end pressure cannot be separated (that test matched on all quarter-end buying, scheme lines included).

**What it gives in rupees.**
- Claims paid 1 Oct 2025–30 Sep 2026 that are extra because of the scheme share: **₹3.62 cr (95%: ₹3.37 to ₹3.86 cr)**. Per-claim attribution: each claim × b·s ÷ (a + b·s) for its stockist-batch and tier. That is 73% of the ₹4.94 cr claimed on scheme-bought stockist-batches and 71% of all Tier A and B expiry claims (₹5.13 cr).
- Forward (this year's scheme sales when they come back): scheme-line sales Oct 2025–Sep 2026 were ₹46.36 cr at PTS including free packs (5,415 lines; paid part ₹39.72 cr). At ₹9.82 per ₹100 that is about ₹4.55 cr (₹4.0 to ₹5.1 cr). It is higher than the claims-paid figure because claims paid in a year come from older, smaller sales and some of this year's have not arrived yet.
- Still an association: stockists are not assigned to schemes at random. The within-stockist comparison (+9.74) answers the obvious "different stockists" objection, but a stockist's choice to take the scheme on a given batch may still reflect expected demand (cannot be tested without secondary sales).

**The "91% of expiry claims" figure, checked (29 Nov 2026).** Throwaway script in the scratchpad (`excess/e.py`), read-only, using `claims_checked.pkl`, `stockist_batch.pkl` and `mature.pkl`.
- The arithmetic holds. Expiry claims from 1 Oct 2025 to 30 Sep 2026 (near expiry and expired, not rejected, quantity × PTS) total ₹5.406 cr. Of that, ₹4.943 cr sits on stockist-batches with at least one scheme pack: **91.4%**. Every claim matches a sales row. Spread over packs in proportion, ₹2.78 cr is on the scheme-line packs themselves.
- It lacks a baseline, and it uses the same "any scheme pack" definition that makes ₹3.8 cr run high. On matured batches, stockist-batches with any scheme pack took **48.8% of supply but 87.4% of claims** (Tier A+B: 62.1% of supply, 90.4% of claims). Only 23.3% of supply was actually on scheme lines (Tier A+B: 29.7%). So "91%" is not the share the scheme causes, and with no baseline it reads as more than it shows.
- On the D483 method, the extra part is ₹3.62 cr of ₹5.41 cr: **about two-thirds (67%) of the year's expiry claims**. Products outside Tier A and B have no scheme and add nothing. Not yet verified.
- Where "91%" or "₹4.94 cr of ₹5.41 cr" is used as evidence: discovery short note line 42 (CFO's ask); deck `ask` speaker notes; onboarding `05_stakeholders.md` and `12_conflicts_gaps_and_open_questions.md`; `demo_prep/06_demo_run_sheet.md`. The ₹4.94 cr also appears as the base of the old method (short note line 23, full note line 25), which goes when D483 is adopted.

**Full re-check of the dose-response method (29 Nov 2026, user asked for a thorough re-analysis before the demo).** Scratchpad `excess/f.py`, read-only, rebuilt from the raw CSVs through `load.py`.
- **Rebuild matches.** 6,981 matured Tier A+B stockist-batches, ₹116.90 cr supplied, ₹5.466 cr claimed: identical to `mature.pkl`. Slopes reproduce: Tier A base 2.12% + 9.86; Tier B base 0.53% + 9.60.
- **A simpler "pure" comparison is not usable.** Stockist-batches bought 100% on scheme are only ₹1.3 cr of Tier A supply and ₹0.1 cr of Tier B. Most scheme stock is mixed (Tier A ₹64.1 cr). Hence the slope, shown as grouped bars.
- **Grouped bars for a slide** (Tier A, share bought on scheme → return rate, supply, stockist-batches): 0% 1.8% (₹24.5 cr, 2,233); 1–25% 4.3% (₹5.3 cr, 218); 25–50% 6.8% (₹31.6 cr, 1,393); 50–75% 7.1% (₹21.6 cr, 1,023); 75–100% 10.1% (₹6.8 cr, 380). Tier B: 0.5, 1.9, 4.4, 7.2, and 0.0 on ₹0.1 cr (6 batches, too thin to show).
- **Same slope at every shelf life** (average months left at invoice, A+B): 9–12 months 9.7; 12–15 10.6; 15–18 10.6 (₹65 cr, the bulk); 18+ 12.0 on ₹1 cr; under 9 months under ₹1 cr.
- **A second way of splitting the claims gives the same answer.** Using each grouped bar's own rate minus the 0% rate, instead of the line: ₹3.85 cr (A 3.32, B 0.53), against ₹3.62 cr from the line, inside its range.
- **Correction to the 29 Nov wording "claims paid":** the ₹3.62 cr is on claims *raised* 1 Oct 2025–30 Sep 2026 and not rejected. ₹0.65 cr of it is on claims still pending (248 of 1,748 Tier A+B claims). Say "claims", not "claims paid".
- **Annual figures swing, so only last year's claims are a headline.** Scheme-line sales (PTS including free packs): Apr–Sep 2024 ₹12.73 cr (data starts 1 Apr 2024); Oct 2024–Sep 2025 ₹64.50 cr; Oct 2025–Sep 2026 ₹46.36 cr. By quarter they peaked at ₹16–18 cr from Dec 2024 to Jun 2025, then ran ₹10–13 cr. Claims arrive a median 14.1 months after a batch's first invoice. Extra claims by claim year: Oct 2024–Sep 2025 ₹0.88 cr (39% of ₹2.28 cr); Oct 2025–Sep 2026 ₹3.62 cr (67% of ₹5.41 cr). The forward ₹4.55 cr (₹46.36 cr × 9.82%) would be ₹6.3 cr on the year before, so it is kept for questions only.
- **Correction (29 Nov, verifier):** Tier A+B claims from 1 Oct 2025 to 30 Sep 2026 are 1,753, with 252 pending, not 1,748 / 248 as written above. ₹0.65 cr on pending is unchanged. Forward ₹4.553 cr rounds to ₹4.6 cr. 1,462 of the 5,415 scheme lines that year are cancelled zero-quantity rows (3,953 carry stock). Robustness: on batches made from 1 Apr 2024 (all their sales in the data) the slope is A 9.71, B 9.21. Per-SKU slopes run 4.76–13.78, all positive; 6 of 150 stockists are negative. ₹8.5 cr (D3) is still-to-come on batches bought partly on scheme at the old any-scheme rates; the new line on the same stock gives ≈ ₹9.8 cr net (₹2.47 cr normal + ₹8.70 cr extra − ₹1.34 cr already claimed). Full verifier record in `notes/03` (29 Nov).
- **D3 ₹8.5 cr "still to arrive": replaced by D487 (29 Nov 2026)** in the deliverables, re-based on the new line (≈ ₹9.8 cr). The ₹8.479 cr figure above stays as history.
- **Plain check of the rate from the bars (29 Nov, main session, read-only query on `mature.pkl`):** Tier A average scheme share by bar (value-weighted): 20.5%, 37.8%, 59.7%, 83.2%. Extra over the 0% rate per ₹100 of scheme stock: 12.27, 13.27, 8.96, 9.98. The line gives 9.86. Decomposition of last year's claims: ₹4.94 cr on batches with any scheme stock = ₹3.62 cr extra + ₹1.32 cr normal; ₹0.46 cr on batches with none.
