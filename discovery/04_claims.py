"""H1 claims leakage. Every policy rule in CO-POL-014 section 5 tested on every claim in the register."""
import re
import pandas as pd
from load import claims, sales, batches, skus, stockists
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 200)


def normalise_invoice(ref):
    """'INV-S01/2502/029606' -> 'INV/S01/2502/029606'. Same regex as pilot/agent/rules.normalise_invoice (D476).
    Format only: separators become '/', digits are never changed (D68)."""
    return ref.replace("-", "/") if re.fullmatch(r"INV[-/][A-Z]\d{2}[-/]\d{4}[-/]\d+", ref) else ref


c, s, b, sk, stk = claims(), sales(), batches(), skus(), stockists()
raw_ref = c.original_invoice_ref
c["original_invoice_ref"] = raw_ref.map(normalise_invoice)
c["ref_rewritten"] = c.original_invoice_ref != raw_ref        # kept so 05 can show what the fix added
print("invoice refs rewritten dash -> slash:", int(c.ref_rewritten.sum()), "(217 in the raw file; 1 sits on an exact duplicate row load.py drops)")
c = c.merge(sk[["sku_code", "pts_inr"]], how="left")
c["value"] = c.qty_claimed * c.pts_inr                      # claim value at master PTS (overview 5.1)
c["paid"] = c.credit_value_inr.where(c.status == "Credited", 0).fillna(0)
c = c.merge(b[["batch_no", "sku_code", "mfg_date", "expiry_date"]].rename(columns={"sku_code": "bm_sku", "expiry_date": "bm_expiry"}), on="batch_no", how="left")
c["in_master"] = c.bm_sku.notna()
c = c.merge(stk[["stockist_code", "cnf_code"]].rename(columns={"cnf_code": "stk_cnf"}), on="stockist_code", how="left")
exp = c.claim_type.isin(["Near expiry", "Expired"])
print("claims:", len(c), "| value Rs cr:", round(c.value.sum() / 1e7, 2), "| credited Rs cr:", round(c.paid.sum() / 1e7, 2), "| date range", c.claim_date.min().date(), c.claim_date.max().date())
print("by type (n, value cr, paid cr):\n", c.groupby("claim_type").agg(n=("claim_no", "size"), value=("value", lambda x: x.sum() / 1e7), paid=("paid", lambda x: x.sum() / 1e7)).round(2))

# --- sales per stockist x batch
sb = s[s.batch_no != ""].groupby(["stockist_code", "batch_no"]).agg(sold=("invoiced_qty", "sum"), free=("free_qty", "sum"), first_inv=("invoice_date", "min"), last_inv=("invoice_date", "max")).reset_index()
sb["supplied"] = sb.sold + sb.free
c = c.merge(sb, on=["stockist_code", "batch_no"], how="left")
batch_first_sale = s[s.batch_no != ""].groupby("batch_no").invoice_date.min()
c["batch_sold_in_data"] = c.batch_no.isin(batch_first_sale.index)

F = {}
# R1 wrong SKU for batch
F["R1 batch belongs to a different SKU (batch master)"] = c.in_master & (c.bm_sku != c.sku_code)
# R2 claimed expiry differs from master
F["R2 expiry as claimed != batch master expiry"] = c.in_master & (c.bm_sku == c.sku_code) & (c.expiry_date_as_claimed != c.bm_expiry)
# R3 window, on the best available expiry
true_exp = c.bm_expiry.where(c.in_master & (c.bm_sku == c.sku_code), c.expiry_date_as_claimed)
d = (c.claim_date - true_exp).dt.days
F["R3a expiry claim > 90 days after expiry (5.2)"] = exp & (d > 90)
F["R3b expiry claim > 90 days before expiry (5.2)"] = exp & (d < -90)
c["true_exp"], c["days_from_exp"] = true_exp, d
# R4 never supplied to this stockist (only testable where the batch appears in the sales extract)
F["R4 batch never invoiced to this stockist (batch is in sales extract)"] = exp & c.batch_sold_in_data & c.supplied.isna()
# R5 quantity limit, cumulative over all credited/pending expiry claims per stockist-batch
ce = c[exp & (c.status != "Rejected")].sort_values(["claim_date", "src_row"])
cum = ce.groupby(["stockist_code", "batch_no"]).qty_claimed.cumsum()
c.loc[ce.index, "cum_qty"] = cum
F["R5 cumulative qty claimed > packs supplied incl. free (5.5)"] = exp & c.supplied.notna() & (c.cum_qty > c.supplied)
c["excess_qty"] = (c.cum_qty - c.supplied).clip(lower=0).clip(upper=c.qty_claimed)
# R6 repeat claim on same stockist + batch (5.6)
c.loc[ce.index, "nth"] = ce.groupby(["stockist_code", "batch_no"]).cumcount() + 1
F["R6 repeat expiry claim, same stockist and batch (5.6)"] = exp & (c.nth > 1)
# R7 invoice reference
has_ref = c.original_invoice_ref != ""
F["R7a no invoice ref, claim before 01-04-2025 (5.4 not yet in force)"] = exp & ~has_ref & (c.claim_date < "2025-04-01")
F["R7b no invoice ref, on/after 01-04-2025 (5.4: ledger + AM approval)"] = exp & ~has_ref & (c.claim_date >= "2025-04-01")
inv = s[s.batch_no != ""].groupby(["invoice_no", "stockist_code", "batch_no"]).size().reset_index()[["invoice_no", "stockist_code", "batch_no"]]
inv_any = set(s.invoice_no)
key = set(map(tuple, inv.values))
ref_exists = c.original_invoice_ref.isin(inv_any)
ref_match = pd.Series([(r, k, bn) in key for r, k, bn in zip(c.original_invoice_ref, c.stockist_code, c.batch_no)], index=c.index)
inv_date = s.groupby("invoice_no").invoice_date.first()
c["ref_date"] = c.original_invoice_ref.map(inv_date)
F["R7c invoice ref not found in sales extract (invoice dated in extract period)"] = has_ref & ~ref_exists & (c.original_invoice_ref.str.split("/").str[2] >= "2404")
F["R7d invoice ref exists but not for this stockist+batch"] = has_ref & ref_exists & ~ref_match
# R8 wrong CFA
F["R8 claim logged at a CFA other than the stockist's CFA (5.1)"] = c.cnf_code != c.stk_cnf
# R9 breakage / short supply > 7 days after invoice
F["R9 breakage/short-supply claim > 7 days after invoice (5.2)"] = ~exp & c.ref_date.notna() & ((c.claim_date - c.ref_date).dt.days > 7)
F["R9b breakage/short-supply with no invoice ref"] = ~exp & ~has_ref
# R10 credit value != claim value
F["R10 credit value != qty x PTS (credited)"] = (c.status == "Credited") & ((c.credit_value_inr - c.value).abs() > 1)

out = []
for name, m in F.items():
    c[name.split()[0]] = m
    out.append((name, int(m.sum()), round(c.value[m].sum() / 1e5, 1), int((m & (c.status == "Credited")).sum()), round(c.paid[m].sum() / 1e5, 1), str(sorted(c.src_row[m])[:5])))
print("\n", pd.DataFrame(out, columns=["rule", "claims", "value_lakh", "credited", "paid_lakh", "example src rows"]).to_string(index=False))
c.to_pickle("discovery/out/claims_checked.pkl")
print("\nin_master by type:", c.groupby("in_master").agg(n=("claim_no", "size"), val_lakh=("value", lambda x: x.sum() / 1e5)).round(1).to_dict("index"))
print("credit - claim value where R10: sum Rs lakh", round((c.credit_value_inr - c.value)[c.R10].sum() / 1e5, 2), "| over-credited n:", int(((c.credit_value_inr - c.value)[c.R10] > 0).sum()), "under:", int(((c.credit_value_inr - c.value)[c.R10] < 0).sum()))
print(c[c.R10][["src_row", "claim_no", "qty_claimed", "pts_inr", "value", "claim_value_inr", "credit_value_inr"]].head(6).to_string())
print("\nstatus:", c.status.value_counts().to_dict(), "| rejected remarks:", c[c.status == "Rejected"].remarks.value_counts().to_dict())
