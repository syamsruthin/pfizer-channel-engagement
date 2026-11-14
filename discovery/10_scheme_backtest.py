"""Can stockist overstock be estimated from primary sales alone, and does it predict returns?
For each past scheme window, estimate each stockist x SKU's stock (in months of offtake) on the 21st, from its purchase history,
then compare what share of the scheme-window purchase later came back."""
import numpy as np, pandas as pd
from load import sales, batches, skus
pd.set_option("display.width", 250)
s, b, sk = sales(), batches(), skus()
c = pd.read_pickle("discovery/out/claims_checked.pkl")
s = s[s.batch_no != ""].copy(); s["packs"] = s.invoiced_qty + s.free_qty; s["ym"] = s.invoice_date.dt.to_period("M")
SCHEME = ["PFL1001","PFL1002","PFL1003","PFL1101","PFL1102","PFL1103","PFL1105","PFL1202","PFL1301","PFL1303","PFL1004","PFL1104","PFL1201","PFL1302","PFL1401"]
s = s[s.sku_code.isin(SCHEME)]
claimed = c[c.claim_type.isin(["Near expiry", "Expired"]) & (c.status != "Rejected")].groupby(["stockist_code", "batch_no"]).qty_claimed.sum()
exp = b.set_index("batch_no").expiry_date
def implied_stock(hist, asof):
    """Monthly walk: stock = max(stock + bought - offtake, 0); offtake = average monthly purchase over the history."""
    m = hist.groupby("ym").packs.sum().reindex(pd.period_range(hist.ym.min(), asof.to_period("M") - 1), fill_value=0)
    if len(m) < 6 or m.mean() <= 0: return np.nan, np.nan
    off = m.mean(); st = 0.0
    for v in m: st = max(st + v - off, 0)
    return st / off, off
rows = []
for y, mth in [(2024, 12), (2025, 3), (2025, 6), (2025, 9)]:
    w0 = pd.Timestamp(y, mth, 22); w1 = w0 + pd.offsets.MonthEnd(0)
    win = s[(s.invoice_date >= w0) & (s.invoice_date <= w1) & s.scheme_code.notna()]
    hist = s[s.invoice_date < pd.Timestamp(y, mth, 1)]
    hg = {k: g for k, g in hist.groupby(["stockist_code", "sku_code"])}
    for (stk, sku, bn), g in win.groupby(["stockist_code", "sku_code", "batch_no"]):
        if exp[bn] > pd.Timestamp("2026-06-30") or (stk, sku) not in hg: continue
        months, off = implied_stock(hg[(stk, sku)], w0)
        bought = g.packs.sum(); back = min(claimed.get((stk, bn), 0), s[(s.stockist_code == stk) & (s.batch_no == bn)].packs.sum())
        rows.append((f"{y}-{mth:02d}", stk, sku, months, bought / off if off else np.nan, bought, back, bought * g.pts_inr.iloc[0], back * g.pts_inr.iloc[0]))
r = pd.DataFrame(rows, columns=["window", "stk", "sku", "stock_months_before", "months_bought", "bought", "back", "bought_val", "back_val"]).dropna()
print("scheme purchases tested:", len(r), "value Rs cr", round(r.bought_val.sum() / 1e7, 2))
for col, bins in (("stock_months_before", [-1, 0.5, 1, 1.5, 2.5, 99]), ("months_bought", [0, 1.5, 2, 2.5, 3, 99])):
    r["band"] = pd.cut(r[col], bins)
    print(f"\nby {col}:\n", r.groupby("band", observed=True).agg(n=("stk", "size"), bought_cr=("bought_val", lambda v: v.sum() / 1e7), back_cr=("back_val", lambda v: v.sum() / 1e7)).assign(return_pct=lambda d: 100 * d.back_cr / d.bought_cr).round(2))
r["after"] = r.stock_months_before + r.months_bought; r["band"] = pd.cut(r.after, [0, 2, 2.5, 3, 3.5, 4, 99])
print("\nby estimated stock AFTER the scheme purchase (months):\n", r.groupby("band", observed=True).agg(n=("stk", "size"), bought_cr=("bought_val", lambda v: v.sum() / 1e7), back_cr=("back_val", lambda v: v.sum() / 1e7)).assign(return_pct=lambda d: 100 * d.back_cr / d.bought_cr).round(2))
print(r.groupby("window").agg(n=("stk", "size"), ret=("back_val", "sum"), b=("bought_val", "sum")).assign(pct=lambda d: 100 * d.ret / d.b).round(1))
