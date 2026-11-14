# Project Sankalp pilot

A decision-support tool on the Project Sankalp extracts (to 30 Sep 2026). Three views, one LangGraph workflow.
It recommends or drafts; a named owner decides. Fictional teaching case; keep this repository private.

| View | Owner who decides | Question it answers |
|---|---|---|
| Claim check | Commercial Finance claims executive | Should this claim be approved, rejected, or looked at by a person? |
| Scheme outlook | National Sales Manager; CFO for cap exceptions | Which product and C&F pairs should the next circular leave out, and how much stock is expected back? |
| Stock at risk | Regional Distribution Manager; Head of Supply Chain | Which lots are not being picked, which products are at zero, and where is spare stock? |

## Files
```
app.py                  API routes only
config.py               every policy number, with its clause
agent/llm.py            the model provider and the two model jobs
agent/prompts.py        both prompts
agent/data.py           loads the cleaned CSVs once; exact lookups with file and row evidence
agent/rules.py          the claim rules, plain Python
agent/views.py          scheme outlook and stock at risk, plain Python
agent/graph.py          the LangGraph graph: state, nodes, edges
data/                   cleaned extracts (each row keeps `src_row`, its line in the raw CSV)
scripts/prepare_data.py cleans the raw extracts into data/
public/                 index.html, app.js, style.css
tests/                  test_rules.py, test_graph.py (no API key needed)
checks/                 check_set.csv, run_checks.py, run_emails.py
```

## Run it
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt uvicorn pytest httpx
cp .env.example .env               # add your OpenRouter key
pytest -q
uvicorn app:app --reload           # http://127.0.0.1:8000
```

## Accuracy
- Every number on screen shows its file and rows, or the policy clause.
- A quantity read from an email is used only where the email writes it as a quantity (a unit such as strips after it with no other number straight after the unit, "qty" or "quantity" before it, or the Qty column of a table) and, in an email with more than one claim line, on its batch's text line; otherwise it is not used and a person reads it. This does not stop a number that is itself written like a quantity but is not the claimed one (a pack size such as "10 strips each", or a second count such as an invoiced or damaged quantity) being read as the quantity, and it relies on the model returning one form line per claim line.
- A claim looked up from the register also shows how long it waited for its credit note against the 30-day limit (CO-POL-014 §5.6). This is a note; it never changes the recommendation.
- The scheme outlook says LEAVE OUT or NO OBJECTION ON STOCK OR SHELF LIFE, never that a pair may run: it lists the stockist stock norm (CO-POL-014 §4.5) and the minimum order (Annexure B) as not checked: the extracts hold no secondary sales or stockist stock (the Regional Sales Manager confirms §4.5 with the stockist), and the minimum order applies to each stockist's order, which does not exist yet at product and C&F level.
- If a record is missing the tool says NOT FOUND or NEEDS A PERSON. It does not guess or correct.
- `python checks/run_checks.py` runs 20 real records with hand-agreed answers through the live graph.

## What the model does and does not do
The model reads one email into a form and writes a two-sentence note. Code checks the form against the email
text, applies every rule, chooses the recommendation, and replaces the note with a template if it contains a
number that is not in the facts. Scheme and stock views use no model at all.
