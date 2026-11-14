"""Run the check set through the live graph and report how many match the hand-agreed answer. Needs OPENROUTER_API_KEY.
Usage: python checks/run_checks.py"""
import csv, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from agent import data as D
from agent.graph import run

emails = {e["email_id"]: e for e in D.emails()}
rows = list(csv.DictReader(open(Path(__file__).parent / "check_set.csv")))
right = 0
for r in rows:
    out = run(view="email", email=emails[r["id"]]) if r["kind"] == "email" else run(view="claim", claim_no=r["id"])
    ok = out["recommendation"] == r["expected"]; right += ok
    print(f"{'OK  ' if ok else 'MISS'} {r['id']:15} expected {r['expected']:15} got {out['recommendation']:15} {'' if ok else '<-- ' + out['note'][:120]}")
print(f"\n{right} of {len(rows)} match the hand-agreed answer.")
sys.exit(0 if right == len(rows) else 1)
