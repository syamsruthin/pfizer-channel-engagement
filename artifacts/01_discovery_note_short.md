# Project Sankalp: Discovery note (short version)

15 Nov 2026; short version 19 Nov 2026 · last modified 29 Nov 2026. The full note, with the evidence for every figure, is `artifacts/01_discovery_note.md`.

The money is lost in how stock is sold and where it is sent, not in the forecast. About ₹10 of every ₹100 of stock supplied on quarter-end schemes comes back as extra expiry: ₹3.6 cr of last year's claims. ₹5.15 cr a year of orders go unsupplied outside scheme windows while Kolkata holds 3.3 months of cover. Both figures are estimates from the extracts.

## Ranked problems

The extracts reconcile to the QBR scorecard in all five quarters. Values are at PTS (price to stockist). "A year" is 1 Oct 2025 to 30 Sep 2026.

| # | Problem | Size, and what kind of money it is | Owner |
| --- | --- | --- | --- |
| 1 | Quarter-end schemes load stock that comes back as expiry | **Estimate:** ₹3.6 cr a year (₹3.4 to 3.9 cr) of expiry claims above the normal rate, about two-thirds of the year's ₹5.41 cr. An association, not proof of cause. Free goods were ₹6.63 cr a year at PTS value, not their cost to the company. | Arjun Sethi (NSM); CFO for the cap |
| 2 | Stock sits in the wrong C&F | **Opportunity:** ₹5.15 cr a year of order lines not supplied outside scheme windows, ₹2.39 cr of it at Lucknow. Lucknow holds 0.3 months of cover and Kolkata 3.3. | Kavita Rao, Head of Supply Chain |
| 3 | Short-dated stock is dispatched | **Directional:** ₹0.3–1.0 cr a year of extra returns. It overlaps with 1. | Kavita Rao; C&F agents |
| 4 | Kolkata does not pick oldest-first | **Exposure:** ₹59.9 lakh in 41 lots not moving at 31 Aug 2026. ₹6.0 lakh of it reaches the 60-day block by March 2027. Picked oldest-first, none of it need be lost. | Kavita Rao; Kolkata C&F |
| 5 | Claims credited against policy | **Realised:** about ₹22 lakh a year credited on claims that fail a rule; each needs a person to confirm. A further ₹65.9 lakh a year was paid with no invoice quoted (a person, not a rule). | Neha Bansal, Controller |
| 6 | Credit notes take 45 days against 30 | **Timing:** 360 claims pending at 30 Sep 2026, worth ₹95.95 lakh. Valid claims are still paid. | Neha Bansal |
| 7 | Breakage in transit | **Realised:** ₹8 lakh in 30 months. Not pursued. | None |

These are different kinds of money and must not be added up; 1 and 3 overlap. On the same method, about ₹9.8 cr of claims are still to arrive on stock bought at least partly on scheme, against a ₹2.45 cr returns provision: a possible exposure, not a booked liability.

**How the scheme figure is worked out.** A return is recorded per stockist and batch, so each stockist's purchase of a batch is the unit. On batches whose claim window has closed, the share that came back rises with the share bought on scheme (Tier A: 1.8% with none, 10.1% when mostly on scheme): about ₹10 extra per ₹100 supplied on scheme, and 9 to 11 within each stockist, each stockist and product, and each product and expiry date. Each of the year's claims is split into normal and extra by that rate; the extra adds to ₹3.6 cr. Quarter-end buying without a scheme adds about a quarter as much. It replaces the earlier ₹2.1 to 3.8 cr, whose two methods counted scheme stock too loosely or by invoice line (`discovery/13_scheme_dose_response.py`).

## Why it happens

Two things known on the invoice date predict a return: the shelf life left, and whether the stock was sold on a scheme.

*In the online copy and the PDF this table is not shown; a chart of the same rates (gap in points, source `discovery/11_return_drivers.py`, gaps from unrounded rates) follows the three bullets below.*

| Shelf life left at invoice | 6–9 months | 9–12 | 12–15 | 15–18 | Over 18 |
| --- | --- | --- | --- | --- | --- |
| Returned, not on scheme | 13.4% | 6.6% | 3.3% | 1.5% | 0.7% |
| Returned, on scheme | 15.6% | 10.5% | 6.8% | 5.8% | 5.6% |

- **The scheme asks for a load.** Tier A gets 10+2 from the 22nd of the quarter's last month. In FY26, 29.6% of primary sales were invoiced in those windows. Primary did not grow, but free goods rose from ₹6.45 cr to ₹7.72 cr.
- **Unsold stock can only come back.** A stockist may not sell a drug past expiry (Drugs Rules 1945, Rule 65(17)). Pfizer settles each return by credit note, one of two GST routes (CBIC Circular 72/46/2018-GST).
- **Allocation was not revisited.** Lucknow's share of primary sales rose to 18.8%, while its share of C&F stock fell to 3.4%.

## Our view on the CFO's ask

A demand-forecasting tool would recover little of this money. ₹32.7 cr of the ₹38.3 cr unsupplied since April 2024 is on Tier A products inside the scheme windows. The rest is largely allocation, which a national forecast does not change. About two-thirds of the year's expiry claims (₹3.6 cr of ₹5.41 cr) are the extra that goes with scheme buying, while forecast error stayed at about 14% (demand planner).

## Problems and users chosen

Three views, one per owner. **Scheme outlook:** the National Sales Manager, before quarter-end, picks the pairs to leave out of the circular (problems 1 and 3). **Stock at risk:** the Head of Supply Chain, monthly, sees the lots to pick first and the stock to move (2 and 4). **Claim check:** the claims executive, on each claim, approves, rejects or refers (5 and 6).

**Left out:** the forecasting tool; a stockist overstock list (estimated stock did not predict returns on 1,736 past scheme purchases, and there is no secondary sales data); breakage recovery (₹8 lakh in 30 months).

## Open questions and limits

For the client: do unsupplied lines include credit blocks (until then the ₹5.15 cr is an opportunity, not a loss)? Was oldest-first picking switched off at Kolkata in February 2026? Can secondary sales be had for a few large stockists? **Limits:** first-pass sizes; totals reconcile and every figure was re-run from the raw files, but rows have not been hand-checked one by one. Sources: `data-pack/data/` to 30 Sep 2026, `discovery/`, CO-POL-014 v4.2, the C&F agreement, interviews. Fictional teaching case by FDE Academy; Pfizer Limited is not involved.
