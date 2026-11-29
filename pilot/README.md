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
agent/inbox.py          the claims inbox: the 30 stored readings re-checked by the graph, one row each
data/                   cleaned extracts (each row keeps `src_row`, its line in the raw CSV)
data/email_readings.json the model's stored raw reading of each mailbox email (scripts/read_emails.py)
scripts/prepare_data.py cleans the raw extracts into data/
scripts/read_emails.py  reads the 30 emails with the model once and stores the raw forms (needs OPENROUTER_API_KEY)
public/                 classic.html, app.js, style.css (the earlier plain page, at /classic)
public/app/             the React build (committed), served at /app/; / redirects there
web/                    React + TypeScript + Vite source for public/app/
tests/                  test_rules.py, test_views.py, test_graph.py, test_inbox.py, test_web.py, test_trace.py (no API key needed)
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

## Claims inbox (stored readings)
`data/email_readings.json` holds the model's reading of each of the 30 mailbox emails, as the model returned it (before
`verify_form`), with the model name and the date read. `python scripts/read_emails.py` rewrites it (44,722 tokens on
16 Nov 2026, printed by the script); an email the model could not read is stored as a failed reading. `GET /api/inbox` runs every stored reading
through the graph with `stored_form` (the code node `use_stored_form` takes the place of `read_email`, then the same
checks) and `template_only` (the template note), so it makes no model call and always applies the current rules. One row
per email: email id, received date, sender, the mailbox rule's stockist code and its name, kind, recommendation, who
decides, the deciding check in a few words with its clause, and:
- value in INR: what the email claims, packs as read x PTS (`rules.value_at_pts`, `sku_master.csv` rows) for every line with a
  batch in the batch master and a quantity in packs, whatever the rules said; null unless every line has one. `value_note`
  says where the checks valued something else (already credited, only the extra packs checked, a line written twice, a line
  not valued). The review screen's line values are the checked ones.
- credit note due (CO-POL-014 §5.6, received + 30 days) only on a claim or resubmission recommended APPROVE or NEEDS A PERSON
  with nothing already credited; for a resubmission chasing a Pending claim, 30 days from that claim's date in the register.
- a status query whose claim is in the register has no recommendation (that claim's own checks are not an answer to the
  email) but a `status_answer`: register status, credit note number and date if credited, register date, credit note due,
  and days past it at 30 Sep 2026 (the data date) or at the credit note date; its value is the register's `claim_value_inr`
  (null with a note when the register leaves it blank). A status query with no claim number stays NEEDS A PERSON, one not
  in the register NOT FOUND.
The response also has a `summary`: for claims and resubmissions, the count, the count by recommendation, the total of the
values they have and how many have none; for every other row, the count by kind (a row with no kind counts as "not checked").
An email with no stored reading, or whose checks raised, gets a row with no recommendation and a note. With tracing on,
the whole inbox is one trace named `claims-inbox`.
Opening one email still runs the live graph with the model (`/api/run`).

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

Screens: `#/signin` (demo users, no password), `#/claims` (the inbox from `/api/inbox`: two tabs, claims and resubmissions /
status queries and the rest; the server's summary; filter chips by recommendation and a text filter; sorted by credit note due,
then value, by default; a table on a laptop, cards on a phone), `#/claims/:id` (the email beside the
result of `view: "email"`), `#/schemes`, `#/stock` (one C&F, or all six as six requests), `#/about`.
Sign-in is simulated: the demo user and a random session id are kept in `localStorage` (the app works without it) and
sent as `X-Demo-User` and `X-Session-Id` on every request. `/api/run` passes them to `run()` as `user_id` and
`session_id`, which go to trace metadata only; a value that is missing, longer than 64 characters or not made of
letters, digits, `_ . : -` becomes `None`. A signed-out visit to a screen goes to sign-in and, after it, back to that screen
if it is in the user's menu, else to their start page. The router runs without React transitions (`useTransitions={false}`),
so a navigation renders together with the sign-in or Switch user beside it. Each role sees its own menu; this is enforced in the browser only and is not
security. No decision is recorded yet. A screen that throws while it renders or runs an effect shows a card ("This screen
hit an error", the message, a link to the start page, Reload) instead of a blank page; the header keeps working and
moving to another screen clears it. Every effect has a block body (`src/effects.test.ts` fails otherwise).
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
- The scheme outlook also splits last quarter's free goods by C&F (`summary.free_goods_by_cnf`: primary, free goods at PTS, %, `above_cap_rate`, and two sets of `primary_sales.csv` rows: the C&F's lines with free goods and all its lines in the window), using the same window (`free_goods_window_from` / `_to`, shown on screen) and formula as the national figure, always for all six C&Fs; the screen lists them in the grid's C&F order. It is information only: the 3% cap (CO-POL-014 §4.4) is on the whole portfolio, so a C&F above it is marked "above 3% on its own", not a breach, and nothing else in the view changes.
- Values on the free-goods card (primary and free goods by C&F and All India) are exact to the paisa in the API, the hover and the evidence, so the six C&Fs add to All India exactly; the short forms shown on the card (₹28.5 L) are rounded and need not add. Other money is whole rupees.
- The "Return rates used" card (and the rate table on `/classic`) says how each historical return rate is worked out (`rate_method`, written from the same constants as `return_rates()`: batches expired by 30 Jun 2026, months of 30.44 days).
- If a record is missing the tool says NOT FOUND or NEEDS A PERSON. It does not guess or correct.
- `python checks/run_checks.py` runs 20 case records with hand-agreed answers through the live graph.

## What the model does and does not do
The model reads one email into a form and writes a two-sentence note. Code checks the form against the email
text, applies every rule, chooses the recommendation, and replaces the note with a template if it contains a
number that is not in the facts, contradicts the recommendation, or says the claim was decided, approved or
rejected (the tool recommends; the named owner decides). Scheme and stock views use no model at all.
