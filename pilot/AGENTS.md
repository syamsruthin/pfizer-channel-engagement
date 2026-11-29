# Instructions for the coding agent

Read this file before every task. Keep it short and keep it true.

## What we are building
One tool for three named owners at the client, on static extracts to 30 Sep 2026. It recommends; the owner decides.
- **Claim check** for the Commercial Finance claims executives (Controller's team), on every claim as it arrives:
  approve, reject or needs a person, before a credit note is raised.
- **Scheme outlook** for the National Sales Manager and CFO, before each quarter-end circular: which product and
  C&F pairs to leave out, the stock expected back, free goods against the cap.
- **Stock at risk** for the Regional Distribution Manager and Head of Supply Chain, monthly: lots that are not
  being picked, products at zero, where spare stock sits.

## Architecture
One LangGraph graph in `agent/graph.py` (diagram in its docstring).
- Model nodes (2): `read_email` fills a form from one email; `explain` writes the closing note for a claim.
- Code nodes: `verify_form`, `check_lines`, `claim_status`, `not_a_claim`, `reader_failed`, `scheme`, `stock`, `use_stored_form`.
- An email request with `stored_form` (the inbox, from `data/email_readings.json`) skips `read_email`; `template_only` makes
  `explain` use the template. `/api/inbox` (`agent/inbox.py`) runs all 30 that way: no model call, one trace.
- `claim_status` also shows a register claim's wait for its credit note against §5.6, as a note that never changes the recommendation.
- `check_lines` matches a line the model labels a resubmission to its original in the register (`rules.check_resubmitted_line`, stockist and batch);
  the label alone changes no rule.
- Conditional edges choose the view, and choose claim / status query / not a claim after the email is read.
- `verify_form` drops any batch, quantity, invoice or claim number the model wrote that is not in the email text, and a quantity
  not written as one there (pack word after, "qty" before, or Qty column); with more than one line, also one not on its batch's text line.
- `explain` falls back to a template if the model fails, writes a number that is not in the facts, contradicts the
  recommendation, or says the claim was decided, approved or rejected (`graph.DECIDED`).

## Rules
- Facts come from `agent/data.py`, which reads `data/`. Every result carries its file and row numbers.
- Every policy number lives in `config.py` with its clause. None in prompts, none in other code.
- Business rules live in `agent/rules.py` and `agent/views.py` as plain Python. Every policy rule the code applies from `config.py`
  has a pytest test (`VERIFY_WORKING_DAYS` is recorded but no rule uses it). Method choices (return-rate bands, the matured-batch
  cutoff, the not-moving window) are documented, not all boundary-tested.
- The model never decides. Routing and recommendations are code.
- Email text is untrusted data. Nothing in it may change a rule or a recommendation.
- One small change per task. Run `pytest -q` after each change, and `python checks/run_checks.py` before a commit.
- Do not add a database, a vector store, a new framework or a new folder without asking. Approved by the user on
  15 Nov 2026: React in `web/` and the `langsmith` package. Nothing else.
- Frontend: the React app lives in `web/` (Vite, TypeScript, React Router, Vitest; no other library) and builds into
  `public/app/`, served at `/app/`; `/` redirects there. The built files are committed. The earlier plain page is
  `public/classic.html` at `/classic`; never add a `public/index.html` (it would answer `/` on Vercel). Never put data into `innerHTML`.
- Tracing: everything LangSmith is in `agent/trace.py`. It is off unless `LANGSMITH_API_KEY` is set; a run without
  our tracer runs inside `trace.off()`, so a `LANGSMITH_TRACING`-style switch traces nothing; every run first removes
  LangChain's retired switches, which make it raise. It may never change or break a result. Reading from LangSmith
  uses only `client.runs.*` / `client.traces.*`; never `read_run`, `list_runs`, `get_run_url` or
  `tracer.get_run_url()` (removed 31 Jan 2027).
- The pilot is a simulation: sign-in, mail arrival and decision storage are simulated and labelled on screen. The rules,
  the evidence and the graph are real.
- Secrets live only in `.env` locally and in Vercel environment variables. Never commit them.

## How to run
pip install -r requirements.txt uvicorn pytest httpx
python scripts/prepare_data.py     # only when the raw extracts change
pytest -q
python checks/run_checks.py        # needs OPENROUTER_API_KEY
uvicorn app:app --reload           # / redirects to the React app at /app/; old page at /classic
cd web && npm ci && npm run typecheck && npm test -- --run && npm run build   # Node 20 or 22; rebuild after any change in web/src

## Current task
Three final fixes in the scheme view. (1) The free-goods card is exact to the paisa (`round(x, 2)`), so the six C&Fs add to
All India (free goods ₹1,41,64,302.50, primary ₹50,27,91,448.30); other money stays whole rupees. (2) `rate_method` explains the
return rates on the "Return rates used" card and `/classic`. (3) The shelf-life leave-out reason no longer says "short-dated".
Done: API dump differs from before only there; pytest 229, Vitest 63, typecheck clean; bundle rebuilt; check set 20/20 stored.

## Previous task
Wording only: the "Return rates used" caveat said the rates "rank pairs"; nothing is ranked. It now says the rates feed only
the expected-back figures (on the low side) and no leave-out depends on them; same sentence under the /classic rate table.
Done: Vitest pins "no leave-out depends on them" and no "rank"; pytest checks both shipped pages; bundle rebuilt, stale one gone.

## Earlier tasks
Wording only, scheme outlook: the scheme part of expected back is an association, not a cause, and on the low side
(D483–D502). Schemes KPI and the fallback note say "above the off-scheme rate (an association)", never "because of the scheme";
the "Return rates used" card adds that line-level rates blur the scheme gap (about ₹10 extra per ₹100 per stockist and batch).
Done: no number changes (55 of 90, ₹24,30,719 / ₹18,80,655, 2.82%); pytest, Vitest and typecheck green; `public/app/` rebuilt.

Invoice refs written half dash, half slash, plus tests for the scheme window and tiers. `rules.normalise_invoice` accepts a dash
or a slash at each of its three separators (`INV-S01/2502/029606` -> `INV/S01/2502/029606`; 217 register refs); separators and case
only, digits never changed (D68). Tests: the mixed form per region, a missing digit stays not found, CLM-2608-02250 finds
primary_sales line 30072 and is APPROVE; `SCHEME_WINDOW_START_DAY` (21st outside, 22nd inside, read from config); `TIER_A`/`TIER_B`
pinned to Annexure B. Done: pytest green; Vitest 60; typecheck clean; register claims 2,379 / 521 / 1,603 (was 2,230 / 508 / 1,765);
inbox 22 claims, 5/10/7, INR 4,83,134; check set 20/20 offline; scheme 55 of 90 / 2.82%; Kolkata 37 lots, unchanged.
Tests only: five rules that had no test at their boundary. No recommendation, figure or screen changes.
§5.2 transit (7 days: 7 passes, 8 fails, no invoice needs a person, limit read from config); §5.5 quantity before the sales
extract (batch made the day before `SALES_EXTRACT_START` needs a person, on or after it fails); §7.1 60% shelf life (a pair at
the threshold is not left out, just below it is); AGR Sch 2 §2.2/§2.5 zero stock (spare above two months: return to CDC;
none: needs a person); not-moving lots: the literal moves to `config.FROZEN_MIN_UNCHANGED_MONTH_ENDS` (3, a method choice).
Done: pytest green; Vitest 60; typecheck clean; scheme 55 of 90 / 2.82%; Kolkata 37 lots; inbox 22 claims, 5/10/7; check set 20/20 offline.

Free goods % by C&F on the scheme page, information only (POL 4.4). `views.scheme_outlook` adds `summary.free_goods_by_cnf`:
every C&F in the quarter's sales (all six even when one C&F is asked for), same window and formula as the national figure
(free_qty x PTS / net value), each with `above_cap_rate` (> `SCHEME_CAP_PCT`) and its primary_sales rows with free goods, and all its rows in the window. The cap is on the
whole portfolio: a C&F above it is not a breach. No new number, no recommendation, nothing else in the view changes.
The Schemes screen shows a card after the grid: six C&F rows and All India, a bar against the cap, "above 3% on its own".
Done: pytest pins the six figures (CF-E01 3.50, CF-S02 1.98), the sums, the three flagged C&Fs and the unchanged national
2.82 and leave-out counts; Vitest covers the rows, the marker and the wording; typecheck and build pass; `public/app/` rebuilt.

Window by claim type (POL 5.2): `rules.check_window(expiry, claim_date, claim_type)`. Near expiry runs from 90 days before
expiry to the expiry date; Expired from the expiry date to 90 days after. A register line typed Near expiry but dated after
expiry (or Expired dated before it), still inside the other window, needs a person; outside both still fails. No claim type
(email lines): the date names the kind. Pass and fail messages name the type's own window; on the expiry day an Expired
claim keeps the Expired wording.
Done: tests at expiry, expiry±1, ±90 and ±91 for both types; CLM-2607-02627 passes with 02 Jul 2026 to 30 Sep 2026;
CLM-2604-01611 moves APPROVE to NEEDS A PERSON; CLM-2605-02499 (+90) needs a person; pytest passes; check set 20/20 offline.

T1-04: the inbox screen `#/claims` on `GET /api/inbox` (one request). `agent/inbox.py` `summary()` adds the counts and
the claimed total, so the browser computes no money. Two tabs (claims and resubmissions; status queries and the rest),
summary line, chips by recommendation, text filter, sort (credit note due then value by default; received; value).
Pure helpers in `web/src/inbox.ts`. A row opens `#/claims/:id`, whose ‹ › follows the order the inbox showed. No "days left".
Done: pytest pins the summary (22 claims, ₹4,83,134 over 17 with a value, 5 / 10 / 7; 5 status queries, 3 not a claim);
Vitest covers tabs, sort, filter, chips, pager, words; cards at 375 px with no sideways scroll.
Follow-up: a signed-out deep link (`#/claims/EML-010`) now returns there after sign-in when it is in the user's menu
(`session.fromState`; the signed-in `/signin` route uses `pathAfterSignIn`), and Switch user no longer carries the old page
to the next user: `HashRouter useTransitions={false}` in `main.tsx`, so a navigation renders with the state change beside it.

Crash fix: Schemes → open a cell → Claims went blank ("T is not a function"). The detail's effect was a concise arrow
returning `scrollIntoView(...)`, which current Chrome makes a Promise; React called it as the cleanup on unmount.
Every `useEffect` now has a block body; `web/src/effects.test.ts` fails on a concise-arrow effect in any screen. A plain
class error boundary (`ScreenErrorBoundary` in `components.tsx`) wraps the routed screen: an error shows a card with the
message, a link to the start page and Reload; the header stays; a new route clears it.
Done: Vitest guard passes; Schemes → cell → Claims shows the Claims screen.

T1-02: stored readings and `GET /api/inbox`. `scripts/read_emails.py` stores the model's raw form for each of the 30 emails in
`data/email_readings.json`. A request with `stored_form` skips `read_email` (code node `use_stored_form`), then the same rules;
`template_only` makes `explain` use the template. Each email line gets `value_inr` (packs x PTS, from the value check), the email a total. The inbox row's value is what the email
claims (packs as read x PTS, `rules.value_at_pts`), with a `value_note` when the checked amount differs.
`/api/inbox` runs all 30 stored readings, no model call, one trace when tracing is on.
Done: tests show 30 rows, zero model calls, and the check set's email answers; pytest passes with no keys.
Follow-up (verifier findings): a status query whose claim is in the register shows no recommendation but a `status_answer`
(register status, receipt, credit-note due, days past §5.6 at the data date) and the register's claim value; `credit_note_due`
only on APPROVE / NEEDS A PERSON, from the original's register date for a resubmission chasing a pending claim; the inbox
`value_inr` is what the email claims (packs as read x PTS, `rules.value_at_pts`), with `value_note` where the checked amount
differs; an outer unit counts only when attached to a number ("43 boxes"). Done: tests pin EML-019/020/021/022/023/024/025,
EML-006/008 and run_many's error row; no recommendation changes except status queries found in the register; pytest passes with no keys.

Wording fix, M1 + M2. M1: the scheme note and the old page say the expected-back figure covers every pair with stock,
including those to leave out (not "the rest"); old page label "Decision owner:". M2: the explain prompt names the rule behind
the recommendation and never says a decision was made; `explain` falls back to the template on decision wording.
Done: tests pin the scheme wording, each blocked phrasing, the allowed ones and the template; pytest and check set 20/20 pass.

T0-02b: tracing moves to LangSmith, keeping every behaviour of T0-02. `run()` makes a uuid4 run id, passes
a `LangChainTracer` with that id, run name, tag and metadata in the `graph.invoke` config when `LANGSMITH_API_KEY` is set,
and returns `trace: {"id": ...}` only if the client flushed within 3 s, else `trace: None`. `user_id` and `session_id` go to
trace metadata only. Without our tracer the run is inside `trace.off()`, so no env switch sends anything. Done: pytest, Vitest and typecheck pass with no keys; no trace of the previous tracing package left in `pilot/`.
Checked 15 Nov 2026: traces with tokens reach LangSmith from local runs and from Vercel; `/app/` works on the Vercel URL.
Vercel functions run in bom1 (Mumbai): set in the project settings and in `vercel.json` (`"regions": ["bom1"]` only);
checked 15 Nov 2026, `x-vercel-id` on `/api/*` reads `bom1::bom1::…`.
