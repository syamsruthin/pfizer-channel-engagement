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
agent/trace.py          LangSmith tracing, on only when LANGSMITH_API_KEY is set
data/                   cleaned extracts (each row keeps `src_row`, its line in the raw CSV)
scripts/prepare_data.py cleans the raw extracts into data/
public/                 classic.html, app.js, style.css (the earlier plain page, at /classic)
public/app/             the React build (committed), served at /app/; / redirects there
web/                    React + TypeScript + Vite source for public/app/
tests/                  test_rules.py, test_graph.py, test_web.py, test_trace.py (no API key needed)
checks/                 check_set.csv, run_checks.py, run_emails.py
```

## Run it
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt uvicorn pytest httpx
cp .env.example .env               # add your OpenRouter key
pytest -q
uvicorn app:app --reload           # http://127.0.0.1:8000 (redirects to /app/)
```

## Tracing (LangSmith)
Off unless `LANGSMITH_API_KEY` is set. `LANGSMITH_PROJECT` names the project (default `sankalp-pilot`, also when empty)
and `LANGSMITH_ENDPOINT` picks the region. The app attaches the tracer to each run itself. A run without that tracer
runs with LangChain tracing switched off in code (`trace.off()`), so a tracing switch in the environment
(`LANGSMITH_TRACING`, `LANGSMITH_TRACING_V2`, `LANGCHAIN_TRACING_V2`, `LANGCHAIN_TRACING`) traces nothing; with the key
set it adds no second trace. There is no need to set one. Every `run()` first removes the retired switches
`LANGCHAIN_TRACING` and `LANGCHAIN_HANDLER` from the process environment, for good (`trace.drop_retired_switches()`):
LangChain raises on them whenever its own v2 tracing check is false, which is so with tracing off in code and also with
the key set unless a v2 switch says "true".
When on, each `run()` is one trace named `claim-email`, `claim-register`, `scheme` or `stock`, tagged with the view:
every graph node is a child run and each model call an LLM run with its tokens. The trace carries the view, the email id,
claim number or C&F code, the data date, the model name and `rules_version`, a 12-character hash of `config.py`,
`agent/rules.py`, `agent/views.py`, `agent/prompts.py`, `agent/graph.py` and `agent/llm.py` (not `data/`).
`run(user_id=..., session_id=...)` (keyword only) sends them to LangSmith as trace metadata only (`user_id`, and the
session as `thread_id`, the key LangSmith groups threads on), never into the result. Empty values are not sent.

What leaves for LangSmith when tracing is on is more than this metadata: every graph node's input and output (for an
email, that includes the email body, the sender's name, the stockist code, the form the model returned and the whole
result) and both model prompts and replies. The pilot's data is fictional. LangSmith self-hosting is Enterprise-only
(LangSmith pricing page, 15 Nov 2026); a real deployment would self-host or mask email bodies before sending.

The result gains `trace`. It is `None` when tracing is off, when setting it up or flushing raised, or when the flush did
not finish within 3 seconds. Otherwise it is `{"id": ...}`, the run id `run()` chose for the trace before it started.
That is not proof it arrived: a wrong key (the server answers 401) and a tracer whose callbacks failed still return the
id. A refused connection measured `None` after about 3 seconds, because the SDK's retries outlast the wait. So a
LangSmith outage adds about 3 seconds to each traced request. If the graph raises with tracing on, the error goes up
at once and the queued trace is not flushed. Tracing never changes a result, and `cost.seconds` counts the graph only,
not tracing. Tests run with every key and switch cleared and send nothing to LangSmith; some send to a local capture
server on 127.0.0.1 to prove that.

## Frontend
A React + TypeScript app in `web/`, built into `public/app/` and served at `/app/` (hash routes). `/` redirects to
`/app/`; the earlier plain page stays at `/classic` (`public/classic.html`; there is no `public/index.html`, so no static
file answers `/` before the FastAPI redirect, on Vercel or locally). The built files are committed, so the deploy needs no
Node build step. Needs Node 20 (20.10 tested) or 22; the test runner (Vitest 4) does not support Node 21 or 23.

Screens: `#/signin` (demo users, no password), `#/claims` (the 30 mailbox emails), `#/claims/:id` (the email beside the
result of `view: "email"`), `#/schemes`, `#/stock` (one C&F, or all six as six requests), `#/about`.
Sign-in is simulated: the demo user and a random session id are kept in `localStorage` (the app works without it) and
sent as `X-Demo-User` and `X-Session-Id` on every request. `/api/run` passes them to `run()` as `user_id` and
`session_id`, which go to trace metadata only; a value that is missing, longer than 64 characters or not made of
letters, digits, `_ . : -` becomes `None`. Each role sees its own menu; this is enforced in the browser only and is not
security. No decision is recorded yet.
```bash
cd web && npm install
npm run dev          # http://localhost:5173/app/ , /api goes to uvicorn on port 8000
npm test -- --run    # Vitest
npm run build        # writes ../public/app/ ; commit the result
```

## Accuracy
- Every number on screen shows its file and rows, or the policy clause.
- A quantity read from an email is used only where the email writes it as a quantity (a unit such as strips after it with no other number straight after the unit, "qty" or "quantity" before it, or the Qty column of a table) and, in an email with more than one claim line, on its batch's text line; otherwise it is not used and a person reads it. This does not stop a number that is itself written like a quantity but is not the claimed one (a pack size such as "10 strips each", or a second count such as an invoiced or damaged quantity) being read as the quantity, and it relies on the model returning one form line per claim line.
- A claim looked up from the register also shows how long it waited for its credit note against the 30-day limit (CO-POL-014 §5.6). This is a note; it never changes the recommendation.
- A claim line in an email the model labels a resubmission is matched to its original: a non-rejected register claim with the same stockist and batch. Comparing needs the stockist, the batch and a quantity in packs. Same packs and already credited: REJECT. CO-POL-014 §5.6 requires the earlier-claim check; rejecting rather than sending to a person is the business's choice (decision D114). Same packs and pending: that claim's own check, with its wait. More packs: the original is treated as the same goods and only the extra packs are checked, as a new claim dated on the email. Fewer packs, more than one original, or an original but no quantity in packs to compare: NEEDS A PERSON naming the originals. "Already credited" and these person results show only the party and original checks (plus batch and quantity when the quantity could not be compared). No original: checked as a new claim, with a note that the register ends 30 Sep 2026. The word "resubmission" alone never moves the claim date. This relies on the model labelling the email; one it labels a plain claim gets the duplicate check (same stockist, batch and quantity goes to a person) instead. With no stockist code, no original is looked for and the line is checked as a new claim.
- The scheme outlook says LEAVE OUT or NO OBJECTION ON STOCK OR SHELF LIFE, never that a pair may run: it lists the stockist stock norm (CO-POL-014 §4.5) and the minimum order (Annexure B) as not checked: the extracts hold no secondary sales or stockist stock (the Regional Sales Manager confirms §4.5 with the stockist), and the minimum order applies to each stockist's order, which does not exist yet at product and C&F level.
- If a record is missing the tool says NOT FOUND or NEEDS A PERSON. It does not guess or correct.
- `python checks/run_checks.py` runs 20 real records with hand-agreed answers through the live graph.

## What the model does and does not do
The model reads one email into a form and writes a two-sentence note. Code checks the form against the email
text, applies every rule, chooses the recommendation, and replaces the note with a template if it contains a
number that is not in the facts, contradicts the recommendation, or says the claim was decided, approved or
rejected (the tool recommends; the named owner decides). Scheme and stock views use no model at all.
