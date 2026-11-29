"""H1 sizing: de-overlap the rule failures, look inside repeats, annualise."""
import pandas as pd
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 200)
c = pd.read_pickle("discovery/out/claims_checked.pkl")
exp = c.claim_type.isin(["Near expiry", "Expired"])
print("expiry claims with supplied qty known:", int((exp & c.supplied.notna()).sum()), "of", int(exp.sum()), "| batch not in sales extract:", int((exp & ~c.batch_sold_in_data).sum()))
# verify the documented duplicate (Doc 5, 11 Aug 2026)
print(c[(c.stockist_code == "STK0025") & (c.batch_no == "F2440122")][["src_row", "claim_no", "claim_date", "qty_claimed", "status", "credit_note_no", "paid", "supplied", "remarks", "original_invoice_ref"]].to_string())
# repeats: exact same qty as an earlier claim on same stockist+batch?
e = c[exp & (c.status != "Rejected")].sort_values(["stockist_code", "batch_no", "claim_date", "src_row"])
first_qty = e.groupby(["stockist_code", "batch_no"]).qty_claimed.transform("first")
prev_date = e.groupby(["stockist_code", "batch_no"]).claim_date.shift()
c.loc[e.index, "same_qty_as_first"] = e.qty_claimed == first_qty
c.loc[e.index, "gap_days"] = (e.claim_date - prev_date).dt.days
rep = c[c.R6]
print("\nrepeats:", len(rep), "| same qty as first claim:", int(rep.same_qty_as_first.sum()), "| gap days quartiles:", rep.gap_days.quantile([.1, .5, .9]).tolist())
print("repeat x over-qty:\n", pd.crosstab(rep.same_qty_as_first, rep.R5, margins=True))
print("repeats where supplied unknown:", int(rep.supplied.isna().sum()))
print("repeat credited paid lakh: same qty", round(rep[rep.same_qty_as_first].paid.sum() / 1e5, 1), "| different qty", round(rep[~rep.same_qty_as_first.astype(bool)].paid.sum() / 1e5, 1))
print(rep[["src_row", "claim_no", "claim_date", "stockist_code", "batch_no", "qty_claimed", "supplied", "cum_qty", "status", "same_qty_as_first", "gap_days", "remarks", "original_invoice_ref"]].head(8).to_string())
print("repeats by cnf:", rep.groupby("cnf_code").paid.sum().div(1e5).round(1).to_dict())
print("repeats by fy_q (n):", rep.groupby("fy_q").size().to_dict())
# hard-fail categories, de-overlapped in priority order, paid value
c["excess_val"] = c.excess_qty.fillna(0) * c.pts_inr
cats = [("A duplicate: repeat claim, same stockist+batch+qty", c.R6 & c.same_qty_as_first.fillna(False).astype(bool)),
        ("B over-quantity: claimed more than supplied (other)", c.R5),
        ("C outside window: >90 days after expiry", c.R3a),
        ("D outside window: >90 days before expiry", c.R3b),
        ("E no invoice ref before 5.4 existed", c.R7a),
        ("F breakage/short supply >7 days after invoice", c.R9)]
taken = pd.Series(False, index=c.index); rows = []; first = {}
last12 = c.claim_date >= "2025-10-01"
for name, m in cats:
    m = m & ~taken; taken |= m; first[name[0]] = m          # first[letter] = claims this category won
    cr = m & (c.status == "Credited"); pe = m & (c.status == "Pending")
    rows.append((name, int(m.sum()), round(c.paid[cr].sum() / 1e5, 1), round(c.paid[cr & last12].sum() / 1e5, 1), int(pe.sum()), round(c.value[pe].sum() / 1e5, 1)))
t = pd.DataFrame(rows, columns=["category (first match wins)", "claims", "credited_lakh_30m", "credited_lakh_last12m", "pending_n", "pending_lakh"])
print("\n", t.to_string(index=False)); print("TOTAL credited 30m lakh:", t.credited_lakh_30m.sum().round(1), "| last 12m:", t.credited_lakh_last12m.sum().round(1), "| pending lakh:", t.pending_lakh.sum().round(1))
c["hard_fail"] = taken
# Clear-cut leakage: A, B, C, F only, as in the notes' clear-cut figure (D and E stay in the hard-fail table above).
# B counts only the EXCESS part (excess_qty x PTS: packs claimed beyond packs supplied), not the whole claim.
# 12 months = claims dated 1 Oct 2025 - 30 Sep 2026 (the register ends 30 Sep 2026).
print("\nClear-cut leakage, first match wins (A repeat same qty, B over-quantity excess part only, C >90 days after expiry, F late transit):")
cr_all = c.status == "Credited"
cc = []
for k in "ABCF":
    m = first[k]; cr = m & cr_all
    val = c.excess_val if k == "B" else c.paid          # B: excess packs x PTS; others: credit actually paid
    cc.append((k, int(m.sum()), val[cr].sum() / 1e5, val[cr & last12].sum() / 1e5, int((m & (c.status == "Pending")).sum())))
    if k == "B":
        print("  B whole-claim credited value (for reference, NOT in the total): 30m Rs lakh %.2f | 12m %.2f" % (c.paid[cr].sum() / 1e5, c.paid[cr & last12].sum() / 1e5))
cc = pd.DataFrame(cc, columns=["category", "claims", "credited_lakh_30m", "credited_lakh_12m_to_30sep26", "pending_n"])
print(cc.round(2).to_string(index=False))          # totals below are summed before rounding
print("Clear-cut total (A + B excess + C + F): %d claims, Rs %.2f lakh credited over 30 months, Rs %.2f lakh in the 12 months to 30 Sep 2026, %d pending"
      % (cc.claims.sum(), cc.credited_lakh_30m.sum(), cc.credited_lakh_12m_to_30sep26.sum(), cc.pending_n.sum()))
new_f = first["F"] & c.ref_rewritten & last12          # late-transit claims found only because the dash ref now matches sales
print("Late-transit claims dated 1 Oct 2025 - 30 Sep 2026 added by the invoice-ref fix:", int(new_f.sum()), "| credited Rs lakh %.2f" % (c.paid[new_f].sum() / 1e5))
print(c[new_f][["src_row", "claim_no", "claim_date", "original_invoice_ref", "ref_date", "status", "paid"]].to_string())
print("share of credited value failing a hard rule: %.1f%%" % (100 * c.paid[taken].sum() / c.paid.sum()), "| last 12m credited total lakh:", round(c.paid[last12].sum() / 1e5, 1))
# soft: 5.4 route
soft = c.R7b & ~taken
print("\nSoft (needs a person): no-invoice claims since 01-04-2025, not otherwise failing:", int(soft.sum()), "| credited lakh:", round(c.paid[soft].sum() / 1e5, 1), "| last 12m:", round(c.paid[soft & last12].sum() / 1e5, 1), "| share of expiry claims FY27 H1 without ref: %.1f%%" % (100 * (exp & (c.original_invoice_ref == "") & (c.claim_date >= "2026-04-01")).sum() / (exp & (c.claim_date >= "2026-04-01")).sum()))
print("no-ref by cnf (n):", c[exp & (c.original_invoice_ref == "")].groupby("cnf_code").size().to_dict(), "| remarks:", c[exp & (c.original_invoice_ref == "")].remarks.value_counts().to_dict())
print("unverifiable (batch not in master) expiry claims:", int((exp & ~c.in_master).sum()), "paid lakh:", round(c.paid[exp & ~c.in_master].sum() / 1e5, 1))
print("hard fails by verifier:\n", c[taken].groupby("verified_by").agg(n=("claim_no", "size"), paid_lakh=("paid", lambda x: x.sum() / 1e5)).round(1))
top = c[taken].groupby("stockist_code").paid.sum().sort_values(ascending=False)
print("top stockists by hard-fail credited (lakh):", top.head(8).div(1e5).round(1).to_dict(), "| stockists with any:", int((top > 0).sum()))
# TAT
cr = c[c.status == "Credited"].assign(tat=lambda d: (d.credit_note_date - d.claim_date).dt.days)
print("\nTAT days: mean %.1f, median %.0f, share > 30 days %.0f%%" % (cr.tat.mean(), cr.tat.median(), 100 * (cr.tat > 30).mean()), "| pending:", int((c.status == "Pending").sum()), "oldest", c[c.status == "Pending"].claim_date.min().date(), "value lakh", round(c.value[c.status == "Pending"].sum() / 1e5, 1))
c.to_pickle("discovery/out/claims_checked.pkl")
