# 13 — FAQ and how to talk to pharma stakeholders

Labels and source keys: see [README](README.md).

---

## Part A — FAQ

**Q: Why doesn't the company just refuse expired returns?**
A: The trade expects take-back; the company's policy accepts near-expiry and expired returns within windows
[D2 §5.1–5.2], and AIOCD members' claims are settled the same way [D2 §5.1]. The history of the norm is BACKGROUND.
The practical lever is to sell less stock the trade cannot use (S1), not to stop take-back.

**Q: If the stockist owns the stock after buying it, why is expiry the company's cost?**
A: Because the company refunds it with a credit note at PTS [D2 §5.7]. So over-selling today becomes a refund
tomorrow. Finance has to provide for it in advance (Ind AS 115) [D6 §2].

**Q: Why can't the company see what stockists sell?**
A: Stockists are independent businesses; they don't send secondary sales statements, and the 2023 DMS pilot failed
because they didn't upload [D1 §3; D4 §3].

**Q: What exactly is "fill rate" here?**
A: Quantity delivered ÷ quantity ordered on stockist orders. In the extract, ordered quantity on scheme lines includes
the free packs, so unsupplied = ordered − invoiced − free; only this matches the QBR [decision D15; F01 §1].

**Q: Isn't 10+2 just a discount?**
A: Economically, roughly (2 free on 12 ≈ 16.7% off), but the policy forbids value discounts and net-rate deals
[D2 §2.4, §4.1]; schemes must be quantity-linked free goods. The free packs are billed at zero and accrued as trade
spend [D2 §4.6].

**Q: Why are 18-month products the worst for expiry?**
A: Shorter life means less time to sell before the claim window opens. All five 18-month SKUs are Tier A scheme
products [D2 Ann. B; `sku_master.csv`]; they return 8.6% when bought on scheme [F01 Problem 1].

**Q: Why not move stock from Kolkata to Lucknow directly?**
A: The contract forbids C&F-to-C&F transfers; it must go back to the CDC with Head SC approval, 10–14 days
[D3 §6.4, Sch 2 §2.5].

**Q: What's the difference between FEFO and FIFO?**
A: FIFO = first in, first out (by arrival). FEFO = first expiry, first out (by expiry date). The contract requires
FEFO [D3 §6.3]. They usually match but not always (a later delivery can carry an earlier-expiring batch).

**Q: What happens to stock that hits the 60-day block at a C&F?**
A: It is blocked, destroyed monthly by an SPCB-authorised incinerator, and written off against the inventory provision
[D2 §7.2; D3 Sch 2 §2.7]. That loss is not in the CFO's "claims % of sales" KPI (INTERP).

**Q: Why is a wrong credit note such a big deal?**
A: It moves money that may not come back, and it is a GST tax document reported to the invoice registration portal (IRP) [D1 §5], so an
invented invoice or batch makes it "wrong on paper" [PB p.3; D1 §5].

**Q: Why won't the NSM get his overstocked-stockists list?**
A: Without secondary data, stockist stock can only be estimated from purchases; our back-test of 1,736 scheme purchases
showed that estimate does not predict returns (12–17% flat) [F01 §6; decision D38]. A list that looks precise but
predicts nothing would mislead the RSMs.

**Q: Is the CFO wrong?**
A: His observation is right (short and long at once; returns rising) [D6 §1; F01 Problem 2]. His diagnosis
(forecast) is not supported [VN5; F01 §3]. Say "the forecast hasn't changed; where the stock goes and how it's sold
has" — not "you're wrong".

**Q: Is the Kolkata C&F at fault?**
A: The evidence says its WMS stopped picking FEFO [VN6; F01 Problem 4], which breaches the contract [D3 §6.3]. Whether
the company's own change-control step was done is unknown (OPEN Q4), so blame is not yet settled.

**Q: Are duplicate claims fraud?**
A: Not necessarily. Most repeat claims are legitimate (different quantities within supply) [F01 Problem 5]; resubmissions
are often caused by late credit notes and even advised by a C&F [VN4]. The tool sends same-quantity repeats to a person
rather than rejecting [decision D65].

**Q: Why does the tool say "needs a person" so often?**
A: Because the brief counts a guess as a failure even when right [PB p.6]. Missing invoice, unknown batch, outer units,
unverifiable sender: the honest answer is a person.

**Q: What does the model actually do in the pilot?**
A: Two jobs: read an email into a form, and write the closing explanation. Every fact, rule and recommendation is code
[decisions D43, D44].

---

## Part B — Phrasebook: saying it the way the client says it

| Instead of… | Say… | Why |
|---|---|---|
| "distributor" | "stockist" | Client's word [D1 §3] |
| "warehouse partner" | "C&F" or "CFA" (e.g. "Hooghly C&F", "CF-E01") | Client's word [D1 §3.2] |
| "sales" (unqualified) | "primary" (to stockists) or "secondary" (to chemists) | Different things [RG p.2] |
| "refund" | "credit note" / "CN" | Client's word [D2 §5.6] |
| "returns" | "NE / expiry claims" (or "BED", "short supply" for those types) | Client's categories [D2 §5.2] |
| "discount promotion" | "quarter-end scheme", "QS", "10 + 2", "free goods / FOC" | [D2 §4] |
| "price" | "PTS" for company–stockist value; "MRP" for the pack price | [D2 §2] |
| "inventory" | "stock", "cover" ("months of cover") | [D3 Sch 2 §2.2 speaks of "two months of its allocated volume"; F01 Problem 2 uses "months of stock cover"] |
| "lot" (fine) / "item" | "batch" for production runs, "SKU" for products | [D1 §5] |
| "out of stock" | "short supply", "zero stock at the C&F", "line cancelled" | [D3 Sch 2 §2.4] |
| "stock moved between warehouses" | "return to CDC" (never "IDT" — not allowed) | [D3 Sch 2 §2.5] |
| "the forecast" | "the national forecast" and "the allocation split" — keep them separate | [D3 Sch 2 §2.2] |
| brand names (Monte-LC, Amox-Clav) | generic description + SKU code (PFL1301, PFL1002) in writing | [D1 §2.1; decision D8] |
| "₹52,000,000" | "₹5.2 crore"; "₹800,000" = "₹8 lakh" | Indian convention |
| "Q3 2025" | "Q3 FY26" (Oct–Dec 2025) | Indian FY [D6] |

### Talking to each panel member

| Person | Open with | Avoid | Have ready |
|---|---|---|---|
| **CFO Rohan** | His KPI (claims % of primary) and rupees; "your QBR reconciles to the extract" | A long root-cause story; dismissing the vendor without evidence | VN5 (MAPE flat); F01 §3; scheme outlook for December; ₹9.8 cr extrapolation and its caveat (was ₹8.5 cr; D487) |
| **Head SC Kavita** | "You asked where stock will expire before it does — here it is" | Blaming her for allocation without acknowledging the Cipla load | Kolkata frozen lots and dates; contract clauses §4.3, §6.3, §7.2; Lucknow vs Kolkata shares |
| **NSM Arjun** | Lucknow's supply problem is real and visible | "Channel stuffing", naming reps from VN3 | Return rates by scheme/no scheme; D6 §2 Finance quote; why no stockist list (back-test) |

### Words to use carefully

- **"Fraud"** — never. Say "credited against policy" or "possible duplicate".
- **"Wrong"** about a person — say "the data shows…" and cite the row.
- **"Forecast"** — say which: national forecast, allocation, or scheme overlay.
- **"Lost sales"** — say "unsupplied at PTS; some re-ordered later" (decision D27).
- **"Will come back"** — say "at historical return rates, about…" (it is an extrapolation, decision D25).
