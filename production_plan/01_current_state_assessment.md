# 01. Current state assessment

How this was done: every file in `pilot/` was read; `pytest -q` was run (89 passed, 2.6 s);
the app was started locally and each view was used in a browser at desktop width and at
375 px; the API was probed with malformed requests. Line references are to the code as of
commit `0cb4e6e`.

## 1. What the pilot is

- About 1,200 lines of Python, 620 lines of tests, and 140 lines of HTML, CSS and JavaScript.
- FastAPI with three routes: `/api/health`, `/api/emails`, `/api/run` ([app.py](../pilot/app.py)).
- One LangGraph graph with two model nodes and seven code nodes ([graph.py](../pilot/agent/graph.py)).
- Seven cleaned CSV files (9.8 MB, 103,558 rows) loaded into pandas on first use ([data.py](../pilot/agent/data.py)).
- Model: `openai/gpt-4o-mini` through OpenRouter ([llm.py:15](../pilot/agent/llm.py:15)).
- No database, no sign-in, no stored state.

## 2. Strengths to keep

These are design decisions that most production systems of this kind get wrong. They carry
over unchanged.

| Strength | Where | Why it matters |
|---|---|---|
| Code decides, the model never does | `rules.decide`, `graph.route` | The recommendation is reproducible and testable. |
| Model output is distrusted until found in the source | `graph.verify_form` | A hallucinated batch or quantity cannot reach a rule. |
| The explanation is checked and replaced if it invents a number | `graph.explain` | The prose cannot contradict the checks. |
| Every figure carries file and row numbers | `data.ev` | A finance user can check any claim by hand. |
| Every policy number in one file with its clause | [config.py](../pilot/config.py) | One place to change, one place to review. |
| "Needs a person" and "not found" are first-class results | `rules._r` | The tool says what it does not know. |
| The tool lists what it did not check | `views.scheme_outlook` `not_checked` | No false assurance on the stock norm or minimum order. |
| It still works with no model | `graph.explain` fallback, scheme and stock views | An outage degrades the note, not the decision. |
| Honest tests | `tests/` (70 test functions) | Rules have boundary tests; the graph is tested with stored forms. |

## 3. Findings

Severity: **High** blocks production use. **Medium** must be fixed before a wider rollout.
**Low** is polish or debt.

### 3.1 State, workflow and audit

| # | Sev | Finding | Evidence |
|---|---|---|---|
| A1 | High | Nothing is stored. A recommendation exists only in the browser until the tab changes. | [app.py:38](../pilot/app.py:38) returns the result and keeps nothing. |
| A2 | High | The human decision is never captured: no approve, reject, override, reason or approver. | No write route exists. |
| A3 | High | No audit trail: which data, which rule version, which model and prompt produced a result cannot be reconstructed later. | No versions recorded anywhere. |
| A4 | High | Two claims on the same batch checked at the same time would both pass the quantity rule, because the register is read-only. | `rules.check_quantity` reads `expiry_claims.csv`. |
| A5 | Medium | The same email is re-read by the model on every click and can give a different form each time. | `graph.read_email` has no cache or stored extraction. |
| A6 | Medium | Evidence is cut to the first 12 rows; the rest are a count. Enough for a screen, not for an audit. | [data.py:30](../pilot/agent/data.py:30) |

### 3.2 Security and privacy

| # | Sev | Finding | Evidence |
|---|---|---|---|
| S1 | High | No authentication or authorisation on any route. | [app.py](../pilot/app.py) |
| S2 | High | `/api/emails` serves the mailbox extract (names, bodies, stockist codes) to anyone. | [app.py:32](../pilot/app.py:32) |
| S3 | High | `/api/run` accepts a pasted email of any size from anyone and sends it to the model: open spend on the API key, no rate limit. | [app.py:22](../pilot/app.py:22), probed. |
| S4 | Medium | Errors return the exception type and message to the caller; a model failure message is put in the result notes. | [app.py:50](../pilot/app.py:50), [graph.py:284](../pilot/agent/graph.py:284) |
| S5 | Medium | Stockist emails go to a model through an aggregator (OpenRouter) with no recorded data-processing terms, region or retention setting. | [llm.py:14](../pilot/agent/llm.py:14) |
| S6 | Medium | No security headers (CSP, frame, referrer), observed on the response. The page builds HTML from strings; escaping is consistent today but is one slip from script injection, since email bodies are attacker-controlled. | [app.js:3](../pilot/public/app.js:3) |
| S7 | Low | Secrets: `.env` is not in git history (checked). The feedback pack reports the key was in the project zip; if it has not been rotated, rotate it. | `git log -- pilot/.env` is empty. |

### 3.3 Correctness and robustness

| # | Sev | Finding | Evidence |
|---|---|---|---|
| C1 | High | The data date is a constant, so "pending for N days", "last scheme window" and "last quarter" are all frozen at 30 Sep 2026. | [config.py:35](../pilot/config.py:35) |
| C2 | High | Quarter start is `DATA_AS_OF.month - 2`. For January or February this is 0 or -1 and `pd.Timestamp` raises. | [views.py:96](../pilot/agent/views.py:96) |
| C3 | Medium | The invented-number guard passes any number that is a substring of an allowed one, or contains one. A made-up "20" passes because "2026" is in the facts. | [graph.py:270](../pilot/agent/graph.py:270) |
| C4 | Medium | A pasted email with no `received_date` that the model reads as a claim raises `KeyError` in `check_lines`. | [graph.py:153](../pilot/agent/graph.py:153); the request model takes `email: dict` unvalidated. |
| C5 | Medium | Policy has one version. A claim must be judged under the policy in force on its date; only the ledger route has a start date. Scheme tiers are a tuple in code although Annexure B changes by circular. | [config.py:13](../pilot/config.py:13), [config.py:23](../pilot/config.py:23) |
| C6 | Medium | The return-rate table uses a hard-coded maturity date, so it never learns from newer batches. | [views.py:14](../pilot/agent/views.py:14) |
| C7 | Low | The C&F list is typed into the JavaScript rather than served by the API. | [app.js:5](../pilot/public/app.js:5) |
| C8 | Low | A model call is spent explaining results that need no explanation (claim not found, not a claim). | Probed: NOT FOUND returned a model-written note. |
| C9 | Low | Money is formatted two ways on one card: "INR 4,829,770" in the note and "INR 48,29,770" in the tile beside it. | Python `:,` in `graph.template_note`; `en-IN` in [app.js:4](../pilot/public/app.js:4). Seen on the Kolkata stock view. |

### 3.4 Data

| # | Sev | Finding | Evidence |
|---|---|---|---|
| D1 | High | Data arrives by a developer running a script against files in the repo. No feed, no schedule, no load record. | [prepare_data.py](../pilot/scripts/prepare_data.py) |
| D2 | Medium | Every lookup is a full scan of a DataFrame (93,063 sales rows). Fast enough now (scheme view for all six C&Fs: 0.8 s); will not hold with years of invoices and concurrent users. | [data.py:56](../pilot/agent/data.py:56) |
| D3 | Medium | `emails()` re-reads the CSV on every call. | [data.py:83](../pilot/agent/data.py:83) |
| D4 | Medium | Known holes are handled honestly but remain holes: no secondary sales, no stockist stock, batches before Oct 2023 archived, sales before Apr 2024 absent. | [config.py:33](../pilot/config.py:33) |
| D5 | Low | A stale 4,424-line run output is committed. | `checks/last_run_emails.json` |

### 3.5 Model use

| # | Sev | Finding | Evidence |
|---|---|---|---|
| M1 | High | Model quality is measured on 20 records, by recommendation only. There is no per-field score for extraction and no measured rate of wrong approvals. | `checks/check_set.csv` |
| M2 | Medium | One provider, one retry, a 40 s timeout, inside the web request. A claim check took 4.8 s in the session. | [llm.py:38](../pilot/agent/llm.py:38) |
| M3 | Medium | Model name comes from an environment variable and is not recorded with the result. A silent model change would alter extractions with no trace. | [llm.py:15](../pilot/agent/llm.py:15) |
| M4 | Low | The documented limits remain: a pack size written like a quantity can be taken as the quantity; the resubmission path depends on the model's label. | [README.md:40](../pilot/README.md:40) |

### 3.6 Engineering and operations

| # | Sev | Finding | Evidence |
|---|---|---|---|
| E1 | High | No logging, request IDs, metrics or error tracking. | No logging import anywhere. |
| E2 | High | No CI, no lint, no type checking, no build. | No `.github/`, no config files. |
| E3 | Medium | Six top-level pins, no lockfile or hashes; `uvicorn`, `pytest`, `httpx` are installed by hand. | [requirements.txt](../pilot/requirements.txt) |
| E4 | Medium | No deployment definition (no `vercel.json`, no Dockerfile). Serverless hosting suits neither pandas cold starts nor background work. | Repo listing. |
| E5 | Low | No tests of the frontend. The HTTP routes have a small test (`tests/test_graph.py` lines 202 to 206: health, emails, one run, 404, 400). An earlier version of this row wrongly said the routes were untested. | `tests/` |
| E6 | Low | `graph.py` mixes workflow, text parsing, stockist resolution and note writing in 313 lines. | [graph.py](../pilot/agent/graph.py) |

### 3.7 User experience

Detailed in [03_ui_ux_redesign.md](03_ui_ux_redesign.md). The headline items:

| # | Sev | Finding |
|---|---|---|
| U1 | High | No queue. One email at a time from a dropdown of 30. |
| U2 | High | No way to act on a recommendation. |
| U3 | High | The card reads "APPROVE / Decided by: …", which looks like a decision already made. |
| U4 | Medium | The rupee value of a claim is in the sixth row of a table, not in the header. |
| U5 | Medium | Scheme view: 90 rows on a page 14,015 px tall, no sort, filter, search or export. |
| U6 | Medium | Stock view at phone width: the table is 660 px wide in a 343 px column and rows are about 300 px tall, mostly blank. |
| U7 | Medium | Check names and evidence are internal: "party", "repeat", `packs_supplied_incl_free=1914`. |
| U8 | Low | Results disappear on switching tabs; no link to a result; the button is not disabled while a check runs. |

## 4. What this means

The rule logic is production quality in approach and needs a new home, not a rewrite. Everything
around it (storage, identity, ingestion, workflow, interface, operations) is absent rather than
wrong, which is the right state for a pilot. The plan is therefore mostly additive: wrap the
existing rules in an application, then replace the frozen CSV files with live data.
