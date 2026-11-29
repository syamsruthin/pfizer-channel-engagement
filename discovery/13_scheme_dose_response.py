"""How much expiry return does each rupee sold on a scheme add? One method (D483-D487, notes/06_scheme_figure_plan.md).
Unit: stockist x batch on matured batches (expiry <= 30 Jun 2026), Tiers A and B, from 06's mature.pkl. For each one:
v = supplied x PTS (free packs counted), r = claimed x PTS (06 already caps claimed at supplied), s = scheme-line packs / all packs,
y = r / v. A straight line y = a + b*s per tier, weighted by v (bigger purchases count more). b is the extra return per rupee on
scheme. Last year's expiry claims are then split: extra = value x b*s / (a + b*s), with the claim's own stockist-batch s.
Ranges resample stockists (cluster bootstrap, fixed seed). Section 5 holds the checks, 6 the claims still to come, 7 supporting figures.
Run discovery/04_claims.py, 05_claims_size.py and 06_schemes.py first: this script reads their pickles in discovery/out/."""
import numpy as np, pandas as pd
from load import sales, batches
pd.set_option("display.width", 250)
DRAWS, SEED = 1000, 13
TIER_A = ["PFL1001","PFL1002","PFL1003","PFL1101","PFL1102","PFL1103","PFL1105","PFL1202","PFL1301","PFL1303"]   # as 06
TIER_B = ["PFL1004","PFL1104","PFL1201","PFL1302","PFL1401"]
BARS = [-1, 0, 0.25, 0.5, 0.75, 1]
BAR_NAMES = ["0", "0-25%", "25-50%", "50-75%", "75-100%"]
cr = lambda x: x / 1e7

def wls(d, cols):
    """Weighted least squares of y on a constant plus cols, weights v. Returns [constant, coefficients...]."""
    X = np.column_stack([np.ones(len(d))] + [d[c].to_numpy(float) for c in cols])
    w = np.sqrt(d.v.to_numpy())
    return np.linalg.lstsq(X * w[:, None], d.y.to_numpy() * w, rcond=None)[0]

def lines(d):
    """Per-tier line y = a + b*s: {tier: (a, b)}."""
    return {t: tuple(wls(g, ["s"])) for t, g in d.groupby("tier")}

def within_slope(d, cell):
    """Slope of y on s after removing each cell's weighted mean from both (compares each cell only with itself)."""
    g = d.groupby(cell)
    ys = d.y - g.y.transform(lambda x: np.average(x, weights=d.v[x.index]))
    ss = d.s - g.s.transform(lambda x: np.average(x, weights=d.v[x.index]))
    return (d.v * ys * ss).sum() / (d.v * ss * ss).sum()

def resample(d, rng):
    """One cluster-bootstrap draw: stockists drawn with replacement, each keeps all its stockist-batches."""
    st = d.stockist_code.unique()
    pick = pd.Series(rng.choice(st, len(st), replace=True)).value_counts()
    return d[d.stockist_code.isin(pick.index)].assign(v=lambda x: x.v * x.stockist_code.map(pick))  # a stockist drawn k times weighs k times

# 1. Base
m = pd.read_pickle("discovery/out/mature.pkl").query("tier in ['A', 'B']").copy()
m["v"] = m.supplied * m.pts_inr
m["r"] = m.claimed.clip(upper=m.supplied) * m.pts_inr      # no-op: 06 already capped claimed at supplied
m["s"] = m.scheme_supplied / m.supplied
m["y"] = m.r / m.v
m["dB"] = (m.tier == "B").astype(int)
c = pd.read_pickle("discovery/out/claims_checked.pkl")
raw = c[c.claim_type.isin(["Near expiry", "Expired"]) & (c.status != "Rejected")].groupby(["stockist_code", "batch_no"]).qty_claimed.sum()  # 06's filter, before its cap
over = m.join(raw.rename("raw"), on=["stockist_code", "batch_no"]).eval("raw > supplied").sum()
print("1. BASE  matured (expiry <= 30-06-2026) Tier A+B stockist-batches:", len(m),
      f"| supplied Rs {cr(m.v.sum()):.2f} cr | claimed Rs {cr(m.r.sum()):.3f} cr | claimed already capped at supplied by 06;"
      f" stockist-batches here whose raw claims exceeded supply before that cap: {over}")

# 2. The line
L = lines(m)
for t, (a, b) in L.items():
    print(f"2. LINE  Tier {t}: y = {a:.2%} + {100*b:.2f}% x s   (a = normal return rate; b = extra rupees back per Rs 100 supplied on scheme)")
pooled_b = wls(m, ["dB", "s"])[2]
rng = np.random.default_rng(SEED)
boot_b = [wls(resample(m, rng), ["dB", "s"])[2] for _ in range(DRAWS)]
print(f"   pooled with tier dummy: b = {100*pooled_b:.2f}; stockist bootstrap 95% ({DRAWS} draws, seed {SEED}): {100*np.percentile(boot_b, 2.5):.2f} to {100*np.percentile(boot_b, 97.5):.2f}")

# 3. Grouped bars
m["bar"] = pd.cut(m.s, BARS, labels=BAR_NAMES)
bars = m.groupby(["tier", "bar"], observed=True).agg(return_pct=("r", "sum"), supply_cr=("v", "sum"), stockist_batches=("v", "size"))
bars["return_pct"] = 100 * bars.return_pct / bars.supply_cr
bars["supply_cr"] = cr(bars.supply_cr)
print("\n3. GROUPED BARS (share of the stockist-batch bought on scheme):\n", bars.round(1).to_string())

# 4. Last year's extra claims
sb = pd.read_pickle("discovery/out/stockist_batch.pkl")
sb["s"] = sb.scheme_supplied / sb.supplied
exp = c[c.claim_type.isin(["Near expiry", "Expired"]) & (c.status != "Rejected") & c.claim_date.between("2025-10-01", "2026-09-30")]
exp = exp.merge(sb[["stockist_code", "batch_no", "s", "scheme_supplied"]], how="left", on=["stockist_code", "batch_no"])
exp["tier"] = np.where(exp.sku_code.isin(TIER_A), "A", np.where(exp.sku_code.isin(TIER_B), "B", "none"))
ab = exp[exp.tier != "none"].copy()
print(f"\n4. CLAIMS 1-10-2025 to 30-09-2026 (near expiry or expired, not rejected): all SKUs Rs {cr(exp.value.sum()):.3f} cr, {len(exp)} claims"
      f" | Tier A+B Rs {cr(ab.value.sum()):.3f} cr, {len(ab)} claims, {(ab.status == 'Pending').sum()} pending"
      f" | A+B claims with no stockist-batch supply (s set to 0): {ab.s.isna().sum()}")
ab["s"] = ab.s.fillna(0)

def extra(claims, L):
    a, b = claims.tier.map(lambda t: L[t][0]), claims.tier.map(lambda t: L[t][1])
    return claims.value * b * claims.s / (a + b * claims.s)

ab["extra"] = extra(ab, L)
print(f"   extra = value x b*s / (a + b*s): total Rs {cr(ab.extra.sum()):.2f} cr (A {cr(ab[ab.tier == 'A'].extra.sum()):.3f}, B {cr(ab[ab.tier == 'B'].extra.sum()):.3f})"
      f" = {ab.extra.sum() / exp.value.sum():.0%} of all expiry claims | on pending claims Rs {cr(ab[ab.status == 'Pending'].extra.sum()):.2f} cr")
rng = np.random.default_rng(SEED)
boot_x = [cr(extra(ab, lines(resample(m, rng))).sum()) for _ in range(DRAWS)]
print(f"   stockist bootstrap 95% (line refitted per draw, claims fixed; {DRAWS} draws, seed {SEED}): Rs {np.percentile(boot_x, 2.5):.2f} to {np.percentile(boot_x, 97.5):.2f} cr")

# 5. Checks
print("\n5. CHECKS")
print(f"(a) slope within cells: stockist x tier {100*within_slope(m, ['stockist_code', 'tier']):.2f} | stockist x SKU {100*within_slope(m, ['stockist_code', 'sku_code']):.2f}"
      f" | SKU x expiry date {100*within_slope(m, ['sku_code', 'expiry_date']):.2f}")
sl = sales().query("batch_no != ''").copy()
sl["packs"] = sl.invoiced_qty + sl.free_qty
sl["qe_window"] = sl.invoice_date.dt.day.ge(22) & sl.invoice_date.dt.month.isin([3, 6, 9, 12])
sl["qe_off_scheme"] = sl.packs.where(sl.qe_window & sl.scheme_code.isna(), 0)
q = sl.groupby(["stockist_code", "batch_no"])[["qe_off_scheme", "packs"]].sum()
m = m.join((q.qe_off_scheme / q.packs).rename("q"), on=["stockist_code", "batch_no"])
for t, g in m.groupby("tier"):
    a, b, k = wls(g, ["s", "q"])
    print(f"(b) quarter-end test Tier {t}: y = {100*a:.2f} {100*b:+.2f} x s {100*k:+.2f} x q   (in % points; q = share of packs off scheme, day >= 22 of Mar/Jun/Sep/Dec)")
print(f"    scheme lines invoiced outside those windows: {(sl.scheme_code.notna() & ~sl.qe_window).sum()} of {sl.scheme_code.notna().sum()}")
rate = bars.return_pct / 100
ab["bar"] = pd.cut(ab.s, BARS, labels=BAR_NAMES)
br = ab.apply(lambda x: rate[(x.tier, x.bar)], axis=1)
b0 = ab.tier.map(lambda t: rate[(t, "0")])
share = ((br - b0) / br).where(br > 0, 0)    # a bar with 0% return (Tier B 75-100%) gives 0 extra, not -inf
print(f"(c) split by grouped bars (claim's bar rate - 0% rate) / bar rate: Rs {cr((ab.value * share).sum()):.2f} cr")
mfg = batches().set_index("batch_no").mfg_date
new = m[m.batch_no.map(mfg) >= "2024-04-01"]
print("(d) batches made from 1-04-2024 (batch_master mfg_date):", len(new), "stockist-batches |",
      " | ".join(f"Tier {t}: {a:.2%} + {100*b:.2f}% x s" for t, (a, b) in lines(new).items()))
per_sku = pd.Series({k: wls(g, ["s"])[1] for k, g in m.groupby("sku_code")})
print(f"(e) per-SKU slope: {100*per_sku.min():.2f} to {100*per_sku.max():.2f}, {(per_sku > 0).sum()} of {len(per_sku)} positive")

# 6. Still to arrive
f = sb[(sb.scheme_supplied > 0) & (sb.expiry_date > "2026-06-30")].copy()
assert f.sku_code.isin(TIER_A + TIER_B).all(), f"SKUs with scheme packs outside Tier A/B: {sorted(set(f.sku_code) - set(TIER_A + TIER_B))}"
f["tier"] = np.where(f.sku_code.isin(TIER_A), "A", "B")
f["v"], f["sv"], f["cv"] = f.supplied * f.pts_inr, f.scheme_supplied * f.pts_inr, f.claimed * f.pts_inr
normal = (f.tier.map(lambda t: L[t][0]) * f.v).sum()
scheme = (f.tier.map(lambda t: L[t][1]) * f.sv).sum()
print(f"\n6. STILL TO ARRIVE  stockist-batches with any scheme packs, expiry after 30-06-2026: {len(f)}"
      f" | supply Rs {cr(f.v.sum()):.2f} cr | scheme-line supply Rs {cr(f.sv.sum()):.2f} cr")
print(f"   expected claims = normal Rs {cr(normal):.2f} cr + scheme Rs {cr(scheme):.2f} cr | already claimed Rs {cr(f.cv.sum()):.2f} cr"
      f" | still to come Rs {cr(normal + scheme - f.cv.sum()):.2f} cr")
byexp = f.groupby("expiry_date").v.sum().cumsum()
print(f"   expiry from {f.expiry_date.min():%b %Y} to {f.expiry_date.max():%b %Y}; half the supply value expires by {byexp[byexp >= byexp.iloc[-1] / 2].index[0]:%b %Y}")

# 7. Supporting
sch = sl[sl.scheme_code.notna()].assign(val=lambda x: x.packs * x.pts_inr)
y1 = sch[sch.invoice_date.between("2024-10-01", "2025-09-30")].val.sum()
y2 = sch[sch.invoice_date.between("2025-10-01", "2026-09-30")].val.sum()
print(f"\n7. SUPPORTING  scheme-line sales at PTS incl. free packs: Oct 2024-Sep 2025 Rs {cr(y1):.2f} cr | Oct 2025-Sep 2026 Rs {cr(y2):.2f} cr"
      f" | forward = latter x pooled b Rs {cr(y2 * pooled_b):.2f} cr   (scheme lines with no batch number are left out: they carry {sales().query('batch_no == \"\" and scheme_code.notna()').eval('invoiced_qty + free_qty').sum()} packs)")
print(f"   last-year expiry claims on stockist-batches with any scheme pack: Rs {cr(exp[exp.scheme_supplied > 0].value.sum()):.3f} of {cr(exp.value.sum()):.3f} cr")
allm = pd.read_pickle("discovery/out/mature.pkl")
v = allm.supplied * allm.pts_inr
print(f"   matured, all tiers: stockist-batches with any scheme pack hold {v[allm.bought_on_scheme].sum() / v.sum():.1%} of supply and"
      f" {(allm.claimed * allm.pts_inr)[allm.bought_on_scheme].sum() / (allm.claimed * allm.pts_inr).sum():.1%} of claimed value;"
      f" scheme lines are {(allm.scheme_supplied * allm.pts_inr).sum() / v.sum():.1%} of supply")
