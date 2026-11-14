# Our analysis of the feedback pack: what to take, adapt and drop

Written 14 Nov 2026 by the main session. It covers all 12 files in this folder (README and reports 01 to 11),
compared against `notes/00` to `notes/03`, the pilot code as it stands today, and the scoring in the brief.

Numbers marked **[V]** were re-derived from the raw CSVs by the verifier on 14 Nov 2026 (section 9). Everything
else quoted from the pack is the pack's own claim.

---

## 1. Verdict

The pack is a careful static review, and its reading of the case agrees with ours. Its best contributions are
one security finding, one correction to our notes, and four places where a number or a label on screen claims
more than the data supports. Most of the rest is a plan for taking the pilot to production, which the brief does
not ask for and partly forbids.

| | Count | What it is |
|---|---|---|
| Take as written | 9 items | Section 4 |
| Take the concern, change the remedy | 8 items | Section 5 |
| Already done since the review, or an artefact of the zip | 9 items | Section 6 |
| Drop | 14 items | Section 7 |
| Things the pack does not cover that carry marks | 8 items | Section 8 |

**The single biggest risk in following the pack literally:** its backlog spends the eight days on hardening and
governance, and has nothing on "Research and reasoning", which is 20 of the 100 marks and has not started.

---

## 2. What the pack is, and how far to trust it

- **Source.** A review of `pfizer-fde-use-case.zip`, which sits in the project root and was made at 10:26 on
  14 Nov. The pack was written at 12:18. Two code slices (D79, D81) and a check-set run happened after that, so
  the pack describes an older state.
- **Method.** The reviewer read every file and recomputed nine measures from the cleaned CSVs with plain CSV
  parsing. It ran nothing: no tests, no API, no model call, no discovery script (pack README, "Important limits").
- **What that means.**
  - Its code findings are from reading, so each one had to be checked against the code. I did that for every
    finding listed in sections 4 and 5.
  - Its recomputed numbers are a second, independent method on the same data. All nine agree with ours
    (section 9). That is useful support, not a replacement for our own verifier.
  - Its "not proven" list (tests not run, check set not run) is a statement about the review, not about the pilot.
- **Standard it judges against.** A controlled pilot handling real money at a real company. The brief judges
  against six criteria (`notes/00` §2) and a three-rule accuracy bar on a live URL with no log-in. Where the two
  standards differ, the brief wins. This is the reason for most of section 7.
- **Labels.** The pack tags every statement as source fact, prior analysis (our notes) or its own review. That
  discipline is worth copying in the deck's evidence appendix.

---

## 3. The pack against the scoring

| Criterion | Marks | What the pack adds | What it leaves out |
|---|---|---|---|
| Problem discovery | 20 | Confirms the framing and nine reconciled measures. Challenges how the two largest numbers are worded. | Nothing new found in the data. No new problem. |
| Research and reasoning | 20 | Nothing. | The whole criterion: regulator, tax and trade-practice research at source. |
| Design choices | 15 | Endorses the code/model split, the single graph and the small stack. Flags two labels that over-claim. | The graph-shape question (D80), cost per run. |
| Money and coverage | 15 | Money categories and a no-double-count rule. | Advises against a total; the brief asks for rupees a year. |
| Working pilot | 15 | Key exposure; input limits. | Deploying early; the phone test; the no-log-in requirement (it recommends the opposite). |
| Accuracy | 15 | Independent check-set labels, false-approve rate, untested rules, line-level reading of quantities. | The check set has since been run (20 of 20). |

---

## 4. Take as written

Ordered by how much is at stake. "Ref" is the pack file and item. "Checked" is what I confirmed myself.

### T1. Replace the OpenRouter key and remove the zip that contains it
- **Ref:** 05 P0; 08 SEC-01; 11 DR-06.
- **Checked:** `pfizer-fde-use-case.zip` in the project root contains `pilot/.env`, holding the same key value as
  the file on disk **[V]**. The zip was given to
  an outside reviewer, so the key has left this machine. No file in this folder contains the key value **[V]**.
- **Do:** revoke the key at OpenRouter and create a new one (only you can do this). Delete the zip, or rebuild it
  without `pilot/.env`, before `git init`, so it can never be committed.
- **Add (mine, not the pack's):** set a spending limit on the new key. The brief requires a live URL with no
  log-in, and the page accepts a pasted email, so anyone with the URL can spend the key.
- **Cost:** ten minutes. No code.

### T2. The scheme view's CAN RUN says more than was checked
> **Built 14 Nov 2026 as slice D85** (`notes/02` section O). **Correction:** the text below says the 1.5× minimum
> order cannot be tested for lack of secondary sales data. That is wrong. The rule is on stockist purchases, which
> `primary_sales.csv` holds; it is not tested in this view because the view is by product and C&F before any order
> exists. The same error is in §10 item 2. Found by the verifier against the policy PDF.
- **Ref:** 05 P1 (scheme view); 08 COD-01; 11 DR-08.
- **Checked:** `views.py` gives CAN RUN when there is stock and the first batch has at least 60% of shelf life.
  It does not test stockist stock against 2.5 months (§4.5) or the 1.5× minimum order (Annexure B), and it
  cannot, because there is no secondary sales data (D38). Both numbers sit unused in `config.py`
  (`SCHEME_STOCK_NORM_MONTHS`, `SCHEME_MOQ_MULTIPLE`), which we had already flagged.
- **Why it matters:** rule 2 of the accuracy bar. A label that reads as "compliant" when two of the policy's
  tests were never run is close to a guess. The NSM on the panel is the person most likely to press on it.
- **Do:** rename CAN RUN to a label that states only what was tested, and print on the view which policy tests
  were not run and why. That also gives the two unused config values a job. Wording is your call (section 10).
- **Cost:** one small slice: label, one fixed line of text, one test, README line.

### T3. Free goods were under the cap in the latest quarter; our notes imply the opposite
- **Ref:** 01 (business thesis table); 04 (recomputed metrics); 10 (evidence discipline).
- **Checked:** free goods were 2.82% of primary in FY27 Q2 (Jul to Sep 2026), ₹1.42 cr on ₹50.28 cr **[V]**.
  The 21 Aug draft circular expected about 4.1%. `notes/00` line 461 reads that email as "cap breach planned in
  advance". The plan was to breach; the outcome did not.
- **Still true:** the cap was exceeded in 7 of the last 8 quarters **[V]**, as `notes/01` says. The one quarter
  under the cap is the latest, which is the quarter the scheme view prints on screen.
- **Why the quarter came in low:** see section 9, item 4. In the scheme window of 22 to 30 Sep, ₹9.78 cr of scheme-SKU
  orders went unsupplied **[V]**. "Under the cap" coincides with the stock-out; cause is not shown.
- **Do:** add a correction entry to `notes/01` (not a rewrite), and prepare the answer for "your own screen says
  2.8%, under the cap".

### T4. Defend the two largest numbers before they go on a slide
- **Ref:** 04 H2 and H3; 11 A-01, A-02; 03 "decisions that need reframing".
- **₹3.79 cr a year, scheme excess.** The pack's objection: the scheme and non-scheme groups differ in shelf
  life, SKU and place, so the raw gap is not all scheme effect. We already hold half the answer: `notes/01` §6
  shows schemes add four to five points of returns within every shelf-life band. What is missing is the excess
  recomputed with band-matched rates, giving a low and a high figure. One script.
- **₹5.15 cr a year, unsupplied outside scheme windows.** The pack's objection: some lines are credit blocks or
  were re-ordered. Two checks are possible from the data we have, and the pack misses both:
  1. Split the lines by whether the C&F had the SKU in the nearest month-end snapshot. `notes/00` §19.1 item 5
     said to do this and it was not done.
  2. For each unsupplied line, was the same stockist supplied the same SKU within 30 days? That measures
     re-ordering directly.
- **Do:** one discovery script each from the coder, then the verifier. Report each figure as a range with its
  method.

### T5. Have the check-set answers re-agreed independently, and report wrong approvals separately
- **Ref:** 07 §3 and release gate G2; 08 REL-02; 11 A-08, DR-09.
- **Checked:** our own open item K3 says the same: the answers were agreed in the work that built the rules.
- **Do:** the verifier labels all 20 records blind, from the emails, the policy and the raw rows, before seeing
  `check_set.csv`. Disagreements come to you. On the slide show a table of expected against actual, with the
  count of wrong APPROVEs on its own line.
- **Extra, from the pack's "false approve is the costly error":** the last full mailbox run gave 7 APPROVEs and
  only 1 of the 20 check-set records expects APPROVE. Have the verifier hand-check those approvals too.

### T6. The stored mailbox run is out of date
- **Ref:** 11 A-07; 05 (checks row).
- **Checked:** `pilot/checks/last_run_emails.json` is from 08:49, before D79 changed EML-013 from REJECT to
  NEEDS A PERSON. It still shows 9 REJECT.
- **Do:** re-run `checks/run_emails.py` after the next slice, or delete the file. A panel member reading the repo
  would find a stored result that contradicts the check set.

### T7. Tests for the rules that have none
- **Ref:** 05 P1 (policy coverage) and the policy-to-function table; 07 coverage table; 08 TST-01.
- **Checked:** already our open item K4. Still missing: the 7-day transit rule (`check_transit`) at days 7 and
  8, value at PTS, and the thresholds in `views.py` (60% shelf life, 60-day block, two-month norm, the frozen-lot
  count) beyond two broad tests. The brief asks for a test for every rule.
- **Take from the pack:** its policy → function → test table (file 05) is a good format. A one-page version in
  the README answers "which test covers this rule?" for any line the panel picks.

### T8. A quantity is accepted if the number appears anywhere in the email
- **Ref:** 05 P2 (LLM extraction).
- **Checked:** `graph.py` `verify_form` searches the whole subject and body for the quantity. In an email with
  several lines, the model could attach line 1's quantity to line 2's batch and the check would pass. The SKU
  check only confirms the code exists in the master.
- **Why it matters:** a swapped quantity that still fits within supply would be approved. That is the "guess
  that happens to pass" the accuracy bar counts as a failure.
- **Do (smallest fix):** when an email has more than one claim line, require the quantity to appear on the same
  line of text as its batch; if not, that line goes to a person. One slice with a test built from a real
  multi-line email.

### T9. Say what kind of money each figure is
- **Ref:** 04 "five money concepts"; 03 reframing table; 10 "evidence discipline in the room".
- **Checked:** our notes already carry most caveats (D25 extrapolation, D27 sales value not profit, D28 overlap,
  D30 first match wins, D32 needs a person is not leakage). The pack's phrasing is tighter and ready to use:
  - "PTS value of unsupplied lines", not "lost sales".
  - "Stock at risk", not "write-off avoided".
  - "Returns above the non-scheme rate", not "caused by schemes".
  - Pending claims (₹94 to 96 lakh) are a cash and service matter; valid claims still have to be paid.
- **Do:** use these words in the discovery note and deck. See A1 for where I disagree with the pack on totals.

---

## 5. Take the concern, change the remedy

| # | Pack says | Why not as written | Do instead |
|---|---|---|---|
| A1 | Never add the money categories into one total (04; 11 DR-05). | The brief scores "rupees a year, with the method shown", and the CFO persona wants an answer, not a caveat. | One table: each problem, its kind of money, its range, its overlap. Then one "recoverable a year" range built only from lines that do not overlap, with the method beside it. |
| A2 | A benefits ledger with 13 fields (04; 08 FIN-01). | A system for a live programme. | The same table as A1, in the discovery note. |
| A3 | Rename APPROVE to "POLICY ELIGIBLE – PENDING VERIFICATION", or add workflow states (05 P1; 08 GOV-01). | The brief's own routing words are approve, reject, send to a person. A rename touches code, tests and the check set a week out. Workflow states need storage, which is out of scope. | Keep the label. On an APPROVE, print what the named person must still do: physical verification within 10 working days (§5.6). This uses `VERIFY_WORKING_DAYS`, the third unused config value. Your call (section 10). |
| A4 | An immutable audit store (05 P1; 08 AUD-01). | A database is out of scope and a build-guide warning sign. | An audit export of one result as a file: decision, checks, rows, clauses, model calls. It is listed extra credit and closes D58 (only 12 row numbers on screen). |
| A5 | Authentication, roles and a private deployment (05 P2; 06; 08 API-01, DEP-01). | The brief requires a live URL that works with no log-in. | A spending limit on the key (T1), a cap on the length of a pasted email, and a cap on model output length. |
| A6 | A separate labelled suite for extraction: languages, tables, typos, injection (07 §4; 08 LLM-01). | Days of work; the 30 real emails already include these cases. | Run the check set three times and report whether any answer changes (our work log notes it was run once). Have the verifier compare the model's fields with the email text for all 30 emails. Print tokens and cost in `run_checks.py`; the architecture note needs cost per run. |
| A7 | A 12-minute narrative in 9 steps (10). | The panel's time box is 3 min problem, 3 design, 4 demo, 2 risks and asks, then 8 of questions. The pack gives the problem 5 minutes and the demo 3. | Keep its demo order (a reject, a needs-a-person, an approve, then stock, then scheme with its limits stated). Re-cut the timings to the brief's. |
| A8 | Phased roadmap, RACI, stop triggers (09). | Not a deliverable. | One slide for "risks and asks": the data we need from the client and what each unlocks. A rollout plan is listed extra credit. |

---

## 6. Already done, or an artefact of the zip

| Pack says | Status today |
|---|---|
| 29 tests, not run (05, 07) | 34 tests, all passing **[V]**. Run after D79 and D81 (`notes/03`). |
| Check set not run; no score recorded (07; 08 REL-02) | Run with the real model on 14 Nov: 20 of 20 (`notes/03`). The independent re-agreement in T5 is still open. |
| Check set has 5 REJECT, 10 NEEDS A PERSON | Now 4 and 11, after D79 changed EML-013. |
| Unused policy values in `config.py` | `CN_DAYS` is used since D81. Three remain; T2 and A3 would use them. |
| `README.md` refers to an absent `starter/`; `CLAUDE.md` to an absent `.claude/agents/` (05 P2) | Both exist in the project. They were left out of the zip. |
| Cache files, bytecode and macOS files in the archive (02, 05 P2) | Zip artefacts. `pilot/.gitignore` already excludes `.env`, `__pycache__/`, `.pytest_cache/`, `.venv/`. |
| Build on clean Python 3.12 with pinned dependencies (08 REL-01) | Done: `.venv` is 3.12 (D21); `requirements.txt` pins every package; `.python-version` exists. |
| Raw-to-clean row counts and QBR reconciliation (08 DAT-01) | Done in `notes/01` §1 on seven measures across five quarters. The pack confirms the row counts. |
| 18 client questions (11) | These are our own Q1 to Q18 from `notes/00` §17 and §19.3, reordered. Nothing new. |

---

## 7. Drop, with the reason

| Pack item | Reason |
|---|---|
| SSO, roles, least privilege, rate limits, WAF, encrypted logs (06; 08 API-01) | Contradicts "works on a device never used before, with no log-in". Production concerns. |
| Persistent decision store, approval queues, maker-checker (05, 06) | Needs a database; out of scope. The tool stops at a recommendation (D36, D52). |
| Secret scanning in CI, release manifests with hashes, dependency lockfile (05, 07, 08) | A pinned `requirements.txt` and `.gitignore` are what the build guide asks for. |
| Data-quality gates, signed manifests, freshness monitoring (06) | The pilot runs on fixed extracts to 30 Sep 2026 (D41). |
| Five role-based usability sessions (08 UX-01) | No users to run them with. The phone test in the build guide stays. |
| Prospective benefit measurement, control cohorts (04; 08 BEN-01) | Needs months of live operation. One sentence in "asks" covers it. |
| WMS logs, physical counts, destruction certificates as work items (08 OPS-01, CLA-01, DAT-02) | We cannot obtain them. They are already client questions 1 to 4, 9 and 17. |
| Replaying the audio to check the transcripts (11 A-05) | The transcripts came with the pack; we quote only the translated speech (D20). |
| Not deserialising the pickle files (11 DR-07) | They are our own discovery outputs. Sensible for the reviewer, irrelevant to us. |
| Property-based tests, accessibility and security test suites (07) | Beyond "a test for every rule". |
| Model monitoring, red-team, vendor review, DPIA (06, 09) | Production governance. |
| "Fictional case" banner on every screen and slide (10) | Not asked for. D8 (no brand names) covers the pack's own constraint. |
| The pack's 14 to 22 Nov schedule (09) | It deploys on 21 Nov; the build guide says deploy early. It has no research days. Section 11 below replaces it. |
| "Presentation readiness: private demo" (10 checklist) | The repo is private; the URL must be open. |

---

## 8. What the pack does not cover

1. **Research and reasoning, 20 marks.** No regulator, tax or trade-practice research exists yet (open item K1).
   The pack never mentions it.
2. **The two notes.** Discovery note and architecture note, two pages each, with fixed contents (`notes/00` §2).
3. **Cost per run.** Required in the architecture note. Tokens are returned per request but the check runner
   does not total them.
4. **Deploying early.** The pilot is not deployed and not under git (K7). This is the largest delivery risk and
   the pack schedules it for the day before submission.
5. **Extra credit.** Batch mode over a month of claims showing rupees caught; before/after report; evidence
   appendix mapping each slide number to file and rows. The pack touches only the audit export, as a database.
6. **The graph-shape defence (D80).** One `check_lines` node against the brief's parallel-node pattern. The pack
   praises the graph and does not test the choice the panel is likeliest to question.
7. **H9, unclaimed contract remedies.** Not mentioned.
8. **Its own caution, pushed too far.** Followed literally, the pack produces a deck with no rupee figure and an
   answer to the CFO that begins "we separate exposure from realised savings". The brief marks that down.

Also found while checking the pack's claims (mine, not in the pack):

- Three clause references are written directly in code instead of `config.py` `CLAUSES`:
  `"SC-AGR-CF-003 Sch 2 §2.4"` and `"CO-POL-014 §4.3"` in `views.py`, and `"Overview §5.2"` in `rules.py`.
  D51 says every clause lives in `config.py`.
- The error path in `app.py` returns the Python exception text to the page. Harmless here, but the "error" state
  is one of the four every screen must show, so it should read as a sentence.

---

## 9. Numbers: the pack's, ours and the verifier's

The pack recomputed from the cleaned CSVs. The verifier column is from the raw CSVs on 14 Nov 2026.

| # | Measure | Pack | Our notes | Verifier [V] | Verdict |
|---|---|---|---|---|---|
| 1 | Q1 FY27 primary | ₹51.3572 cr | ₹51.36 cr | ₹51.3572 cr | Agree |
| 2 | Q1 FY27 free goods % | 3.690% | 3.69% | 3.690% | Agree |
| 3 | FY27 Q2 primary; free goods % | ₹50.2791 cr; 2.817% | Not stated | ₹50.2791 cr; 2.817% | New to our notes (T3) |
| 4 | Cap exceeded in 7 of last 8 quarters | Not stated | Stated | 7 of 8; FY27 Q2 is the one under | Holds; the exception is the latest quarter |
| 5 | Q1 FY27 fill rate | 90.848% | 90.85% | not re-run | Agree |
| 6 | Lucknow SKUs at zero, 30 Sep | 23 of 36 | 23 | not re-run | Agree |
| 7 | Cover, Lucknow vs Kolkata | 0.32 vs 3.31 months | 0.3 vs 3.3 | not re-run | Agree |
| 8 | Unsupplied, last 12 months; outside scheme windows | ₹33.3096 cr; ₹5.1485 cr | ₹33.3 cr; ₹5.15 cr | not re-run | Agree |
| 9 | Pending claims | 360; ₹94.37 lakh | 360; ₹95.9 lakh | 360; ₹94.37 lakh as written, ₹95.95 lakh at PTS | Both right, different bases (below) |
| 10 | Credit-note wait, credited claims | 45.18 days; 75.75% over 30 | 45.2 days; 76% | not re-run | Agree |
| 11 | Sales and claim rows after cleaning | 93,063; 4,503 | 93,063; 4,503 | not re-run | Agree |

**Item 9, the one apparent disagreement.** ₹94.37 lakh is the sum of `claim_value_inr` as written by the
stockists. ₹95.9 lakh is quantity claimed at the master PTS, which is how `notes/01` values everything (D17).
The verifier found the whole gap of ₹1.58 lakh is 8 pending claims with a blank `claim_value_inr`
(raw lines 4243, 4329, 4371, 4482, 4484, 4488, 4493, 4524). The other 352 pending claims are valued exactly at
quantity × master PTS. So ₹94.37 lakh, the pack's figure, undercounts; ₹95.95 lakh is the complete figure. The deck should state the basis once and use one figure.

**Item 4 of the verifier's brief: why FY27 Q2 came in under the cap.**

- **All of the quarter's free goods went out in the nine days from 22 to 30 Sep 2026**: ₹1.416 cr on Tier A and
  Tier B SKUs. Free quantity is zero in July, August and 1 to 21 September. **[V]**
- **In the same nine days, ₹9.78 cr of ordered quantity on those SKUs was not supplied** (Tier A ₹9.44 cr on 525
  of 1,115 order lines; Tier B ₹0.34 cr on 47 of 589). That is about 6.9 times the free goods given. **[V]**
- **Tier A fill in the window was 48.7%**, against 80.7% on 1 to 21 Sep. For the whole month it was 53.9% by
  quantity with free packs counted as supplied (the "54%" in `notes/01`), and 50.0% by PTS value. August was
  97.1%; July was 72.9%. **[V]**
- **Headroom under the cap was about ₹0.09 cr**: 3% of ₹50.28 cr is ₹1.508 cr, against ₹1.416 cr given. **[V]**
- **What this supports:** being under the cap coincides with half the scheme orders going unsupplied. The data
  does not show cause, and the free goods that full supply would have triggered were not computed. Say
  "coincides with", not "because of".
- **Not verified:** the 3% cap and the tier lists were taken from `pilot/config.py`, not re-read in the policy
  PDF. 45 multi-row order lines with an unusual ordered-quantity pattern were not inspected one by one.

---

## 10. Decisions for you

| # | Question | My recommendation |
|---|---|---|
| 1 | Replace the OpenRouter key and delete or rebuild the zip? | Yes, today, before `git init`. Set a spending limit on the new key. |
| 2 | Rename CAN RUN in the scheme view? To what? | Yes. "NO OBJECTION ON STOCK OR SHELF LIFE", with a fixed line: "Not checked: stockist stock against 2.5 months (§4.5) and the 1.5× minimum order (Annexure B). No secondary sales data. The NSM decides." |
| 3 | Rename APPROVE, or keep it and add the remaining human steps? | Keep it, and add the steps (A3). |
| 4 | Fix the quantity reading for multi-line emails (T8), or accept it and say so? | Fix it. It is the one place a wrong APPROVE can come from the model. |
| 5 | Commission the two sizing checks in T4? | Yes. They protect ₹8.9 cr of the headline figures and need two scripts. |
| 6 | Show money as categories with one non-overlapping "recoverable" range (A1)? | Yes. |
| 7 | Audit export as a file (A4)? | Only after the core is live; it is extra credit. |

Nothing above has been changed in `pilot/` or `discovery/`. Each accepted item becomes its own slice with a
decision-log entry.

---

## 11. Suggested order of work to 22 Nov

This folds the accepted items into the plan in `notes/00` §21.2. The pack's own schedule is dropped (section 7).

| When | Work | Who |
|---|---|---|
| Today, 14 Nov | T1: new key, zip removed. `git init`, first commit. | You |
| 15 Nov | Deploy the pilot as it stands to Vercel, so deployment risk is retired. Research at source starts (K1). T5: check set re-agreed blind; headline numbers hand-checked (K2). | You; researcher; verifier |
| 16 Nov | T4: two sizing scripts, then verified. T3 correction written. Discovery note draft with the money table (A1, T9). | coder; verifier; main session |
| 17 Nov | Slices: T2 (scheme label), A3 (approve steps), T8 (quantity per line). One commit each. | coder; verifier |
| 18 Nov | T7: missing rule tests and the rule-to-test table. T6 and A6: re-run the mailbox, check set three times, tokens and cost printed. | coder; verifier |
| 19 Nov | Extra credit if the core is live and correct: batch mode with rupees caught; audit export (A4). | coder |
| 20 Nov | Architecture note. Deck, 12 slides, timings from A7. Evidence appendix. | main session |
| 21 Nov | Rehearsal on a phone using the pack's question table (file 10), with rupee answers. Fixes only. | You |
| 22 Nov | Submit early in the day. | You |

---

## 12. File by file

| File | Usefulness | Keep for |
|---|---|---|
| README | Medium | Its limits list: what the reviewer did not run. |
| 01 Executive assessment | Medium | The FY27 Q2 free-goods point; the per-sponsor "what to hear" paragraphs as rehearsal material. |
| 02 Source inventory | Low | Second confirmation of row counts and reconciliation. The zip inventory is of no further use. |
| 03 Discovery and stakeholders | Medium | The reframing table; the decision matrix (decision, owner, cadence, output, human evidence) as a slide format. |
| 04 Financial validation | High | Money categories; the challenges to ₹3.79 cr and ₹5.15 cr. Drop the ledger and the refusal to total. |
| 05 Code review | High | Key exposure; CAN RUN; quantity reading; the rule-to-test table. Drop audit store, auth, release manifests. |
| 06 Architecture and governance | Low | One paragraph for "what production would need" in the architecture note. The non-goals list agrees with the brief. |
| 07 Testing and evaluation | Medium | Blind re-agreement; wrong approvals counted separately; coverage gaps. Drop the fixture suite and gates G3, G5, G6. |
| 08 Backlog | Medium | SEC-01, REL-02, COD-01, TST-01 map to T1, T5, T2, T7. The other 13 items are dropped or adapted. |
| 09 Roadmap | Low | Source for one "asks" slide. |
| 10 Steering preparation | High | Demo order; question table; wording discipline; readiness checklist (minus "private"). |
| 11 Decision register | Low to medium | A-01, A-02, A-07, A-08 are real. The questions are ours already. The template is heavier than `notes/02`. |
