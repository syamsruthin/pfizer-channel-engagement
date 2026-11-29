# Project Sankalp — working agreement

Start sessions from this folder (the project root), not from `pilot/`, so the agents in `.claude/agents/` load.

## Who does what
Everything runs on Opus 5.5: thinking (main session, verifier, researcher) at high effort, coding (coder) at medium effort.

- **Main session (Opus 5.5, high)** — does the thinking itself: analysis, money sizing, design and architecture, pilot scope, plans for the coder, and writing the notes and deck. It does not write code beyond trivial edits.
- **coder** (Opus 5.5, medium) — all code: `pilot/`, scripts saved to `discovery/`, tests, deploy config, fixes. One slice per task.
- **verifier** (Opus 5.5 high, read-only, fresh context) — independent checks: re-derives numbers from raw rows, re-agrees check-set answers by hand, finds untested rules, reviews a coder change.
- **researcher** (Opus 5.5 high) — web research at source (regulators, tax rules, trade-channel practice) with citations, kept out of the main session's context.

## Flow
1. Main session plans the slice: files, behaviour, tests, what "done" means.
2. coder implements, tests, and explains the diff.
3. verifier checks the change and any number it puts on screen.
4. Main session relays the result; the user reads the diff and commits. One slice, one commit.

Run the verifier before any number goes into a note, the deck or the live URL — not only after code changes.

## Record everything (standing rule)
The user must be able to explain every aspect and decision of this project. Nothing may be missed.

- `notes/00_project_picture.md` — what the pack says (sources, rules, stakeholders, traps, client questions).
- `notes/01_discovery_findings.md` — every finding, with number, method, script and rows.
- `notes/02_decision_log.md` — every decision: what, why, alternatives dropped, where it lives, and whether the reason is recorded or inferred.
- `notes/03_work_log.md` — every piece of work in order: what was done, what it found, what it changed, dead ends included.
- `notes/04_domain_onboarding/` — pharma domain and project onboarding guide for a newcomer: channel, terms, stakeholders, every email and voice note, scenarios, workflow, requirements, and a central traceability matrix (README explains the labels and source keys).
- `notes/05_app_guide/` — the pilot screen by screen: how to use each tab, what every label, badge, check and figure means, how it is worked out, and a demo script with likely questions (README is the index).
- `notes/06_scheme_figure_plan.md` — plan for the one scheme figure (₹10 per ₹100, ₹3.6 cr): numbers, exact edits, order of work, panel questions.
- `notes/07_final_reconciliation_and_qa.md` — the pre-submission numerical reconciliation (problems 3 and 5, the ₹1) and the final QA report (fixes, test results, deployment, remaining risks).
- `notes/research/` — sourced fact tables from the researcher, one dated file per question (item, finding, source URL, date read, confidence).

Rules:
- Write to the notes in the same turn the work happens, before reporting it as done. Work that is not in the notes is not finished.
- Record dead ends, rejected options, corrections and things that could not be verified, not only results.
- Any change to `pilot/` or `discovery/` gets a decision-log entry for each choice in it (a rule, a threshold, a status, a file, a library) with the reason.
- Never delete or rewrite history: when something changes, add a new entry and mark the old one "replaced by".
- If a reason is not known, write "not recorded" and ask the user. Do not make one up.
- Sub-agents end every report with a "For the notes" section; the main session copies it into the notes in full.
- New kinds of content get a new numbered file in `notes/` and a line in this list.

## Scripts and queries
Thinking agents may run existing scripts and throwaway read-only queries. Anything saved to `discovery/` or `pilot/` is written by the coder.

## Ground rules
- Money first: rank work by rupees a year recovered.
- Every number sourced to file + row or clause; "not found" / "needs a person" over a guess.
- Code does facts and rules; the model only reads, classifies and explains.
- Use `.venv/bin/python` for Python work.
- `pilot/AGENTS.md` is a graded deliverable and the coder's instructions: keep it short and true.
