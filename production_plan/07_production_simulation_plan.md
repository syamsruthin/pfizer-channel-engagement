# 07. Production simulation plan (the operative plan for the submission)

Revision 2, 15 Nov 2026. Changes from revision 1, on your instruction: the interface is built
in **React**, **Langfuse** traces every run with model cost, and **dummy logins** replace the
plain role picker. Section 11 lists what changed.

**Update, 15 Nov 2026 (D157, D182):** the tracing tool is now **LangSmith**, not Langfuse. Section 6 is
kept as written for the record; read it with the substitutions in its opening note.

The aim is not a real production system. It is a deployed pilot that behaves like a production
workplace in the demo. This file is the plan to build from; files 02 and 04 are reference for
the architecture note and the "risks and asks" slide.

Nothing here has been implemented.

## 1. What the brief says, and where this plan departs from it

Read from `03_build_and_deploy_guide.pdf`, `how_are_you_evaluated.png`, `demo_plan.png` and
`Deliverables.png`.

| Fact from the brief | Effect on this plan |
|---|---|
| Scoring: discovery 20, research 20, design 15, money and coverage 15, working pilot 15, accuracy 15. | The pilot and its accuracy are 30 points. The build must leave time for the notes and deck. |
| The one fixed requirement is a LangGraph graph. "Streamlit, Gradio, React or Next.js" are allowed on "your own path". | React is permitted. |
| "No marks for a fancier stack." React "adds build steps you will have to debug." "You own the debugging." | React and Langfuse earn nothing by themselves. They earn marks only through what they let the demo show: a user deciding, and a traceable run. De-risk the build and deploy on day one. |
| Warning sign: "a database, vector store, queue or second framework has appeared". | React is a second framework and Langfuse a new service. This is a deliberate departure. Still no database and no queue. |
| "The panel will ask any of you about any line." | Keep the React code small and plain. Few libraries. Read every diff. |
| The URL must work "on a phone that has never seen it, with no log-in". | Dummy logins must not block anyone: one tap on a listed demo user, no password. |
| Live demo is 4 minutes. | Built around one 4-minute path (section 9). |
| Not rewarded: "a chatbot with no user or decision", "numbers nobody can reproduce", "a diagram that doesn't run". | Dummy users give the named user. Evidence stays on every number. A Langfuse trace is the graph diagram, running. |

## 2. The idea

A simulated working day at the client, 16 Oct 2026. A person signs in as a named demo user and
lands on their own screen. The claims executive works an inbox of 30 emails the system has
already read and checked, decides each one, and leaves a decision log the Controller can audit.
The National Sales Manager drops product and C&F pairs in a scheme grid and watches the totals
move. The Regional Distribution Manager sees lots ordered by days left. Every run, model call,
cost and decision is visible in Langfuse.

| Real | Simulated, and labelled as such |
|---|---|
| Every rule and recommendation (`rules.py`, `views.py`) | Sign-in: demo users, no passwords, no accounts |
| File-and-row evidence | Mail arrival: the 30-message extract stands in for a mailbox feed |
| The LangGraph graph, run live on request | Decision storage: the browser, mirrored to Langfuse; no database |
| The model reading an email, verified in code | Credit note handoff: a logged line, nothing is sent |
| Tracing, token counts and model cost in Langfuse | "Today": the date of the latest email in the extract |
| The check set and tests | Access control: screens are chosen by role in the browser only |

A line in the header says "Simulation" and opens an About panel with this table.

## 3. Architecture of the simulation

```
 Browser: React app (static files)                     Vercel function: FastAPI
 ┌──────────────────────────────────┐   /api/*        ┌────────────────────────────┐
 │ Demo sign-in → role screens      │ ───────────────▶│ app.py  routes only        │
 │ Inbox · Review · Decision log    │  X-Demo-User    │ agent/graph.py  LangGraph  │──▶ OpenRouter model
 │ Scheme grid · Stock board        │  X-Session      │ agent/rules.py, views.py   │
 │ Decisions in localStorage        │ ◀───────────────│ data/*.csv, readings JSON  │
 └──────────────────────────────────┘  result +       └─────────────┬──────────────┘
                                        trace id                     │ callback handler
                                                                     ▼
                                                        Langfuse Cloud: traces, spans,
                                                        tokens, cost, decision scores
```

The server stays stateless, so Vercel works as it does today. State lives in two places:
the browser (decisions, the signed-in demo user) and Langfuse (the durable, server-side record).

### Stored readings

The model's reading of each of the 30 emails is stored once in the repository (the form
returned, the model name, the date read). `checks/last_run_emails.json` holds an older version
and is regenerated. When the inbox loads, the server runs `verify_form` and the rules on the
stored forms, live and in code. The inbox therefore makes no model calls, cannot fail on a
provider outage during the demo, and still reflects the current rules.

### Live read on request

Each claim has a "Read this email again, live" button that runs the full graph with the model.
The result carries the Langfuse trace ID, and the screen shows the steps the graph took.

## 4. React front end

**Stack.** Vite, React and TypeScript in `pilot/web/`. React Router with hash routes, so a
static host needs no rewrite rules. Plain CSS with a small set of design tokens. A typed
`fetch` wrapper that attaches the demo user and session headers. No UI kit, no state library,
no data-fetching library: local state and one context for the signed-in user are enough at
this size. Vitest for the few pure functions (money format, scheme totals, decision log).

**Screens** (designs in file 03):

| Route | Screen | Demo user who lands here |
|---|---|---|
| `#/signin` | Demo sign-in | Everyone |
| `#/claims` | Inbox | Claims executive |
| `#/claims/:id` | Claim review and decision | Claims executive |
| `#/log` | Decision log, with trace links | Controller |
| `#/schemes` | Scheme grid | National Sales Manager, CFO |
| `#/stock` | Stock board | Head of Supply Chain, Regional Distribution Manager |
| `#/about` | What is real and what is simulated | Everyone |

**Shape of the code.** One file per screen, a handful of shared components (money, date,
recommendation badge, evidence drawer, clause link, trace link), one API module, one types
module. Target under about 1,200 lines of TypeScript in total. That is an estimate.

**Build and deploy.** Vercel's FastAPI support serves `public/` from its CDN and allows a build
command, set as `[tool.vercel.scripts] build` in `pyproject.toml` or `buildCommand` in
`vercel.json` (Vercel docs, read 15 Nov 2026). Plan:

1. Vite builds into `pilot/public/`.
2. Try the Vercel build command first, on a preview deployment.
3. **Not verified:** whether `npm` is available in that build step for a Python project. If it
   is not, the fallback is to build locally and commit the built files in `public/`, which
   deploys exactly as the pilot does today.

Locally, the Vite dev server proxies `/api` to uvicorn on port 8000, and
`.claude/launch.json` gains a second entry. The local Node is 20.10; recent Vite releases need
a newer Node, so check the required version before scaffolding and upgrade or pin.

**What this replaces.** `public/index.html`, `app.js` and `style.css` are removed once the
React build reaches the same three views. Until then both exist, and the old page is the
fallback if the React build is not ready.

## 5. Dummy logins

- A sign-in screen lists the demo users as cards. One tap signs in. There is no password field,
  so the URL still opens for anyone on any phone, as the brief requires.
- The cards use the people in the pack so the panel sees themselves in it. From
  `notes/04_domain_onboarding/05_stakeholders.md`: Rohan Mehta (CFO), Kavita Rao (Head of
  Supply Chain), Arjun Sethi (National Sales Manager), Neha Bansal (Controller). The three
  marked "on the panel" there are the first three. The claims executives are not named in the
  pack (the Controller has "a team of two"), so that card is labelled by role. Take the
  Regional Distribution Manager's name from the stakeholder note; it was not checked here.
- Signing in stores the user in the browser and sends two headers with every request: the demo
  user's ID and a session ID. The server passes both to Langfuse, so every trace is tied to a
  user and a session. That is the point of the login beyond appearance.
- Each role lands on its own screen and sees its own menu. This is enforced in the browser
  only; the API does not check it. The About panel says so. Do not present it as security.
- The header shows who is signed in, with a switch-user control for the demo.
- Every decision in the log carries the demo user who made it. A second-approval rule can be
  shown cheaply: an override decided by the claims executive appears in the Controller's log
  as "awaiting second approval" (Tier 3).

## 6. Langfuse (replaced by LangSmith, 15 Nov 2026, D157, D182)

**Read this section with these changes.** The pilot traces with LangSmith (`langsmith` package,
already a dependency of `langchain-core`). What is traced is unchanged: one trace per run named
by view, a run per graph node, each model call with tokens, user and session in metadata.
Differences: our code attaches a `LangChainTracer` per run only when `LANGSMITH_API_KEY` is set,
and runs without it under `tracing_context(enabled=False)`, so LangChain's global switch traces
nothing; the trace id is a uuid chosen before the run and passed as `run_id`; a person's decision
becomes LangSmith **feedback** on the run, not a Langfuse score (call not yet read at source);
cost needs a custom price entry whose match pattern covers `openai/gpt-4o-mini`; a single trace
can be shared by public link (documented). Free Developer plan (pricing page, 15 Nov 2026):
1 seat, 5,000 base traces a month, 14-day retention, US or EU. A claim run counts as one trace.
Production: LangSmith self-hosting is Enterprise only, so the production line is "self-host
(Enterprise) or mask email bodies before sending". Analysis: `notes/03_work_log.md`, 15 Nov 2026.

**Reading traces back (D183, 15 Nov 2026).** LangSmith's old run lookup and run search
(`read_run`, `list_runs`, `get_run_url`) stop working on 31 Jan 2027. T0-03 (cost check), T1-06
(decisions as feedback) and T1-07 ("View trace" link) use the SmithDB-backed methods from the
start: `client.runs.query` / `runs.retrieve` / `runs.get_url`, and `client.traces.query` for
trace totals (`trace_aggregates`: total tokens and cost, no prompt/completion split). Watch:
only the ID is returned unless fields are listed in `selects` (uppercase); `min_start_time`
defaults to one day ago; a run's tokens and cost exclude its children; the project is passed by
ID, not name; `runs.get_url` needs the project ID and trace ID. Before planning T0-03 and T1-06,
read at source whether the Python methods have a non-async form and whether `create_feedback`
needs the project ID. Guides: docs.langchain.com/langsmith/smithdb-sdk-migration (and its
`-runs`, `-query-runs` pages).


### What is traced

| Item | How it appears in Langfuse |
|---|---|
| One graph run (`/api/run`) | One trace, named by view (`claim-email`, `claim-register`, `scheme`, `stock`) |
| Each graph node | A span with its input, output and duration, created automatically by the callback handler |
| Each model call (read, explain) | A generation with prompt, response, tokens and cost |
| Who and when | `user_id` = demo user, `session_id` = browser session |
| What it was about | Tags: view, recommendation, note source (model or template). Metadata: email or claim ID, data date, rules hash, model name, prompt hash, git commit |
| The rule checks | The output of the `check_lines` or `claim_status` node: every check, status, clause and evidence rows |
| Fields the code refused from the model | The output of `verify_form` (`dropped`) |
| A person's decision | Scores attached to the trace: the decision, and whether it was an override, with the reason as the comment |
| Check-set runs | Tagged `check-set` with the git commit, so every accuracy claim has traces behind it |
| Inbox load | One trace for the batch, not thirty. See "Budget" below |

### Wiring

Confirmed from the Langfuse documentation on 15 Nov 2026:

- `from langfuse.langchain import CallbackHandler`, passed as
  `config={"callbacks": [handler]}` to `graph.invoke`. User, session and tags go in the
  config's `metadata` as `langfuse_user_id`, `langfuse_session_id` and `langfuse_tags`.
- Environment variables: `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY`, `LANGFUSE_BASE_URL`.
- The SDK sends events in the background. In a short-lived function they must be flushed
  before the response returns (`get_client().flush()`), or traces are lost when Vercel freezes
  the function. This adds some latency to each request; measure it.
- The current Python SDK requires `langchain-core` 1 or later. The pilot pins 1.7.6.

To build:

- One change in `graph.run()` to attach the handler and metadata, only when the Langfuse keys
  are set. With no keys the app and all tests run exactly as now.
- `run()` returns the trace ID. The React app shows a "View trace" link on every result.
- A small `POST /api/decision` route that records the decision as scores on that trace. It
  writes nothing else. **Not verified:** the exact score call in the current SDK; read the
  SDK reference before writing it.
- `langfuse` pinned in `requirements.txt`; the three variables in `.env.example` and in
  Vercel's environment settings.

### Cost

Langfuse works out cost in one of two ways: it is sent with the generation, or it is inferred
by matching the model name to a price definition and multiplying by the token counts. If the
name matches no definition, no cost is shown.

- The model name here is `openai/gpt-4o-mini`, the OpenRouter form. **Not verified:** whether
  Langfuse's built-in definitions match it.
- Langfuse documents direct capture of OpenRouter's own cost figure only for its OpenAI SDK
  wrapper, not for the LangChain path this pilot uses.
- So the reliable route is a **custom model definition** in the Langfuse project settings for
  `openai/gpt-4o-mini`, with OpenRouter's input and output prices. Cost is then inferred from
  the tokens the callback already reports.
- Check it once: run the 20-record check set, then compare Langfuse's total cost for those
  traces with OpenRouter's activity page for the same calls. Record the two numbers. Only then
  quote a cost per claim on a slide.
- What this gives the deck: cost per claim read, cost per day by user, and the share of runs
  that needed no model at all (scheme, stock, inbox, not-found).

The app itself shows tokens and a trace link, not rupees. Cost is read in Langfuse, where it
is computed, so there is one source for the number.

### Plan limits and budget

Langfuse Cloud's free Hobby plan (pricing page, 15 Nov 2026): 50,000 billable units a month,
where traces, observations and scores each count; 30 days of data access; 2 users; regions
in the EU, the US and Japan.

- A single claim run produces a trace plus roughly ten to fifteen observations. That is an
  estimate; count the real number on the first trace. At that rate the allowance covers a few
  thousand runs, which is ample, provided the inbox is not traced as thirty separate runs on
  every page load. Trace the inbox as one batch and cache its result in memory.
- Two users: you and one other. The panel cannot browse the project. **Not verified:** whether
  a single trace can be shared by public link on this plan. If not, show Langfuse from your
  own signed-in browser during the demo.
- 30 days of access is enough for 22 Nov. Keep screenshots of the key traces for the deck.
- There is no India region. The data is fictional, so this is acceptable here. In the
  architecture note, say that production would self-host Langfuse (it is open source) or mask
  email bodies before sending.

### What Langfuse does not replace

The file-and-row evidence stays in the application's own response and on screen. Langfuse is
the run log and the cost meter; it is not where a finance user checks a number.

## 7. Scope, in three tiers

Each row is one slice and one commit. Stop at the end of any tier.

### Tier 0: de-risk the two new parts (half a day, do first)

| ID | Slice | Done when |
|---|---|---|
| T0-01 | Scaffold `pilot/web/` with Vite, React and TypeScript. One page that calls `/api/health`. Deploy to a Vercel preview. | The page loads from the preview URL on a phone and shows the health result. The build route (Vercel build command, or committed files) is settled. |
| T0-02 | Attach the Langfuse handler in `graph.run()` behind the environment keys; flush before returning. Run one claim locally and one on the preview. | Both traces appear in Langfuse with node spans and two generations. Tests pass with no keys set. |
| T0-03 | Add the model price definition; run the check set tagged `check-set`; compare cost with OpenRouter. | The two totals are written down and agree, or the difference is explained. |
| T0-04 | Update `AGENTS.md`: React in `web/`, Langfuse, the simulation's real and simulated parts. | It is short and true. |

If T0-01 is not working by the end of the first day, fall back to the plain-JavaScript version
of this plan and keep Langfuse, which is independent of the front end.

### Tier 1: the claims workplace (about 2 days)

| ID | Slice | Done when |
|---|---|---|
| T1-01 | Backend fixes a panel could trip over: quarter-start arithmetic (`views.py:96`); exact-match number guard (`graph.py:270`); typed request with a length cap on pasted email; no exception text in responses; no model call for not-found and not-a-claim; one money format with lakh and crore. | A failing-then-passing test for each. |
| T1-02 | Regenerate stored readings as `data/email_readings.json`; `GET /api/inbox` re-checks all 30 with no model call, as one Langfuse trace. | A test asserts 30 rows, zero model calls, and agreement with the check set. |
| T1-03 | App shell, demo sign-in, role landing pages, header with user and "Simulation" link, About panel. Headers sent on every request. | Signing in as each user lands on the right screen; a trace shows that user and session. |
| T1-04 | Inbox: stockist, value, recommendation, deciding reason, days left on the 30-day limit. Sort and filter. Cards at phone width. | Usable at 375 px. |
| T1-05 | Review: email beside the result. "Recommended" and "Decision owner". Value in the header. Failed checks open, passed checks folded. Plain check names. Evidence drawer. | No code identifier on screen. |
| T1-06 | Decisions: approve, reject, send to a person; a reason is required on an override. Stored in the browser and sent to `POST /api/decision` as Langfuse scores. Inbox counter updates. | The decision survives a reload and appears on the trace with the user. |
| T1-07 | Live read: button runs the graph; the screen shows the steps, the dropped fields, tokens, and a "View trace" link. | The link opens the matching trace. |
| T1-08 | Decision log for the Controller: who, when, recommendation, decision, reason, versions, trace link; CSV download. | Each row opens its trace. |

### Tier 2: the larger-rupee views (about 1 day)

| ID | Slice | Done when |
|---|---|---|
| T2-01 | Scheme grid: 15 products by 6 C&Fs, each cell showing the recommendation and the first batch's shelf life. | The empty C&Fs are visible at a glance on a laptop. |
| T2-02 | Click a cell, row or column to drop or include it; totals update from the per-pair figures the server returns. | A Vitest test proves the total equals the sum of included cells. |
| T2-03 | Cell detail with reason, clause and evidence; the "not checked" list stays visible; CSV download. | Evidence is one click from any cell. |
| T2-04 | Stock board: lots as cards by days until blocked, all six C&Fs with a filter; each zero-stock product shows the giving C&F. | No horizontal scroll at 375 px. |
| T2-05 | Remove the old `index.html`, `app.js`, `style.css`. | Only the React build is served. |

### Tier 3: only if time remains

| ID | Slice | Note |
|---|---|---|
| T3-01 | Highlight in the email the words each field was read from. | Strong for trust. |
| T3-02 | Second approval: an override waits in the Controller's log for a second demo user. | Shows segregation of duties with two logins. |
| T3-03 | "New email arrives" through the live graph. | Adds a live dependency to the demo path. |
| T3-04 | The check set as a Langfuse dataset, scored per run. | Makes accuracy visible over time; not needed for the submission. |

### Not doing

Real authentication, a database, a job queue, a mail connector, an as-of date refactor,
feeding decisions back into the rules, and prompts managed in Langfuse (they stay in
`prompts.py`, as `AGENTS.md` requires). Files 02 and 04 describe these as what production adds.

## 8. Keeping it explainable and accurate

- No slice changes a rule's outcome except the two fixes in T1-01. `pytest` and the check set
  run after every slice.
- Langfuse must never affect a result. If it is unreachable the request still succeeds; add a
  test that runs the graph with a failing handler.
- New Python dependency: `langfuse` only. New JavaScript dependencies: React, React Router,
  Vite, TypeScript, Vitest. Nothing else without a reason written in `AGENTS.md`.
- You will be asked about any line. For each React file, be able to say what it shows, where
  its data comes from, and what state it holds.

## 9. The 4-minute demo this is built for

| Time | On screen | Point made |
|---|---|---|
| 0:00 | Demo sign-in. Tap the claims executive. Inbox of 30 by due date, with rupee values. | A named user with a day's work. |
| 0:25 | Open a rejected claim. Email beside the failing check, clause and source rows. Reject it. | Code decides; every figure is sourced; the person decides. |
| 1:05 | Open the email with text addressed to an AI. It was ignored; every rule still applied. | Untrusted input cannot move a recommendation. |
| 1:30 | "Read again, live". Steps appear. Open the trace: nodes, the two model calls, tokens, cost, the user, the decision score. | The graph runs, and every run is traceable and costed. |
| 2:15 | Switch user to Neha Bansal. Decision log with versions and trace links. | The record an auditor needs. |
| 2:35 | Switch to Arjun Sethi. Scheme grid; drop the empty C&Fs; totals move. | The largest rupee problem, as a decision. |
| 3:30 | Kavita Rao, on a phone: lots by days left in Kolkata. | Works where it is used. |
| 3:50 | About panel. | Honest about the gap to production; leads into the asks. |

Keep the Langfuse project open in a second tab, already signed in. Pick the two claim emails
in advance and confirm both are in the check set.

## 10. Calendar to 22 Nov (submission date revised to 29 Nov 2026)

A proposal. Submission opens Fri 20 Nov and closes Sun 22 Nov. React and Langfuse add about a
day to revision 1, taken from the slack that was there.

| Day | Build | Other deliverables |
|---|---|---|
| Sun 15 | Tier 0 | |
| Mon 16 | T1-01 to T1-04 | |
| Tue 17 | T1-05 to T1-08; deploy; test on a phone | Research at source |
| Wed 18 | T2-01 to T2-03 | Discovery note draft |
| Thu 19 | T2-04, T2-05; freeze the code | Architecture note draft |
| Fri 20 | Fixes only; re-run the check set with traces; re-agree its answers | Deck |
| Sat 21 | | Rehearse twice against the live URL; finish notes |
| Sun 22 | | Submit |

The repository has no discovery note, architecture note or deck yet, and research at source
was open at the last record. Those carry 40 points against the pilot's 30. Cut lines, in order:
drop Tier 3; drop Tier 2 (the scheme and stock screens then stay as simple React tables of the
existing output); if Tier 0 fails, drop React and keep Langfuse.

## 11. What changed from revision 1

| Revision 1 | Revision 2 |
|---|---|
| Plain JavaScript in `public/`, no build step | React, TypeScript and Vite in `pilot/web/`, built into `public/` |
| A role picker in the header | A demo sign-in screen with named users, tied to Langfuse user and session |
| A trace list returned by `run()` and shown on screen | Langfuse traces, with a link from every result; the on-screen steps remain |
| Decisions in the browser only | Browser, mirrored to Langfuse as scores on the trace |
| Tokens shown on screen; no cost | Tokens on screen; cost in Langfuse, checked against OpenRouter |
| No new dependency | `langfuse` in Python; React, React Router, Vite, TypeScript, Vitest in `web/` |
| About 2.5 days of build | About 3.5 days of build |

## 12. Not verified

- Whether `npm` runs in Vercel's build step for a FastAPI project (T0-01 settles it).
- Whether Langfuse prices `openai/gpt-4o-mini` without a custom definition, and whether its
  cost matches OpenRouter's (T0-03 settles it).
- The exact Langfuse call for attaching a score, and whether traces can be shared by link on
  the free plan.
- The Node version the current Vite needs.
- All day, line and unit counts in this file are estimates.
