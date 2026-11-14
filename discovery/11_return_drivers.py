"""What does predict a return? Months of shelf life left on the invoice date, scheme vs not, by line."""
import pandas as pd
from load import sales, batches, skus
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 100)
s, b, sk = sales(), batches(), skus()
c = pd.read_pickle("discovery/out/claims_checked.pkl")
s = s[s.batch_no != ""].merge(b[["batch_no", "expiry_date"]]).merge(sk[["sku_code", "shelf_life_months"]])
s["packs"] = s.invoiced_qty + s.free_qty; s["val"] = s.packs * s.pts_inr
s["months_left"] = (s.expiry_date - s.invoice_date).dt.days / 30.44; s["on_scheme"] = s.scheme_code.notna()
s = s[s.expiry_date <= "2026-06-30"]
claimed = c[c.claim_type.isin(["Near expiry", "Expired"]) & (c.status != "Rejected")].groupby(["stockist_code", "batch_no"]).qty_claimed.sum().rename("claimed")
tot = s.groupby(["stockist_code", "batch_no"]).packs.sum().rename("tot")
s = s.join(claimed, on=["stockist_code", "batch_no"]).join(tot, on=["stockist_code", "batch_no"]).fillna({"claimed": 0})
s["back_val"] = (s.claimed.clip(upper=s.tot) / s.tot) * s.val          # returned packs spread pro rata over the lines that supplied the batch
s["band"] = pd.cut(s.months_left, [0, 6, 9, 12, 15, 18, 40])
t = s.groupby(["band", "on_scheme"], observed=True).agg(lines=("val", "size"), supplied_cr=("val", lambda v: v.sum() / 1e7), back_cr=("back_val", lambda v: v.sum() / 1e7))
t["return_pct"] = 100 * t.back_cr / t.supplied_cr
print("Return % by months of shelf life left at invoice (matured batches):\n", t.round(2))
s["rsl"] = s.months_left / s.shelf_life_months; s["rb"] = pd.cut(s.rsl, [0, .4, .5, .6, .7, 1.1])
t = s.groupby(["rb", "on_scheme"], observed=True).agg(supplied_cr=("val", lambda v: v.sum() / 1e7), back_cr=("back_val", lambda v: v.sum() / 1e7)); t["return_pct"] = 100 * t.back_cr / t.supplied_cr
print("\nby share of shelf life left:\n", t.round(2))
t = s.groupby(["sku_code", "on_scheme"]).agg(supplied_cr=("val", lambda v: v.sum() / 1e7), back_cr=("back_val", lambda v: v.sum() / 1e7)); t["return_pct"] = 100 * t.back_cr / t.supplied_cr
print("\nby SKU (scheme SKUs only):\n", t[t.index.get_level_values(0).isin(s[s.on_scheme].sku_code.unique())].round(2).unstack()["return_pct"])
w = s[s.on_scheme].groupby("cnf_code").agg(v=("val", "sum"), bk=("back_val", "sum")); print("\nscheme lines return % by CFA:", (100 * w.bk / w.v).round(1).to_dict())
