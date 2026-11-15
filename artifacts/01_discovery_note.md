# Project Sankalp: Discovery note

15 Nov 2026

The money is lost in how stock is sold and where it is sent, not in the forecast: quarter-end schemes return about ₹3.8 cr a year above the normal rate, and ₹5.2 cr a year of orders go unsupplied outside scheme windows while Kolkata holds 3.3 months of cover.

## Ranked problems

The extracts reconcile to the QBR scorecard in all five quarters (Q1 FY27: primary ₹51.36 cr, expiry claims 2.75%, C&F stock ₹14.05 cr), so the figures below can be trusted to the row. Values are at PTS. "A year" is 1 Oct 2025 to 30 Sep 2026.

| # | Problem | Size and what kind of money | Evidence | Owner |
| --- | --- | --- | --- | --- |
| 1 | Quarter-end schemes load stock that comes back as expiry | ₹3.79 cr a year of returns above the non-scheme rate. Free goods cost a further ₹6.63 cr a year. | `primary_sales.csv` joined to `expiry_claims.csv`, script `09_final_sizing.py`. Example: row 92742, 739 + 148 free packs on 27 Sep 2026 against a normal 226 to 686 a month. Policy §4.4. | Arjun Sethi, National Sales Manager; CFO for cap exceptions |
| 2 | Stock sits in the wrong C&F | ₹5.15 cr a year of orders unsupplied outside scheme windows (PTS value, not profit; part is re-ordered). Lucknow ₹2.39 cr of it. | `03_supply.py`; `cnf_stock_snapshot.csv` at 30 Sep 2026: Lucknow 0.3 months of cover and 23 of 36 SKUs at zero, Kolkata 3.3 months. | Kavita Rao, Head of Supply Chain |
| 3 | Short-dated stock is dispatched | About ₹0.6 cr a year of extra returns. Approximate, and overlaps with 1. | 4,866 of 90,435 dispatch lines left with under 60% of shelf life (policy §7.1). `primary_sales.csv` rows 81944 and 81945. | Kavita Rao; C&F agents |
| 4 | Kolkata does not pick oldest-first | ₹59.9 lakh of stock at risk in 41 lots at 31 Aug 2026; the first reaches the 60-day block on 30 Jan 2027. | `discovery/out/kolkata_frozen_lots.csv`; 51% to 67% of Kolkata lines shipped a newer batch, 0% at every other C&F. Agreement §6.3. | Kavita Rao; Kolkata C&F |
| 5 | Claims credited against policy | ₹21 to 23 lakh a year clear-cut. A further ₹65.9 lakh a year paid on claims with no invoice quoted, which need a person, not a rule. | `05_claims_size.py`. Duplicate: `expiry_claims.csv` rows 3269 and 3596, each credited ₹26,846.40. Policy §5.2, §5.5, §5.6. | Neha Bansal, Controller |
| 6 | Credit notes take 45 days against 30 | 360 claims pending, ₹95.95 lakh. A cash and service matter: valid claims are still paid. | `05_claims_size.py`; mean 45.2 days, 76% over the limit (policy §5.6). | Neha Bansal |
| 7 | Breakage in transit | ₹8 lakh in 30 months. Not pursued. | 182 claims in `expiry_claims.csv`. | None |

The figures are not additive: 1 and 3 overlap, and 2 is sales value while 1 and 5 are cash. One number looks forward: at past return rates about ₹8.5 cr of claims are still to arrive on scheme stock already sold, against a returns provision of ₹2.45 cr (QBR §3.2). That is an extrapolation, not a forecast.

## Why it happens

Two things known on the invoice date predict a return: the shelf life left on the batch, and whether it was sold on a scheme. A scheme adds two to five points at every level of shelf life.

| Shelf life left at invoice | Returned, not on scheme | Returned, on scheme |
| --- | --- | --- |
| 6 to 9 months | 13.4% | 15.6% |
| 9 to 12 months | 6.6% | 10.5% |
| 12 to 15 months | 3.4% | 6.8% |
| 15 to 18 months | 1.5% | 5.8% |
| Over 18 months | 0.7% | 5.6% |

Measured on batches that expired by 30 Jun 2026, so their claim window has closed (`11_return_drivers.py`).

- **The scheme asks for a load.** Annexure B gives 10+2 on Tier A from the 22nd of the quarter's last month, with a minimum order of 1.5 times the stockist's monthly average. FY26 saw 29.6% of primary invoiced in those nine days. Primary did not grow: ₹205.0 cr in FY25, ₹204.1 cr in FY26, while free goods rose from ₹6.45 cr to ₹7.72 cr.
- **What is loaded must come back.** A stockist may not sell or stock a drug past expiry, and may hold it only while arranging withdrawal or reimbursement with the manufacturer ([Drugs Rules 1945, Rule 65(17)](https://cdsco.gov.in/opencms/resources/UploadCDSCOWeb/2022/drug_rules/Drugs%20Rules,%201945.pdf)). Unsold scheme stock therefore returns as a claim.
- **Each return is a tax document.** The return is settled by a credit note against the original supply under section 34 of the CGST Act ([CBIC Circular 72/46/2018-GST](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-no-72_new.pdf)). A credit note on the wrong batch, or with no invoice, is wrong on paper as well as in cash.
- **Allocation was not revisited.** Lucknow's share of national primary rose from 15.5% to 18.8% while its share of C&F stock fell from 15.5% to 3.4%. The Head of Supply Chain says the FY26 review of shares was rolled forward.
- **No one sees past the stockist.** There is no secondary sales data, so the policy's stock-norm test (§4.5) is done by asking the stockist.

## Our view on the CFO's ask

A demand-forecasting tool would recover little of this money. "Short and long at the same time" is true, but the cause is where stock is sent and how it is sold.

- **The fill-rate fall is a scheme effect.** ₹32.7 cr of the ₹38.3 cr unsupplied since April 2024 is on the ten Tier A products inside the nine-day scheme windows. Tier A fill was 97% in August 2026 and 54% in September (by quantity, free packs counted as supplied).
- **The rest is allocation.** A better national forecast does not change the split between Lucknow and Kolkata.
- **National stock is adequate.** With oldest-first picking, no stock at any C&F is projected to expire unsold at current sales.
- **Returns follow scheme purchases.** 91% of the year's expiry claims (₹4.94 cr of ₹5.41 cr) are on stock bought on a scheme line.
- **Forecast accuracy did not move** (about 14% error, per the demand planner) while both measures worsened.

The CFO asked to see the expiry impact of schemes before December. The answer is the table above and the ₹8.5 cr still to come. One caution for the room: free goods were 2.82% of primary in Q2 FY27, under the 3% cap for the first time in eight quarters, but in that same window ₹9.78 cr of scheme orders went unsupplied.

## Problems and users chosen

One system with shared data and rules, and three users who each make a named decision. It recommends; the owner decides.

| View | User and decision | When | Problems covered |
| --- | --- | --- | --- |
| Scheme outlook | National Sales Manager decides which product and C&F pairs to leave out of the circular; the CFO sees expected returns and free goods against the cap | Before each quarter-end | 1, 3 |
| Stock at risk | Regional Distribution Manager and Head of Supply Chain decide which lots to pick first and where to request a return to the central warehouse | Monthly | 2, 4 |
| Claim check | Commercial Finance claims executive approves, rejects or refers each claim before a credit note is raised | Every claim, about 150 a month | 5, 6 |

Left out, with the reason:

- **The forecasting tool:** see above.
- **The stockist overstock list the National Sales Manager asked for.** We tested it on 1,736 past scheme purchases (₹22.0 cr). Stock estimated from primary sales does not predict returns: the rate stays between 12% and 17% whatever the estimate. Without secondary sales it would look precise and predict nothing, so the scheme view works by product and C&F.
- **Breakage:** ₹8 lakh in 30 months.

## Open questions

For the client:

1. Do unsupplied order lines include credit blocks as well as stock-outs? This decides how much of the ₹5.15 cr is a supply problem.
2. What is the C&F handling-fee rate? It is needed to size the contract remedies not claimed from Kolkata.
3. For claims with no invoice, was the ledger check and written Area Manager approval (policy §5.4) done? The register shows only "approved".
4. Was oldest-first picking switched off when the Kolkata warehouse system changed in February 2026?
5. Can secondary sales or stockist stock be obtained for even a few large stockists? It would make the §4.5 stock norm testable.
6. Who reviews allocation shares, and when was it last done?

Limits of these figures:

- Sizes are first-pass. Each was re-run from the raw files on 15 Nov 2026, but the rows behind the headline numbers have not been hand-checked one by one.
- The ₹3.79 cr compares scheme and non-scheme stock that also differ in product and shelf life. A band-matched range has not been computed yet.
- 971 expiry claims (₹85.4 lakh credited) are on batches made before October 2023, which are missing from the batch master and cannot be checked.

## Sources

- **Data:** the seven extracts in `data-pack/data/`, to 30 Sep 2026. Row numbers are line numbers in the raw CSV, header as line 1. Every figure is printed by a script in `discovery/`; the method for each is in `notes/01_discovery_findings.md`.
- **Client documents:** Trade Terms, Schemes and Returns Policy CO-POL-014 v4.2; C&F Agency Agreement SC-AGR-CF-003; QBR finance pack; stakeholder interviews; the inbox export and six voice notes.
- **Drugs Rules 1945, Rule 65(17):** consolidated text on the [CDSCO website](https://cdsco.gov.in/opencms/resources/UploadCDSCOWeb/2022/drug_rules/Drugs%20Rules,%201945.pdf), read 15 Nov 2026.
- **CBIC Circular No. 72/46/2018-GST of 26 Oct 2018**, on the return of time-expired medicines: [GST Council copy](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-no-72_new.pdf), read 15 Nov 2026.

Fictional teaching case by FDE Academy. Pfizer Limited is not involved; every person, figure and record is invented.
