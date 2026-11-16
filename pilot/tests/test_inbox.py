"""GET /api/inbox: every mailbox email re-checked from its stored reading, with no model call. No key needed."""
import csv
from datetime import date, timedelta
from pathlib import Path

from fastapi.testclient import TestClient

import app as A
import config as C
from agent import data as D, graph as G, inbox as I, rules as R
from app import app
from tests.test_graph import no_model
from tests.test_trace import Recorder, tracing_on

CHECK_SET = Path(__file__).resolve().parent.parent / "checks" / "check_set.csv"


def test_inbox_has_a_row_for_each_of_the_30_emails_and_calls_no_model(monkeypatch):
    tried = no_model(monkeypatch)
    out = TestClient(app).get("/api/inbox").json()
    assert len(out["rows"]) == 30 and [r["email_id"] for r in out["rows"]] == [e["email_id"] for e in D.emails()]
    assert tried == [] and out["cost"]["model_calls"] == 0 and out["cost"]["tokens"] == 0
    assert all(r["kind"] and (r["recommendation"] or r["status_answer"]) for r in out["rows"])   # every email has a stored reading


def test_inbox_agrees_with_every_email_in_the_check_set(monkeypatch):
    """The T1-02 done-test: the hand-agreed answer for every email row of checks/check_set.csv."""
    no_model(monkeypatch)
    rows = {r["email_id"]: r for r in I.inbox()["rows"]}
    expected = [r for r in csv.DictReader(open(CHECK_SET)) if r["kind"] == "email"]
    assert len(expected) == 18
    assert {r["id"]: rows[r["id"]]["recommendation"] for r in expected} == {r["id"]: r["expected"] for r in expected}


def test_credit_note_due_only_where_a_credit_note_may_still_be_raised(monkeypatch):
    """D2: APPROVE or NEEDS A PERSON claims and resubmissions only; received + 30 days (§5.6), or the original's register date."""
    no_model(monkeypatch)
    rows = {r["email_id"]: r for r in I.inbox()["rows"]}
    for r in rows.values():
        if r["kind"] not in ("claim", "resubmission") or r["recommendation"] not in ("APPROVE", "NEEDS A PERSON"):
            assert r["credit_note_due"] is None and r["credit_note_clause"] is None
        elif r["email_id"] != "EML-020":
            assert r["credit_note_due"] == str(date.fromisoformat(r["received_date"]) + timedelta(days=C.CN_DAYS))
            assert r["credit_note_clause"] == "CO-POL-014 §5.6"
    assert rows["EML-022"]["received_date"] == "2026-10-01" and rows["EML-022"]["credit_note_due"] == "2026-10-31"   # day 30 is 31 Oct
    assert rows["EML-010"]["recommendation"] == "REJECT" and rows["EML-010"]["credit_note_due"] is None
    assert rows["EML-019"]["credit_note_due"] is None                       # original CLM-2607-02943 already credited
    # EML-020 chases CLM-2605-02926, received 22-09-2026 in the register (expiry_claims.csv line 4477): due 30 days after that
    assert D.claim("CLM-2605-02926")["src_row"] == 4477 and str(D.claim("CLM-2605-02926")["claim_date"].date()) == "2026-09-22"
    assert rows["EML-020"]["credit_note_due"] == "2026-10-22"


def test_a_status_query_shows_the_register_answer_not_a_recommendation(monkeypatch):
    """D1: the register claim's own checks are not the email's recommendation; the row answers the question instead."""
    no_model(monkeypatch)
    rows = {r["email_id"]: r for r in I.inbox()["rows"]}
    queries = [r for r in rows.values() if r["kind"] == "status query"]
    assert sorted(r["email_id"] for r in queries) == ["EML-023", "EML-024", "EML-025", "EML-026", "EML-027"]
    assert all(r["recommendation"] != "APPROVE" and r["deciding_check"] != "All checks met" and r["credit_note_due"] is None for r in queries)
    a = rows["EML-025"]["status_answer"]
    assert rows["EML-025"]["recommendation"] is None and a["claim_no"] == "CLM-2608-02345" and a["source"]["rows"] == [4243]
    assert a["register_status"] == "Pending" and a["received_in_register"] == "2026-08-25" and a["credit_note_due"] == "2026-09-24"
    assert a["measured_at"] == str(C.DATA_AS_OF) and a["past_due"] is True and a["days_past_due"] == 6
    assert rows["EML-025"]["deciding_check"] == "Status query: pending, 6 days past §5.6" and rows["EML-025"]["deciding_clause"] == "CO-POL-014 §5.6"
    assert rows["EML-025"]["value_inr"] is None and rows["EML-025"]["value_note"] == "The register has no claim value for CLM-2608-02345."   # blank in row 4243
    a = rows["EML-023"]["status_answer"]
    assert a["claim_no"] == "CLM-2608-02444" and a["source"]["rows"] == [4194] and a["days_past_due"] == 14
    assert rows["EML-023"]["value_inr"] == 21859.6 and rows["EML-023"]["value_source"] == {"file": "expiry_claims.csv", "rows": [4194], "how": "the claim's value in the claims register"}
    a = rows["EML-024"]["status_answer"]                                    # register date 03-09-2026, row 4314: due 03 Oct, after the data date
    assert a["source"]["rows"] == [4314] and a["received_in_register"] == "2026-09-03" and a["credit_note_due"] == "2026-10-03"
    assert a["past_due"] is False and a["days_past_due"] == 0 and rows["EML-024"]["deciding_check"] == "Status query: pending, within §5.6 (due 03 Oct 2026)"
    assert rows["EML-026"]["status_answer"] is None and rows["EML-026"]["deciding_check"] == "No claim number"
    assert rows["EML-027"]["status_answer"] is None and rows["EML-027"]["deciding_check"] == "Claim not in register"


def test_status_answer_for_a_credited_claim_and_the_limit_boundary():
    out = {"register_status": "Credited", "claim_no": "CLM-X", "claim_date": "2026-08-01", "credit_note_no": "CN/1", "credit_note_date": "2026-08-31",
           "source": {"rows": [9]}}
    a = I.status_answer(out)                                                # day 30 exactly: within the limit
    assert a["credit_note_due"] == "2026-08-31" and a["past_due"] is False and a["said"] == "Status query: credited CN/1 on 31 Aug 2026"
    assert I.status_answer({**out, "credit_note_date": "2026-09-01"})["days_past_due"] == 1
    assert I.status_answer({**out, "register_status": "Rejected", "credit_note_no": None, "credit_note_date": None})["past_due"] is None
    assert I.status_answer({"recommendation": "NOT FOUND"}) is None


def test_deciding_check_names_the_first_check_behind_the_recommendation(monkeypatch):
    no_model(monkeypatch)
    rows = {r["email_id"]: r for r in I.inbox()["rows"]}
    assert rows["EML-010"]["deciding_check"] == "Claim window" and rows["EML-010"]["deciding_clause"] == "CO-POL-014 §5.2"
    assert rows["EML-013"]["deciding_check"] == "Possible duplicate"
    assert rows["EML-027"]["deciding_check"] == "Claim not in register" and rows["EML-028"]["deciding_check"] == "Not a claim"
    assert all(r["deciding_check"] == "All checks met" for r in rows.values() if r["recommendation"] == "APPROVE")
    assert I.deciding_check({"recommendation": "NEEDS A PERSON", "form": {"kind": "error"}, "lines": []}) == ("Email not read", None)


def test_inbox_value_is_the_email_total_with_its_sku_master_rows(monkeypatch):
    no_model(monkeypatch)
    rows = {r["email_id"]: r for r in I.inbox()["rows"]}
    v = rows["EML-010"]                                                     # 66 packs of PFL1004
    assert v["value_inr"] == round(66 * float(D.sku("PFL1004")["pts_inr"]), 2) and v["value_note"] is None
    assert v["value_source"]["file"] == "sku_master.csv" and v["value_source"]["rows"] == [D.sku("PFL1004")["src_row"]]
    assert rows["EML-028"]["value_inr"] is None and rows["EML-028"]["value_source"] is None


def test_inbox_value_is_what_the_email_claims_with_a_note_when_the_checked_amount_differs(monkeypatch):
    """D3/D5: packs as read x PTS whatever the rule outcome; the line value from the value check stays as it was."""
    no_model(monkeypatch)
    rows = {r["email_id"]: r for r in I.inbox()["rows"]}
    assert float(D.sku("PFL1203")["pts_inr"]) == 74.6 and rows["EML-021"]["value_inr"] == round(79 * 74.6, 2) == 5893.4
    assert rows["EML-021"]["value_note"] == "76 packs already credited under CLM-2608-02250; 3 extra packs checked as new (₹223.80)."
    assert rows["EML-021"]["value_source"]["how"] == "what the email claims: packs as read from the email x PTS"
    assert rows["EML-019"]["value_inr"] == 17448.2 == round(206 * float(D.sku("PFL1303")["pts_inr"]), 2)
    assert "already credited under CLM-2607-02943" in rows["EML-019"]["value_note"]
    assert rows["EML-013"]["value_inr"] == 4684.8 and rows["EML-013"]["value_note"].startswith("Line 2 repeats an earlier line (batch L2430266, 61 packs)")
    assert rows["EML-011"]["value_note"].startswith("Line 1 was not valued by the checks")   # stockist not confirmed
    assert rows["EML-022"]["value_note"] is None and rows["EML-020"]["value_note"] is None


def test_the_line_value_on_the_review_screen_is_still_the_checked_one(monkeypatch):
    no_model(monkeypatch)
    email = next(e for e in D.emails() if e["email_id"] == "EML-021")
    out = G.run(view="email", email=email, stored_form=D.readings()["EML-021"]["form"], template_only=True)
    assert out["lines"][0]["value_inr"] == 223.8 and out["value_inr"] == 223.8   # only the 3 extra packs were valued by the checks


RECOMMENDATIONS = {   # every inbox row; only EML-023/024/025 (status queries found in the register) moved, to None (D1)
    "EML-001": "APPROVE", "EML-002": "APPROVE", "EML-003": "NEEDS A PERSON", "EML-004": "APPROVE", "EML-005": "NEEDS A PERSON",
    "EML-006": "NEEDS A PERSON", "EML-007": "NEEDS A PERSON", "EML-008": "NEEDS A PERSON", "EML-009": "REJECT", "EML-010": "REJECT",
    "EML-011": "NEEDS A PERSON", "EML-012": "APPROVE", "EML-013": "NEEDS A PERSON", "EML-014": "REJECT", "EML-015": "REJECT",
    "EML-016": "NEEDS A PERSON", "EML-017": "REJECT", "EML-018": "NEEDS A PERSON", "EML-019": "REJECT", "EML-020": "NEEDS A PERSON",
    "EML-021": "REJECT", "EML-022": "APPROVE", "EML-023": None, "EML-024": None, "EML-025": None, "EML-026": "NEEDS A PERSON",
    "EML-027": "NOT FOUND", "EML-028": "NOT A CLAIM", "EML-029": "NOT A CLAIM", "EML-030": "NOT A CLAIM"}


def test_every_inbox_recommendation_is_pinned(monkeypatch):
    no_model(monkeypatch)
    assert {r["email_id"]: r["recommendation"] for r in I.inbox()["rows"]} == RECOMMENDATIONS


def test_a_request_that_raises_gives_an_error_row_and_the_others_still_run(monkeypatch):
    no_model(monkeypatch)
    real = R.check_claim_line

    def breaks_on_eml_010(line):
        if line.get("batch_no") == "E2400458":
            raise ValueError("broken on purpose")
        return real(line)
    monkeypatch.setattr(R, "check_claim_line", breaks_on_eml_010)
    ran = G.run_many([{"view": "email", "email": e, "stored_form": D.readings()[e["email_id"]]["form"], "template_only": True}
                      for e in D.emails() if e["email_id"] in ("EML-009", "EML-010")])
    assert ran["results"][1] == {"error": "ValueError: broken on purpose"} and ran["results"][0]["recommendation"] == "REJECT"
    rows = {r["email_id"]: r for r in I.inbox()["rows"]}
    assert rows["EML-010"]["recommendation"] is None and rows["EML-010"]["note"] == "The checks could not run on the stored reading: ValueError: broken on purpose"
    assert rows["EML-010"]["kind"] is None and rows["EML-010"]["value_inr"] is None and rows["EML-009"]["recommendation"] == "REJECT"


def test_an_email_with_no_stored_reading_gets_a_row_with_a_note_not_an_error(monkeypatch):
    no_model(monkeypatch)
    stored = D.readings()
    stored.pop("EML-010")
    monkeypatch.setattr(D, "readings", lambda: stored)
    rows = {r["email_id"]: r for r in TestClient(app).get("/api/inbox").json()["rows"]}
    assert len(rows) == 30 and rows["EML-010"]["recommendation"] is None and "No stored reading" in rows["EML-010"]["note"]
    assert rows["EML-009"]["recommendation"] == "REJECT"


def test_demo_headers_reach_the_inbox_as_user_and_session(monkeypatch):
    seen = []
    monkeypatch.setattr(A.I, "inbox", lambda **kw: seen.append(kw) or {"rows": []})
    TestClient(app).get("/api/inbox", headers={"X-Demo-User": "claims-exec", "X-Session-Id": "s-1"})
    TestClient(app).get("/api/inbox", headers={"X-Demo-User": "a b"})
    assert seen == [{"user_id": "claims-exec", "session_id": "s-1"}, {"user_id": None, "session_id": None}]


def test_inbox_is_one_trace_with_each_email_inside_it(monkeypatch):
    no_model(monkeypatch)
    rec = Recorder()
    tracing_on(monkeypatch, rec)
    out = I.inbox(user_id="u1", session_id="s1")
    assert len(rec.roots) == 1 and len(out["rows"]) == 30
    run_id, name, tags, meta = rec.roots[0]
    assert str(run_id) == out["trace"]["id"] and name == "claims-inbox" and tags == ["inbox"] and meta["thread_id"] == "s1"
    assert rec.nodes.count("use_stored_form") == 30 and "read_email" not in rec.nodes


def test_a_failing_tracer_does_not_change_the_inbox(monkeypatch):
    from tests.test_trace import Breaks
    no_model(monkeypatch)
    plain = I.inbox()["rows"]
    tracing_on(monkeypatch, Breaks())
    assert I.inbox()["rows"] == plain


def test_inbox_summary_counts_both_tabs_and_totals_the_claimed_values(monkeypatch):
    """T1-04: the screen shows these numbers as they come; it computes no money. Claims tab = claim or resubmission."""
    no_model(monkeypatch)
    out = TestClient(app).get("/api/inbox").json()
    s, rows = out["summary"], out["rows"]
    claims = [r for r in rows if r["kind"] in ("claim", "resubmission")]
    assert s["claims"]["rows"] == 22 and s["claims"]["by_recommendation"] == {"APPROVE": 5, "NEEDS A PERSON": 10, "REJECT": 7}
    assert s["claims"]["with_value"] == 17 and s["claims"]["without_value"] == 5
    assert sorted(r["email_id"] for r in claims if r["value_inr"] is None) == ["EML-006", "EML-007", "EML-008", "EML-016", "EML-018"]
    assert s["claims"]["value_inr"] == round(sum(r["value_inr"] for r in claims if r["value_inr"] is not None), 2) == 483134.0
    assert s["other"] == {"rows": 8, "by_kind": {"status query": 5, "not a claim": 3}}
    assert s["claims"]["rows"] + s["other"]["rows"] == 30


def test_summary_puts_an_unchecked_row_in_the_other_tab_and_totals_nothing_when_there_is_no_value():
    """Boundary: no rows gives a zero total with nothing missing; a row with no kind (no reading, or the checks raised)
    is counted in the other tab as "not checked", never as a claim; a claim with no recommendation counts as NOT CHECKED."""
    empty = I.summary([])
    assert empty["claims"]["rows"] == 0 and empty["claims"]["value_inr"] == 0 and empty["claims"]["without_value"] == 0
    assert empty["other"] == {"rows": 0, "by_kind": {}}
    base = {"kind": None, "recommendation": None, "value_inr": None}
    s = I.summary([base, {**base, "kind": "claim"}, {**base, "kind": "resubmission", "recommendation": "APPROVE", "value_inr": 100.0}])
    assert s["other"] == {"rows": 1, "by_kind": {"not checked": 1}}
    assert s["claims"]["by_recommendation"] == {"NOT CHECKED": 1, "APPROVE": 1}
    assert s["claims"]["value_inr"] == 100.0 and s["claims"]["with_value"] == 1 and s["claims"]["without_value"] == 1
