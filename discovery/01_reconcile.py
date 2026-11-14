"""Reconcile the cleaned data to the QBR scorecard (Doc 6 §1) before trusting anything else."""
import pandas as pd
from load import sales, claims, snapshots, skus

pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
s, c, sn, sk = sales(), claims(), snapshots(), skus()
s["foc_value"] = s["free_qty"] * s["pts_inr"]
q = s.groupby("fy_q").agg(primary_cr=("net_value_inr", lambda x: x.sum() / 1e7), foc_cr=("foc_value", lambda x: x.sum() / 1e7),
                          ordered=("ordered_qty", "sum"), invoiced=("invoiced_qty", "sum"))
q["foc_pct"] = 100 * q.foc_cr / q.primary_cr
q["fill_pct"] = 100 * q.invoiced / q.ordered
exp = c[c.claim_type.isin(["Near expiry", "Expired"])]
q["exp_claims_cr"] = exp.groupby("fy_q").claim_value_inr.sum() / 1e7
q["exp_claims_cr_qtyxpts"] = (exp.merge(sk[["sku_code", "pts_inr"]]).assign(v=lambda d: d.qty_claimed * d.pts_inr).groupby("fy_q").v.sum() / 1e7)
q["claims_pct"] = 100 * q.exp_claims_cr_qtyxpts / q.primary_cr
cr = c[c.status == "Credited"].assign(tat=lambda d: (d.credit_note_date - d.claim_date).dt.days)
q["tat_days"] = cr.groupby("fy_q").tat.mean()
order = sorted(q.index, key=lambda x: (x[2:4], x[5]))
print(q.loc[order].round(2))
inv = sn.merge(sk[["sku_code", "pts_inr"]]).assign(v=lambda d: d.qty_on_hand_packs * d.pts_inr)
print("\nCFA inventory at PTS, Rs cr, by snapshot:\n", (inv.groupby("snapshot_date").v.sum() / 1e7).round(2))
# phasing FY26
f = s[s.fy_q.str.startswith("FY26")].copy()
f["m_in_q"] = (f.invoice_date.dt.month - 4) % 3 + 1
print("\nFY26 phasing by month in quarter:", (100 * f.groupby("m_in_q").net_value_inr.sum() / f.net_value_inr.sum()).round(1).to_dict())
last9 = f[(f.m_in_q == 3) & (f.invoice_date.dt.day >= 22)].net_value_inr.sum() / f.net_value_inr.sum()
print("FY26 share from the 22nd of month 3:", round(100 * last9, 1))
# split-line structure
print("\nrows with blank ordered_qty:", s.ordered_qty.isna().sum(), "| blank batch:", (s.batch_no == "").sum())
g = s.groupby(["invoice_no", "sku_code"]).size()
print("invoice+sku groups:", len(g), "with >1 row:", (g > 1).sum())
print(s[s.invoice_no.isin(g[g > 1].index.get_level_values(0)[:2])].sort_values(["invoice_no", "src_row"]).drop(columns=["fy_q", "foc_value"]).to_string())
print("\nQ1 FY27 expiry claims by TA (Rs lakh):\n", (exp[exp.fy_q == "FY27Q1"].merge(sk[["sku_code", "therapy_area"]]).groupby("therapy_area").claim_value_inr.sum() / 1e5).round(1))
