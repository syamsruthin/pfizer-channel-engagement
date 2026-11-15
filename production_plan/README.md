# Project Sankalp: a production simulation for the pilot

Written 15 Nov 2026. Nothing in this folder has been implemented.

## Read this first

The folder was written in two passes.

- **Pass 1 (files 01 to 06)** treated the request as a plan for a real production system.
- **Pass 2 (file 07)** follows the clarified aim: a deployed pilot that *behaves like* a
  production workplace in the demo, in place of a basic one-form app. Not a real production
  project.

**[07_production_simulation_plan.md](07_production_simulation_plan.md) is the plan to build
from.** Files 02, 04 and 05 describe what real production would need; they are kept as source
material for the architecture note and the "risks and asks" slide, not as work.

## The short version

The pilot gets the hard part right: code decides, the model only reads and explains, and every
figure carries its file and rows. What it lacks for a convincing demo is a user doing a job.
Today a person picks one record from a dropdown and reads a verdict. Nothing can be decided and
nothing is recorded.

The simulation adds that, with no database and no queue (file 07, revision 2):

1. **A React interface** (Vite, TypeScript) with an inbox sorted by due date and rupees, a
   review screen with the email beside the checks, a scheme planner as a product-by-C&F grid
   with drop-and-recalculate, and a stock board ordered by days left.
2. **Dummy logins.** A sign-in screen of named demo users from the pack, one tap, no password.
   Each lands on their own screen, and every run is tied to that user.
3. **Langfuse tracing.** Every graph run is a trace with a span per node, the two model calls
   with tokens and cost, the demo user and session, and the person's decision attached.
4. **Stored readings.** The model's reading of the 30 emails is stored once; the inbox re-runs
   the rules on them live, with no model calls. Fast, and safe in a demo.
5. **Decisions** in the browser, mirrored to Langfuse, with a downloadable decision log.

**Update, 15 Nov 2026 (D157, D182):** read "Langfuse" in this file as **LangSmith**. Decisions become
LangSmith feedback on the run; see the opening note of file 07 section 6.

## What the brief says that shaped this

- No marks for a fancier stack; the marks are for the AI system, not the CSS.
- A database, queue or second framework appearing is listed as a warning sign.
- The live URL must open on a phone with no log-in.
- The live demo is 4 minutes.
- Discovery and research carry 40 of 100 points; the working pilot and accuracy carry 30.

So: no database, no real sign-in, and a hard cap on build time.

React and Langfuse were added on your instruction after this was read. The guide permits React
but gives it no marks and warns that it adds build steps, and it lists a second framework as a
warning sign. File 07 therefore starts with a half-day Tier 0 that proves the React deploy and
the Langfuse trace before anything else is built, with a fallback to plain JavaScript.

## Corrections to pass 1

| Earlier statement | Correction |
|---|---|
| "Protect the live URL" with access control (README, S-01, P0-01). | The brief requires the URL to open with no log-in. Protect the model budget with a spend cap, stored readings and an input length cap instead (file 07 section 6). |
| "No tests of the HTTP routes" (finding E5, item P0-16). | Wrong. `tests/test_graph.py` lines 202 to 206 test the routes through the test client. |
| Remove `checks/last_run_emails.json` (D5, O-12, P0-18). | Regenerate it as the stored readings the inbox uses (T1-01). |
| Move the frontend to React and TypeScript (P-03). | Revision 1 of file 07 said no; revision 2 says yes, on your instruction. Kept small: React, React Router, Vite, TypeScript, Vitest, nothing else. |
| Sign-in through the client's identity provider (S-03). | Dummy logins only: listed demo users, no password, role screens chosen in the browser. Not security, and labelled as such. |
| Logs, traces and metrics through a general telemetry stack (O-05, O-06). | Langfuse alone, for traces, tokens, cost and decisions. |

## Files

| File | What it covers | Status |
|---|---|---|
| [07_production_simulation_plan.md](07_production_simulation_plan.md) | Scope in three tiers, how it works without a database, the demo script, the calendar. | **Build from this** |
| [01_current_state_assessment.md](01_current_state_assessment.md) | Review of the pilot with file and line. | Valid, with the corrections above |
| [03_ui_ux_redesign.md](03_ui_ux_redesign.md) | UX findings from the browser session and the screen designs. | Design source for file 07 |
| [02_target_architecture.md](02_target_architecture.md) | What a real production system would look like. | Reference for the architecture note |
| [04_engineering_workstreams.md](04_engineering_workstreams.md) | Security, data, model quality, testing, operations for real production. | Reference for risks and asks |
| [05_roadmap_and_backlog.md](05_roadmap_and_backlog.md) | Six-phase production roadmap. | Superseded by file 07 |
| [06_decisions_and_risks.md](06_decisions_and_risks.md) | Decisions, assumptions, risks. | Decisions become asks to the steering group |

## Two fixes worth making whatever else is built

- The scheme view computes the quarter start as `month - 2`
  ([views.py:96](../pilot/agent/views.py:96)), which fails for a data date in January or February.
- The check on the model's note accepts an invented number that is a substring of an allowed
  one, for example "20" when "2026" is in the facts ([graph.py:270](../pilot/agent/graph.py:270)).

## Not checked

Only the local app was run; the deployed URL was not tested. Rupee sizes are quoted from
`notes/01_discovery_findings.md` and were not re-derived. Line counts and day estimates in
file 07 are estimates. Four technical points are unverified and listed in file 07 section 12:
whether `npm` runs in Vercel's build step for a FastAPI project, whether Langfuse prices the
OpenRouter model name without a custom definition, the exact Langfuse call for a score, and
the Node version the current Vite needs. Nothing was added to the project notes and no figure went through the
verifier.
