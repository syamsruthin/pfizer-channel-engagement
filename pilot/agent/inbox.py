"""The claims inbox: every email in the mailbox extract, re-checked from its stored reading, one row each. No model call.

The stored readings (data/email_readings.json) are the model's raw forms. Each runs through the graph with stored_form,
so verify_form and every rule run live, in code, on today's rules; the note is the template (template_only).
A row only reads the graph's result; it never changes a recommendation, except that a status query answers with the
register's facts instead of one (see status_answer).
"""
from datetime import date, datetime, timedelta

import config as C
from agent import data as D, graph as G, rules as R

KINDS = {"claim": "claim", "resubmission": "resubmission", "status_query": "status query", "other": "not a claim", "error": "reader failed"}
CLAIM_KINDS = ("claim", "resubmission")                     # the kinds a credit note can be due on
OPEN = ("APPROVE", "NEEDS A PERSON")                        # a credit note may still be raised on these; not on REJECT
PLAIN_NAMES = {"party": "Stockist", "batch": "Batch", "window": "Claim window", "quantity": "Quantity", "repeat": "Possible duplicate",
               "invoice": "Invoice", "ledger": "No invoice quoted", "original": "Earlier claim"}   # check id -> a few words for the row
WANTED = {"REJECT": ("fail",), "NEEDS A PERSON": ("person", "not_found")}


def deciding_check(out: dict) -> tuple[str, str | None]:
    """The check that set the recommendation, in a few words, and its clause: the first failing check for REJECT,
    the first needs-a-person or not-found check for NEEDS A PERSON. Results with no lines say why there were none."""
    rec, kind = out.get("recommendation"), (out.get("form") or {}).get("kind")
    if rec == "APPROVE":
        return "All checks met", None
    for line in out.get("lines", []):
        for c in line["checks"]:
            if c["status"] in WANTED.get(rec, ()):
                return PLAIN_NAMES.get(c["check"], c["check"]), c["clause"] or None
    if kind == "error":
        return "Email not read", None
    if rec == "NOT A CLAIM":
        return "Not a claim", None
    if rec == "NOT FOUND":
        return "Claim not in register", None
    return ("No claim number" if kind == "status_query" else "No line to check"), None


def status_answer(out: dict) -> dict | None:
    """A status query whose claim is in the register: what the register says, and its wait against POL 5.6.
    Receipt is the register's claim date (as in rules.check_settlement); the credit note is due CN_DAYS later. Pending is measured
    at C.DATA_AS_OF, the stated date of the extracts; Credited at the credit note date. None if the claim is not in the register."""
    if not out.get("register_status"):
        return None
    status, received = out["register_status"], date.fromisoformat(out["claim_date"])
    due = received + timedelta(days=C.CN_DAYS)
    at = C.DATA_AS_OF if status == "Pending" else (date.fromisoformat(out["credit_note_date"]) if out.get("credit_note_date") else None)
    over = (at - due).days if at else None                    # None: rejected, or credited with no credit note date (no date is guessed)
    if status == "Pending":
        said = f"pending, {over} days past §5.6" if over > 0 else f"pending, within §5.6 (due {due:%d %b %Y})"
    elif status == "Credited":
        said = f"credited {out.get('credit_note_no') or '(no credit note number)'}" + (f" on {at:%d %b %Y}" if at else "")
    else:
        said = status.lower()
    return {"claim_no": out["claim_no"], "register_status": status, "credit_note_no": out.get("credit_note_no"),
            "credit_note_date": out.get("credit_note_date"), "received_in_register": str(received), "credit_note_due": str(due),
            "measured_at": str(at) if at else None, "past_due": None if over is None else over > 0, "days_past_due": None if over is None else max(over, 0),
            "clause": C.CLAUSES["settlement"], "source": out["source"], "said": f"Status query: {said}"}


def credit_note_due(out: dict, received: date) -> str | None:
    """POL 5.6: within CN_DAYS of receipt. Only where a credit note may still be raised: a claim or resubmission recommended
    APPROVE or NEEDS A PERSON, with no line already credited. A line chasing a Pending original (it carries that claim's
    settlement note) was received when the original was: its register date. Any other line was received with the email."""
    if (out.get("form") or {}).get("kind") not in CLAIM_KINDS or out.get("recommendation") not in OPEN:
        return None
    if any(c["check"] == "original" and c["status"] == "fail" for i in out["lines"] for c in i["checks"]):   # already credited
        return None
    starts = []
    for i in out["lines"]:
        settled = [e["values"]["claim_date"] for c in i["checks"] if c["check"] == "settlement" for e in c["evidence"]]
        starts.append(date.fromisoformat(settled[0]) if settled else received)
    return str(min(starts) + timedelta(days=C.CN_DAYS)) if starts else None


def claimed_value(out: dict) -> tuple[float | None, list[int], list[float | None]]:
    """What the email claims: each line's packs as read x PTS, by rules.value_at_pts (the one place a value is made),
    whatever the rules said about the line. The SKU is the batch master's for the batch read. A line with no known batch,
    no quantity, or a count in outer units has no value; the total is None unless every line has one (a part-total understates)."""
    values, rows = [], []
    for i in out.get("lines", []):
        b = D.batch(i["line"].get("batch_no") or "")
        qty = i["line"].get("qty")
        if b is None or not qty or qty <= 0 or (out.get("form") or {}).get("outer_units"):
            values.append(None)
            continue
        e = R.value_at_pts(b["sku_code"], qty)["evidence"][0]
        values.append(e["values"]["value_inr"])
        rows += e["rows"]
    total = None if not values or None in values else round(sum(values), 2)
    return total, sorted(set(rows)), values


def value_note(out: dict, values: list[float | None]) -> str | None:
    """Why the amount the checks valued differs from what the email claims, line by line. None when they agree."""
    said, seen = [], set()
    for n, (i, claimed) in enumerate(zip(out.get("lines", []), values), 1):
        ln, checks = i["line"], {c["check"]: c for c in i["checks"]}
        key = (ln.get("batch_no"), ln.get("qty"))
        if key in seen and key[0]:
            said.append(f"Line {n} repeats an earlier line (batch {key[0]}, {key[1]} packs); if they are the same goods, the email counts them twice")
        elif "original" in checks and checks["original"]["status"] == "fail":
            v = checks["original"]["evidence"][0]["values"]
            said.append(f"{v['qty_claimed']} packs already credited under {v['claim_no']} (credit note {v['credit_note_no']})")
        elif "original" in checks and checks["original"]["status"] == "person":
            said.append(f"Line {n} was not valued by the checks: a person must first match it to its original claim")
        elif x := i.get("extra_only"):
            status = checks["original"]["evidence"][0]["values"]["statuses"].lower()
            said.append(f"{x['already']} packs already {status} under {x['claim_no']}; {x['extra']} extra packs checked as new (₹{i['value_inr']:,.2f})")
        elif claimed is not None and i.get("value_inr") != claimed:
            said.append(f"Line {n} was not valued by the checks (they value a line only once the stockist is confirmed)" if i.get("value_inr") is None else f"Line {n} was checked at ₹{i['value_inr']:,.2f}")
        seen.add(key)
    return "; ".join(said) + "." if said else None


def row(email: dict, out: dict | None, reading: dict | None) -> dict:
    received = datetime.strptime(email["received_date"], "%d-%m-%Y").date()
    code = (email.get("stockist_code_by_mailbox_rule") or "").strip().upper() or None
    s = D.stockist(code) if code else None
    r = {"email_id": email["email_id"], "received_date": str(received), "from_name": email["from_name"],
         "stockist_code": code, "stockist_name": s["stockist_name"] if s else None,          # the mailbox rule's code; a name match only
         "source": {"file": "claim_emails.csv", "email_id": email["email_id"]},
         "kind": None, "recommendation": None, "decided_by": None, "value_inr": None, "value_source": None, "value_note": None,
         "deciding_check": None, "deciding_clause": None, "credit_note_due": None, "credit_note_clause": None, "status_answer": None,
         "read_by": reading and reading.get("model"), "read_on": reading and reading.get("read_on"), "note": None}
    if out is None:
        return {**r, "note": "No stored reading for this email. Run scripts/read_emails.py, or open the email to read it live."}
    if "error" in out:
        return {**r, "note": f"The checks could not run on the stored reading: {out['error']}"}
    kind = (out.get("form") or {}).get("kind")
    r = {**r, "kind": KINDS.get(kind, kind), "recommendation": out["recommendation"], "decided_by": out["decided_by"]}
    answer = status_answer(out) if kind == "status_query" else None
    if answer:                                  # the register claim's own checks are not this email's recommendation (D1)
        return {**r, "recommendation": None, "status_answer": answer, "deciding_check": answer["said"], "deciding_clause": answer["clause"],
                "value_inr": out["claim_value_inr"],
                "value_note": None if out["claim_value_inr"] is not None else f"The register has no claim value for {answer['claim_no']}.",
                "value_source": {"file": "expiry_claims.csv", "rows": answer["source"]["rows"], "how": "the claim's value in the claims register"}}
    why, clause = deciding_check(out)
    total, rows, values = claimed_value(out)
    due = credit_note_due(out, received)
    return {**r, "value_inr": total, "value_note": value_note(out, values) if total is not None else None,
            "value_source": {"file": "sku_master.csv", "rows": rows, "how": "what the email claims: packs as read from the email x PTS"} if total is not None else None,
            "deciding_check": why, "deciding_clause": clause, "credit_note_due": due, "credit_note_clause": C.CLAUSES["settlement"] if due else None}


def summary(rows: list[dict]) -> dict:
    """The inbox's two tabs in numbers, so the screen computes no money. Claims: rows whose kind is claim or resubmission,
    counted by recommendation, with the total of the values they have and how many have none (that total understates).
    Other: every other row (status query, not a claim, reader failed, no reading), counted by kind."""
    claims = [r for r in rows if r["kind"] in CLAIM_KINDS]
    other = [r for r in rows if r["kind"] not in CLAIM_KINDS]
    valued = [r["value_inr"] for r in claims if r["value_inr"] is not None]
    by_rec, by_kind = {}, {}
    for r in claims:
        by_rec[r["recommendation"] or "NOT CHECKED"] = by_rec.get(r["recommendation"] or "NOT CHECKED", 0) + 1
    for r in other:
        by_kind[r["kind"] or "not checked"] = by_kind.get(r["kind"] or "not checked", 0) + 1
    return {"claims": {"rows": len(claims), "by_recommendation": by_rec, "value_inr": round(sum(valued), 2),
                       "with_value": len(valued), "without_value": len(claims) - len(valued),
                       "value_how": "sum of value_inr over the claims rows that have one (each row carries its sku_master.csv rows)"},
            "other": {"rows": len(other), "by_kind": by_kind}}


def inbox(*, user_id: str | None = None, session_id: str | None = None) -> dict:
    """One row per email in claim_emails.csv, in file order, and the summary of both tabs.
    An email with no stored reading gets a row with recommendation None."""
    emails, stored = D.emails(), D.readings()
    have = [e for e in emails if e["email_id"] in stored]
    ran = G.run_many([{"view": "email", "email": e, "stored_form": stored[e["email_id"]]["form"], "template_only": True} for e in have],
                     user_id=user_id, session_id=session_id)
    results = dict(zip((e["email_id"] for e in have), ran["results"]))
    rows = [row(e, results.get(e["email_id"]), stored.get(e["email_id"])) for e in emails]
    return {"rows": rows, "summary": summary(rows), "cost": ran["cost"], "trace": ran["trace"]}
