"""Stranded Kolkata batches (aggregated per batch), RSL vs returns, and each checkable claim from the inbox and voice notes."""
import pandas as pd
from load import sales, snapshots, batches, skus, claims
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 200)
s, sn, b, sk = sales(), snapshots(), batches(), skus()
raw = sn[sn.batch_no != ""]
dup = raw.groupby(["snapshot_date", "cnf_code", "batch_no"]).size()
print("snapshot rows sharing date+CFA+batch:", int((dup > 1).sum()), "groups; example:\n", raw[(raw.cnf_code == "CF-E01") & (raw.batch_no == "F2520392")].sort_values("snapshot_date")[["src_row", "snapshot_date", "sku_code", "batch_no", "qty_on_hand_packs", "avg_monthly_outward_packs"]].tail(6).to_string())
x = raw.groupby(["snapshot_date", "cnf_code", "sku_code", "batch_no", "expiry_date"], as_index=False).qty_on_hand_packs.sum().merge(sk[["sku_code", "pts_inr", "therapy_area"]])
def stuck(d0, d1="2026-09-30", thr=0.95):
    a, z = x[x.snapshot_date == d0], x[x.snapshot_date == d1]
    m = a.merge(z, on=["cnf_code", "sku_code", "batch_no", "expiry_date", "pts_inr", "therapy_area"], suffixes=("_0", "_1"))
    m = m[m.qty_on_hand_packs_1 >= thr * m.qty_on_hand_packs_0].copy(); m["val"] = m.qty_on_hand_packs_1 * m.pts_inr; return m
for d0 in ("2026-03-31", "2026-06-30"):
    m = stuck(d0); print(f"\nBatches with no outward movement {d0} -> 30-09-2026:", m.groupby("cnf_code").agg(batches=("batch_no", "nunique"), val_lakh=("val", lambda v: round(v.sum() / 1e5, 1))).to_dict("index"))
m = stuck("2026-03-31"); k = m[m.cnf_code == "CF-E01"].assign(block_date=lambda d: d.expiry_date - pd.Timedelta(days=60)).sort_values("block_date")
print("Kolkata stranded since March by TA (lakh):", (k.groupby("therapy_area").val.sum() / 1e5).round(1).to_dict(), "| total", round(k.val.sum() / 1e5, 1))
print("hits 60-day block by half-year (lakh):", (k.groupby(k.block_date.dt.year.astype(str) + "H" + ((k.block_date.dt.month > 6) + 1).astype(str)).val.sum() / 1e5).round(1).to_dict())
print(k[["sku_code", "batch_no", "expiry_date", "block_date", "qty_on_hand_packs_0", "qty_on_hand_packs_1", "val"]].head(6).to_string())
k.to_csv("discovery/out/kolkata_stranded_batches.csv", index=False)
# Kolkata stock by TA over time
e = x[x.cnf_code == "CF-E01"].assign(val=lambda d: d.qty_on_hand_packs * d.pts_inr).pivot_table(index="snapshot_date", columns="therapy_area", values="val", aggfunc="sum") / 1e5
print("\nKolkata stock by TA (lakh):\n", e.round(0).iloc[[5, 6, 7, 10, 13]])

# RSL vs return rate
mature = pd.read_pickle("discovery/out/mature.pkl"); d = pd.read_pickle("discovery/out/dispatch_rsl.pkl")
low = d.groupby(["stockist_code", "batch_no"]).rsl_pct.min().rename("min_rsl").reset_index()
mm = mature.merge(low); mm["rsl_band"] = pd.cut(mm.min_rsl, [0, .6, .75, 1.01], labels=["<60%", "60-75%", ">75%"])
print("\nReturn % on matured stockist-batches by RSL at dispatch and scheme:\n", mm.groupby(["rsl_band", "bought_on_scheme"], observed=True).apply(lambda g: pd.Series({"supplied_cr": (g.supplied * g.pts_inr).sum() / 1e7, "return_pct": 100 * (g.claimed * g.pts_inr).sum() / (g.supplied * g.pts_inr).sum()}), include_groups=False).round(2))

# ---- cases
sb = s.merge(sk[["sku_code", "product_description"]])
def show(t, df, cols): print(f"\n[{t}]\n", df[cols].to_string())
c0 = ["src_row", "invoice_no", "invoice_date", "sku_code", "batch_no", "ordered_qty", "invoiced_qty", "free_qty", "net_value_inr", "scheme_code"]
g = sb[(sb.stockist_code == "STK0007") & (sb.sku_code == "PFL1301") & (sb.invoice_date >= "2026-06-01")]
show("Gurpreet STK0007 Monte-LC since Jun 2026", g, c0)
g2 = sb[(sb.stockist_code == "STK0007") & (sb.sku_code == "PFL1301") & (sb.invoice_date >= "2025-10-01")]
print("STK0007 PFL1301 packs supplied per month (last 12m):", g2.groupby(g2.invoice_date.dt.to_period("M")).apply(lambda q: int(q.invoiced_qty.sum() + q.free_qty.sum()), include_groups=False).to_dict())
show("Gurpreet STK0007 Amox-Clav Jul-Sep 2026", sb[(sb.stockist_code == "STK0007") & (sb.sku_code == "PFL1002") & (sb.invoice_date >= "2026-07-01")], c0)
k8 = sb[(sb.stockist_code == "STK0140") & (sb.invoice_date >= "2026-09-22")]
print("\n[Kiran: STK0140 New Enterprises, 22-30 Sep 2026] net value Rs lakh:", round(k8.net_value_inr.sum() / 1e5, 2), "| free packs value lakh:", round((k8.free_qty * k8.pts_inr).sum() / 1e5, 2), "| lines:", len(k8), "| rows", k8.src_row.min(), "-", k8.src_row.max(), "| its average month Apr-Aug 2026 lakh:", round(sb[(sb.stockist_code == "STK0140") & (sb.invoice_date >= "2026-04-01") & (sb.invoice_date < "2026-09-01")].net_value_inr.sum() / 5e5, 2))
for stk, lab in (("STK0151", "Om Pharma Varanasi Jul 2026"), ("STK0152", "Royal Pharma Gorakhpur Sep 2026")):
    q = sb[(sb.stockist_code == stk) & sb.sku_code.isin(["PFL1001", "PFL1002", "PFL1101"]) & (sb.invoice_date >= ("2026-07-10" if stk == "STK0151" else "2026-09-01")) & (sb.invoice_date <= ("2026-07-31" if stk == "STK0151" else "2026-09-30"))]
    show(lab, q, c0)
n2 = x[(x.cnf_code == "CF-N02") & x.sku_code.isin(["PFL1001", "PFL1002", "PFL1101"])].groupby(["snapshot_date", "sku_code"]).qty_on_hand_packs.sum().unstack().iloc[-4:]
print("\n[Vaishali 2,000-pack top-up] CF-N02 month-end stock:\n", n2, "\nCF-N02 Sept 2026 packs invoiced:", sb[(sb.cnf_code == "CF-N02") & sb.sku_code.isin(["PFL1001", "PFL1002", "PFL1101"]) & (sb.invoice_date >= "2026-09-01")].groupby("sku_code").invoiced_qty.sum().to_dict())
show("Om Distributors STK0063 invoice INV/E01/2512/057739", sb[sb.invoice_no == "INV/E01/2512/057739"], c0)
o = sb[(sb.stockist_code == "STK0063") & (sb.sku_code == "PFL1101")]
print("STK0063 B-complex packs per quarter:", o.groupby("fy_q").apply(lambda q: int(q.invoiced_qty.sum() + q.free_qty.sum()), include_groups=False).to_dict())
c = claims()
show("Matrix Medicos CLM-2607-02627", c[c.claim_no == "CLM-2607-02627"], ["src_row", "claim_no", "claim_date", "stockist_code", "sku_code", "batch_no", "qty_claimed", "claim_value_inr", "status", "original_invoice_ref"])
show("Ganesh STK0007 batch B2430142 claims", c[(c.stockist_code == "STK0007") & (c.batch_no == "B2430142")], ["src_row", "claim_no", "claim_date", "qty_claimed", "status", "credit_note_date", "credit_value_inr", "remarks"])
