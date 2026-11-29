# Project Sankalp: Discovery note

15 Nov 2026 · last modified 29 Nov 2026

The money is lost in how stock is sold and where it is sent, not in the forecast: about ₹10 of every ₹100 of stock supplied on quarter-end schemes comes back as extra expiry, ₹3.6 cr of last year's claims, and ₹5.15 cr a year of orders go unsupplied outside scheme windows while Kolkata holds 3.3 months of cover. Both are estimates from the extracts; what kind of money each one is, and how far it can be trusted, is stated beside it.

## Ranked problems

The extracts' totals reconcile to the QBR scorecard in all five quarters (Q1 FY27: primary ₹51.36 cr, expiry claims 2.75%, C&F stock ₹14.05 cr), after removing 746 repeated sales rows and 23 repeated claim rows. That shows the extracts match the company's own reporting in total; it does not show that each row is right, and the rows behind the headline figures have not been checked one by one. Values are at PTS (price to stockist; terms are defined at the end). "A year" is 1 Oct 2025 to 30 Sep 2026 unless a row gives another date.

| # | Problem | Size, and what kind of money it is | Evidence | Owner |
| --- | --- | --- | --- | --- |
| 1 | Quarter-end schemes load stock that comes back as expiry | **Estimate:** ₹3.6 cr a year (₹3.4 to 3.9 cr) of expiry claims above the normal rate, about two-thirds of the year's ₹5.41 cr; method below. An association, not proof of cause. **Free goods at PTS value:** ₹6.63 cr a year, free packs multiplied by PTS. It is the price-to-stockist value of the packs given free, not what they cost the company; the extracts hold no cost. | `primary_sales.csv` joined to `expiry_claims.csv`, scripts `discovery/13_scheme_dose_response.py` (₹3.6 cr) and `06_schemes.py` (₹6.63 cr free goods). Example: row 92742, 739 + 148 free packs on 27 Sep 2026 against a normal 226 to 686 a month. Policy §4.4. | Arjun Sethi, National Sales Manager; CFO for cap exceptions |
| 2 | Stock sits in the wrong C&F | **Opportunity, not a confirmed loss:** ₹5.15 cr a year of order lines not supplied outside scheme windows. It is sales value at PTS, not profit; part is re-ordered, and the extract does not say why a line was not supplied (open question 1). Lucknow ₹2.39 cr of it. | `discovery/07_stock_fefo_rsl.py` (₹5.15 cr), `03_supply.py` (cover); `cnf_stock_snapshot.csv` at 30 Sep 2026: Lucknow 0.3 months of cover and 23 of 36 SKUs at zero, Kolkata 3.3 months. | Kavita Rao, Head of Supply Chain |
| 3 | Short-dated stock is dispatched | **Directional estimate:** about ₹0.3 to 1.0 cr a year of extra returns, depending on the base used. An association, and it overlaps with 1. | 4,866 of 90,435 dispatch lines left with under 60% of shelf life (policy §7.1). `discovery/14_short_dated_sizing.py`: on matured batches, stock dispatched under 60% came back 3.8 to 4.6 points more, ₹1.47 cr over 17 months of supply; a year is ₹1.04 cr on whole batches, ₹0.49 cr on the short-dated lines alone, ₹0.27 cr at last year's lower volume. `primary_sales.csv` rows 81944 and 81945. | Kavita Rao; C&F agents |
| 4 | Kolkata does not pick oldest-first | **Exposure, not a loss:** ₹59.9 lakh in 41 lots that had not moved for two or more month-ends at 31 Aug 2026. It is the full value of those lots at PTS, not weighted by the chance of loss. ₹6.0 lakh reaches the 60-day block by March 2027 (the first lot's last pick day is 30 Jan 2027) and ₹43.0 lakh by September 2027; picked oldest-first, none need be lost. At 30 Sep 2026 the list is 37 lots, ₹48.3 lakh, as the pilot shows. | `discovery/out/kolkata_frozen_lots.csv`; a quarter to two-thirds of Kolkata lines shipped a newer batch (28% to 67%, depending on how a lot counts as not moving), 0% at every other C&F under every definition. Agreement §6.3. | Kavita Rao; Kolkata C&F |
| 5 | Claims credited against policy | **Realised:** about ₹22 lakh a year (₹22.07 lakh, claims dated 1 Oct 2025 to 30 Sep 2026) credited on claims that fail a policy rule on the register's own data; each still needs a person to confirm before any recovery. A further ₹65.9 lakh a year paid on claims with no invoice quoted, which need a person, not a rule. | `discovery/05_claims_size.py` prints it: repeat claims ₹8.70 lakh, over-quantity excess ₹0.68 lakh, expiry claims over 90 days late ₹9.19 lakh, transit claims over 7 days late ₹3.50 lakh. Duplicate: `expiry_claims.csv` rows 3269 and 3596, each credited ₹26,846.40. Policy §5.2, §5.5, §5.6. | Neha Bansal, Controller |
| 6 | Credit notes take 45 days against 30 | **Timing, not a saving:** 360 claims pending, ₹95.95 lakh, at 30 Sep 2026. Valid claims are still paid. | `discovery/05_claims_size.py`; mean 45.2 days, 76% over the limit (policy §5.6). | Neha Bansal |
| 7 | Breakage in transit | **Realised:** ₹8 lakh in 30 months. Not pursued. | 182 claims in `expiry_claims.csv`. | None |

The figures must not be added into one benefit. They are different kinds of money: free goods at PTS value (1), money already credited on claims (5), estimates against a comparison rate (1, 3), an opportunity in sales value (2), an exposure that can still be avoided (4) and a timing matter (6). 1 and 3 also overlap.

One number looks forward: about ₹9.8 cr of claims are still to arrive on batches stockists bought at least partly on scheme, against a returns provision of ₹2.45 cr (QBR §3.2). It is the normal rate on that stock (₹2.47 cr) plus about ₹10 per ₹100 of its ₹88.8 cr supplied on scheme lines (₹8.70 cr), less ₹1.34 cr already claimed; the batches expire from July 2026 to June 2029, half by value by May 2027. It is a possible exposure from applying past rates to stock already in the trade, not a booked liability and not a forecast.

**How the scheme figure is worked out** (`discovery/13_scheme_dose_response.py`). A return is recorded against a stockist and a batch, not an invoice line, so the unit is one stockist's purchase of one batch. On batches that expired by 30 Jun 2026, whose claim window has closed, the share of each purchase that came back is set against the share bought on a scheme line (free packs counted, values at PTS). In Tier A it rises step by step: 1.8% with no scheme packs, 4.3% up to a quarter, 6.8% to half, 7.1% to three-quarters, 10.1% above. A straight line through them gives a normal rate (Tier A 2.1%, Tier B 0.5%) plus about ₹10 extra for every ₹100 supplied on scheme (Tier A 9.86, Tier B 9.60). The top step shows it directly: those purchases were on average 83% on scheme and return 8.3 points more than purchases with none, and 8.3 ÷ 0.83 ≈ 10. Each of the year's expiry claims is split into its normal and extra part by that line, using its batch's scheme share: the extra parts add to ₹3.6 cr, with a range of ₹3.4 to 3.9 cr when stockists are drawn again at random. ₹0.65 cr of it is on claims still pending.

- **Like compared with like.** The extra per ₹100 stays between 9 and 11 within each stockist, each stockist and product, and each product and expiry date. It is positive for every product (about 5 to 14), and 9.7 (Tier A) and 9.2 (Tier B) on batches made since April 2024, whose sales are all in the extracts. Splitting the claims by the grouped rates instead of the line gives ₹3.85 cr.
- **Quarter-end timing.** Every scheme line is invoiced from the 22nd of a quarter's last month. Stock bought in the same days without a scheme adds about a quarter as much as scheme stock in Tier A (2.4 points against 10.1) and nothing in Tier B, though little stock is bought that way.
- **Earlier figures replaced.** The note first gave ₹2.1 to 3.8 cr. ₹3.8 cr gave a batch's whole excess to the scheme even when only a few packs came on scheme; ₹2.1 cr compared invoice lines, though a return cannot be traced to a line. ₹3.8 cr is printed by `discovery/09_final_sizing.py` and both are re-tested in `discovery/12_scheme_excess_matched.py`; kept as history.
- **What it does not prove.** An overstocked stockist may be the one who takes the scheme, or may take it on stock they already expect to sell slowly; there is no stockist stock or secondary sales data to test that. The figure is the size of an association, not a saving that a change to schemes is proven to deliver.

## Why it happens

Two things known on the invoice date predict a return: the shelf life left on the batch, and whether it was sold on a scheme. Compared invoice line by invoice line, stock sold on a scheme comes back two to five points more often at every level of shelf life. Lines blur the gap, because a return is recorded per stockist and batch; counted that way it is about ₹10 per ₹100 supplied on scheme (above). That is an association, not proof of cause.

*In the online copy and the PDF this table has a chart above it: return rate by shelf life, off and on scheme, with the gap in points (source `discovery/11_return_drivers.py`; gaps from unrounded rates; titled "By invoice line", with a note that per stockist and batch the gap is about ₹10 per ₹100).*

| Shelf life left at invoice | Returned, not on scheme | Returned, on scheme |
| --- | --- | --- |
| 6 to 9 months | 13.4% | 15.6% |
| 9 to 12 months | 6.6% | 10.5% |
| 12 to 15 months | 3.3% | 6.8% |
| 15 to 18 months | 1.5% | 5.8% |
| Over 18 months | 0.7% | 5.6% |

Measured on batches that expired by 30 Jun 2026, so their claim window has closed (`discovery/11_return_drivers.py`).

- **The scheme asks for a load.** Annexure B gives 10+2 on Tier A from the 22nd of the quarter's last month, with a minimum order of 1.5 times the stockist's monthly average. FY26 saw 29.6% of primary invoiced in those windows (the 22nd to month-end: 9 days in June and September, 10 in March and December). Primary did not grow: ₹205.0 cr in FY25, ₹204.1 cr in FY26, while free goods rose from ₹6.45 cr to ₹7.72 cr.
- **Unsold stock can only come back.** A stockist may not sell or stock a drug past expiry, and may hold it only while arranging withdrawal or reimbursement with the manufacturer ([Drugs Rules 1945, Rule 65(17)](https://cdsco.gov.in/opencms/resources/UploadCDSCOWeb/2022/drug_rules/Drugs%20Rules,%201945.pdf)). Unsold scheme stock therefore returns as a claim.
- **Each return is a tax document.** GST lets the return be treated as a fresh supply with its own invoice or settled by a credit note against the original supply ([CBIC Circular 72/46/2018-GST](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-no-72_new.pdf), para 3); Pfizer’s policy uses the credit note (CO-POL-014 §5.6–5.7). A credit note on the wrong batch, or with no invoice, is wrong on paper as well as in cash.
- **Allocation was not revisited.** Lucknow's share of national primary rose from 15.5% to 18.8% while its share of C&F stock fell from 15.5% to 3.4%. The Head of Supply Chain says the FY26 review of shares was rolled forward.
- **No one sees past the stockist.** There is no secondary sales data, so the policy's stock-norm test (§4.5) is done by asking the stockist.

## Our view on the CFO's ask

A demand-forecasting tool would recover little of this money. "Short and long at the same time" is true, but the money is in where stock is sent and how it is sold.

- **The fill-rate fall sits in the scheme windows.** ₹32.7 cr of the ₹38.3 cr unsupplied since April 2024 is on the ten Tier A products inside the quarter-end scheme windows. Tier A fill was 97% in August 2026 and 54% in September (by quantity, free packs counted as supplied).
- **The rest is largely allocation.** A better national forecast does not change the split between Lucknow and Kolkata.
- **National stock is adequate.** With oldest-first picking, no stock at any C&F is projected to expire unsold at current sales.
- **Returns follow scheme purchases.** About two-thirds of the year's expiry claims (₹3.6 cr of ₹5.41 cr) are the extra that goes with scheme buying. Batches bought at least partly on scheme took about half of supply but about 87% of claims (on batches whose claim window has closed).
- **Forecast accuracy did not move** (about 14% error, per the demand planner) while both measures worsened.

The CFO asked to see the expiry impact of schemes before December. The answer is the table above and the ₹9.8 cr still to come. One caution for the room: free goods were 2.82% of primary in Q2 FY27, under the 3% cap for the first time in eight quarters, but in that same window ₹9.78 cr of Tier A and B orders went unsupplied.

## Problems and users chosen

One system with shared data and rules, and three users who each make a named decision. It recommends or flags; the named owner decides, and nothing it shows is a credit note, a circular or a stock movement.

| View | User and decision | When | Problems covered |
| --- | --- | --- | --- |
| Scheme outlook | National Sales Manager decides which product and C&F pairs to leave out of the circular; the CFO sees expected returns and free goods against the cap | Before each quarter-end | 1, 3 |
| Stock at risk | Regional Distribution Manager and Head of Supply Chain decide which lots to pick first and where to request a return to the central warehouse | Monthly | 2, 4 |
| Claim check | Commercial Finance claims executive approves, rejects or refers each claim before a credit note is raised | Every claim, about 150 a month | 5, 6 |

The owners are as the policy, the C&F agreement and the interviews name them, and are to be confirmed with the client. Carrying out a decision sits with others: the C&F moves the stock, and a claim with no invoice also needs the Area Manager's written approval (policy §5.4).

Left out, with the reason:

- **The forecasting tool:** see above.
- **The stockist overstock list the National Sales Manager asked for.** We tested it on 1,736 past scheme purchases (₹22.0 cr). Stock estimated from primary sales does not predict returns: the rate stays between 12% and 17% whatever the estimate. Without secondary sales it would look precise and predict nothing, so the scheme view works by product and C&F.
- **Breakage recovery:** ₹8 lakh in 30 months. The claim check still applies the 7-day transit rule to breakage claims; recovering the money is not pursued.

## Open questions

For the client:

1. Do unsupplied order lines include credit blocks and cancellations as well as stock-outs? Until this is known the ₹5.15 cr is an opportunity, not a loss caused by supply. Data needed: the status and reason code of each order line.
2. What is the C&F handling-fee rate? It is needed to size the contract remedies not claimed from Kolkata.
3. For claims with no invoice, was the ledger check and written Area Manager approval (policy §5.4) done? The register shows only "approved".
4. Was oldest-first picking switched off when the Kolkata warehouse system changed in February 2026?
5. Can secondary sales or stockist stock be obtained for even a few large stockists? It would make the §4.5 stock norm testable.
6. Who reviews allocation shares, and when was it last done?
7. Are the decision owners in the table above the people who hold that authority today?

Limits of these figures:

- Sizes are first-pass. Two checks have been made: the totals reconcile to the QBR, and each figure was re-derived from the raw files on 15 Nov 2026, and again on 24 and 29 Nov. Neither checks single rows; the rows behind the headline numbers have not been hand-checked one by one.
- The scheme figure is an association. The rate stays 9 to 11 within each stockist, each stockist and product, and each product and expiry date, and quarter-end buying without a scheme adds about a quarter as much; stockist stock could not be tested.
- 971 expiry claims (₹85.4 lakh credited) are on batches made before October 2023, which are missing from the batch master and cannot be checked.

## Sources

- **Data:** the seven extracts in `data-pack/data/`, to 30 Sep 2026. Row numbers are line numbers in the raw CSV, header as line 1. Every figure is printed by, or worked from, a script in `discovery/`; the method for each is in `notes/01_discovery_findings.md`. File paths are from the root of the project repository.
- **Client documents:** Trade Terms, Schemes and Returns Policy CO-POL-014 v4.2; C&F Agency Agreement SC-AGR-CF-003; QBR finance pack; stakeholder interviews; the inbox export and six voice notes.
- **Drugs Rules 1945, Rule 65(17):** consolidated text on the [CDSCO website](https://cdsco.gov.in/opencms/resources/UploadCDSCOWeb/2022/drug_rules/Drugs%20Rules,%201945.pdf), read 15 Nov 2026.
- **CBIC Circular No. 72/46/2018-GST of 26 Oct 2018**, on the return of time-expired medicines: [GST Council copy](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-no-72_new.pdf), read 15 Nov 2026; para 3 re-read 26 Nov 2026.

## Terms

- **PTS:** price to stockist, the price the company invoices a stockist. Rupee values of stock, sales and claims are packs multiplied by PTS; amounts paid on claims are the register's credited values.
- **C&F:** carrying and forwarding agent, the contracted regional warehouse (CFA in the client's documents) that holds the company's stock, dispatches it to stockists on the company's invoice and receives their claims. There are six.
- **Stockist:** the distributor that buys from the company through a C&F and sells on to retailers and sub-stockists.
- **Primary sales:** company to stockist. Secondary sales, stockist to retailer, are not in the data.
- **Scheme and free goods:** a quarter-end offer of extra packs; 10+2 means two free with ten bought.
- **Expiry claim:** a stockist's claim for credit on near-expiry or expired stock, allowed from 90 days before expiry to 90 days after it (policy §5.2).
- **QBR:** the quarterly business review finance pack.

Fictional teaching case by FDE Academy. Pfizer Limited is not involved; every person, figure and record is invented.
