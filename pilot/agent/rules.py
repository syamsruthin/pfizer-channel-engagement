"""The claim rules, in plain Python. No model is involved in any decision here.

Each check returns one dict:
    {"check", "clause", "status", "message", "evidence"}
status is one of:
    pass       the rule is met
    fail       the rule is broken (a reason to reject)
    person     the data cannot settle it; a named person must look
    not_found  the record does not exist in the extracts
    note       shown to the reader, does not change the recommendation
"""
import re
from datetime import date, timedelta

import pandas as pd

import config as C
from agent import data as D


def _r(check, status, message, evidence=None, clause=None) -> dict:
    return {"check": check, "clause": clause or C.CLAUSES.get(check, ""), "status": status, "message": message, "evidence": evidence or []}


def normalise_invoice(ref: str | None) -> str:
    """'inv-s02-2510-053444' -> 'INV/S02/2510/053444'. Format only; never changes digits.
    Each of the three separators may be a dash or a slash: the register writes 217 refs as 'INV-S01/2502/029606'."""
    ref = (ref or "").strip().upper()
    return ref.replace("-", "/") if re.fullmatch(r"INV[-/][A-Z]\d{2}[-/]\d{4}[-/]\d+", ref) else ref


def check_stockist(stockist_code: str | None) -> dict:
    row = D.stockist(stockist_code) if stockist_code else None
    if row is None:
        return _r("party", "person", "The sender could not be matched to one stockist code. A credit note can only go to the stockist that was invoiced.")
    return _r("party", "pass", f"{row['stockist_code']} {row['stockist_name']}, {row['city'] or row['state']}, billed by {row['cnf_code']}.",
              [D.ev("stockist_master", row["src_row"], stockist_code=row["stockist_code"], cnf_code=row["cnf_code"])])


def check_batch(batch_no: str | None, sku_code: str | None, expiry_claimed: str | None) -> tuple[dict, dict | None]:
    """Is the batch real, is it the product named, and what is its true expiry date?"""
    if not batch_no:
        return _r("batch", "person", "No batch number was given. A claim cannot be checked without one.", clause=C.CLAUSES["invoice"]), None
    b = D.batch(batch_no)
    if b is None:
        return _r("batch", "not_found", f"Batch {batch_no} is not in the batch master. The master only covers batches made from "
                  f"{C.BATCH_MASTER_START:%b %Y}; older batches were archived, so product and expiry cannot be confirmed.", clause="Overview §5.2"), None
    e = [D.ev("batch_master", b["src_row"], batch_no=b["batch_no"], sku_code=b["sku_code"], expiry_date=str(b["expiry_date"].date()))]
    if sku_code and sku_code != b["sku_code"]:
        return _r("batch", "person", f"The claim names {sku_code} but batch {b['batch_no']} belongs to {b['sku_code']}.", e, "Overview §5.2"), b
    if expiry_claimed and expiry_claimed[:7] != f"{b['expiry_date']:%Y-%m}":
        return _r("batch", "note", f"Expiry as claimed ({expiry_claimed[:7]}) differs from the batch master ({b['expiry_date']:%Y-%m}). The batch master date is used.", e, "Overview §5.2"), b
    return _r("batch", "pass", f"Batch {b['batch_no']} is {b['sku_code']}, expiry {b['expiry_date']:%d %b %Y}.", e, "Overview §5.2"), b


def _days(n: int) -> str:
    """'1 day', '2 days'."""
    return f"{n} day" if n == 1 else f"{n} days"


def check_window(expiry: date, claim_date: date, claim_type: str | None = None) -> dict:
    """POL 5.2: Near expiry from 90 days before expiry to the expiry date; Expired from the expiry date to 90 days after.
    A claim typed for one window but dated in the other needs a person, not a reject: the date or the type may be the error."""
    opens, closes = expiry - timedelta(days=C.NEAR_EXPIRY_DAYS_BEFORE), expiry + timedelta(days=C.EXPIRED_DAYS_AFTER)
    days = (claim_date - expiry).days
    own = {"Near expiry": ("near-expiry", opens, expiry), "Expired": ("expired", expiry, closes)}.get(claim_type)   # (name, opens, closes)
    if claim_date > closes:
        said = f"Claim dated {claim_date:%d %b %Y} is {_days(days)} after expiry ({expiry:%d %b %Y}). "
        if own is None:
            return _r("window", "fail", said + f"The window closed on {closes:%d %b %Y}.")
        return _r("window", "fail", said + f"The {own[0]} window closed on {own[2]:%d %b %Y}, and no claim is accepted more than "
                  f"{C.EXPIRED_DAYS_AFTER} days after expiry ({closes:%d %b %Y}).")
    if claim_date < opens:
        said = f"Claim dated {claim_date:%d %b %Y} is {_days(-days)} before expiry ({expiry:%d %b %Y}). "
        if own is None:
            return _r("window", "fail", said + f"The window opens on {opens:%d %b %Y}.")
        return _r("window", "fail", said + f"The {own[0]} window opens on {own[1]:%d %b %Y}, and no claim is accepted earlier than "
                  f"{C.NEAR_EXPIRY_DAYS_BEFORE} days before expiry ({opens:%d %b %Y}).")
    if claim_type == "Near expiry" and days > 0:
        return _r("window", "person", f"Claimed as Near expiry, but dated {claim_date:%d %b %Y}, {_days(days)} after expiry ({expiry:%d %b %Y}). "
                  f"The near-expiry window closed on {expiry:%d %b %Y}, and §5.2 rejects a claim outside its window. "
                  f"The date falls inside the Expired window (to {closes:%d %b %Y}). Confirm the claim type and date before deciding.")
    if claim_type == "Expired" and days < 0:
        return _r("window", "person", f"Claimed as Expired, but dated {claim_date:%d %b %Y}, {_days(-days)} before expiry ({expiry:%d %b %Y}). "
                  f"The expired window opens on {expiry:%d %b %Y}, and §5.2 rejects a claim outside its window. "
                  f"The date falls inside the near-expiry window (from {opens:%d %b %Y}). Confirm the claim type and date before deciding.")
    if days > 0 or claim_type == "Expired":                    # the expiry day is in both windows: an Expired claim keeps its own
        return _r("window", "pass", f"Expired: claim date {claim_date:%d %b %Y} is inside the expired window {expiry:%d %b %Y} to {closes:%d %b %Y}.")
    return _r("window", "pass", f"Near expiry: claim date {claim_date:%d %b %Y} is inside the near-expiry window {opens:%d %b %Y} to {expiry:%d %b %Y} "
              f"({C.NEAR_EXPIRY_DAYS_BEFORE} days before expiry up to the expiry date).")


def _earlier(stockist_code: str, batch_no: str, claim_no: str | None):
    """Claims in the register before this one (all of them, for a claim that is not in the register yet). Rejected ones are ignored."""
    e = D.earlier_claims(stockist_code, batch_no)
    if claim_no and (e.claim_no == claim_no).any():
        me = e[e.claim_no == claim_no].iloc[0]
        e = e[(e.claim_date < me.claim_date) | ((e.claim_date == me.claim_date) & (e.src_row < me.src_row))]
    return e[e.status != "Rejected"]


def check_transit(invoice_ref: str | None, claim_date: date) -> dict:
    """POL 5.2: breakage in transit and short supply must be claimed within 7 days of the invoice."""
    lines = D.invoice_lines(normalise_invoice(invoice_ref))
    if lines.empty:
        return _r("window", "person", "No invoice found to date this claim against; the 7-day rule cannot be checked.")
    inv = lines.iloc[0]["invoice_date"].date(); days = (claim_date - inv).days
    e = [D.ev("primary_sales", lines.src_row, invoice_date=str(inv))]
    if days > C.TRANSIT_CLAIM_DAYS:
        return _r("window", "fail", f"Claim dated {claim_date:%d %b %Y} is {days} days after the invoice of {inv:%d %b %Y}. The limit is {C.TRANSIT_CLAIM_DAYS} days.", e)
    return _r("window", "pass", f"Claimed {days} day(s) after the invoice of {inv:%d %b %Y}.", e)


def check_quantity(stockist_code: str, b: dict, qty: int, claim_no: str | None = None) -> dict:
    """POL 5.5: packs claimed for a batch, across all claims, must not exceed packs invoiced to that stockist incl. free."""
    lines = D.supplied(stockist_code, b["batch_no"])
    if lines.empty:
        if b["mfg_date"].date() >= C.SALES_EXTRACT_START:
            return _r("quantity", "fail", f"Batch {b['batch_no']} was never invoiced to {stockist_code}.")
        return _r("quantity", "person", f"No invoice of batch {b['batch_no']} to {stockist_code} since {C.SALES_EXTRACT_START:%d %b %Y}. "
                  "The batch was made before the sales extract starts, so an earlier supply cannot be ruled out.")
    packs = int(lines.invoiced_qty.sum() + lines.free_qty.sum())
    earlier = _earlier(stockist_code, b["batch_no"], claim_no)
    already = int(earlier.qty_claimed.sum())
    e = [D.ev("primary_sales", lines.src_row, packs_supplied_incl_free=packs)]
    if already:
        e.append(D.ev("expiry_claims", earlier.src_row, packs_already_claimed=already))
    if already + qty > packs:
        left = max(packs - already, 0)
        return _r("quantity", "fail", f"{qty} packs claimed, but only {packs} were supplied and {already} are already claimed. At most {left} can be accepted.", e)
    return _r("quantity", "pass", f"{qty} packs claimed; {packs} supplied, {already} claimed earlier.", e)


def check_repeat(stockist_code: str, batch_no: str, qty: int, claim_no: str | None = None) -> dict:
    """POL 5.6: look for an earlier claim on the same stockist and batch."""
    earlier = _earlier(stockist_code, batch_no, claim_no)
    if earlier.empty:
        return _r("repeat", "pass", "No earlier claim on this stockist and batch in the register.")
    same = earlier[earlier.qty_claimed == qty]
    e = [D.ev("expiry_claims", earlier.src_row, claim_nos=", ".join(earlier.claim_no), statuses=", ".join(earlier.status))]
    if not same.empty:
        c = same.iloc[-1]
        return _r("repeat", "person", f"Possible duplicate: {c['claim_no']} of {c['claim_date']:%d %b %Y} is for the same stockist, batch and quantity ({qty}), status {c['status']}. Confirm these are different goods.", e)
    return _r("repeat", "note", f"{len(earlier)} earlier claim(s) on this stockist and batch, for different quantities.", e)


def check_invoice(invoice_ref: str | None, stockist_code: str, batch_no: str, claim_date: date) -> dict:
    """POL 5.3: the original invoice must be quoted. POL 5.4: if not, ledger check plus written Area Manager approval."""
    ref = normalise_invoice(invoice_ref)
    if not ref:
        if claim_date >= C.LEDGER_ROUTE_FROM:
            return _r("ledger", "person", "No invoice number quoted. Needs the stockist's purchase ledger for this batch and written Area Manager approval.")
        return _r("invoice", "fail", f"No invoice number quoted, and the ledger route only exists from {C.LEDGER_ROUTE_FROM:%d %b %Y}.")
    lines = D.invoice_lines(ref)
    if lines.empty:
        return _r("invoice", "not_found", f"Invoice {ref} is not in the sales extract ({C.SALES_EXTRACT_START:%b %Y} to {C.DATA_AS_OF:%b %Y}).")
    mine = lines[(lines.stockist_code == stockist_code) & (lines.batch_no == batch_no)]
    if mine.empty:
        who = ", ".join(sorted(lines.stockist_code.unique()))
        return _r("invoice", "fail", f"Invoice {ref} exists but does not carry batch {batch_no} for {stockist_code} (it is billed to {who}).",
                  [D.ev("primary_sales", lines.src_row, invoice_no=ref)])
    return _r("invoice", "pass", f"Invoice {ref} of {mine.iloc[0]['invoice_date']:%d %b %Y} carries this batch for this stockist.",
              [D.ev("primary_sales", mine.src_row, invoice_no=ref, packs=int(mine.invoiced_qty.sum() + mine.free_qty.sum()))])


def check_settlement(status: str, claim_date: date, credit_note_date: date | None, src_row: int) -> dict | None:
    """POL 5.6: a credit note within 30 days of receipt. Shown as a note only: lateness is not a reason to approve or reject.
    Receipt is the register's claim date. Credited: measured to the credit note date. Pending: measured to the data date.
    Rejected, or credited with no credit note date: None (no date is guessed)."""
    if status == "Credited" and credit_note_date:
        days = (credit_note_date - claim_date).days
        said = f"Credit note raised {days} days after the claim of {claim_date:%d %b %Y}"
        values = {"credit_note_date": str(credit_note_date)}
    elif status == "Pending":
        days = (C.DATA_AS_OF - claim_date).days
        said = f"Pending {days} days as of {C.DATA_AS_OF:%d %b %Y}, the data date (claim of {claim_date:%d %b %Y})"
        values = {"data_as_of": str(C.DATA_AS_OF)}
    else:
        return None
    over = days - C.CN_DAYS
    verdict = "within the limit" if over <= 0 else f"over by {over} day{'s' if over > 1 else ''}"
    e = [D.ev("expiry_claims", src_row, status=status, claim_date=str(claim_date), **values)]
    return _r("settlement", "note", f"{said}. The limit is {C.CN_DAYS} days from receipt: {verdict}.", e)


def value_at_pts(sku_code: str, qty: int) -> dict:
    """POL 5.7: the claim's value at PTS. A note; value_inr in the evidence is the same figure as a number, for totals."""
    s = D.sku(sku_code)
    value = round(qty * float(s["pts_inr"]), 2)
    return _r("value", "note", f"{qty} packs x PTS {s['pts_inr']} = INR {value:,.2f}.",
              [D.ev("sku_master", s["src_row"], sku_code=sku_code, pts_inr=s["pts_inr"], value_inr=value)])


DECIDED_BY = "Commercial Finance claims executive (Controller's team)"


def decide(checks: list[dict]) -> str:
    """Routing is code, never the model. A person always makes the final decision on money."""
    statuses = {c["status"] for c in checks}
    if "fail" in statuses:
        return "REJECT"
    if statuses & {"person", "not_found"}:
        return "NEEDS A PERSON"
    return "APPROVE"


def check_claim_line(line: dict) -> dict:
    """Run every rule on one claim line.
    line = {stockist_code, sku_code, batch_no, expiry_claimed ('YYYY-MM-DD' or None), qty, invoice_ref, claim_date (date), unit_is_pack (bool),
            claim_type (optional), claim_no (optional: set when the claim is already in the register)}
    """
    checks = [check_stockist(line.get("stockist_code"))]
    batch_check, b = check_batch(line.get("batch_no"), line.get("sku_code"), line.get("expiry_claimed"))
    checks.append(batch_check)
    qty, stk = line.get("qty"), line.get("stockist_code")
    if not qty or qty <= 0:
        checks.append(_r("quantity", "person", "No usable quantity was given."))
    elif not line.get("unit_is_pack", True):
        checks.append(_r("quantity", "person", "The quantity is not stated in packs (for example boxes). Confirm the pack count before checking."))
    transit = line.get("claim_type") in ("Breakage in transit", "Short supply")
    if transit:
        checks.append(check_transit(line.get("invoice_ref"), line["claim_date"]))
    elif b is not None:
        checks.append(check_window(b["expiry_date"].date(), line["claim_date"], line.get("claim_type")))
    if b is not None and qty and qty > 0 and checks[0]["status"] == "pass":
        cn = line.get("claim_no")
        checks.append(check_repeat(stk, b["batch_no"], qty, cn))
        if line.get("unit_is_pack", True):
            checks.append(check_quantity(stk, b, qty, cn))
            checks.append(value_at_pts(b["sku_code"], qty))
        checks.append(check_invoice(line.get("invoice_ref"), stk, b["batch_no"], line["claim_date"]))
    return {"recommendation": decide(checks), "decided_by": DECIDED_BY, "checks": checks}


def match_original(stockist_code: str, batch_no: str, qty: int) -> tuple[str, pd.DataFrame]:
    """D113: a line the sender calls a resubmission is matched to its original: non-rejected register claims with the same
    stockist AND batch (D118: the sender's word alone never counts). Returns (case, originals), case being one of
        none     no such claim
        credited one original, same quantity, Credited
        pending  one original, same quantity, Pending
        larger   one original, this line claims more packs than it
        person   more than one original, a smaller quantity, or a status this rule does not know"""
    o = _earlier(stockist_code, batch_no, None)
    if o.empty:
        return "none", o
    if len(o) > 1:
        return "person", o
    c = o.iloc[0]
    if qty > c.qty_claimed:
        return "larger", o
    if qty == c.qty_claimed and c.status in ("Credited", "Pending"):
        return c.status.lower(), o
    return "person", o


def check_original(case: str, originals: pd.DataFrame, qty: int) -> dict:
    """D114-D117: what the original says about this line, as one check named `original` under §5.6.
    case is one from match_original, or no_qty: originals exist but this line has no quantity in packs to compare."""
    clause = C.CLAUSES["repeat"]
    if case == "none":
        return _r("original", "note", f"No earlier claim for this stockist and batch in the register (which ends {C.DATA_AS_OF:%d %b %Y}).", clause=clause)
    e = [D.ev("expiry_claims", originals.src_row, claim_nos=", ".join(originals.claim_no), qty_claimed=", ".join(str(int(q)) for q in originals.qty_claimed),
              statuses=", ".join(originals.status))]
    if case in ("person", "no_qty"):
        found = "; ".join(f"{c.claim_no} of {c.claim_date:%d %b %Y}, {int(c.qty_claimed)} packs, {c.status}" for c in originals.itertuples())
        if case == "no_qty":
            return _r("original", "person", f"The sender calls this a resubmission, and the register holds: {found}. The quantity in this email "
                      "could not be compared (not given, not usable, or not in packs). A person must match this email to its original.", e, clause)
        return _r("original", "person", f"The sender calls this a resubmission of {qty} packs, but the register holds: {found}. "
                  "A person must match this email to its original.", e, clause)
    c = originals.iloc[0]
    if case == "credited":
        cn_date = "no date recorded" if pd.isna(c.credit_note_date) else f"dated {c.credit_note_date:%d %b %Y}"
        e = [D.ev("expiry_claims", c.src_row, claim_no=c.claim_no, qty_claimed=int(c.qty_claimed), status=c.status,
                  credit_note_no=c.credit_note_no, credit_note_date="" if pd.isna(c.credit_note_date) else str(c.credit_note_date.date()))]
        return _r("original", "fail", f"Already credited under {c.claim_no}, credit note {c.credit_note_no} {cn_date}. Do not raise a second credit note.", e, clause)
    if case == "pending":
        return _r("original", "note", f"This email chases {c.claim_no} of {c.claim_date:%d %b %Y}, still Pending in the register. "
                  "Do not log a new claim; the checks here are that claim's own.", e, clause)
    return _r("original", "note", f"The sender calls this a resubmission. The register holds {c.claim_no} of {c.claim_date:%d %b %Y} for "
              f"{int(c.qty_claimed)} packs ({c.status}); it is treated as the same goods, so only the {qty - int(c.qty_claimed)} extra packs "
              "are checked here, as a new claim dated on this email.", e, clause)


def check_resubmitted_line(line: dict) -> dict:
    """D113-D118: one claim line from an email the sender calls a resubmission. `line` is as for check_claim_line, dated on the email.
    The original's own date is used only when a real register claim matches stockist and batch; otherwise this is a new claim."""
    qty = line.get("qty")
    if not qty or qty <= 0 or not line.get("unit_is_pack", True):  # packs cannot be compared with the original
        originals = _earlier(line["stockist_code"], line["batch_no"], None)
        res = check_claim_line(line)
        if originals.empty:                                     # nothing to match: exactly as a new claim
            return res
        checks = [c for c in res["checks"] if c["check"] in ("party", "batch", "quantity")] + [check_original("no_qty", originals, qty)]
        return {"recommendation": decide(checks), "decided_by": DECIDED_BY, "checks": checks}   # no window on the email date
    case, originals = match_original(line["stockist_code"], line["batch_no"], qty)
    found = check_original(case, originals, qty)
    if case in ("credited", "person"):                          # nothing new to check: the original settles it, or a person must
        checks = [check_stockist(line["stockist_code"]), found]
        return {"recommendation": decide(checks), "decided_by": DECIDED_BY, "checks": checks}
    if case == "pending":                                       # the original's own check, as a register lookup shows it
        c = originals.iloc[0]
        res = check_claim_line(register_claim_line(c.claim_no))
        settlement = check_settlement(c.status, c.claim_date.date(), None, c.src_row)
        res["checks"] += [found] + ([settlement] if settlement else [])   # notes, added after decide
        return res
    if case == "larger":                                        # only the extra packs are new; check_quantity counts the original itself
        line = {**line, "qty": qty - int(originals.iloc[0].qty_claimed)}
    res = check_claim_line(line)
    res["checks"].append(found)
    if case == "larger":                                        # for the closing note: say that only the extra packs were checked
        res["extra_only"] = {"claim_no": originals.iloc[0].claim_no, "already": int(originals.iloc[0].qty_claimed), "extra": line["qty"]}
    return res


def register_claim_line(claim_no: str) -> dict | None:
    """Turn one row of the claims register into a line the rules can check. None if the claim number does not exist."""
    c = D.claim(claim_no)
    if c is None:
        return None
    return {"claim_no": c["claim_no"], "stockist_code": c["stockist_code"], "sku_code": c["sku_code"], "batch_no": c["batch_no"],
            "expiry_claimed": str(c["expiry_date_as_claimed"].date()), "qty": int(c["qty_claimed"]), "invoice_ref": c["original_invoice_ref"],
            "claim_date": c["claim_date"].date(), "claim_type": c["claim_type"], "unit_is_pack": True,
            "register": D.ev("expiry_claims", c["src_row"], claim_no=c["claim_no"], status=c["status"], claim_date=str(c["claim_date"].date()))}
