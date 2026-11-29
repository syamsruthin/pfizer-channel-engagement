"""The scheme and stock views at their limits. No key needed.
Stock at risk: the date shown for a lot that is not moving is the LAST day it can be picked (D239).
POL 7.1 / AGR Sch 2 2.3 block stock with LESS than 60 days to expiry, so on expiry - 60 days exactly 60 remain and it can
still be picked. Also: the 60% shelf-life leave-out (POL 7.1), zero stock against the two-month norm (AGR Sch 2 2.2 / 2.5)
and the not-moving threshold (a method choice in config)."""
import math
from datetime import date

import pandas as pd
import pytest

import config as C
from agent import data as D, views as V
from agent.views import stock_risk


def test_last_pick_day_is_expiry_minus_block_days_and_still_pickable():
    lots = stock_risk("CF-E01")["frozen_lots"]
    lot = next(l for l in lots if l["batch_no"] == "E2520531")
    assert lot["expiry"] == "2027-04-30" and lot["last_pick_day"] == "2027-03-01"   # 60 days before 30 Apr 2027
    assert "can be picked until 01 Mar 2027" in lot["reason"]


def test_every_frozen_lot_carries_last_pick_day_not_blocked_from():
    lots = [l for c in ("CF-E01", "CF-N01", "CF-N02", "CF-S01", "CF-S02", "CF-W01") for l in stock_risk(c).get("frozen_lots", [])]
    assert lots
    for l in lots:
        assert "blocked_from" not in l
        assert (date.fromisoformat(l["expiry"]) - date.fromisoformat(l["last_pick_day"])).days == C.BLOCK_DAYS_TO_EXPIRY
        assert "can be picked until" in l["reason"]
    assert [l["last_pick_day"] for l in stock_risk("CF-E01")["frozen_lots"]] == sorted(l["last_pick_day"] for l in stock_risk("CF-E01")["frozen_lots"])


def test_every_frozen_lot_names_the_60_day_clauses_and_its_expiry_evidence():
    """D260: the last pick day rests on POL 7.1-7.2 and AGR Sch 2 2.3, so those clauses travel with it; the FEFO clause stays the reason."""
    lots = [l for c in ("CF-E01", "CF-N01", "CF-N02", "CF-S01", "CF-S02", "CF-W01") for l in stock_risk(c).get("frozen_lots", [])]
    assert lots
    for l in lots:
        assert l["last_pick_clause"] == C.CLAUSES["block"]
        assert l["last_pick_clause"] == "CO-POL-014 §7.1–7.2; SC-AGR-CF-003 Sch 2 §2.3"   # exact: §7.2 is the "blocked, then destroyed" clause
        assert l["clause"] == C.CLAUSES["fefo"]
        snap = next(e for e in l["evidence"] if e["file"] == "cnf_stock_snapshot.csv")
        assert snap["values"]["expiry"] == l["expiry"]


# --- POL 7.1: a pair is left out when the batch that ships first has LESS than C.MIN_RSL_SHARE of its shelf life left.
def _first_batch_share(cnf: str, sku_code: str) -> float:
    """The share the view compares, worked out the same way: months left (days / 30.44) over shelf life, oldest batch first."""
    sn = D.table("cnf_stock_snapshot"); as_of = sn.snapshot_date.max()
    held = sn[(sn.snapshot_date == as_of) & (sn.cnf_code == cnf) & (sn.sku_code == sku_code) & (sn.batch_no != "")].sort_values("expiry_date")
    months = (held.iloc[0].expiry_date - as_of).days / 30.44
    return months / D.table("sku_master").set_index("sku_code").loc[sku_code].shelf_life_months


def _pair(cnf: str, sku_code: str) -> dict:
    return next(r for r in V.scheme_outlook(cnf)["rows"] if r["sku_code"] == sku_code)


@pytest.mark.parametrize("sku_code", ["PFL1201", "PFL1101"])       # CF-E01: first batch at 58% (left out) and 72% (not)
def test_pair_exactly_at_the_shelf_life_threshold_is_kept_and_just_below_is_left_out(monkeypatch, sku_code):
    share = _first_batch_share("CF-E01", sku_code)
    monkeypatch.setattr(C, "MIN_RSL_SHARE", share)                  # the first batch is exactly at the threshold
    assert _pair("CF-E01", sku_code)["recommendation"] == "NO OBJECTION ON STOCK OR SHELF LIFE"
    monkeypatch.setattr(C, "MIN_RSL_SHARE", math.nextafter(share, 1))   # the first batch is just below it
    out = _pair("CF-E01", sku_code)
    assert out["recommendation"] == "LEAVE OUT" and out["clause"] == C.CLAUSES["rsl"]


def test_shelf_life_leave_outs_are_exactly_the_stocked_pairs_below_60_percent():
    assert C.MIN_RSL_SHARE == 0.60
    s = V.scheme_outlook()
    stocked = [r for r in s["rows"] if r.get("first_batch")]
    for r in stocked:
        below = _first_batch_share(r["cnf_code"], r["sku_code"]) < 0.60
        assert (r["recommendation"] == "LEAVE OUT") == below
    no_stock = [r for r in s["rows"] if not r.get("first_batch")]
    assert all(r["recommendation"] == "LEAVE OUT" for r in no_stock)
    assert (len(no_stock), sum(r["recommendation"] == "LEAVE OUT" for r in stocked)) == (49, 6)
    assert (s["summary"]["pairs"], s["summary"]["leave_out"]) == (90, 55)


# --- Stock view on a small made-up snapshot: four month-ends, a test C&F CF-T with one SKU at zero and two lots.
ENDS = [pd.Timestamp(d) for d in ("2026-06-30", "2026-07-31", "2026-08-31", "2026-09-30")]


def _snapshot(other_qty: float, other_outward: int = 100) -> pd.DataFrame:
    rows = [  # cnf, sku, batch, month-end, qty, outward
        ("CF-T", "PFL1001", "", ENDS[3], 0, 100),                  # zero stock here
        ("CF-U", "PFL1001", "U1", ENDS[3], other_qty, other_outward),
        ("CF-V", "PFL1001", "V1", ENDS[3], 10_000, 0),              # lots of stock but no outward: never a source
    ]
    rows += [("CF-T", "PFL1002", "T3", e, q, 50) for e, q in zip(ENDS, (60, 50, 50, 50))]   # same quantity at 3 month-ends
    rows += [("CF-T", "PFL1003", "T2", e, q, 50) for e, q in zip(ENDS, (60, 45, 40, 40))]   # same quantity at 2 month-ends
    return pd.DataFrame([{"src_row": i + 2, "snapshot_date": e, "cnf_code": c, "cnf_city": "Testpur", "sku_code": s, "batch_no": b,
                          "expiry_date": pd.NaT if not b else pd.Timestamp("2027-06-30"), "qty_on_hand_packs": float(q),
                          "avg_monthly_outward_packs": o} for i, (c, s, b, e, q, o) in enumerate(rows)])


def _use_snapshot(monkeypatch, snap):
    real = D.table
    monkeypatch.setattr(D, "table", lambda name: snap if name == "cnf_stock_snapshot" else real(name))


def _zero(monkeypatch, other_qty, other_outward=100) -> dict:
    _use_snapshot(monkeypatch, _snapshot(other_qty, other_outward))
    (item,) = stock_risk("CF-T")["zero_stock"]
    return item


def test_zero_stock_boundary_at_the_two_month_norm(monkeypatch):
    # AGR Sch 2 2.2: stock is topped up to two months of outward (100 a month -> 200 packs); only packs above that are spare,
    # and spare stock moves by a return to the CDC (Sch 2 2.5). Nothing spare anywhere -> a person.
    at_norm = _zero(monkeypatch, 2 * 100)                           # exactly C.TOP_UP_MONTHS of cover: nothing spare
    assert at_norm["recommendation"] == "NEEDS A PERSON" and at_norm["clause"] == C.CLAUSES["return_cdc"]
    one_over = _zero(monkeypatch, 2 * 100 + 1)                      # one pack above the norm
    assert one_over["recommendation"] == "REQUEST RETURN TO CDC" and one_over["clause"] == C.CLAUSES["return_cdc"]
    assert (one_over["source_cnf"], one_over["spare_packs"]) == ("CF-U", 1)
    assert "2-month norm" in one_over["reason"] and f"up to {C.RETURN_TO_CDC_DAYS} days" in one_over["reason"]
    assert one_over["evidence"][1]["file"] == "cnf_stock_snapshot.csv" and one_over["evidence"][1]["values"]["cnf_code"] == "CF-U"


def test_zero_stock_a_cnf_with_no_outward_is_never_a_source(monkeypatch):
    item = _zero(monkeypatch, 5_000, other_outward=0)               # CF-U and CF-V both hold stock but ship nothing
    assert item["recommendation"] == "NEEDS A PERSON"


def test_zero_stock_norm_is_read_from_config(monkeypatch):
    monkeypatch.setattr(C, "TOP_UP_MONTHS", 1.5)                    # 150 packs is now the norm: 200 leaves 50 spare
    item = _zero(monkeypatch, 200)
    assert item["recommendation"] == "REQUEST RETURN TO CDC" and item["spare_packs"] == 50


# --- Lots not moving: the same quantity at C.FROZEN_MIN_UNCHANGED_MONTH_ENDS (3) or more month-ends in a row. A method choice.
def test_lot_unchanged_at_three_month_ends_is_listed_and_at_two_is_not(monkeypatch):
    assert C.FROZEN_MIN_UNCHANGED_MONTH_ENDS == 3
    _use_snapshot(monkeypatch, _snapshot(0))
    lots = stock_risk("CF-T")["frozen_lots"]
    assert [(l["batch_no"], l["unchanged_month_ends"]) for l in lots] == [("T3", 3)]


def test_not_moving_threshold_is_read_from_config(monkeypatch):
    _use_snapshot(monkeypatch, _snapshot(0))
    monkeypatch.setattr(C, "FROZEN_MIN_UNCHANGED_MONTH_ENDS", 2)
    assert sorted(l["batch_no"] for l in stock_risk("CF-T")["frozen_lots"]) == ["T2", "T3"]
    monkeypatch.setattr(C, "FROZEN_MIN_UNCHANGED_MONTH_ENDS", 4)
    assert stock_risk("CF-T")["frozen_lots"] == []


def test_kolkata_not_moving_lots_are_unchanged_by_the_constant(monkeypatch):
    s = stock_risk("CF-E01")["summary"]
    assert (s["frozen_lots"], s["frozen_value_inr"]) == (37, 4829770)
    monkeypatch.setattr(C, "FROZEN_MIN_UNCHANGED_MONTH_ENDS", 4)    # 17 of the 37 are unchanged at exactly 3 month-ends
    assert stock_risk("CF-E01")["summary"]["frozen_lots"] == 37 - 17


# --- Scheme window (POL Annexure B): each circular runs from the 22nd of the quarter's last month to month-end.
# The data's last scheme invoices fall on 24-30 Sep 2026, so the 21st/22nd boundary is tested on two added rows.
def _with_sales(monkeypatch, extra: list[dict]):
    real = D.table
    sales = real("primary_sales")
    rows = [{**sales.iloc[0].to_dict(), "src_row": 900000 + i, "cnf_code": "CF-E01", "sku_code": "PFL1002", "batch_no": "TEST1",
             "free_qty": 0, "scheme_code": "QS-FY27Q2-A", **r} for i, r in enumerate(extra)]
    both = pd.concat([sales, pd.DataFrame(rows).astype(sales.dtypes.to_dict())], ignore_index=True)
    monkeypatch.setattr(D, "table", lambda name: both if name == "primary_sales" else real(name))


def _scheme_packs(cnf: str, sku: str) -> int:
    return next(r for r in V.scheme_outlook(cnf)["rows"] if r["sku_code"] == sku)["last_scheme_packs"]


def test_scheme_window_starts_on_the_22nd_not_the_21st(monkeypatch):
    assert C.SCHEME_WINDOW_START_DAY == 22
    before = _scheme_packs("CF-E01", "PFL1002")
    _with_sales(monkeypatch, [{"invoice_date": pd.Timestamp("2026-09-21"), "invoiced_qty": 1000},    # outside: the day before
                              {"invoice_date": pd.Timestamp("2026-09-22"), "invoiced_qty": 7}])      # inside: the first day
    assert _scheme_packs("CF-E01", "PFL1002") == before + 7


def test_scheme_window_start_day_is_read_from_config(monkeypatch):
    sales = D.table("primary_sales")
    def raw(day):                                   # scheme packs for CF-E01 PFL1002 from that day of Sep 2026, straight from the table
        w = sales[(sales.invoice_date >= pd.Timestamp(2026, 9, day)) & sales.scheme_code.notna()
                  & (sales.cnf_code == "CF-E01") & (sales.sku_code == "PFL1002")]
        return int(w.invoiced_qty.sum() + w.free_qty.sum())
    assert _scheme_packs("CF-E01", "PFL1002") == raw(22) > raw(25) > 0
    monkeypatch.setattr(C, "SCHEME_WINDOW_START_DAY", 25)
    assert _scheme_packs("CF-E01", "PFL1002") == raw(25)


# --- Scheme tiers (POL Annexure B, circular register): Tier A as QS-FY25Q1-A, Tier B as QS-FY25Q3-B, unchanged to QS-FY27Q2.
def test_scheme_tiers_match_annexure_b():
    assert C.TIER_A == ("PFL1001", "PFL1002", "PFL1003", "PFL1101", "PFL1102", "PFL1103", "PFL1105", "PFL1202", "PFL1301", "PFL1303")
    assert C.TIER_B == ("PFL1004", "PFL1104", "PFL1201", "PFL1302", "PFL1401")
    rows = V.scheme_outlook()["rows"]
    assert len(rows) == 6 * 15
    assert {r["sku_code"] for r in rows if r["tier"] == "A"} == set(C.TIER_A)
    assert {r["sku_code"] for r in rows if r["tier"] == "B"} == set(C.TIER_B)
