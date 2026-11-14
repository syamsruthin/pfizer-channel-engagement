"""Frozen lots at CFAs (row level), scheme-attributable returns per year, forward claim liability."""
import pandas as pd
from load import sales, snapshots, skus
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 200)
s, sn, sk = sales(), snapshots(), skus()
x = sn[sn.batch_no != ""].merge(sk[["sku_code", "pts_inr", "therapy_area", "product_description"]])
dates = sorted(x.snapshot_date.unique()); monthly = dates[7:]           # 31-03-2026 onwards
keyset = {d: set(zip(g.cnf_code, g.batch_no, g.qty_on_hand_packs)) for d, g in x.groupby("snapshot_date")}
def frozen_since(row, upto):
    n = 0
    for d in reversed([m for m in monthly if m < upto]):
        if (row.cnf_code, row.batch_no, row.qty_on_hand_packs) in keyset[d]: n += 1
        else: break
    return n
for upto in (pd.Timestamp("2026-08-31"), pd.Timestamp("2026-09-30")):
    cur = x[x.snapshot_date == upto].copy(); cur["months_frozen"] = [frozen_since(r, upto) for r in cur.itertuples()]
    cur["val"] = cur.qty_on_hand_packs * cur.pts_inr
    f = cur[cur.months_frozen >= 2]
    print(f"\nLots with exactly the same quantity for >=2 earlier month-ends, as at {upto.date()}:", f.groupby("cnf_code").agg(lots=("batch_no", "size"), val_lakh=("val", lambda v: round(v.sum() / 1e5, 1))).to_dict("index"))
    if upto.month == 8:
        k = f[f.cnf_code == "CF-E01"].assign(block_date=lambda d: d.expiry_date - pd.Timedelta(days=60)).sort_values("block_date")
        print("Kolkata frozen lots by TA (lakh):", (k.groupby("therapy_area").val.sum() / 1e5).round(1).to_dict(), "| frozen 5 months (since 31-03):", int((k.months_frozen >= 5).sum()), "lots, lakh", round(k[k.months_frozen >= 5].val.sum() / 1e5, 1))
        print("block date by quarter (lakh):", (k.groupby(k.block_date.dt.to_period("Q").astype(str)).val.sum() / 1e5).round(1).to_dict())
        print(k[["src_row", "sku_code", "product_description", "batch_no", "expiry_date", "block_date", "qty_on_hand_packs", "months_frozen", "val"]].head(10).to_string())
        k.to_csv("discovery/out/kolkata_frozen_lots.csv", index=False)
        sep = x[(x.snapshot_date == "2026-09-30") & (x.cnf_code == "CF-E01")]
        still = k.merge(sep.groupby("batch_no").qty_on_hand_packs.max().rename("sep_max"), on="batch_no", how="left")
        print("of those, value still on hand at 30-09 (lot qty within 10%):", round(still[(still.sep_max >= 0.9 * still.qty_on_hand_packs)].val.sum() / 1e5, 1))
print("\nrows per CFA-batch at 31-08-2026 (multiple rows = separate lots/locations):", x[x.snapshot_date == "2026-08-31"].groupby(["cnf_code", "batch_no"]).size().groupby("cnf_code").mean().round(2).to_dict())

# scheme-attributable returns, last 12 months
c = pd.read_pickle("discovery/out/claims_checked.pkl"); sbt = pd.read_pickle("discovery/out/stockist_batch.pkl")
exp = c[c.claim_type.isin(["Near expiry", "Expired"]) & (c.status != "Rejected") & (c.claim_date >= "2025-10-01")]
e = exp.merge(sbt[["stockist_code", "batch_no", "scheme_supplied"]], how="left")
e["grp"] = e.scheme_supplied.apply(lambda v: "not traceable (batch pre-dates sales extract)" if pd.isna(v) else "bought on scheme line" if v > 0 else "never on scheme")
print("\nExpiry claims last 12m (Rs cr) by purchase route:", (e.groupby("grp").value.sum() / 1e7).round(2).to_dict(), "| total", round(e.value.sum() / 1e7, 2))
TIER_A = ["PFL1001","PFL1002","PFL1003","PFL1101","PFL1102","PFL1103","PFL1105","PFL1202","PFL1301","PFL1303"]
on = e[e.grp == "bought on scheme line"]; a = on[on.sku_code.isin(TIER_A)].value.sum(); bb = on[~on.sku_code.isin(TIER_A)].value.sum()
excess = a * (7.02 - 1.76) / 7.02 + bb * (4.86 - 0.46) / 4.86
print("claims on scheme-bought stock: Tier A %.2f cr, Tier B %.2f cr -> excess over the non-scheme return rate: %.2f cr a year" % (a / 1e7, bb / 1e7, excess / 1e7))
fy = s.assign(fy=s.fy_q.str[:4]).groupby("fy").agg(primary_cr=("net_value_inr", lambda v: v.sum() / 1e7), foc_cr=("free_qty", lambda v: (v * s.loc[v.index, "pts_inr"]).sum() / 1e7))
print("\nPrimary and free goods by FY (FY27 = H1 only):\n", fy.round(2).T)
r = s[(s.stockist_code == "STK0152") & (s.invoice_date >= "2026-09-01")]
print("\nSTK0152 Sept 2026 lines:", len(r), "| unsupplied lines:", int((r.batch_no == "").sum()), "| SKUs unsupplied:", sorted(r[r.batch_no == ""].sku_code.unique()))
r2 = s[(s.stockist_code == "STK0152") & (s.invoice_date >= "2026-08-01")]; print("STK0152 Aug-Sep unsupplied by SKU:", r2[r2.batch_no == ""].groupby("sku_code").ordered_qty.sum().to_dict())
