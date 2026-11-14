"""Run every email in the claims mailbox extract through the live graph and print one line each. Needs OPENROUTER_API_KEY.
Usage: python checks/run_emails.py"""
import collections, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from agent import data as D
from agent.graph import run

res = {}
for e in D.emails():
    o = run(view="email", email=e); res[e["email_id"]] = o
    lines = "; ".join(f"{i['line'].get('batch_no') or '-'} x{i['line'].get('qty')} {i['recommendation']} [{', '.join(c['check'] + ':' + c['status'] for c in i['checks'] if c['status'] not in ('pass', 'note'))}]" for i in o["lines"])
    print(e["email_id"], o["form"]["kind"], "|", o["recommendation"], "|", lines, "|", " ".join(o.get("notes", []))[:120], "|", o["note_by"][:30])
json.dump(res, open(Path(__file__).parent / "last_run_emails.json", "w"), default=str, indent=1)
print(collections.Counter(o["recommendation"] for o in res.values()), "| tokens", sum(o["cost"]["tokens"] for o in res.values()), "| seconds", round(sum(o["cost"]["seconds"] for o in res.values())))
