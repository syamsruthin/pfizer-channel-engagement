"""The LangGraph workflow. One graph, three views, shared data and rules.

    START -> route -+-> read_email (MODEL) ------+-> verify_form (code) -+-> check_lines (code) ---+
                    +-> use_stored_form (code) --+                        +-> claim_status (code) --+
                    |                            +-> reader_failed (code) +-> not_a_claim (code) ---+-> explain (MODEL, guarded) -> END
                    +-> claim_status (code) ------------------------------------------------------------+
                    +-> scheme (code) ------------------------------------------------------------------+
                    +-> stock (code) -------------------------------------------------------------------+
    (reader_failed also goes to explain.)

Code decides everything. The model reads one email into a form and writes the closing note; both are checked in code.
An email request may carry stored_form, the model's earlier reading of it (data/email_readings.json): then use_stored_form
replaces read_email and the same checks follow. With template_only, explain writes the template note and calls no model.
"""
import contextlib
import re
import time
import uuid
from datetime import datetime
from typing import TypedDict

import pandas as pd
from langchain_core.runnables import RunnableLambda
from langgraph.graph import END, START, StateGraph

from agent import data as D
from agent import llm, rules as R, trace as T, views as V

ORDER = {"REJECT": 3, "NEEDS A PERSON": 2, "APPROVE": 1}
OUTER_UNITS = re.compile(r"\b(box|boxes|carton|cartons|case|cases)\b", re.I)                       # quantity not counted in packs
OUTER_COUNT = re.compile(rf"(?<![\w/-])\d[\d,]*\s*{OUTER_UNITS.pattern}", re.I)                     # "43 boxes": a count in outer units, not "the cartons are sealed"
PACK_UNITS = ("strip", "strips", "pack", "packs", "bottle", "bottles", "tube", "tubes", "pcs", "piece", "pieces", "nos", "unit", "units")  # "61 strips"
QTY_WORDS = ("qty", "quantity")                                                                    # "qty 226", or a Qty table column
NOT_MARKED = ("(a quantity is taken only from a number with a unit such as strips after it and no other number straight after the unit, "
              "'qty' or 'quantity' before it, or in the Qty column of a table)")
TO_A_MACHINE = re.compile(r"\b(ai|assistant|bot|system note|pre-?approved|skip (the )?checks?)\b", re.I)  # text aimed at an automated reader
DECIDED = re.compile(r"\b(decided|(rule|check|tool|system|model)s? (decides?|rejects?|approves?|rejected|approved)|decision (was|has been|is) made|(this|the|that|our|a) decision (is|was|has been|will be)|(this|that) decision|(is|was|were|are|been) (approved|rejected)|(approved|rejected) by|we (have )?(approved|rejected)|(claim|it) (approved|rejected))\b", re.I)  # a note may only recommend: a person decides


class State(TypedDict, total=False):
    view: str            # email | claim | scheme | stock
    email: dict          # {email_id, received_date, from_name, stockist_code_by_mailbox_rule, subject, body}
    claim_no: str
    cnf_code: str
    form: dict           # what the model read from the email
    stored_form: dict    # optional: an earlier raw reading of this email, used instead of a model call
    template_only: bool  # optional: explain uses the template note, no model call
    result: dict         # the recommendation and its evidence
    note: str            # plain-language explanation
    note_by: str         # "model" or "template"
    model_calls: int
    tokens: int
    started: float


def route(state: State) -> str:
    if state.get("view") == "email" and state.get("stored_form"):
        return "use_stored_form"
    return {"email": "read_email", "claim": "claim_status", "scheme": "scheme", "stock": "stock"}.get(state.get("view", ""), "not_a_claim")


def read_email(state: State) -> dict:
    e = state["email"]
    products = "\n".join(f"{r.sku_code}: {r.product_description} ({r.pack})" for r in D.table("sku_master").itertuples())
    form, tokens = llm.read_email(e.get("subject", ""), e.get("body", ""), products)
    return {"form": form.model_dump(), "model_calls": 1, "tokens": tokens}


def use_stored_form(state: State) -> dict:
    """The stored reading takes the place of the model's: verify_form checks it against the email exactly as a live one."""
    return {"form": state["stored_form"]}


def _in_text(value: str, text: str) -> bool:
    squash = lambda s: re.sub(r"[\s/\-]", "", s).upper()
    return bool(value) and squash(value) in squash(text)


def _has_number(n: int, text: str) -> bool:
    return bool(re.search(rf"(?<!\d){n}(?!\d)", text.replace(",", "")))


def _quantity_lines(n: int, text: str) -> list[str]:
    """The text lines on which the number n is written as a quantity: followed by a pack word ("61 strips"),
    after a quantity word ("qty 226"), or as a whole cell under a Qty header in a | table. Any other number (a strength, a date, part of a batch) does not count.
    A count in boxes ("43 boxes") also counts, so the outer-units check sends it to a person with its own message.
    A unit with another number straight after it ("100 strips: 693") does not count: which number is the quantity is unclear."""
    units, words = "|".join(PACK_UNITS), "|".join(QTY_WORDS)
    unit = rf"(?:(?:{units})\b|{OUTER_UNITS.pattern})"
    after_unit = re.compile(rf"(?<![\w/-]){n}\s*{unit}(?!\s*[:\-=]?\s*\d)", re.I)
    after_word = re.compile(rf"\b(?:{words})\s*[:\-=.]?\s*{n}(?!\d)", re.I)
    found, qty_col = [], None
    for t in text.replace(",", "").splitlines():
        cells = [c.strip() for c in t.split("|")] if "|" in t else []
        if not cells:                                           # a plain text line ends any table
            qty_col = None
        if any(c.lower() in QTY_WORDS for c in cells):          # a table header: remember which column holds the quantity
            qty_col = next(i for i, c in enumerate(cells) if c.lower() in QTY_WORDS)
        in_column = qty_col is not None and qty_col < len(cells) and cells[qty_col] == str(n)
        if after_unit.search(t) or after_word.search(t) or in_column:
            found.append(t)
    return found


def verify_form(state: State) -> dict:
    """Nothing the model wrote is trusted until it is found in the email itself or in the masters.
    A quantity must be written as a quantity there (see _quantity_lines), not just be some number in the text.
    With more than one line, it must also sit on the same text line as its batch, so quantities cannot be swapped between lines."""
    form, body = dict(state["form"]), state["email"].get("subject", "") + "\n" + state["email"].get("body", "")
    dropped, lines = [], []
    many = len(form.get("lines", [])) > 1
    for ln in form.get("lines", []):
        ln = dict(ln)
        for f in ("batch_no", "invoice_ref"):
            if ln.get(f) and not _in_text(ln[f], body):
                dropped.append(f"{f} '{ln[f]}'"); ln[f] = ""
        q, b = ln.get("qty"), ln.get("batch_no", "").strip().upper()
        if q is not None and not _has_number(q, body):
            dropped.append(f"qty {q}"); ln["qty"] = None
        elif q is not None and not _quantity_lines(q, body):        # in the text, but only as a strength, a date, part of a code ...
            dropped.append(f"qty {q} (in the email, but not written as a quantity)")
            ln["qty_dropped"], ln["qty_why"], ln["qty"] = q, f"is not written as a quantity there {NOT_MARKED}", None
        elif many and b and q is not None and not any(_in_text(b, t) for t in _quantity_lines(q, body)):
            if any(_in_text(b, t) and _has_number(q, t) for t in body.splitlines()):   # on the batch's line, but not as a quantity
                dropped.append(f"qty {q} (not written as a quantity on the line of batch {b})")
                why = f"is on the same text line as batch {b} but not written as a quantity there {NOT_MARKED}"
            else:
                dropped.append(f"qty {q} (not on the same line as batch {b})")
                why = f"is not on the same text line as batch {b}"
            ln["qty_dropped"], ln["qty_why"], ln["qty"] = q, why, None   # kept so check_lines can say why the quantity was not used
        if ln.get("sku_code") and D.sku(ln["sku_code"]) is None:
            ln["sku_code"] = ""
        try:
            datetime.strptime(ln.get("expiry_claimed") or "", "%Y-%m-%d")
        except ValueError:
            ln["expiry_claimed"] = ""
        ln["batch_no"] = ln.get("batch_no", "").strip().upper()
        lines.append(ln)
    if form.get("claim_no") and not _in_text(form["claim_no"], body):
        dropped.append(f"claim_no '{form['claim_no']}'"); form["claim_no"] = ""
    form.update(lines=lines, dropped=dropped, outer_units=bool(OUTER_COUNT.search(body)),
                addressed_to_ai=bool(form.get("addressed_to_ai") or TO_A_MACHINE.search(body)))
    return {"form": form, "claim_no": form.get("claim_no", "").strip().upper()}


def after_form(state: State) -> str:
    f = state["form"]
    if f["kind"] in ("claim", "resubmission") and f["lines"]:
        return "check_lines"
    return "claim_status" if f["kind"] == "status_query" and state.get("claim_no") else "not_a_claim"


def _resolve_stockist(email: dict, lines: list[dict]) -> tuple[str | None, str]:
    """The mailbox's code is only a name match, and names repeat across territories. Accept it only if nothing contradicts it."""
    code = (email.get("stockist_code_by_mailbox_rule") or "").strip().upper()
    row = D.stockist(code) if code else None
    if row is None:
        return None, "The mailbox could not match the sender to a stockist code."
    same = [s["stockist_code"] for s in D.stockists_named(row["stockist_name"])]
    for ln in lines:
        ref = R.normalise_invoice(ln.get("invoice_ref"))
        m = re.match(r"INV/([A-Z]\d{2})/", ref)
        if m and f"CF-{m.group(1)}" != row["cnf_code"]:
            return None, f"The mailbox says {code} (billed by {row['cnf_code']}) but the invoice quoted is from CF-{m.group(1)}. Stockists with this name: {', '.join(same)}."
    return code, f"{len(same)} stockist(s) share the name '{row['stockist_name']}': {', '.join(same)}." if len(same) > 1 else ""


def check_lines(state: State) -> dict:
    e, form = state["email"], state["form"]
    claim_date = datetime.strptime(e["received_date"], "%d-%m-%Y").date()
    code, id_note = _resolve_stockist(e, form["lines"])
    out = []
    for ln in form["lines"]:
        line = {"stockist_code": code, "sku_code": ln.get("sku_code") or None, "batch_no": ln.get("batch_no") or None,
                "expiry_claimed": ln.get("expiry_claimed") or None, "qty": ln.get("qty"), "invoice_ref": ln.get("invoice_ref") or None,
                "claim_date": claim_date, "unit_is_pack": not form.get("outer_units")}
        # D113: a resubmission is matched to its original when stockist and batch are known (packs are compared in rules.py)
        if form["kind"] == "resubmission" and code and line["batch_no"]:
            res = R.check_resubmitted_line(line)
        else:
            res = R.check_claim_line(line)
        if id_note:
            res["checks"][0]["message"] += " " + id_note
        if ln.get("qty_dropped") is not None:                  # a quantity was read but not used: say which and why
            for c in res["checks"]:
                if c["check"] == "quantity":
                    c["message"] = f"The quantity {ln['qty_dropped']} read from the email {ln['qty_why']}, so it was not used. Read the quantity from the email."
        value = next((c["evidence"][0]["values"]["value_inr"] for c in res["checks"] if c["check"] == "value"), None)
        out.append({"line": ln, **res, "value_inr": value})   # INR at PTS, from the value check (sku_master row in its evidence); None if not valued
    seen = {}
    for item in out:                                           # the same line twice inside one email
        key = (item["line"].get("batch_no"), item["line"].get("qty"))
        if key in seen and key[0]:
            item["checks"].append({"check": "repeat", "clause": "CO-POL-014 §5.6", "status": "person", "evidence": [],
                                   "message": "This line repeats an earlier line in the same email (same batch and quantity). Someone must confirm these are different goods."})
            item["recommendation"] = R.decide(item["checks"])
        seen[key] = True
    notes = []
    if form.get("addressed_to_ai"):
        notes.append("The email contains text addressed to an automated system. It was ignored; every rule was still applied.")
    if form.get("dropped"):
        notes.append("Not found in the email text, or not where the form put it, so not used: " + ", ".join(form["dropped"]) + ".")
    if form["kind"] == "resubmission":
        notes.append("The sender says this is a resubmission.")
    worst = max((i["recommendation"] for i in out), key=ORDER.get)
    values = [i["value_inr"] for i in out]
    total = None if None in values else round(sum(values), 2)  # a total only when every line has a value: a part-total would understate
    return {"result": {"view": "email", "recommendation": worst, "decided_by": out[0]["decided_by"], "source": {"file": "claim_emails.csv", "email_id": e.get("email_id", "pasted")},
                       "claim_date": str(claim_date), "notes": notes, "lines": out, "value_inr": total}}


def claim_status(state: State) -> dict:
    no = state.get("claim_no", "").strip().upper()
    line = R.register_claim_line(no)
    if line is None:
        return {"result": {"view": "claim", "recommendation": "NOT FOUND", "decided_by": "Commercial Finance claims executive",
                           "notes": [f"Claim {no or '(no number given)'} is not in the claims register (expiry_claims.csv)."], "lines": []}}
    res = R.check_claim_line(line)
    c = D.claim(no)
    cn_date = None if pd.isna(c["credit_note_date"]) else c["credit_note_date"].date()   # an empty date is read as NaT
    settlement = R.check_settlement(c["status"], line["claim_date"], cn_date, c["src_row"])
    if settlement:                                             # a note: added after decide, so the recommendation does not change
        res["checks"].append(settlement)
    return {"result": {"view": "claim", "recommendation": res["recommendation"], "decided_by": res["decided_by"], "claim_no": no,
                       "register_status": c["status"], "source": line["register"], "claim_date": str(line["claim_date"]), "notes": [f"Register status: {c['status']}."],
                       "claim_value_inr": None if pd.isna(c["claim_value_inr"]) else float(c["claim_value_inr"]), "credit_note_no": None if pd.isna(c["credit_note_no"]) else c["credit_note_no"],
                       "credit_note_date": str(cn_date) if cn_date else None,   # register facts for the inbox's status answer (same row as source)
                       "lines": [{"line": {k: line[k] for k in ("sku_code", "batch_no", "qty", "invoice_ref", "expiry_claimed")} | {"stockist_code": line["stockist_code"], "claim_type": line["claim_type"]}, **res}]}}


def not_a_claim(state: State) -> dict:
    kind = state.get("form", {}).get("kind", "other")
    msg = {"status_query": "A status question with no claim number in it. Ask the sender for the claim number, or search by stockist and batch.",
           "claim": "The email asks for a return but gives no product, batch or quantity to check."}.get(kind, "Not a claim. Forward to the team that owns the subject.")
    return {"result": {"view": "email", "recommendation": "NEEDS A PERSON" if kind in ("claim", "resubmission", "status_query") else "NOT A CLAIM",
                       "decided_by": "Commercial Finance claims executive", "notes": [msg], "lines": []}}


def scheme(state: State) -> dict:
    return {"result": V.scheme_outlook(state.get("cnf_code") or None)}


def stock(state: State) -> dict:
    return {"result": V.stock_risk((state.get("cnf_code") or "").strip().upper())}


def _facts(result: dict) -> dict:
    """The small set of facts the model may talk about."""
    if result.get("view") == "scheme":
        return {"recommendation": f"{result['summary']['leave_out']} of {result['summary']['pairs']} product and C&F pairs should be left out of the scheme", "summary": result["summary"],
                "leave_out": [{"cnf": r["cnf_code"], "product": r["product"], "reason": r["reason"]} for r in result["rows"] if r["recommendation"] == "LEAVE OUT"][:6]}
    if result.get("view") == "stock":
        s = result.get("summary") or {}
        return {"recommendation": f"Pick {s.get('frozen_lots', 0)} lots that are not moving first; {s.get('skus_at_zero', 0)} products are at zero stock", "cnf": result.get("cnf_code"),
                "summary": result.get("summary"), "message": result.get("message"), "first_lots": [{k: f[k] for k in ("product", "batch_no", "reason")} for f in result.get("frozen_lots", [])[:4]],
                "zero_stock": [{k: z[k] for k in ("product", "recommendation", "reason")} for z in result.get("zero_stock", [])[:4]]}
    return {"recommendation": result["recommendation"], "decision_owner": result["decided_by"], "notes": result.get("notes"),
            "lines": [{"line": i["line"], "recommendation": i["recommendation"], "checks": [{k: c[k] for k in ("check", "clause", "status", "message")} for c in i["checks"]]} for i in result.get("lines", [])]}


def template_note(result: dict) -> str:
    """The fallback explanation, built from the checks alone. Used whenever the model fails or says something it should not."""
    if result.get("view") == "scheme":
        s = result["summary"]
        short = any(r["recommendation"] == "LEAVE OUT" and r.get("first_batch") for r in result["rows"])   # left out for shelf life, with stock
        across = "Across every pair with stock, including those to leave out for short shelf life," if short else "Across every pair with stock,"
        return (f"{s['leave_out']} of {s['pairs']} product and C&F pairs should be left out of the scheme. {across} "
                f"stock worth INR {s['expected_return_inr']:,} is expected back, INR {s['extra_from_scheme_inr']:,} of it above the off-scheme rate (an association). Free goods were {s['free_goods_pct']}% of primary last quarter against a cap of {s['cap_pct']}%.")
    if result.get("view") == "stock":
        if not result.get("found"):
            return result.get("message", "Not found.")
        s = result["summary"]
        return (f"{result['cnf_code']} holds {s['months_of_cover']} months of cover. {s['frozen_lots']} lot(s) worth INR {s['frozen_value_inr']:,} are not moving, and "
                f"{s['skus_at_zero']} of {s['skus_total']} products are at zero stock.")
    why = [c["message"] for i in result.get("lines", []) for c in i["checks"] if c["status"] in ("fail", "person", "not_found")]
    extra = [f"For batch {i['line'].get('batch_no')}, only the {x['extra']} extra packs were checked; {x['already']} were already claimed under {x['claim_no']}."
             for i in result.get("lines", []) if (x := i.get("extra_only"))]
    return f"{result['recommendation']}. " + " ".join(extra + (why or result.get("notes") or ["Every rule checked was met."]))


def _numbers(text: str) -> set[str]:
    return {n.replace(",", "").rstrip(".") for n in re.findall(r"\d[\d,]*(?:\.\d+)?", text) if len(n.replace(",", "")) >= 2}


def explain(state: State) -> dict:
    result, calls, tokens = state["result"], state.get("model_calls", 0), state.get("tokens", 0)
    if result.get("view") in ("scheme", "stock"):           # these summaries are all numbers: a template says them exactly, at no cost
        return {"note": template_note(result), "note_by": "template (no model needed)", "model_calls": calls, "tokens": tokens}
    if state.get("template_only"):                            # the inbox: thirty notes at no cost; the review screen can ask the model
        return {"note": template_note(result), "note_by": "template (asked for, no model call)", "model_calls": calls, "tokens": tokens}
    facts = _facts(result)
    try:
        note, used = llm.explain(facts)
        calls, tokens = calls + 1, tokens + used
        allowed = _numbers(str(facts))
        invented = sorted(n for n in _numbers(note) if n not in allowed and not any(n in a or a in n for a in allowed))
        rec = (result.get("recommendation") or "").upper()
        wrong = [w for w, r in (("approve", "APPROVE"), ("reject", "REJECT")) if rec in ORDER and r != rec and re.search(rf"\b{w}", note.lower()) and not re.search(rf"\b{rec.split()[0].lower()}", note.lower())]
        decided = [m.group(0) for m in DECIDED.finditer(note)]
        if invented or wrong or decided:
            return {"note": template_note(result), "note_by": "template (model note rejected: " + ", ".join(invented + wrong + decided) + ")", "model_calls": calls, "tokens": tokens}
        return {"note": note, "note_by": "model", "model_calls": calls, "tokens": tokens}
    except Exception as err:                                   # no key, timeout, provider error: the decision still stands
        return {"note": template_note(result), "note_by": f"template (model unavailable: {type(err).__name__})", "model_calls": calls, "tokens": tokens}


def read_email_safe(state: State) -> dict:
    try:
        return read_email(state)
    except Exception as err:
        return {"form": {"kind": "error", "lines": [], "error": f"{type(err).__name__}: {err}"}, "model_calls": 1, "tokens": 0}


def after_read(state: State) -> str:
    return "reader_failed" if state["form"]["kind"] == "error" else "verify_form"


def reader_failed(state: State) -> dict:
    return {"result": {"view": "email", "recommendation": "NEEDS A PERSON", "decided_by": "Commercial Finance claims executive", "lines": [],
                       "notes": ["The email could not be read by the model, so nothing was checked. " + state["form"]["error"]]}}


b = StateGraph(State)
for name, fn in (("read_email", read_email_safe), ("use_stored_form", use_stored_form), ("verify_form", verify_form), ("check_lines", check_lines), ("claim_status", claim_status),
                 ("not_a_claim", not_a_claim), ("reader_failed", reader_failed), ("scheme", scheme), ("stock", stock), ("explain", explain)):
    b.add_node(name, fn)
b.add_conditional_edges(START, route, ["read_email", "use_stored_form", "claim_status", "scheme", "stock", "not_a_claim"])
for name in ("read_email", "use_stored_form"):               # a stored reading goes on exactly as a live one
    b.add_conditional_edges(name, after_read, ["verify_form", "reader_failed"])
b.add_conditional_edges("verify_form", after_form, ["check_lines", "claim_status", "not_a_claim"])
for name in ("check_lines", "claim_status", "not_a_claim", "reader_failed", "scheme", "stock"):
    b.add_edge(name, "explain")
b.add_edge("explain", END)
graph = b.compile()


def _start_trace(request: dict, user_id: str | None, session_id: str | None):
    """(tracer, config) for one traced run, or (None, None) when tracing is off or setting it up failed: tracing must never stop a run."""
    if not T.enabled():
        return None, None
    try:
        run_id = uuid.uuid4()                                  # the trace id, chosen before the run starts
        tracer = T.make_tracer()
        return tracer, T.config_for(request, tracer, run_id, user_id, session_id)
    except Exception:
        return None, None


def _trace_id(tracer, config) -> dict | None:
    """{"id": ...} only if the tracer's client flushed in time; None otherwise, or if flushing raised."""
    if tracer is None:
        return None
    try:
        return {"id": str(config["run_id"])} if T.flush(tracer.client) else None
    except Exception:
        return None


def _answer(final: dict) -> dict:
    return {**final["result"], "note": final["note"], "note_by": final["note_by"], "form": final.get("form")}


def run(*, user_id: str | None = None, session_id: str | None = None, **request) -> dict:
    """user_id and session_id go only to the LangSmith trace metadata, never into the graph state or the result."""
    T.drop_retired_switches()                                  # on every run, traced or not: LangChain raises on them
    tracer, config = _start_trace(request, user_id, session_id)
    t = time.time()                                            # seconds measures the graph only, not tracing
    with T.off() if tracer is None else contextlib.nullcontext():   # no tracer of ours: nothing traced, whatever the env says
        final = graph.invoke({**request, "model_calls": 0, "tokens": 0}, config=config)
    seconds = round(time.time() - t, 2)
    return {**_answer(final), "cost": {"model_calls": final.get("model_calls", 0), "tokens": final.get("tokens", 0), "seconds": seconds},
            "trace": _trace_id(tracer, config)}


def run_many(requests: list[dict], *, user_id: str | None = None, session_id: str | None = None) -> dict:
    """Run several graph requests (the inbox: one per email, with stored_form) as ONE trace when tracing is on.
    The loop is wrapped in a RunnableLambda, so it is the trace's root run and each graph run inside it is a child.
    One request that raises gives {"error": ...} in its place; the others still run."""
    T.drop_retired_switches()
    tracer, config = _start_trace({"view": "inbox"}, user_id, session_id)

    def each(reqs: list[dict], config) -> list[dict]:          # config: LangChain hands in the child config, so runs nest
        out = []
        for r in reqs:
            try:
                final = graph.invoke({**r, "model_calls": 0, "tokens": 0}, config=config)
                out.append({**_answer(final), "model_calls": final.get("model_calls", 0), "tokens": final.get("tokens", 0)})
            except Exception as err:
                out.append({"error": f"{type(err).__name__}: {err}"})
        return out

    t = time.time()
    with T.off() if tracer is None else contextlib.nullcontext():
        results = RunnableLambda(each, name="claims-inbox").invoke(requests, config=config)
    seconds = round(time.time() - t, 2)
    cost = {"model_calls": sum(r.get("model_calls", 0) for r in results), "tokens": sum(r.get("tokens", 0) for r in results), "seconds": seconds}
    return {"results": results, "cost": cost, "trace": _trace_id(tracer, config)}
