"""H2 schemes -> expiry claims. Return rate of stock bought on a scheme line vs not, FOC over the cap, scheme-window load."""
import pandas as pd
from load import sales, batches, skus
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 200)
s, b, sk = sales(), batches(), skus()
c = pd.read_pickle("discovery/out/claims_checked.pkl")
exp = c.claim_type.isin(["Near expiry", "Expired"]) & (c.status != "Rejected")
print("over-quantity (cat B): excess part only, Rs lakh:", round(c[c.R5].excess_val.sum() / 1e5, 1), "of claim value", round(c[c.R5].value.sum() / 1e5, 1))
print(c[c.R5].sort_values("excess_val", ascending=False)[["src_row", "claim_no", "stockist_code", "batch_no", "qty_claimed", "supplied", "cum_qty", "nth", "status", "paid"]].head(6).to_string())

TIER_A = ["PFL1001","PFL1002","PFL1003","PFL1101","PFL1102","PFL1103","PFL1105","PFL1202","PFL1301","PFL1303"]
TIER_B = ["PFL1004","PFL1104","PFL1201","PFL1302","PFL1401"]
s = s[s.batch_no != ""].copy(); s["on_scheme"] = s.scheme_code.notna(); s["supplied"] = s.invoiced_qty + s.free_qty
# FOC vs cap
q = s.groupby("fy_q").agg(primary=("net_value_inr", "sum"), foc=("free_qty", lambda x: (x * s.loc[x.index, "pts_inr"]).sum()))
q["foc_pct"] = 100 * q.foc / q.primary; q["over_cap_lakh"] = ((q.foc - 0.03 * q.primary).clip(lower=0) / 1e5)
o = sorted(q.index, key=lambda x: (x[2:4], x[5]))
print("\nFOC vs 3% cap:\n", q.loc[o].assign(primary=lambda d: d.primary / 1e7, foc=lambda d: d.foc / 1e7).round(2))
print("FOC last 4 quarters Rs cr:", round(q.loc[o[-4:]].foc.sum() / 1e7, 2), "| over cap last 4q lakh:", round(q.loc[o[-4:]].over_cap_lakh.sum(), 1), "| over cap FY26 lakh:", round(q.loc[[x for x in o if x.startswith('FY26')]].over_cap_lakh.sum(), 1))
# supply per stockist x batch split scheme / non-scheme
sb = s.groupby(["stockist_code", "batch_no", "sku_code"]).agg(supplied=("supplied", "sum"), scheme_supplied=("supplied", lambda x: x[s.loc[x.index, "on_scheme"]].sum())).reset_index()
cl = c[exp].groupby(["stockist_code", "batch_no"]).agg(claimed=("qty_claimed", "sum")).reset_index()
sb = sb.merge(cl, how="left").fillna({"claimed": 0}).merge(b[["batch_no", "expiry_date"]]).merge(sk[["sku_code", "pts_inr", "shelf_life_months", "therapy_area"]])
sb["claimed"] = sb[["claimed", "supplied"]].min(axis=1)   # cap at supplied so over-claims don't inflate the rate
mature = sb[sb.expiry_date <= "2026-06-30"].copy()        # whole claim window has closed inside the data
mature["bought_on_scheme"] = mature.scheme_supplied > 0
mature["tier"] = mature.sku_code.map(lambda x: "A" if x in TIER_A else "B" if x in TIER_B else "none")
def rate(g): return pd.Series({"stockist_batches": len(g), "supplied_cr": (g.supplied * g.pts_inr).sum() / 1e7, "returned_cr": (g.claimed * g.pts_inr).sum() / 1e7, "return_pct": 100 * (g.claimed * g.pts_inr).sum() / (g.supplied * g.pts_inr).sum()})
print("\nReturn rate on matured batches (expiry <= 30-06-2026), by whether this stockist bought the batch on a scheme line:\n", mature.groupby(["tier", "bought_on_scheme"]).apply(rate, include_groups=False).round(2))
print("\nby shelf life:\n", mature.groupby(["shelf_life_months", "bought_on_scheme"]).apply(rate, include_groups=False).round(2))
# share of all traceable expiry-claim value that sits on stockist-batches bought on scheme
tr = sb[sb.claimed > 0]
print("\nTraceable expiry claims value Rs cr:", round((tr.claimed * tr.pts_inr).sum() / 1e7, 2), "| of which on stockist-batches bought (partly) on a scheme line:", round((tr[tr.scheme_supplied > 0].claimed * tr[tr.scheme_supplied > 0].pts_inr).sum() / 1e7, 2))
ca = c[exp].merge(sk[["sku_code", "therapy_area"]]); ca["tier"] = ca.sku_code.map(lambda x: "A" if x in TIER_A else "B" if x in TIER_B else "none")
l12 = ca[ca.claim_date >= "2025-10-01"]
print("Expiry claims last 12m by tier (Rs cr):", (l12.groupby("tier").value.sum() / 1e7).round(2).to_dict(), "total", round(l12.value.sum() / 1e7, 2))
print("Expiry claims last 12m by shelf life x tier:\n", (l12.merge(sk[["sku_code", "shelf_life_months"]]).groupby(["tier", "shelf_life_months"]).value.sum() / 1e7).round(2))
# scheme window share of sales by quarter for Tier A
s["window"] = s.invoice_date.dt.day.ge(22) & s.invoice_date.dt.month.isin([3, 6, 9, 12])
w = s[s.sku_code.isin(TIER_A)].groupby("fy_q").apply(lambda d: 100 * d.net_value_inr[d.window].sum() / d.net_value_inr.sum(), include_groups=False)
print("\nTier A: % of quarter's primary invoiced from the 22nd of month 3:", w.loc[o].round(1).to_dict())
# forward liability: scheme stock in trade whose claim window is still open or not yet open
fut = sb[(sb.expiry_date > "2026-06-30")].copy(); fut["bought_on_scheme"] = fut.scheme_supplied > 0
fut["tier"] = fut.sku_code.map(lambda x: "A" if x in TIER_A else "B" if x in TIER_B else "none")
print("\nStock supplied on batches expiring after 30-06-2026 (claims still to come), Rs cr at PTS:\n", fut.groupby(["tier", "bought_on_scheme"]).apply(lambda g: pd.Series({"supplied_cr": (g.supplied * g.pts_inr).sum() / 1e7, "already_claimed_cr": (g.claimed * g.pts_inr).sum() / 1e7}), include_groups=False).round(2))
mature.to_pickle("discovery/out/mature.pkl"); sb.to_pickle("discovery/out/stockist_batch.pkl")
