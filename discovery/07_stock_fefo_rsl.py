"""H3 sizing (lost orders outside scheme windows), H4 (stranded batches / FEFO at CFAs), H5 (short-RSL dispatch)."""
import pandas as pd
from load import sales, snapshots, batches, skus
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 200)
s, sn, b, sk = sales(), snapshots(), batches(), skus()
ol = pd.read_pickle("discovery/out/order_lines.pkl")
ol["window"] = ol.date.dt.day.ge(22) & ol.date.dt.month.isin([3, 6, 9, 12]); l = ol[ol.date >= "2025-10-01"]
print("H3. Unsupplied value last 12m (Rs cr) by CFA, outside vs inside scheme window:\n", (l.pivot_table(index="cnf", columns="window", values="short_val", aggfunc="sum", margins=True) / 1e7).round(2))
new = ["STK015%d" % i for i in range(1, 7)]
n = ol[ol.stk.isin(new)]
print("six new UP stockists: ordered Rs cr", round((n.ordered * n.pts).sum() / 1e7, 2), "unsupplied Rs cr", round(n.short_val.sum() / 1e7, 2), "fill %", round(100 * (1 - n.short.sum() / n.ordered.sum()), 1))
n02 = ol[(ol.cnf == "CF-N02")]; n02m = n02.groupby(n02.date.dt.to_period("Q")).agg(ordered_cr=("ordered", lambda x: (x * n02.loc[x.index, "pts"]).sum() / 1e7), stockists=("stk", "nunique"))
print("CF-N02 ordered value by calendar quarter:\n", n02m.round(2).T)
shr = s.assign(q=s.invoice_date.dt.to_period("Q")).pivot_table(index="q", columns="cnf_code", values="net_value_inr", aggfunc="sum")
print("\nShare of national primary by CFA, %:\n", (100 * shr.div(shr.sum(axis=1), axis=0)).round(1))
st = pd.read_pickle("discovery/out/stock.pkl")
v = st.pivot_table(index="snapshot_date", columns="cnf_code", values="val", aggfunc="sum")
print("\nShare of national CFA stock value by CFA, %:\n", (100 * v.div(v.sum(axis=1), axis=0)).round(1).iloc[[3, 5, 7, 10, 13]])

# ---- H4 batch-level stock
x = sn[sn.batch_no != ""].merge(sk[["sku_code", "pts_inr", "therapy_area", "shelf_life_months"]])
x["days_to_exp"] = (x.expiry_date - x.snapshot_date).dt.days; x["val"] = x.qty_on_hand_packs * x.pts_inr
blk = x[x.days_to_exp < 60].pivot_table(index="snapshot_date", columns="cnf_code", values="val", aggfunc="sum").fillna(0) / 1e5
print("\nH4. Stock already inside the 60-day block (cannot be dispatched; write-off), Rs lakh:\n", blk.round(1))
print("batches held per CFA per snapshot:\n", x.groupby(["snapshot_date", "cnf_code"]).batch_no.nunique().unstack().iloc[-8:])
# FEFO test from invoices: on each invoice line, was an OLDER batch of the same SKU on hand at that CFA at the previous month-end and still on hand at the next?
sb = s[s.batch_no != ""].merge(b[["batch_no", "expiry_date"]])
prev = x[["snapshot_date", "cnf_code", "sku_code", "batch_no", "expiry_date", "qty_on_hand_packs"]]
dates = sorted(prev.snapshot_date.unique())
res = []
for i in range(7, len(dates) - 1):           # monthly snapshots from Mar 2026
    d0, d1 = dates[i], dates[i + 1]
    inv = sb[(sb.invoice_date > d0) & (sb.invoice_date <= d1)]
    a, z = prev[prev.snapshot_date == d0], prev[prev.snapshot_date == d1]
    both = a.merge(z, on=["cnf_code", "sku_code", "batch_no", "expiry_date"], suffixes=("_0", "_1"))
    old = both[both.qty_on_hand_packs_1 >= both.qty_on_hand_packs_0]          # did not move at all in the month
    old = old[(old.expiry_date - d1).dt.days >= 60]                            # and was not blocked
    j = inv.merge(old, on=["cnf_code", "sku_code"], suffixes=("", "_old"))
    j = j[j.expiry_date > j.expiry_date_old]                                   # shipped a later-expiry batch while the older one sat
    g = j.drop_duplicates(["invoice_no", "sku_code", "batch_no"]).groupby("cnf_code").agg(lines=("invoice_no", "size"))
    tot = inv.groupby("cnf_code").size()
    res.append(pd.DataFrame({"month_to": d1.date(), "non_fefo_lines": g.lines, "all_lines": tot}).fillna(0))
r = pd.concat(res).reset_index(); r["pct"] = (100 * r.non_fefo_lines / r.all_lines).round(1)
print("\nInvoice lines shipping a later-expiry batch while an older, unblocked batch of the same SKU did not move all month (%):\n", r.pivot(index="month_to", columns="cnf_code", values="pct"))
# stranded batches at latest snapshot: not moved since 31-03-2026
a, z = prev[prev.snapshot_date == "2026-03-31"], prev[prev.snapshot_date == "2026-09-30"]
both = a.merge(z, on=["cnf_code", "sku_code", "batch_no", "expiry_date"], suffixes=("_mar", "_sep")).merge(sk[["sku_code", "pts_inr", "therapy_area"]])
stuck = both[both.qty_on_hand_packs_sep >= 0.95 * both.qty_on_hand_packs_mar].copy(); stuck["val"] = stuck.qty_on_hand_packs_sep * stuck.pts_inr
print("\nBatches on hand at 31-03-2026 and still >=95% of that quantity at 30-09-2026:\n", stuck.groupby("cnf_code").agg(batches=("batch_no", "nunique"), val_lakh=("val", lambda v: v.sum() / 1e5)).round(1))
print("Kolkata stranded by therapy area (lakh):", (stuck[stuck.cnf_code == "CF-E01"].groupby("therapy_area").val.sum() / 1e5).round(1).to_dict())
ks = stuck[stuck.cnf_code == "CF-E01"].assign(block_date=lambda d: d.expiry_date - pd.Timedelta(days=60)).sort_values("block_date")
print("Kolkata stranded: value hitting the 60-day block by quarter (lakh):", (ks.groupby(ks.block_date.dt.to_period("Q")).val.sum() / 1e5).round(1).to_dict())
print(ks[["sku_code", "batch_no", "expiry_date", "block_date", "qty_on_hand_packs_mar", "qty_on_hand_packs_sep", "val"]].head(8).to_string())
ks.to_pickle("discovery/out/kolkata_stranded.pkl")
# projected write-off at 30-09-2026 under perfect FEFO from now: stock that cannot leave before expiry-60d at current outward
lat = x[x.snapshot_date == "2026-09-30"].sort_values(["cnf_code", "sku_code", "expiry_date"]).copy()
out = []
for (cnf, sku), g in lat.groupby(["cnf_code", "sku_code"]):
    rate = g.avg_monthly_outward_packs.max() / 30.4; used = 0.0
    for r_ in g.itertuples():
        sellable_days = max(r_.days_to_exp - 60, 0)
        can = max(rate * sellable_days - used, 0); sold = min(can, r_.qty_on_hand_packs); used += sold
        out.append((cnf, sku, r_.batch_no, r_.expiry_date, r_.qty_on_hand_packs - sold, (r_.qty_on_hand_packs - sold) * r_.pts_inr))
pr = pd.DataFrame(out, columns=["cnf", "sku", "batch", "expiry", "unsold_qty", "val"])
print("\nProjected unsaleable stock at the CFA even with perfect FEFO from 30-09-2026 (Rs lakh):", (pr.groupby("cnf").val.sum() / 1e5).round(1).to_dict(), "total", round(pr.val.sum() / 1e5, 1))
pr.to_pickle("discovery/out/projected_writeoff.pkl")

# ---- H5 RSL at dispatch
d = sb.merge(sk[["sku_code", "shelf_life_months"]]); d["days_left"] = (d.expiry_date - d.invoice_date).dt.days
d["rsl_pct"] = d.days_left / (d.shelf_life_months * 30.4375); d["val"] = (d.invoiced_qty + d.free_qty) * d.pts_inr
print("\nH5. Dispatch lines with RSL < 60% (7.1):", int((d.rsl_pct < .6).sum()), "of", len(d), "| value Rs cr", round(d.val[d.rsl_pct < .6].sum() / 1e7, 2), "| lines with < 60 days to expiry:", int((d.days_left < 60).sum()))
t = d.assign(q=d.invoice_date.dt.to_period("Q"), low=d.rsl_pct < .6).groupby(["q", "cnf_code"]).apply(lambda g: 100 * g.val[g.low].sum() / g.val.sum(), include_groups=False).unstack()
print("% of dispatched value below 60% RSL:\n", t.round(1))
print("Annapurna case (Doc 5):\n", d[d.invoice_no == "INV/E01/2606/076199"][["src_row", "invoice_no", "invoice_date", "stockist_code", "sku_code", "batch_no", "expiry_date", "invoiced_qty", "days_left", "rsl_pct"]].to_string())
d[["src_row", "stockist_code", "batch_no", "rsl_pct", "val", "invoice_date", "cnf_code"]].to_pickle("discovery/out/dispatch_rsl.pkl")
