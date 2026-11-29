"""The two stock-side views, in plain Python: the scheme outlook and stock at risk at a C&F.

Both work on the extracts as they stand on config.DATA_AS_OF. They recommend; the named owner decides.
"""
from functools import lru_cache

import pandas as pd

import config as C
from agent import data as D

BANDS = [0, 6, 9, 12, 15, 18, 1000]          # months of shelf life left on the invoice date
BAND_LABELS = ["under 6", "6 to 9", "9 to 12", "12 to 15", "15 to 18", "over 18"]
MATURED = pd.Timestamp("2026-06-30")         # batches expiring by this date: their whole claim window lies inside the data
DAYS_PER_MONTH = 30.44                       # average month (365.25 / 12), to turn days of shelf life into months


def _band(months: float) -> str:
    return BAND_LABELS[int(pd.cut([months], BANDS, labels=False, right=True)[0])] if months > 0 else BAND_LABELS[0]


@lru_cache(maxsize=1)
def return_rates() -> dict:
    """Historical share of supplied value that came back as an expiry claim, by shelf life left at invoice and scheme / no scheme.
    Computed from primary_sales + expiry_claims on matured batches only. A lookup table, not a model."""
    s = D.table("primary_sales"); s = s[s.batch_no != ""].merge(D.table("batch_master")[["batch_no", "expiry_date"]], on="batch_no")
    s = s[s.expiry_date <= MATURED].copy()
    s["packs"] = s.invoiced_qty + s.free_qty
    s["band"] = pd.cut((s.expiry_date - s.invoice_date).dt.days / DAYS_PER_MONTH, BANDS, labels=BAND_LABELS)
    s["scheme"] = s.scheme_code.notna()
    c = D.table("expiry_claims"); c = c[c.claim_type.isin(["Near expiry", "Expired"]) & (c.status != "Rejected")]
    claimed = c.groupby(["stockist_code", "batch_no"]).qty_claimed.sum().rename("claimed")
    total = s.groupby(["stockist_code", "batch_no"]).packs.sum().rename("total")
    s = s.join(claimed, on=["stockist_code", "batch_no"]).join(total, on=["stockist_code", "batch_no"]).fillna({"claimed": 0})
    s["val"] = s.packs * s.pts_inr
    s["back"] = s.claimed.clip(upper=s.total) / s.total * s.val
    g = s.groupby(["band", "scheme"], observed=True).agg(lines=("val", "size"), supplied=("val", "sum"), back=("back", "sum"))
    return {(band, bool(sch)): {"rate": float(r.back / r.supplied), "lines": int(r.lines), "supplied_inr": round(r.supplied)} for (band, sch), r in g.iterrows()}


# How return_rates() works, for the screen. The date and the month length are taken from the code; the rest is prose
# that must be kept in step with return_rates() by hand.
RATE_METHOD = (f"How each rate is worked out: every invoice line, all products, on a batch that expired by {MATURED:%d %b %Y} "
               "(so its whole claim window is in the data), valued at PTS with free packs counted. Near-expiry and expired claims "
               "that were not rejected are added up for each stockist and batch, capped at the packs supplied, and shared across "
               "that stockist's invoice lines of the batch in proportion to packs. Rate = value claimed back ÷ value supplied, "
               "for each band of months left at invoice (expiry date − invoice date, in months of "
               f"{DAYS_PER_MONTH} days) and for lines with and without a scheme code. The same rates are used for every product "
               'and C&F; "Invoice lines" shows how much history each rate rests on.')


def _rate(months_left: float, scheme: bool) -> dict | None:
    return return_rates().get((_band(months_left), scheme))


def _latest_stock() -> pd.DataFrame:
    sn = D.table("cnf_stock_snapshot")
    return sn[sn.snapshot_date == sn.snapshot_date.max()]


def above_cap(pct: float, cap: float) -> bool:
    """A C&F's free goods share is marked only when strictly above the cap (POL 4.4); at the cap it is not."""
    return pct > cap


def scheme_outlook(cnf_code: str | None = None) -> dict:
    """For each scheme SKU at each C&F: is there stock to fill a scheme, how much life is left on what would ship,
    and what share is expected back. Recommendation per SKU and C&F, plus free goods against the cap."""
    sk = D.table("sku_master").set_index("sku_code"); stock = _latest_stock(); as_of = stock.snapshot_date.max()
    sales = D.table("primary_sales")
    w0 = pd.Timestamp(C.DATA_AS_OF.year, C.DATA_AS_OF.month, C.SCHEME_WINDOW_START_DAY)
    last = sales[(sales.invoice_date >= w0) & sales.scheme_code.notna()]            # the most recent scheme window in the data
    rows = []
    for cnf in ([cnf_code] if cnf_code else sorted(stock.cnf_code.unique())):
        for sku_code in C.TIER_A + C.TIER_B:
            s = sk.loc[sku_code]; tier = "A" if sku_code in C.TIER_A else "B"
            held = stock[(stock.cnf_code == cnf) & (stock.sku_code == sku_code) & (stock.batch_no != "")].sort_values("expiry_date")
            win = last[(last.cnf_code == cnf) & (last.sku_code == sku_code)]
            vol = int(win.invoiced_qty.sum() + win.free_qty.sum())
            cancelled = sales[(sales.invoice_date >= w0) & (sales.cnf_code == cnf) & (sales.sku_code == sku_code) & (sales.batch_no == "")]
            row = {"cnf_code": cnf, "sku_code": sku_code, "product": s.product_description, "tier": tier, "stock_packs": int(held.qty_on_hand_packs.sum()),
                   "last_scheme_packs": vol, "evidence": [D.ev("cnf_stock_snapshot", held.src_row if len(held) else stock[(stock.cnf_code == cnf) & (stock.sku_code == sku_code)].src_row, snapshot=str(as_of.date()))]}
            if len(win):
                row["evidence"].append(D.ev("primary_sales", win.src_row, last_scheme_window_packs=vol))
            if held.empty or row["stock_packs"] == 0:
                lost = float((cancelled.ordered_qty * cancelled.pts_inr).sum())
                row.update(recommendation="LEAVE OUT", reason=f"No stock at this C&F on {as_of:%d %b %Y}. In the last scheme window orders worth INR {lost:,.0f} were cancelled unsupplied.", clause="SC-AGR-CF-003 Sch 2 §2.4")
                if len(cancelled):
                    row["evidence"].append(D.ev("primary_sales", cancelled.src_row, cancelled_order_value_inr=round(lost)))
                rows.append(row); continue
            need, ship = max(vol, 1), []
            for b in held.itertuples():                      # oldest first, as the contract requires
                take = min(b.qty_on_hand_packs, need); need -= take
                months = (b.expiry_date - as_of).days / DAYS_PER_MONTH
                ship.append((b.batch_no, take, months, months / s.shelf_life_months))
                if need <= 0:
                    break
            shipped = sum(t for _, t, _, _ in ship)
            exp_scheme = sum(t * s.pts_inr * (_rate(m, True) or {"rate": 0})["rate"] for _, t, m, _ in ship)
            exp_plain = sum(t * s.pts_inr * (_rate(m, False) or {"rate": 0})["rate"] for _, t, m, _ in ship)
            oldest = ship[0]
            row.update(first_batch=oldest[0], months_left_first_batch=round(oldest[2], 1), rsl_first_batch_pct=round(100 * oldest[3]),
                       expected_return_pct=round(100 * exp_scheme / (shipped * s.pts_inr), 1), expected_return_inr=round(exp_scheme),
                       extra_from_scheme_inr=round(exp_scheme - exp_plain))
            if oldest[3] < C.MIN_RSL_SHARE:
                row.update(recommendation="LEAVE OUT", clause=C.CLAUSES["rsl"],
                           reason=f"The batch that ships first ({oldest[0]}) has {oldest[2]:.1f} months left, {100 * oldest[3]:.0f}% of shelf life. Below {C.MIN_RSL_SHARE:.0%} a stockist may refuse it, and stock sold on a scheme with this much shelf life left has come back at {100 * (_rate(oldest[2], True) or {'rate': 0})['rate']:.1f}%.")
            else:
                row.update(recommendation="NO OBJECTION ON STOCK OR SHELF LIFE", clause=C.CLAUSES["rsl"],
                           reason=f"Stock on hand, first batch has {oldest[2]:.1f} months left ({100 * oldest[3]:.0f}% of shelf life). Expected back: {row['expected_return_pct']}% of what ships.")
            rows.append(row)
    # free goods against the cap, whole portfolio, last complete quarter in the data
    q0 = pd.Timestamp(C.DATA_AS_OF.year, C.DATA_AS_OF.month - 2, 1)
    q = sales[sales.invoice_date >= q0]
    foc, primary = float((q.free_qty * q.pts_inr).sum()), float(q.net_value_inr.sum())
    # the same quarter split by C&F, for information: the cap is on the whole portfolio, so a C&F above it is not a breach.
    # Always every C&F, even when one C&F is asked for. These money figures are to the paisa, not whole rupees: free goods are
    # whole packs x PTS (one decimal) and net_value_inr has at most two decimals, so each is exact at paise and the six
    # C&Fs add up to All India exactly (D520).
    by_cnf = []
    for cnf, c in q.groupby("cnf_code"):                            # sorted by code
        c_foc, c_primary = float((c.free_qty * c.pts_inr).sum()), float(c.net_value_inr.sum())
        pct = round(100 * c_foc / c_primary, 2)
        by_cnf.append({"cnf_code": cnf, "primary_inr": round(c_primary, 2), "free_goods_inr": round(c_foc, 2), "free_goods_pct": pct,
                       "above_cap_rate": above_cap(pct, C.SCHEME_CAP_PCT),
                       "evidence": [D.ev("primary_sales", c[c.free_qty > 0].src_row, free_goods_inr=round(c_foc, 2)),      # the lines with free goods
                                    D.ev("primary_sales", c.src_row, primary_inr=round(c_primary, 2))]})                # every line in the window
    out = [r for r in rows if r["recommendation"] == "LEAVE OUT"]
    # two scheme rules this view cannot test, each for its own reason
    not_checked = [{"test": f"A scheme must not be offered to a stockist whose closing stock of the product is above {C.SCHEME_STOCK_NORM_MONTHS} months of average secondary sales.",
                    "clause": C.CLAUSES["stock_norm"],
                    "why": "The extracts hold no secondary sales or stockist stock. The policy notes that stock statements are not received for this portfolio; the Regional Sales Manager confirms by discussion with the stockist."},
                   {"test": f"The minimum scheme order is {C.SCHEME_MOQ_MULTIPLE} times the stockist's average monthly purchase of the product over the previous {C.SCHEME_MOQ_LOOKBACK_MONTHS} months.",
                    "clause": C.CLAUSES["moq"],
                    "why": "This rule applies to each stockist's order. This view is by product and C&F before any order exists, so there is no order to test here."}]
    return {"view": "scheme", "as_of": str(as_of.date()), "decided_by": "National Sales Manager approves the circular; the CFO approves any cap exception (CO-POL-014 §4.3)",
            "not_checked": not_checked,
            "summary": {"pairs": len(rows), "leave_out": len(out), "expected_return_inr": sum(r.get("expected_return_inr", 0) for r in rows),
                        "extra_from_scheme_inr": sum(r.get("extra_from_scheme_inr", 0) for r in rows),
                        "free_goods_last_quarter_inr": round(foc, 2), "primary_last_quarter_inr": round(primary, 2), "free_goods_pct": round(100 * foc / primary, 2), "cap_pct": C.SCHEME_CAP_PCT,
                        "free_goods_window_from": str(q0.date()), "free_goods_window_to": str(q.invoice_date.max().date()), "free_goods_by_cnf": by_cnf},
            "rate_table": [{"months_left": b, "on_scheme": sch, "return_pct": round(float(100 * v["rate"]), 1), "invoice_lines": v["lines"]} for (b, sch), v in sorted(return_rates().items(), key=lambda kv: (BAND_LABELS.index(kv[0][0]), kv[0][1]))],
            "rate_source": f"primary_sales.csv and expiry_claims.csv, batches with expiry up to {MATURED:%d %b %Y}", "rate_method": RATE_METHOD, "rows": rows}


def stock_risk(cnf_code: str) -> dict:
    """What a C&F will lose or is losing: lots that are not moving, SKUs at zero, and where spare stock sits."""
    sn = D.table("cnf_stock_snapshot"); sk = D.table("sku_master").set_index("sku_code")
    dates = sorted(sn.snapshot_date.unique()); as_of = dates[-1]
    here = sn[(sn.cnf_code == cnf_code) & (sn.snapshot_date == as_of)]
    if here.empty:
        return {"view": "stock", "found": False, "message": f"No C&F with code {cnf_code} in cnf_stock_snapshot.csv."}
    # 1. lots with the same quantity at the last FROZEN_MIN_UNCHANGED_MONTH_ENDS or more month-ends: not being picked
    frozen = []
    for r in here[here.batch_no != ""].itertuples():
        same, n = [r.src_row], 0
        for d in reversed(dates[:-1]):
            prev = sn[(sn.cnf_code == cnf_code) & (sn.snapshot_date == d) & (sn.batch_no == r.batch_no) & (sn.qty_on_hand_packs == r.qty_on_hand_packs)]
            if prev.empty:
                break
            n += 1; same.append(prev.src_row.iloc[0])
        if n + 1 >= C.FROZEN_MIN_UNCHANGED_MONTH_ENDS:         # n earlier month-ends + this one
            newer = D.table("primary_sales"); newer = newer[(newer.cnf_code == cnf_code) & (newer.sku_code == r.sku_code) & (newer.invoice_date > dates[-3]) & (newer.batch_no != "") & (newer.batch_no != r.batch_no)]
            last_pick = r.expiry_date - pd.Timedelta(days=C.BLOCK_DAYS_TO_EXPIRY)
            frozen.append({"sku_code": r.sku_code, "product": sk.loc[r.sku_code].product_description, "batch_no": r.batch_no, "packs": int(r.qty_on_hand_packs),
                           "unchanged_month_ends": n + 1, "expiry": str(r.expiry_date.date()), "last_pick_day": str(last_pick.date()),
                           "value_inr": round(r.qty_on_hand_packs * sk.loc[r.sku_code].pts_inr), "other_batches_invoiced_meanwhile": int(newer.batch_no.nunique()),
                           "last_pick_clause": C.CLAUSES["block"], "recommendation": "PICK FIRST", "clause": C.CLAUSES["fefo"],
                           "reason": f"Same quantity at {n + 1} month-ends while {newer.batch_no.nunique()} other batch(es) of this product were invoiced. It can be picked until {last_pick:%d %b %Y}; after that it is blocked and then destroyed.",
                           "evidence": [D.ev("cnf_stock_snapshot", same, qty_on_hand_packs=int(r.qty_on_hand_packs), expiry=str(r.expiry_date.date()))] + ([D.ev("primary_sales", newer.src_row, batches_invoiced=int(newer.batch_no.nunique()))] if len(newer) else [])})
    frozen.sort(key=lambda x: x["last_pick_day"])
    # 2. SKUs at zero here, and the C&Fs holding more than the contract's two months
    allc = sn[sn.snapshot_date == as_of].groupby(["cnf_code", "sku_code"]).agg(qty=("qty_on_hand_packs", "sum"), outward=("avg_monthly_outward_packs", "max"), rows=("src_row", list)).reset_index()
    mine = allc[allc.cnf_code == cnf_code]
    short = []
    for r in mine[mine.qty == 0].itertuples():
        others = allc[(allc.sku_code == r.sku_code) & (allc.cnf_code != cnf_code) & (allc.outward > 0)]
        others = others.assign(spare=(others.qty - C.TOP_UP_MONTHS * others.outward).clip(lower=0), cover=others.qty / others.outward)
        best = others.sort_values("spare", ascending=False).head(1)
        item = {"sku_code": r.sku_code, "product": sk.loc[r.sku_code].product_description, "monthly_outward_packs": int(r.outward),
                "evidence": [D.ev("cnf_stock_snapshot", r.rows, qty_on_hand_packs=0)]}
        if len(best) and best.iloc[0].spare > 0:
            b = best.iloc[0]
            item.update(recommendation="REQUEST RETURN TO CDC", clause=C.CLAUSES["return_cdc"], source_cnf=b.cnf_code, spare_packs=int(b.spare),
                        reason=f"{b.cnf_code} holds {b.cover:.1f} months of cover; {int(b.spare):,} packs are above the {C.TOP_UP_MONTHS:.0f}-month norm. A return to the CDC takes up to {C.RETURN_TO_CDC_DAYS} days.")
            item["evidence"].append(D.ev("cnf_stock_snapshot", b.rows, cnf_code=b.cnf_code, qty_on_hand_packs=int(b.qty), avg_monthly_outward_packs=int(b.outward)))
        else:
            item.update(recommendation="NEEDS A PERSON", clause=C.CLAUSES["return_cdc"], reason="No other C&F holds more than two months of cover. Ask Demand Planning about CDC stock.")
        short.append(item)
    val = float((here.qty_on_hand_packs * here.sku_code.map(sk.pts_inr)).sum()); out = float((mine.outward * mine.sku_code.map(sk.pts_inr)).sum())
    return {"view": "stock", "found": True, "cnf_code": cnf_code, "city": here.cnf_city.iloc[0], "as_of": str(pd.Timestamp(as_of).date()),
            "decided_by": "Regional Distribution Manager requests; Head of Supply Chain approves a return to the CDC (SC-AGR-CF-003 Sch 2 §2.5)",
            "summary": {"stock_value_inr": round(val), "months_of_cover": round(val / out, 1) if out else None, "skus_at_zero": len(short), "skus_total": int(mine.sku_code.nunique()),
                        "frozen_lots": len(frozen), "frozen_value_inr": sum(f["value_inr"] for f in frozen)},
            "frozen_lots": frozen, "zero_stock": short}
