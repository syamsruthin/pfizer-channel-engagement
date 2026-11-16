"""Read every mailbox email once with the model and store its raw form in data/email_readings.json. Needs OPENROUTER_API_KEY.
Run: python scripts/read_emails.py

Only the reading step runs (graph.read_email, the same call a live run makes). The form is stored as the model returned it,
before verify_form: the inbox re-runs verify_form and every rule on it, so it always reflects the current rules.
An email the model could not read is stored as {"kind": "error", ...}, which the graph sends to reader_failed.
"""
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from agent import data as D, graph as G, llm, trace as T   # noqa: E402

OUT = D.DATA / "email_readings.json"
T.drop_retired_switches()                       # LangChain raises on these (see agent/trace.py)
readings, tokens, failed = {}, 0, []
for e in D.emails():
    try:
        with T.off():                           # this script is not traced, whatever the environment says
            got = G.read_email({"email": e})
        form, tokens = got["form"], tokens + got["tokens"]
    except Exception as err:                    # stored as a failed reading, not skipped: the inbox shows it
        form = {"kind": "error", "lines": [], "error": f"{type(err).__name__}: {err}"}
        failed.append(e["email_id"])
    readings[e["email_id"]] = {"form": form, "model": llm.DEFAULT_MODEL, "read_on": str(date.today())}
    print(e["email_id"], form["kind"], len(form["lines"]), "line(s)")
OUT.write_text(json.dumps(readings, indent=1) + "\n")
print(f"\n{len(readings)} readings written to {OUT.name}; tokens {tokens}; failed: {', '.join(failed) or 'none'}")
