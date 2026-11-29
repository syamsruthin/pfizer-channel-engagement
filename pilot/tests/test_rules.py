"""One test per rule, at, just inside and just outside each limit. No model, no API key."""
from datetime import date, timedelta

import pandas as pd
import pytest

import config as C
from agent import data as D, rules as R

EXP = date(2026, 9, 30)


def test_window_last_day_after_expiry_passes_and_next_day_fails():
    assert R.check_window(EXP, EXP + timedelta(days=C.EXPIRED_DAYS_AFTER))["status"] == "pass"
    assert R.check_window(EXP, EXP + timedelta(days=C.EXPIRED_DAYS_AFTER + 1))["status"] == "fail"


def test_window_first_day_before_expiry_passes_and_day_before_fails():
    assert R.check_window(EXP, EXP - timedelta(days=C.NEAR_EXPIRY_DAYS_BEFORE))["status"] == "pass"
    assert R.check_window(EXP, EXP - timedelta(days=C.NEAR_EXPIRY_DAYS_BEFORE + 1))["status"] == "fail"


def test_window_names_near_expiry_and_expired():
    assert "Near expiry" in R.check_window(EXP, EXP)["message"]
    assert "Expired" in R.check_window(EXP, EXP + timedelta(days=1))["message"]


def test_near_expiry_pass_message_ends_the_window_on_the_expiry_date():
    m = R.check_window(EXP, EXP - timedelta(days=10), "Near expiry")["message"]
    assert "near-expiry window 02 Jul 2026 to 30 Sep 2026" in m
    assert f"{C.NEAR_EXPIRY_DAYS_BEFORE} days before expiry up to the expiry date" in m
    assert "29 Dec 2026" not in m                                   # expiry + 90 belongs to the Expired window only


def test_expired_pass_message_starts_at_expiry():
    m = R.check_window(EXP, EXP + timedelta(days=10), "Expired")["message"]
    assert m.startswith("Expired:") and "expired window 30 Sep 2026 to 29 Dec 2026" in m


def test_near_expiry_type_after_expiry_needs_a_person_at_expiry_passes_past_90_fails():
    after = R.check_window(EXP, EXP + timedelta(days=1), "Near expiry")
    assert after["status"] == "person"
    assert "Claimed as Near expiry" in after["message"] and "1 day after expiry (30 Sep 2026)" in after["message"] and "29 Dec 2026" in after["message"]
    assert R.check_window(EXP, EXP, "Near expiry")["status"] == "pass"
    assert R.check_window(EXP, EXP + timedelta(days=C.EXPIRED_DAYS_AFTER + 1), "Near expiry")["status"] == "fail"


def test_expired_type_before_expiry_needs_a_person_at_expiry_passes():
    before = R.check_window(EXP, EXP - timedelta(days=1), "Expired")
    assert before["status"] == "person"
    assert "Claimed as Expired" in before["message"] and "expired window opens on 30 Sep 2026" in before["message"]
    assert R.check_window(EXP, EXP, "Expired")["status"] == "pass"
    assert R.check_window(EXP, EXP - timedelta(days=C.NEAR_EXPIRY_DAYS_BEFORE + 1), "Expired")["status"] == "fail"


def test_mismatched_type_at_the_90_day_edges_still_needs_a_person():
    assert R.check_window(EXP, EXP + timedelta(days=C.EXPIRED_DAYS_AFTER), "Near expiry")["status"] == "person"
    assert R.check_window(EXP, EXP - timedelta(days=C.NEAR_EXPIRY_DAYS_BEFORE), "Expired")["status"] == "person"


def test_expiry_day_keeps_the_expired_type_and_otherwise_says_near_expiry():
    assert R.check_window(EXP, EXP, "Expired")["message"].startswith("Expired: claim date 30 Sep 2026 is inside the expired window 30 Sep 2026 to 29 Dec 2026")
    assert R.check_window(EXP, EXP, "Near expiry")["message"].startswith("Near expiry:")
    assert R.check_window(EXP, EXP, None)["message"].startswith("Near expiry:")


def test_typed_fail_names_its_own_window_and_the_hard_limit():
    late = R.check_window(EXP, EXP + timedelta(days=C.EXPIRED_DAYS_AFTER + 1), "Near expiry")
    assert late["status"] == "fail" and "91 days after expiry (30 Sep 2026)" in late["message"]
    assert "near-expiry window closed on 30 Sep 2026" in late["message"]
    assert f"no claim is accepted more than {C.EXPIRED_DAYS_AFTER} days after expiry (29 Dec 2026)" in late["message"]
    early = R.check_window(EXP, EXP - timedelta(days=C.NEAR_EXPIRY_DAYS_BEFORE + 1), "Expired")
    assert early["status"] == "fail" and "expired window opens on 30 Sep 2026" in early["message"]
    untyped = R.check_window(EXP, EXP + timedelta(days=C.EXPIRED_DAYS_AFTER + 1))["message"]
    assert untyped.endswith("The window closed on 29 Dec 2026.")       # no type: the wording is unchanged


def test_window_messages_say_1_day_not_1_days():
    m = R.check_window(EXP, EXP - timedelta(days=1), "Expired")["message"]
    assert "1 day before expiry" in m and "1 days" not in m


def test_no_claim_type_takes_the_kind_from_the_date():
    r = R.check_window(EXP, EXP + timedelta(days=1), None)
    assert r["status"] == "pass" and r["message"].startswith("Expired:")


def test_register_claim_window_is_its_own_type_window():
    # CLM-2607-02627: Near expiry, dated 29 Jul 2026, batch K2440124 expires 30 Sep 2026.
    res = R.check_claim_line(R.register_claim_line("CLM-2607-02627"))
    w = next(c for c in res["checks"] if c["check"] == "window")
    assert w["status"] == "pass" and "02 Jul 2026 to 30 Sep 2026" in w["message"]


def test_register_near_expiry_claim_dated_after_expiry_needs_a_person():
    # CLM-2604-01611: typed Near expiry, dated 17 Sep 2026, expiry 30 Jun 2026 (79 days after). APPROVE before this rule.
    line = R.register_claim_line("CLM-2604-01611")
    assert line["claim_type"] == "Near expiry" and str(line["claim_date"]) == "2026-09-17"
    res = R.check_claim_line(line)
    w = next(c for c in res["checks"] if c["check"] == "window")
    assert w["status"] == "person" and "79 days after expiry (30 Jun 2026)" in w["message"]
    assert res["recommendation"] == "NEEDS A PERSON"


def test_register_near_expiry_claim_dated_exactly_90_days_after_expiry_needs_a_person():
    # CLM-2605-02499 (expiry_claims.csv line 4505): typed Near expiry, dated 28 Sep 2026, expiry 30 Jun 2026: the last day before the hard limit.
    line = R.register_claim_line("CLM-2605-02499")
    assert line["register"]["rows"] == [4505]
    res = R.check_claim_line(line)
    w = next(c for c in res["checks"] if c["check"] == "window")
    assert w["status"] == "person" and "90 days after expiry (30 Jun 2026)" in w["message"]
    assert res["recommendation"] == "NEEDS A PERSON"


def test_invoice_format_is_normalised_but_digits_never_change():
    assert R.normalise_invoice("inv-s02-2510-053444") == "INV/S02/2510/053444"
    assert R.normalise_invoice(" INV/N01/2412/022066 ") == "INV/N01/2412/022066"
    assert R.normalise_invoice(None) == ""


@pytest.mark.parametrize("written, sales_row", [          # the register's mixed form, one per region (expiry_claims.csv lines 1243, 572, 359, 1131)
    ("INV-N02/2405/003265", 4844), ("INV-S02/2410/018699", 20267), ("INV-E01/2409/014615", 15047), ("INV-W01/2405/004097", 4539)])
def test_mixed_dash_and_slash_invoice_ref_is_normalised_to_the_slash_form(written, sales_row):
    ref = R.normalise_invoice(written)
    assert ref == written.replace("-", "/")
    assert list(D.invoice_lines(ref).src_row) == [sales_row]


def test_invoice_normalising_changes_separators_and_case_only():
    assert R.normalise_invoice("inv-s01/2502/029606") == "INV/S01/2502/029606"
    assert R.normalise_invoice("INV/S01-2502-029606") == "INV/S01/2502/029606"     # either separator in any position
    assert R.normalise_invoice("INV-S01/2502/29606") == "INV/S01/2502/29606"       # a missing digit is never padded back
    assert R.normalise_invoice("INV-S1/2502/029606") == "INV-S1/2502/029606"       # not the invoice pattern: left as written
    res = R.check_invoice("INV-S01/2502/29606", "STK0102", "G2420385", date(2026, 8, 20))
    assert res["status"] == "not_found" and "INV/S01/2502/29606" in res["message"]


def test_register_claim_with_mixed_invoice_ref_finds_its_invoice():
    # CLM-2608-02250 (expiry_claims.csv line 4212) quotes INV-S01/2502/029606; primary_sales.csv line 30072 is INV/S01/2502/029606,
    # STK0102, batch G2420385, 533 packs. Before the fix the invoice check said "not in the sales extract" and the claim needed a person.
    line = R.register_claim_line("CLM-2608-02250")
    assert line["register"]["rows"] == [4212] and line["invoice_ref"] == "INV-S01/2502/029606"
    res = R.check_claim_line(line)
    inv = next(c for c in res["checks"] if c["check"] == "invoice")
    assert inv["status"] == "pass" and inv["evidence"][0]["rows"] == [30072] and inv["evidence"][0]["values"]["packs"] == 533
    assert res["recommendation"] == "APPROVE"


def test_transit_claim_with_mixed_invoice_ref_is_dated_against_its_invoice():
    # CLM-2507-04182 (line 1698), Short supply, quotes INV-.../... : claimed exactly 7 days after the invoice of 28 Jun 2025.
    res = R.check_claim_line(R.register_claim_line("CLM-2507-04182"))
    w = next(c for c in res["checks"] if c["check"] == "window")
    assert w["status"] == "pass" and "7 day(s) after the invoice of 28 Jun 2025" in w["message"]


def test_unknown_batch_is_not_found_never_guessed():
    check, b = R.check_batch("K23O0830", None, None)      # letter O typed for a zero (EML-007)
    assert check["status"] == "not_found" and b is None


def test_batch_from_another_product_needs_a_person():
    check, _ = R.check_batch("F2440122", "PFL1001", None)  # this batch is PFL1401
    assert check["status"] == "person"


def test_claimed_expiry_that_differs_from_master_is_noted_and_master_wins():
    check, b = R.check_batch("K2410413", "PFL1104", "2027-03-31")   # EML-012 claims Mar 2027
    assert check["status"] == "note" and f"{b['expiry_date']:%Y-%m}" == "2026-09"


def test_unknown_stockist_needs_a_person():
    assert R.check_stockist(None)["status"] == "person"
    assert R.check_stockist("STK9999")["status"] == "person"
    assert R.check_stockist("stk0025 ")["status"] == "pass"


def test_repeat_same_quantity_is_flagged_as_possible_duplicate():
    # expiry_claims.csv rows 3269 and 3596: STK0025, F2440122, 272 packs, credited twice
    check = R.check_repeat("STK0025", "F2440122", 272)
    assert check["status"] == "person" and "CLM-2605-04488" in check["evidence"][0]["values"]["claim_nos"]


def test_repeat_different_quantity_is_only_a_note():
    assert R.check_repeat("STK0025", "F2440122", 5)["status"] == "note"


def test_quantity_at_limit_passes_and_one_over_fails():
    b = R.D.batch("F2440122")                      # 2,457 packs supplied to STK0025, 544 already claimed
    left = 2457 - 544
    assert R.check_quantity("STK0025", b, left)["status"] == "pass"
    over = R.check_quantity("STK0025", b, left + 1)
    assert over["status"] == "fail" and f"At most {left}" in over["message"]


def test_batch_never_invoiced_to_stockist_fails():
    # H2510160 was made Aug 2025, inside the sales extract, and never billed to STK0001
    assert R.check_quantity("STK0001", R.D.batch("H2510160"), 10)["status"] == "fail"


def test_missing_invoice_goes_to_a_person_after_ledger_route_and_fails_before():
    assert R.check_invoice(None, "STK0025", "F2440122", C.LEDGER_ROUTE_FROM)["status"] == "person"
    assert R.check_invoice("", "STK0025", "F2440122", C.LEDGER_ROUTE_FROM - timedelta(days=1))["status"] == "fail"


def test_invoice_must_carry_this_batch_for_this_stockist():
    assert R.check_invoice("INV/N01/2412/022066", "STK0025", "F2440122", date(2026, 3, 20))["status"] == "pass"
    assert R.check_invoice("INV/N01/2412/022066", "STK0026", "F2440122", date(2026, 3, 20))["status"] == "fail"
    assert R.check_invoice("INV/N01/2412/999999", "STK0025", "F2440122", date(2026, 3, 20))["status"] == "not_found"


def test_decide_reject_beats_person_beats_approve():
    mk = lambda *s: [{"status": x} for x in s]
    assert R.decide(mk("pass", "note")) == "APPROVE"
    assert R.decide(mk("pass", "person")) == "NEEDS A PERSON"
    assert R.decide(mk("pass", "not_found")) == "NEEDS A PERSON"
    assert R.decide(mk("person", "fail")) == "REJECT"


def test_whole_line_claim_long_after_expiry_is_rejected():
    out = R.check_claim_line({"stockist_code": "STK0074", "sku_code": "PFL1004", "batch_no": "E2400458", "expiry_claimed": "2026-04-30",
                              "qty": 66, "invoice_ref": "INV/E01/2411/020064", "claim_date": date(2026, 10, 16)})   # EML-010
    assert out["recommendation"] == "REJECT"


def test_whole_line_without_batch_needs_a_person():
    out = R.check_claim_line({"stockist_code": "STK0043", "sku_code": "PFL1503", "batch_no": None, "qty": 168, "claim_date": date(2026, 10, 1)})  # EML-006
    assert out["recommendation"] == "NEEDS A PERSON"


CLAIMED = date(2026, 7, 1)


def test_settlement_credit_note_on_the_last_day_is_within_and_next_day_is_over():
    on_time = R.check_settlement("Credited", CLAIMED, CLAIMED + timedelta(days=C.CN_DAYS), 7)
    late = R.check_settlement("Credited", CLAIMED, CLAIMED + timedelta(days=C.CN_DAYS + 1), 7)
    assert on_time["status"] == late["status"] == "note" and on_time["clause"] == "CO-POL-014 §5.6"
    assert "within the limit" in on_time["message"] and "over by 1 day." in late["message"]
    assert late["evidence"][0]["file"] == "expiry_claims.csv" and late["evidence"][0]["rows"] == [7]


def test_settlement_pending_is_measured_to_the_data_date():
    within = R.check_settlement("Pending", C.DATA_AS_OF - timedelta(days=C.CN_DAYS), None, 9)
    over = R.check_settlement("Pending", C.DATA_AS_OF - timedelta(days=C.CN_DAYS + 5), None, 9)
    assert "within the limit" in within["message"] and "over by 5 days" in over["message"]
    assert f"{C.DATA_AS_OF:%d %b %Y}" in over["message"] and over["evidence"][0]["values"]["data_as_of"] == str(C.DATA_AS_OF)


def test_settlement_gives_no_check_for_rejected_or_a_missing_credit_note_date():
    assert R.check_settlement("Rejected", CLAIMED, None, 3) is None
    assert R.check_settlement("Credited", CLAIMED, None, 3) is None


# D113-D118: a line the sender calls a resubmission is matched to its original in the register (stockist AND batch).
def test_match_original_credited_same_quantity():
    case, o = R.match_original("STK0143", "A2530386", 206)            # EML-019: CLM-2607-02943, raw line 4010
    assert case == "credited" and list(o.src_row) == [4010]
    c = R.check_original(case, o, 206)
    assert c["status"] == "fail" and c["clause"] == C.CLAUSES["repeat"] and c["evidence"][0]["rows"] == [4010]
    assert c["message"] == "Already credited under CLM-2607-02943, credit note CN/S02/2609/84578 dated 05 Sep 2026. Do not raise a second credit note."


def test_match_original_pending_same_quantity():
    case, o = R.match_original("STK0143", "A2510533", 226)            # EML-020: CLM-2605-02926, raw line 4477
    assert case == "pending" and list(o.claim_no) == ["CLM-2605-02926"]
    assert R.check_original(case, o, 226)["status"] == "note"


def test_match_original_larger_smaller_and_one_pack_either_side():
    assert R.match_original("STK0102", "G2420385", 79)[0] == "larger"     # EML-021: original CLM-2608-02250 is 76 packs
    assert R.match_original("STK0102", "G2420385", 77)[0] == "larger"     # one pack more
    assert R.match_original("STK0102", "G2420385", 76)[0] == "credited"   # exactly the original
    assert R.match_original("STK0102", "G2420385", 75)[0] == "person"     # one pack fewer
    case, o = R.match_original("STK0102", "G2420385", 79)
    assert "it is treated as the same goods, so only the 3 extra packs are checked here" in R.check_original(case, o, 79)["message"]


def test_match_original_two_originals_need_a_person_naming_both():
    case, o = R.match_original("STK0025", "K2310149", 45)             # CLM-2404-04183 (45) and CLM-2502-00218 (153)
    assert case == "person" and len(o) == 2
    c = R.check_original(case, o, 45)
    assert c["status"] == "person" and "CLM-2404-04183" in c["message"] and "CLM-2502-00218" in c["message"]


def test_match_original_ignores_a_rejected_claim():
    # STK0045 / M2310526: CLM-2508-00255 Credited and CLM-2508-04431 Rejected, both 179 packs. Only the credited one counts.
    case, o = R.match_original("STK0045", "M2310526", 179)
    assert case == "credited" and list(o.claim_no) == ["CLM-2508-00255"]


def test_match_original_none_and_needs_stockist_and_batch_both():
    case, o = R.match_original("STK0043", "D2500228", 241)            # EML-022: no earlier claim
    assert case == "none" and o.empty
    assert R.check_original(case, o, 241)["message"] == f"No earlier claim for this stockist and batch in the register (which ends {C.DATA_AS_OF:%d %b %Y})."
    assert R.match_original("STK0028", "A2530386", 206)[0] == "none"   # same batch and quantity, the other Matrix Medicos: not an original


def test_value_at_pts_gives_the_number_it_prints_with_its_sku_master_row():
    v = R.value_at_pts("PFL1001", 3)                       # PTS 71.4 (sku_master.csv line 2)
    e = v["evidence"][0]
    assert e["file"] == "sku_master.csv" and e["rows"] == [2] and e["values"]["value_inr"] == 214.2
    assert v["status"] == "note" and v["message"] == "3 packs x PTS 71.4 = INR 214.20."


# POL 5.2: breakage in transit and short supply within 7 days of the invoice (C.TRANSIT_CLAIM_DAYS). Day 7 passes, day 8 fails.
INVOICE = "INV/N01/2412/022066"                 # dated 30 Dec 2024 (primary_sales.csv line 26739)
INVOICED = date(2024, 12, 30)


def test_transit_claim_on_day_7_passes_and_day_8_fails():
    on_time = R.check_transit(INVOICE, INVOICED + timedelta(days=C.TRANSIT_CLAIM_DAYS))
    late = R.check_transit(INVOICE, INVOICED + timedelta(days=C.TRANSIT_CLAIM_DAYS + 1))
    assert on_time["status"] == "pass" and on_time["clause"] == "CO-POL-014 §5.2"
    assert late["status"] == "fail" and "8 days after the invoice of 30 Dec 2024. The limit is 7 days." in late["message"]
    assert late["evidence"][0]["file"] == "primary_sales.csv" and late["evidence"][0]["rows"] == [26739]


def test_transit_without_an_invoice_on_file_needs_a_person():
    assert R.check_transit(None, INVOICED)["status"] == "person"
    assert R.check_transit("INV/N01/2412/999999", INVOICED)["status"] == "person"     # not in primary_sales


def test_transit_limit_is_read_from_config(monkeypatch):
    monkeypatch.setattr(C, "TRANSIT_CLAIM_DAYS", 3)
    assert R.check_transit(INVOICE, INVOICED + timedelta(days=3))["status"] == "pass"
    late = R.check_transit(INVOICE, INVOICED + timedelta(days=4))
    assert late["status"] == "fail" and "The limit is 3 days." in late["message"]


@pytest.mark.parametrize("claim_no, claim_type, days, status, recommendation", [
    ("CLM-2404-04177", "Breakage in transit", 3, "pass", "APPROVE"),     # expiry_claims.csv line 2
    ("CLM-2501-04375", "Breakage in transit", 7, "pass", "APPROVE"),     # line 925
    ("CLM-2404-04257", "Breakage in transit", 8, "fail", "REJECT"),      # line 6
    ("CLM-2411-04276", "Short supply", 7, "pass", "APPROVE"),            # line 660
    ("CLM-2411-04035", "Short supply", 8, "fail", "REJECT"),             # line 644
])
def test_register_transit_claims_use_the_7_day_rule_for_both_types(claim_no, claim_type, days, status, recommendation):
    line = R.register_claim_line(claim_no)
    assert line["claim_type"] == claim_type
    res = R.check_claim_line(line)
    w = next(c for c in res["checks"] if c["check"] == "window")
    assert w["status"] == status and f"{days} day" in w["message"] and "invoice" in w["message"]
    assert res["recommendation"] == recommendation


def test_transit_type_on_a_claim_line_uses_the_transit_rule_not_the_expiry_window():
    base = {"stockist_code": "STK0025", "sku_code": "PFL1401", "batch_no": "F2440122", "qty": 1, "invoice_ref": INVOICE}
    for kind in ("Breakage in transit", "Short supply"):
        late = R.check_claim_line({**base, "claim_type": kind, "claim_date": INVOICED + timedelta(days=C.TRANSIT_CLAIM_DAYS + 1)})
        w = next(c for c in late["checks"] if c["check"] == "window")
        assert w["status"] == "fail" and "after the invoice" in w["message"]
        none = R.check_claim_line({**base, "claim_type": kind, "invoice_ref": None, "claim_date": INVOICED})
        assert next(c for c in none["checks"] if c["check"] == "window")["status"] == "person"


# POL 5.5 with the data limit: primary_sales.csv starts on C.SALES_EXTRACT_START, so a batch made before it may have been
# supplied earlier, out of sight. No invoice found: made before that date -> a person; made on or after it -> fail.
def _unsupplied_batch(mfg: date) -> dict:
    return {"batch_no": "TEST-NEVER-SOLD", "mfg_date": pd.Timestamp(mfg)}       # not in primary_sales, so no supply is found


def test_quantity_with_no_supply_needs_a_person_only_for_a_batch_made_before_the_sales_extract():
    day = timedelta(days=1)
    before = R.check_quantity("STK0025", _unsupplied_batch(C.SALES_EXTRACT_START - day), 10)
    assert before["status"] == "person" and "made before the sales extract starts" in before["message"]
    assert R.check_quantity("STK0025", _unsupplied_batch(C.SALES_EXTRACT_START), 10)["status"] == "fail"
    assert R.check_quantity("STK0025", _unsupplied_batch(C.SALES_EXTRACT_START + day), 10)["status"] == "fail"


def test_quantity_extract_start_is_read_from_config(monkeypatch):
    monkeypatch.setattr(C, "SALES_EXTRACT_START", date(2025, 1, 1))
    assert R.check_quantity("STK0025", _unsupplied_batch(date(2024, 12, 31)), 10)["status"] == "person"
    assert R.check_quantity("STK0025", _unsupplied_batch(date(2025, 1, 1)), 10)["status"] == "fail"
