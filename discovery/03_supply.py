"""H3 allocation / short supply. Where and when is demand unsupplied, and was stock sitting at another CFA at the time?"""
import pandas as pd
from load import snapshots, skus
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 300)
ol = pd.read_pickle("discovery/out/order_lines.pkl"); sn, sk = snapshots(), skus()
TIER_A = ["PFL1001","PFL1002","PFL1003","PFL1101","PFL1102","PFL1103","PFL1105","PFL1202","PFL1301","PFL1303"]
ol["tierA"] = ol.sku_code.isin(TIER_A); ol["ym"] = ol.date.dt.to_period("M")
ol["window"] = ol.date.dt.day.ge(22) & ol.date.dt.month.isin([3, 6, 9, 12])
print("Unsupplied value Rs cr by tier and scheme window (all period):\n", (ol.groupby(["tierA", "window"]).short_val.sum() / 1e7).round(2))
m = ol[ol.tierA].groupby("ym").agg(ordered=("ordered", "sum"), short=("short", "sum"), short_cr=("short_val", lambda x: x.sum() / 1e7))
m["fill"] = (100 * (1 - m.short / m.ordered)).round(1)
print("\nTier A SKUs by month:\n", m.loc["2025-04":].round(2))
# stock position: months of cover per CFA x SKU at each snapshot
st = sn.groupby(["snapshot_date", "cnf_code", "sku_code"]).agg(qty=("qty_on_hand_packs", "sum"), outward=("avg_monthly_outward_packs", "max")).reset_index()
st = st.merge(sk[["sku_code", "pts_inr", "therapy_area"]]); st["val"] = st.qty * st.pts_inr; st["tierA"] = st.sku_code.isin(TIER_A)
st["cover"] = st.qty / st.outward.where(st.outward > 0)
z = st[st.qty == 0].groupby(["snapshot_date", "cnf_code"]).size().unstack(fill_value=0)
print("\nSKUs at zero stock, by CFA and snapshot (of 36):\n", z)
print("\nOf which Tier A (of 10):\n", st[(st.qty == 0) & st.tierA].groupby(["snapshot_date", "cnf_code"]).size().unstack(fill_value=0))
v = st.pivot_table(index="snapshot_date", columns="cnf_code", values="val", aggfunc="sum") / 1e7
print("\nStock value Rs cr by CFA:\n", v.round(2))
c = st.groupby(["snapshot_date", "cnf_code"]).apply(lambda d: d.qty.mul(d.pts_inr).sum() / d.outward.mul(d.pts_inr).sum(), include_groups=False).unstack()
print("\nMonths of cover (value-weighted) by CFA:\n", c.round(2))
ca = st[st.tierA].groupby(["snapshot_date", "cnf_code"]).apply(lambda d: d.qty.mul(d.pts_inr).sum() / d.outward.mul(d.pts_inr).sum(), include_groups=False).unstack()
print("\nMonths of cover, Tier A only:\n", ca.round(2))
cb = st[~st.tierA].groupby(["snapshot_date", "cnf_code"]).apply(lambda d: d.qty.mul(d.pts_inr).sum() / d.outward.mul(d.pts_inr).sum(), include_groups=False).unstack()
print("\nMonths of cover, non Tier A:\n", cb.round(2))
st.to_pickle("discovery/out/stock.pkl")
# short and long at the same time: for each snapshot & SKU, CFAs at zero while others hold > 2 months of cover
last = st[st.snapshot_date >= "2026-04-30"]
rows = []
for (d, sku), g in last.groupby(["snapshot_date", "sku_code"]):
    zero = g[g.qty == 0]; long = g[g.cover > 2]
    if len(zero) and len(long):
        excess = ((long.cover - 2) * long.outward * long.pts_inr).sum()
        rows.append((d.date(), sku, ",".join(zero.cnf_code), ",".join(f"{r.cnf_code}:{r.cover:.1f}m" for r in long.itertuples()), round(excess / 1e5, 1)))
sl = pd.DataFrame(rows, columns=["snapshot", "sku", "zero_at", "long_at(>2m cover)", "excess_over_2m_lakh"])
print("\nShort and long at the same time (monthly snapshots Apr-Sep 2026):", len(sl), "SKU-months"); print(sl.to_string())
