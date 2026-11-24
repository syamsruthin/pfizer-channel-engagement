"""Does scheme stock come back more than like-for-like non-scheme stock? Re-tests 09's 3.79 cr 'returns above the non-scheme rate'.
Block 1 works on the stockist-batch, as 06 does (bought on scheme if any of it came on a scheme line), and compares scheme with
non-scheme stock of the same tier, months of shelf life left at invoice and SKU. Block 2 does the same on single invoice lines, as 11
does; it is biased low, because a return cannot be traced to an invoice line, so non-scheme lines of a scheme-bought batch carry the same rate."""
import pandas as pd
from load import sales, batches
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 100)
TIER_A = ["PFL1001","PFL1002","PFL1003","PFL1101","PFL1102","PFL1103","PFL1105","PFL1202","PFL1301","PFL1303"]
BANDS = [0, 6, 9, 12, 15, 18, 40]
s, b = sales(), batches()
c = pd.read_pickle("discovery/out/claims_checked.pkl"); sbt = pd.read_pickle("discovery/out/stockist_batch.pkl")

# last-12-month expiry claims on scheme-bought stock by tier, exactly as 09
exp = c[c.claim_type.isin(["Near expiry", "Expired"]) & (c.status != "Rejected") & (c.claim_date >= "2025-10-01")]
on = exp.merge(sbt[["stockist_code", "batch_no", "scheme_supplied"]], how="left").query("scheme_supplied > 0")
claims12 = on.groupby(on.sku_code.isin(TIER_A).map({True: "A", False: "B"})).value.sum()
print("Expiry claims last 12m on scheme-bought stock, Rs cr:", (claims12 / 1e7).round(4).to_dict())

def excess(d, keys, flag):
    """Per tier: in cells (keys) holding both scheme and non-scheme value, how much of the scheme returns is above the cell's non-scheme rate."""
    g = d.groupby(keys + [flag], observed=True)[["v", "bk"]].sum().unstack(flag)
    m = g[(g[("v", True)] > 0) & (g[("v", False)] > 0)]
    out = {}
    for t in ("A", "B"):
        gt, mt = g[g.index.get_level_values("tier") == t], m[m.index.get_level_values("tier") == t]
        expected = (mt[("v", True)] * mt[("bk", False)] / mt[("v", False)]).sum()
        out[t] = {"excess_share": 1 - expected / mt[("bk", True)].sum(), "scheme_value_matched": mt[("v", True)].sum() / gt[("v", True)].sum(), "cells": f"{len(mt)}/{len(gt)}"}
    return out

def report(d, flag, keysets):
    for keys in keysets:
        r = excess(d, keys, flag)
        rs = sum(claims12[t] * r[t]["excess_share"] for t in ("A", "B")) / 1e7
        print(f"{str(keys):32}", " | ".join(f"{t}: excess {r[t]['excess_share']:.1%}, scheme value matched {r[t]['scheme_value_matched']:.1%}, cells {r[t]['cells']}" for t in ("A", "B")), f"=> Rs {rs:.2f} cr a year")

# Block 1: stockist-batch level
lines = s[s.batch_no != ""].merge(b[["batch_no", "expiry_date"]])
lines["packs"] = lines.invoiced_qty + lines.free_qty
lines["ml_x_packs"] = (lines.expiry_date - lines.invoice_date).dt.days / 30.44 * lines.packs
ml = lines.groupby(["stockist_code", "batch_no"])[["ml_x_packs", "packs"]].sum()
mature = pd.read_pickle("discovery/out/mature.pkl").query("tier != 'none'")
mature = mature.join((ml.ml_x_packs / ml.packs).rename("months_left"), on=["stockist_code", "batch_no"])
mature["band"] = pd.cut(mature.months_left, BANDS)
mature["v"] = mature.supplied * mature.pts_inr; mature["bk"] = mature.claimed * mature.pts_inr
print("\nBLOCK 1 - stockist-batch level (matured batches, tiers A and B)")
report(mature, "bought_on_scheme", [["tier"], ["tier", "band"], ["tier", "sku_code"], ["tier", "sku_code", "band"]])
t = mature.groupby(["band", "bought_on_scheme"], observed=True).agg(value_cr=("v", lambda x: x.sum() / 1e7), returned_cr=("bk", lambda x: x.sum() / 1e7))
t["return_pct"] = 100 * t.returned_cr / t.value_cr
print("\nband x bought_on_scheme:\n", t.round(2))

# Block 2: invoice-line level, as 11_return_drivers.py up to back_val and band
s = lines.copy(); s["val"] = s.packs * s.pts_inr; s["months_left"] = s.ml_x_packs / s.packs; s["on_scheme"] = s.scheme_code.notna()
s = s[s.expiry_date <= "2026-06-30"]
claimed = c[c.claim_type.isin(["Near expiry", "Expired"]) & (c.status != "Rejected")].groupby(["stockist_code", "batch_no"]).qty_claimed.sum().rename("claimed")
tot = s.groupby(["stockist_code", "batch_no"]).packs.sum().rename("tot")
s = s.join(claimed, on=["stockist_code", "batch_no"]).join(tot, on=["stockist_code", "batch_no"]).fillna({"claimed": 0})
s["back_val"] = (s.claimed.clip(upper=s.tot) / s.tot) * s.val
s["band"] = pd.cut(s.months_left, BANDS)
s = s[s.sku_code.isin(s[s.on_scheme].sku_code.unique())].copy()
s["tier"] = s.sku_code.isin(TIER_A).map({True: "A", False: "B"}); s["v"] = s.val; s["bk"] = s.back_val
print("\nBLOCK 2 - invoice-line level (matured batches, SKUs that ever had a scheme line; biased low, see docstring)")
report(s, "on_scheme", [["tier"], ["tier", "band"], ["tier", "sku_code"], ["tier", "sku_code", "band"]])
