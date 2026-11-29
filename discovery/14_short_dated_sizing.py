"""Problem 3 sizing: extra expiry returns on short-dated dispatch (RSL < 60% at dispatch, CO-POL-014 7.1), per year.

Inputs: discovery/out/mature.pkl (from 06) and dispatch_rsl.pkl (from 07). Same band table as 08_cases.py.
Assumptions, all stated:
  1. Unit = stockist x batch on matured batches (expiry <= 30 Jun 2026, so the whole claim window closed inside the data).
     Band = the LOWEST RSL % at which that stockist got that batch (08's bins: <60%, 60-75%, >75%).
  2. Return % = claimed value / supplied value (both at master PTS; claimed is capped at supplied in 06).
  3. The "extra" return associated with short dating = return % of the <60% band minus the 60-75% band, worked out
     separately for stockist-batches bought on a scheme line and not (the scheme raises returns on its own: problem 1).
     This is directional: band membership is not random, and it overlaps the scheme effect.
  4. Annualising: lines on matured stockist-batches were invoiced over a span shorter than the 30-month data window,
     so (a) and (b) divide by that span, not by 2.5 years. (d) shows the old 2.5-year basis only for reference.
  5. (b) gives each short-dated LINE (rsl_pct < 0.6) the extra points of its stockist-batch's scheme group.
  6. (c) applies one weighted extra-points figure (total extra Rs / total <60% band supply) to the last 12 months'
     short-dated lines, because those batches have not matured yet and their scheme group is not in mature.pkl.
Value = (invoiced + free) packs x PTS, as in 06/07. Directional only; overlaps problem 1 (the scheme).
"""
import pandas as pd
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)
mature = pd.read_pickle("discovery/out/mature.pkl"); d = pd.read_pickle("discovery/out/dispatch_rsl.pkl")
low = d.groupby(["stockist_code", "batch_no"]).rsl_pct.min().rename("min_rsl").reset_index()
mm = mature.merge(low); mm["rsl_band"] = pd.cut(mm.min_rsl, [0, .6, .75, 1.01], labels=["<60%", "60-75%", ">75%"])
mm["sup_val"], mm["clm_val"] = mm.supplied * mm.pts_inr, mm.claimed * mm.pts_inr

# 1. band table
t = mm.groupby(["rsl_band", "bought_on_scheme"], observed=True).agg(stockist_batches=("batch_no", "size"), supplied_cr=("sup_val", "sum"), claimed_cr=("clm_val", "sum"))
t["return_pct"] = 100 * t.claimed_cr / t.supplied_cr; t[["supplied_cr", "claimed_cr"]] /= 1e7
print("1. Matured stockist-batches by lowest RSL at dispatch x bought on scheme:\n", t.round(2).to_string())

# 2. extra points of <60% over 60-75%, and the extra Rs on the <60% supply
ex = pd.DataFrame({"extra_pts": t.return_pct.xs("<60%") - t.return_pct.xs("60-75%"), "short_supply_cr": t.supplied_cr.xs("<60%")})
ex["extra_cr"] = ex.extra_pts / 100 * ex.short_supply_cr
print("\n2. Extra return points, <60% band minus 60-75% band, by bought_on_scheme:\n", ex.round(3).to_string())
extra_total = ex.extra_cr.sum(); w_pts = 100 * extra_total / ex.short_supply_cr.sum()
print("extra Rs on <60%% supply: Rs %.3f cr | weighted extra points: %.3f" % (extra_total, w_pts))

# 3. span of invoice dates of lines on matured stockist-batches
lines = d.merge(mature[["stockist_code", "batch_no", "bought_on_scheme"]])
d0, d1 = lines.invoice_date.min(), lines.invoice_date.max(); span_m = (d1 - d0).days / (365.25 / 12)
print("\n3. Lines on matured stockist-batches: %d lines, invoiced %s to %s = %.1f months" % (len(lines), d0.date(), d1.date(), span_m))

# 4. yearly readings
a = extra_total * 12 / span_m
print("\n4. Yearly readings (Rs cr a year):")
print("(a) whole short-dated stockist-batch supply x extra points, annualised over %.1f months: %.3f" % (span_m, a))
sl = lines[lines.rsl_pct < .6]
bl = sl.groupby("bought_on_scheme").val.sum().div(1e7).rename("short_lines_cr").to_frame().join(ex.extra_pts)
bl["extra_cr"] = bl.short_lines_cr * bl.extra_pts / 100
b = bl.extra_cr.sum() * 12 / span_m
print("(b) only the short-dated lines' own value (%d lines, Rs %.2f cr), each x its stockist-batch's scheme-group extra points, annualised over %.1f months: %.3f"
      % (len(sl), sl.val.sum() / 1e7, span_m, b))
print(bl.round(3).to_string())
l12 = d[(d.invoice_date >= "2025-10-01") & (d.invoice_date <= "2026-09-30") & (d.rsl_pct < .6)]
c = l12.val.sum() / 1e7 * w_pts / 100
print("(c) last 12 months' short-dated dispatch (1 Oct 2025 - 30 Sep 2026, %d lines, Rs %.2f cr) x weighted %.3f extra points: %.3f" % (len(l12), l12.val.sum() / 1e7, w_pts, c))
print("(d) old basis, replaced: extra Rs %.3f cr / 2.5 years: %.3f" % (extra_total, extra_total / 2.5))
lo, hi = min(a, b, c), max(a, b, c)
print("\nRange: Rs %.2f-%.2f cr a year (directional; overlaps problem 1, the scheme)" % (lo, hi))
