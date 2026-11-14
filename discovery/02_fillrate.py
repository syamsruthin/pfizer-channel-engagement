"""Fill rate per ORDER LINE (invoice + SKU): ordered = the line's ordered_qty (repeats or is blank on split rows),
invoiced = sum over the batch rows. Reconcile to QBR, then cut by CFA, SKU tier, week of quarter."""
import pandas as pd
from load import sales, skus
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30); pd.set_option("display.max_rows", 200)
s, sk = sales(), skus()
g = s.groupby(["invoice_no", "sku_code"])
print("order lines whose non-null ordered_qty values disagree:", int((g.ordered_qty.nunique() > 1).sum()))
ol = g.agg(ordered=("ordered_qty", "max"), invoiced=("invoiced_qty", "sum"), free=("free_qty", "sum"), date=("invoice_date", "first"),
           cnf=("cnf_code", "first"), stk=("stockist_code", "first"), pts=("pts_inr", "first"), fy_q=("fy_q", "first"),
           scheme=("scheme_code", "first"), nrows=("src_row", "size")).reset_index()
print("lines with no ordered qty at all:", int(ol.ordered.isna().sum()), "| invoiced > ordered:", int((ol.invoiced > ol.ordered).sum()))
ol["short"] = (ol.ordered - ol.invoiced - ol.free).clip(lower=0)  # ordered_qty includes the free packs on scheme lines
ol["short_val"] = ol.short * ol.pts
order = lambda idx: sorted(idx, key=lambda x: (x[2:4], x[5]))
q = ol.groupby("fy_q").agg(ordered=("ordered", "sum"), invoiced=("invoiced", "sum"), short_val_cr=("short_val", lambda x: x.sum() / 1e7))
q["fill_pct"] = 100 * (1 - ol.groupby("fy_q").short.sum() / q.ordered)
print(q.loc[order(q.index)].round(2))
p = ol.pivot_table(index="fy_q", columns="cnf", values=["ordered", "invoiced"], aggfunc="sum")
print("\nFill % by CFA:\n", (100 * p["invoiced"] / p["ordered"]).loc[order(p.index.unique())].round(1))
pv = ol.pivot_table(index="fy_q", columns="cnf", values="short_val", aggfunc="sum") / 1e5
print("\nUnsupplied value Rs lakh by CFA:\n", pv.loc[order(pv.index)].round(1))
ol.to_pickle("discovery/out/order_lines.pkl")
last12 = ol[(ol.date >= "2025-10-01")]
print("\nLast 12 months (Oct 2025 - Sep 2026) unsupplied value Rs cr:", round(last12.short_val.sum() / 1e7, 2), "by CFA:", (last12.groupby("cnf").short_val.sum() / 1e7).round(2).to_dict())
t = last12.merge(sk[["sku_code", "product_description", "therapy_area"]]).groupby(["sku_code", "product_description"]).agg(short_cr=("short_val", lambda x: x.sum() / 1e7), ordered=("ordered", "sum"), invoiced=("invoiced", "sum"))
t["fill"] = (100 * t.invoiced / t.ordered).round(1)
print(t.sort_values("short_cr", ascending=False).head(12).round(2))
