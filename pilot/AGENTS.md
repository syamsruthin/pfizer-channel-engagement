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
- Code nodes: `verify_form`, `check_lines`, `claim_status`, `not_a_claim`, `reader_failed`, `scheme`, `stock`.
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
- Business rules live in `agent/rules.py` and `agent/views.py` as plain Python, each with a pytest test.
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
Wording fix, M1 + M2. M1: the scheme note and the old page say the expected-back figure covers every pair with stock,
including those to leave out (not "the rest"); old page label "Decision owner:". M2: the explain prompt names the rule behind
the recommendation and never says a decision was made; `explain` falls back to the template on decision wording.
Done: tests pin the scheme wording, each blocked phrasing, the allowed ones and the template; pytest and check set 20/20 pass.

## Previous task
T1-03+: demo sign-in, app shell and role screens in `web/`, on the existing APIs. `#/signin` (demo users as cards, no password,
labelled simulated), a shell with role menu and switch-user, `#/claims` inbox, `#/claims/:id` review (`view: "email"`),
`#/schemes`, `#/stock`, `#/about`. Every request sends `X-Demo-User` and `X-Session-Id`; `/api/run` passes them to `run()` as
`user_id` / `session_id` (trace metadata only). `/` redirects to `/app/`; the old page moves to `/classic`.
Done: pytest, typecheck, Vitest and build pass; checked at 375 px and desktop. No decision buttons, no stored readings, no `#/log`.

## Earlier task
T0-02b: tracing moves to LangSmith, keeping every behaviour of T0-02. `run()` makes a uuid4 run id, passes
a `LangChainTracer` with that id, run name, tag and metadata in the `graph.invoke` config when `LANGSMITH_API_KEY` is set,
and returns `trace: {"id": ...}` only if the client flushed within 3 s, else `trace: None`. `user_id` and `session_id` go to
trace metadata only. Without our tracer the run is inside `trace.off()`, so no env switch sends anything. Done: pytest, Vitest and typecheck pass with no keys; no trace of the previous tracing package left in `pilot/`.
Checked 15 Nov 2026: traces with tokens reach LangSmith from local runs and from Vercel; `/app/` works on the Vercel URL.
Vercel functions run in bom1 (Mumbai): set in the project settings and in `vercel.json` (`"regions": ["bom1"]` only);
checked 15 Nov 2026, `x-vercel-id` on `/api/*` reads `bom1::bom1::…`.
