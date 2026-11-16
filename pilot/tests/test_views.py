"""Stock at risk: the date shown for a lot that is not moving is the LAST day it can be picked (D239).
POL 7.1 / AGR Sch 2 2.3 block stock with LESS than 60 days to expiry, so on expiry - 60 days exactly 60 remain and it can
still be picked. No key needed."""
from datetime import date

import config as C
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
