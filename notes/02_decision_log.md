# Decision log

Every decision that shaped the project, so each can be explained and defended. Newest entries go at the end of
their section. Never delete an entry: if a decision changes, add a new one and mark the old one "replaced by".

**How to read "Basis":**
- **Recorded** — the reason is written in a note, a code comment or a document, cited in "Where".
- **Inferred** — the decision is visible in the files but its reason was not written down when it was made. The
  reason given is my reading of the code and notes on 14 Nov 2026. **Confirm or correct these before the panel.**
- **Not recorded** — the decision is visible, and I could not find a reason. These need an answer from you.

Entries D1–D75 were back-filled on 14 Nov 2026 from `notes/00`, `notes/01`, `discovery/` and `pilot/`. The
conversations in which the discovery scripts and the pilot were written were not available for the back-fill, so
anything discussed there and not written into a file is missing here. See section L.

---

## A. Framing and scope

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D1 | Do not build the demand-forecasting tool the CFO asked for. | It would recover little of the money: ₹32.7 cr of ₹38.3 cr unsupplied sits on ten Tier A scheme SKUs inside nine-day scheme windows; the rest is allocation between C&Fs; national stock is adequate; 91% of last year's expiry claims are on scheme-bought stock *(replaced 26 Nov 2026 by D388: on batches the stockist bought at least partly on a scheme line; about ₹2.78 cr of ₹5.41 cr is on the scheme-line packs themselves)*; forecast error stayed about 14% while both measures got worse. | `notes/01` §3; `notes/00` §13 items 1–2, §15 | Recorded |
| D2 | "Reduce cost" means money recovered for the client first, running cost of the pilot second. | The brief judges rupees a year saved with the method shown; the architecture note must also state cost per run. Both point to code for facts and rules, the model only for reading and explaining. | `notes/00` §1 | Recorded |
| D3 | Rank problems by rupees a year, each with evidence rows and a named owner. | Required by the discovery deliverable; a number with no source does not count. | `notes/00` §2, §21.1; `notes/01` §2 | Recorded |
| D4 | Breakage and transport are not pursued. | ₹8 lakh over 30 months (182 claims): too small. This contradicts the Controller's view that breakage is a transporter problem. | `notes/01` Problem 7; `notes/00` §13 item 6 | Recorded |
| D5 | H9 (unclaimed C&F contract remedies) is logged but not sized. | The handling-fee rate is not in the pack; it is a client question (Q16). | `notes/01` §4; `notes/00` §19.1 item 3 | Recorded |
| D6 | Slow credit notes (45 days) are reported as a problem but have no view of their own in the pilot. | Not recorded. Likely because the claim check shortens the cycle indirectly and there is no decision to automate. | `notes/01` Problem 6 | Not recorded |
| D7 | Short-dated dispatch (Problem 3) has no view of its own; it appears inside the scheme outlook as the 60% shelf-life test. | Its money overlaps with schemes (Problem 1), and shelf life left at invoice is one of the two things that predict a return. | `notes/01` Problem 3, §6; `pilot/agent/views.py` | Inferred |
| D8 | Screens, notes and deck use generic product descriptions and SKU codes, not brand names. | The overview says "generic descriptions and internal SKU codes only". The model maps trade shorthand to an SKU and code confirms it against the masters. | `notes/00` §19.2 | Recorded |

## B. Data and cleaning

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D9 | Raw extracts in `data-pack/data/` are never edited. Cleaned copies are written elsewhere. | So every figure can be traced to the client's own file. | `pilot/scripts/prepare_data.py` | Recorded |
| D10 | Every cleaned row keeps `src_row`, its line number in the raw CSV (header = line 1). | The accuracy bar: every number needs its file and row. | `discovery/load.py`, `prepare_data.py` | Recorded |
| D11 | Codes are trimmed and upper-cased; `PFL-1303` becomes `PFL1303`; `CFE01` becomes `CF-E01`. | Mixed formats broke joins. Before this fix, 109 claims looked as if they cited a batch from another SKU; after it, none do. | `load.py`; `notes/01` §1 | Recorded |
| D12 | Three date formats are parsed explicitly; the script stops if any date cannot be parsed. | A silent wrong date would corrupt every window rule. | `load.py` `_date` | Recorded |
| D13 | Exact repeated rows are removed, keeping the first: 746 of 93,809 sales rows, 23 of 4,526 claim rows. | They are export repeats, not business duplicates. Counting them would double sales and invent duplicate claims. Business duplicates are looked for afterwards. | `notes/01` §1; `notes/00` §18 | Recorded |
| D14 | `scheme_code` values of blank, `NA` and `-` mean "not on a scheme". | Three spellings of the same thing in the extract. | `load.py` | Recorded |
| D15 | Unsupplied quantity = ordered − invoiced − free. | `ordered_qty` includes the free packs on scheme lines. Only this definition matches the QBR fill rate (90.85% vs 90.9%); without it fill rate looks 3 to 4 points worse. | `notes/01` §1; `02_fillrate.py` | Recorded |
| D16 | C&F stock is summed across rows for totals, but stuck stock is judged row by row. | One batch at one C&F can sit in several lots; the sum matches the QBR inventory but hides lots that do not move. | `notes/01` §1 | Recorded |
| D17 | All rupee values are at the master PTS. | The overview requires it, and PTS is constant per SKU across all 30 months of sales. | `notes/01` header, §4 | Recorded |
| D18 | The data was accepted as trustworthy only after it reconciled to the client's QBR on seven measures, across all five quarters. | So the panel cannot dismiss the findings as a data error. | `notes/01` §1; `01_reconcile.py` | Recorded |
| D19 | A blank batch on a sales line is read as "line not supplied". | Stated in the pack. It cannot distinguish no stock from a credit block; that is an open client question (Q17). | `notes/00` §19.1 item 5 | Recorded |
| D20 | Voice-note evidence is quoted only from the translated speech, not from any analysis text in the transcripts. | The analysis sections are not the client's words. | `notes/00` §18 | Recorded |
| D21 | A fresh Python 3.12 virtual environment (`.venv`) is used, not the system Anaconda Python. | Anaconda has a NumPy 1/2 conflict that breaks pandas. | Project memory | Recorded |

## C. How each problem was sized

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D22 | "Last 12 months" is 01 Oct 2025 to 30 Sep 2026. | The extracts end on 30 Sep 2026. | `notes/01` header | Recorded |
| D23 | Return rates are measured only on batches expiring by 30 Jun 2026. | Claims are allowed up to 90 days after expiry, so only these batches have a claim window that closed inside the data. Later batches would understate returns. | `notes/01` Problem 1; `views.py` `MATURED` | Recorded |
| D24 | Scheme excess = claims on scheme-bought stock × (scheme rate − non-scheme rate) ÷ scheme rate, by tier. Result ₹3.79 cr a year. | Only the part of returns above the normal rate is blamed on schemes. | `notes/01` Problem 1; `09_final_sizing.py` | Recorded |
| D25 | The ₹8.5 cr still to come back on scheme stock is called an extrapolation, not a forecast. | It applies historical rates to stock already supplied; it answers the CFO's "how much of June will come back?". | `notes/01` Problem 1 | Recorded |
| D26 | Lost supply is sized as ₹5.15 cr unsupplied outside scheme windows, not the ₹33.3 cr total. | ₹28.2 cr of the total falls in scheme windows where stockists order 1.5 times or more of a normal month, so it overstates real lost sales. | `notes/01` Problem 2 | Recorded |
| D27 | The ₹5.15 cr is stated as sales value at PTS, not profit, and partly re-ordered later. | How much is lost for good is a judgement and is said openly. | `notes/01` Problem 2 | Recorded |
| D28 | Short-dated dispatch (₹0.6 cr a year) is marked approximate and overlapping with schemes. | It is the extra returns on stock dispatched under 60% shelf life; much of that stock was also on scheme. | `notes/01` Problem 3 | Recorded |
| D29 | A "frozen lot" is one whose quantity is unchanged across at least three month-end snapshots. | It shows the lot is not being picked while other batches of the same product ship. Only Kolkata has any (41 lots, ₹59.9 lakh at 31 Aug). | `notes/01` Problem 4; `views.py` `stock_risk` | Recorded |
| D30 | Claim leakage is counted with "first match wins" across the rules. | So one claim breaking two rules is not counted twice. | `notes/01` Problem 5 | Recorded |
| D31 | Claims made before the window opens are separated from clear-cut leakage. | The stock would come back in-window anyway, so rejecting them delays the credit and saves little. | `notes/01` Problem 5 | Recorded |
| D32 | Claims with no invoice reference since April 2025 (₹66 lakh a year) are "needs a person", not leakage. | Policy §5.4 allows them through a ledger check and Area Manager approval; the data cannot show whether that happened. | `notes/01` Problem 5 | Recorded |
| D33 | 971 claims on batches made before October 2023 are "cannot be checked", not fraud. | Those batches were archived out of the batch master. | `notes/01` Problem 5; `notes/00` §18 | Recorded |
| D34 | The 327 claims where credit differs from claim value are treated as partial credits. | All are under-credits, none an overpayment. | `notes/01` §1 | Recorded |

## D. Pilot scope and users

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D35 | One system, three views on a shared data layer: claim check, scheme outlook, stock at risk. | The money ranks schemes first and allocation second; claims is fifth but is the best fit for a LangGraph workflow and the accuracy bar and has the clearest regular user. The brief rewards one graph serving several users and counts coverage. | `notes/01` §5; `notes/00` §16 | Recorded |
| D36 | Each view has a named owner who decides; the tool only recommends or drafts. | The charter: credit notes, write-offs, returns to the CDC and scheme approvals stay with their owners. | `notes/00` §3, §19.2; `pilot/AGENTS.md` | Recorded |
| D37 | Owners: claims executive in Commercial Finance (claims); National Sales Manager, with the CFO for cap exceptions (schemes); Regional Distribution Manager and Head of Supply Chain (stock). | Each asked for this in their interview, in their own words. | `notes/00` §16; `pilot/README.md` | Recorded |
| D38 | The scheme view works at SKU and C&F level, not stockist level. | A back-test of 1,736 past scheme purchases showed that stockist stock estimated from primary sales does not predict returns (flat 12% to 17%). Without secondary sales it cannot be done honestly. This replaces the earlier idea in `notes/00` §13 item 7. | `notes/01` §6; `10_scheme_backtest.py` | Recorded |
| D39 | The NSM does not get the stockist list he asked for, and the deck must say why. | Follows from D38. | `notes/01` §6 | Recorded |
| D40 | No design depends on stockists uploading data. | The 2023 DMS pilot stopped because stockists did not upload. | `notes/00` §19.1 item 6 | Recorded |
| D41 | The pilot runs on static extracts to 30 Sep 2026 and writes to no client system. | Charter: read-only on extracts. | `notes/00` §3; `config.py` `DATA_AS_OF` | Recorded |

## E. Architecture and the code/model split

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D42 | One LangGraph graph with conditional edges choosing the view and, after an email is read, claim / status query / not a claim. | LangGraph is the one fixed rule of the brief; cases that need different handling call for conditional edges. | `pilot/agent/graph.py`; `notes/00` §3 | Recorded |
| D43 | The model has two jobs only: read one email into a form, and write a short explanation of a claim decision. | Brief's split: the model reads messy text and explains; code does every exact fact, rule and routing. Also keeps cost per run low. | `graph.py`, `llm.py`, `AGENTS.md` | Recorded |
| D44 | The model never decides. `decide()` in code turns checks into a recommendation. | A step that moves money needs a rule and a named person, not a model. | `rules.py` `decide`; `AGENTS.md` | Recorded |
| D45 | Reading the email uses structured output with a fixed schema (`EmailRead`). | The brief's pattern for "the model fills a form that code acts on". | `llm.py` | Recorded |
| D46 | `verify_form` drops any batch, quantity, invoice or claim number the model wrote that is not found in the email text; an SKU must exist in the SKU master; an expiry must be a real date. | Nothing the model writes is trusted until it is found in the source. A made-up value becomes an empty field, which then goes to a person. | `graph.py` `verify_form` | Recorded |
| D47 | The explanation is rejected and replaced by a template if it contains a number not in the facts, or contradicts the recommendation. | "Nothing is invented" applies to the note as well as the decision. | `graph.py` `explain` | Recorded |
| D48 | Scheme and stock views use no model at all; their note is a template. | Those summaries are all numbers: a template states them exactly and costs nothing. | `graph.py` `explain` | Recorded |
| D49 | If the model fails while reading an email, the answer is NEEDS A PERSON. If it fails while explaining, the decision stands and the template note is used. | A provider error must never produce a guess or a blank screen. | `graph.py` `reader_failed`, `explain` | Recorded |
| D50 | Email text is untrusted. Text aimed at an AI is detected two ways (the model's flag and a word pattern in code), reported on screen, and changes nothing. | One email in the mailbox contains instructions aimed at an AI. Rules are in code, so it cannot change them. | `graph.py`; `prompts.py`; `notes/00` §18 | Recorded |
| D51 | Every policy number is in `config.py` with its clause; none in prompts or other code. | Build-guide rule; makes each number checkable against the policy in one place. | `config.py`; `AGENTS.md` | Recorded |
| D52 | No tool loop, no parallel nodes, no `Send`, no `interrupt()`. | Not recorded. The brief gives credit for these only when the design needs them; every lookup here is known in advance, so plain code nodes suffice. | `graph.py` | Inferred |
| D53 | Model: `openai/gpt-4o-mini` through OpenRouter, temperature 0, 40-second timeout, one retry. | The starter's recommended path; a cheap model is enough for reading and explaining. Timeout and retry values: reason not recorded. | `llm.py`; `notes/00` §3 | Inferred |
| D54 | Stack: FastAPI, plain HTML/CSS/JavaScript, pandas, deploy on Vercel in region `bom1`. | The brief's recommended path. pandas was added to the starter because the brief says to load CSVs with pandas. | `notes/00` §3, §20 | Recorded |
| D55 | Cleaned CSVs are committed in `pilot/data/` and loaded once per process. | Cleaning 94,000 sales rows on every cold start costs time; the brief says load once and never paste a CSV into a prompt. | `notes/00` §20.5; `data.py` | Recorded |
| D56 | Model calls, tokens and seconds are returned with every result. | Listed extra credit, and supports the "cost per run" line in the architecture note. | `graph.py` `run` | Recorded |
| D57 | Folder shape differs from the build guide's target: no `agent/tools.py`, `test_tools.py` or `test_api.py`; added `agent/views.py` and `scripts/`. | Not recorded. There is no tool loop, so no tool wrappers are needed; views hold the two non-claim rule sets. | `pilot/` | Inferred |
| D58 | Evidence lists show at most 12 row numbers plus the total count. | Not recorded. Presumably to keep the screen readable. | `data.py` `ev` | Not recorded |

## F. Claim rules (each maps to a policy clause in `config.py`)

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D59 | Any failed rule gives REJECT; otherwise any "person" or "not found" gives NEEDS A PERSON; otherwise APPROVE. For an email with several lines the worst line sets the overall answer. | A broken rule is a reason to reject; missing data is never a reason to guess. | `rules.py` `decide`; `graph.py` `ORDER` | Recorded |
| D60 | Claim window: from 90 days before expiry to 90 days after (§5.2). Outside it either way is a fail. Expiry comes from the batch master, never from the email. | Policy §5.2; `expiry_date_as_claimed` is not trustworthy. If the claimed expiry differs it is shown as a note and the master wins. | `rules.py` `check_window`, `check_batch` | Recorded |
| D61 | A batch not in the batch master is "not found", sent to a person. The tool never corrects a batch number. | The master only starts in October 2023; a typo (letter O for zero) must not be silently fixed. | `rules.py` `check_batch`; check set EML-007, EML-016 | Recorded |
| D62 | A batch belonging to a different SKU than the one named goes to a person. | The data cannot say which of the two the sender meant. | `rules.py` `check_batch` | Inferred |
| D63 | Quantity (§5.5): packs claimed across all earlier non-rejected claims plus this one must not exceed packs invoiced to that stockist for that batch, free packs included. | Free packs are real stock that can expire; rejected claims did not use up any allowance. | `rules.py` `check_quantity` | Inferred |
| D64 | Batch never invoiced to the stockist: fail if the batch was made on or after 01 Apr 2024, otherwise a person. | Sales data starts 01 Apr 2024; an older batch may have been supplied before the extract begins, so it cannot be ruled out. | `rules.py` `check_quantity` | Recorded |
| D65 | An earlier claim with the same stockist, batch and quantity is "possible duplicate", sent to a person, not rejected. A different quantity is only a note. | 403 of 461 repeat claims are legitimate (different quantity, within supply). Same quantity might still be different goods, so a person confirms. | `rules.py` `check_repeat`; `notes/01` Problem 5 | Recorded |
| D66 | The same batch and quantity written twice inside one email is a fail. | It is the same line twice, not a later claim. | `graph.py` `check_lines`; check set EML-013 | Inferred |
| D67 | No invoice quoted: a person from 01 Apr 2025 (ledger route, §5.4); a fail before that date. | The ledger route did not exist before policy v4.2. | `rules.py` `check_invoice`; `notes/00` §13 item 8 | Recorded |
| D68 | Invoice quoted but not in the extract: "not found". Invoice exists but does not carry that batch for that stockist: fail. Invoice format is normalised, digits never changed. | Not found is honest; a wrong invoice breaks §5.3. | `rules.py` `check_invoice`, `normalise_invoice` | Recorded |
| D69 | The mailbox's stockist code is accepted only if the quoted invoice's C&F does not contradict it. Otherwise a person. | The mailbox matches on name only, and names repeat across territories. A credit note can only go to the stockist that was invoiced (§8.3). | `graph.py` `_resolve_stockist` | Recorded |
| D70 | A quantity in boxes, cartons or cases goes to a person; the tool does not convert units. | Converting would be a guess at pack size. | `graph.py` `OUTER_UNITS`; check set EML-008 | Recorded |
| D71 | Breakage and short-supply claims are checked against 7 days from the invoice, not the expiry window. | Policy §5.2 treats them separately. | `rules.py` `check_transit` | Recorded |
| D72 | A claim already in the register is checked ignoring itself and any later claims. | So a past claim is judged on what was known when it arrived. | `rules.py` `_earlier`; `test_graph.py` | Recorded |

## G. Scheme outlook and stock at risk

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D73 | Scheme outlook: for each Tier A and Tier B SKU at each C&F, LEAVE OUT if there is no stock or if the batch that would ship first has under 60% of shelf life; otherwise CAN RUN with the expected return. Batches are taken oldest first; volume is the last scheme window's (from 22 Sep 2026). Expected returns come from a lookup table of past return rates by shelf life left and scheme / no scheme. Free goods are compared to the 3% cap for the last quarter. | The two things that predict a return are shelf life left at invoice and whether it was a scheme sale; both are known before the circular goes out. The table is a lookup, not a trained model (training models is out of scope). | `views.py` `scheme_outlook`, `return_rates`; `notes/01` §6 | Recorded |
| D74 | Stock at risk: a frozen lot gets PICK FIRST with the date it becomes blocked (expiry − 60 days). An SKU at zero gets REQUEST RETURN TO CDC naming the C&F with the most stock above the two-month norm, or NEEDS A PERSON if none has spare. | Kolkata's lots are lost from 30 Jan 2027 unless picked; a return to the CDC takes up to 14 days and needs the Head of Supply Chain, so the request must name a source and come early. | `views.py` `stock_risk`; `notes/00` §19.1 item 8 | Recorded |

## H. Accuracy, check set and tests

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D75 | Check set of 20 real records: 18 emails from the claims mailbox and 2 claims from the register, each with a hand-agreed answer and the reason. It covers 5 REJECT, 10 NEEDS A PERSON, 1 NOT FOUND, 3 NOT A CLAIM, 1 APPROVE. (Mix replaced after the D113/D114 swap: 6 REJECT, 9 NEEDS A PERSON, 1 NOT FOUND, 3 NOT A CLAIM, 1 APPROVE; see D216.) Tests run without an API key by replacing the model with a fake. | The brief asks for 10 to 20 records with answers agreed by hand; awkward records were chosen on purpose. Free tests can run after every change. | `pilot/checks/check_set.csv`; `pilot/tests/` | Recorded |

## I. Working setup (how the project is built)

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D76 | 14 Nov: sub-agents created — thinking on Fable 5.2, coding on Opus 5.5, both at medium effort. | Your instruction. | `.claude/agents/` | Recorded | Replaced by D314.
| D77 | 14 Nov: setup revised — the main session does the thinking; `coder` codes; a read-only `verifier` checks independently; `researcher` does web research. The `thinker` agent was removed. | Remaining work is mostly research, writing and verification. A separate thinker re-read 1,400 lines of notes on every hand-off; the same agent producing and reviewing a number is weak against the accuracy bar. | `CLAUDE.md`; replaces part of D76 | Recorded |
| D78 | 14 Nov: every finding, decision and dead end is written to `notes/` in the same turn it happens. | Your instruction: you must be able to explain every aspect of the project; the panel may ask about any line. | `CLAUDE.md`; `notes/03_work_log.md` | Recorded |

---

## J. Things considered and dropped

| What | Why dropped | Where |
|---|---|---|
| Demand-forecasting tool | See D1. | `notes/01` §3 |
| Stockist-level "too much stock" list | Back-test showed it predicts nothing (D38). | `notes/01` §6 |
| "109 claims cite a batch from another SKU" | Artefact of SKU code formats; none after cleaning (D11). | `notes/01` §1 |
| "Credits above claim value" | All 327 differences are under-credits (D34). | `notes/01` §1 |
| "Prices changed over time" | PTS is constant per SKU for 30 months. | `notes/01` §4 |
| Breakage as a problem | ₹8 lakh in 30 months (D4). | `notes/01` Problem 7 |
| Rejecting early claims as savings | Mostly timing (D31). | `notes/01` Problem 5 |
| Database, vector store, RAG, trained model, multi-agent framework in the pilot | Out of scope in the brief. | `notes/00` §3 |

## K. Open items (not yet done or not yet verified)

1. Research at source (regulations, tax treatment, trade-channel practice) has not started. `notes/00` §6.3.
2. No row-by-row hand check of the headline numbers yet; rupee sizes are first-pass. `notes/01` header.
3. The check-set answers were agreed in the same work that built the rules; they have not been re-agreed independently.
4. Rules with no test found on 14 Nov: the 7-day transit rule (`check_transit`), value at PTS, and the scheme and stock thresholds in `views.py` beyond two broad tests. The brief asks for a test for every rule.
5. The current check-set score is not written down anywhere. The last full run of all 30 mailbox emails gave 10 NEEDS A PERSON, 9 REJECT, 7 APPROVE, 3 NOT A CLAIM, 1 NOT FOUND (`pilot/checks/last_run_emails.json`); it has not been compared with hand answers beyond the 18 in the check set.
6. Client questions 1 to 18 are unanswered (`notes/00` §17, §19.3), including whether unsupplied lines include credit blocks (Q17) and the handling-fee rate (Q16).
7. `pilot/` is not under git and is not deployed. The build guide expects one slice per commit.
8. Discovery note, architecture note and deck are not written.

## L. Gaps in this log

The reasons marked "Inferred" or "Not recorded" above — D6, D7, D52, D53, D57, D58, D62, D63, D66 — were not
written down when the decision was made. Also missing: anything decided in conversation while the discovery
scripts and pilot were written (roughly 08:16 to 08:53 on 14 Nov) that never reached a file, for example
alternatives that were tried and thrown away. If you remember any, tell me and I will add them.

---

## M. Review of the nine unrecorded reasons (14 Nov 2026)

Each decision from section L was checked against the policy PDF, the starter, the code and the data. The table
gives the answer to use if asked, the evidence for it, and what is still your call. The original entries above
are left as they were; this section replaces their "Why" and "Basis".

| # | Answer to give | Evidence checked | Status |
|---|---|---|---|
| D6 (no view for slow credit notes) | The delay is a staffing and process matter with no rule for a tool to apply per record. The claim check shortens the cycle by sorting claims on arrival. | `config.py` defines `CN_DAYS = 30` and `VERIFY_WORKING_DAYS = 10` but no code uses them, so the pilot does not show how late a pending claim is. | **Open choice 3** below |
| D7 (short-dated dispatch sits inside the scheme view) | Its money overlaps with schemes, and the 60% shelf-life test on the batch that ships first is the same rule (§7.1) applied before the sale. | `notes/01` Problem 3 ("overlaps with Problem 1") and §6; `views.py` uses `MIN_RSL_SHARE`. | Reason holds; now **Recorded** |
| D52 (no tool loop, `Send` or `interrupt()`) | The starter was a tool loop: the model chose which lookups to run. The pilot replaced it with fixed code nodes because every lookup a claim needs is known in advance, so letting the model choose would add calls and a way to skip a check. `interrupt()` is not used because the tool stops at a recommendation; the person decides outside it. | `starter/agent/graph.py` is "a minimal LangGraph tool loop" with `MAX_TRIPS`; `pilot/agent/graph.py` has none. Brief: `Send` and `interrupt()` earn credit only when the design needs them. | Reason holds; **confirm** |
| D52 (no parallel nodes) | All claim rules run inside one node, `check_lines`. They are not independent: repeat, quantity and invoice checks only run once the stockist and the batch are resolved. | `rules.py` `check_claim_line`. The brief's pattern guide says "several independent checks → parallel nodes, one state key each", and graph shape is graded. | **Open choice 2** below |
| D53 (model settings) | `gpt-4o-mini` and temperature 0 come from the starter. The 40-second timeout and one retry were added in the pilot; the starter sets neither. Worst case is 2 calls × 2 attempts × 40 s = 160 s, inside Vercel's 300-second limit, and a slow provider ends in NEEDS A PERSON or a template note, not a hung page. | `starter/agent/llm.py` line 17 vs `pilot/agent/llm.py`; `notes/00` §20.4. | The arithmetic is mine, not a recorded reason; **confirm** |
| D57 (folder shape) | `agent/tools.py` held the `@tool` wrappers for the starter's tool loop; with no loop (D52) there is nothing to wrap. The API test exists as `test_api_routes` inside `tests/test_graph.py`. `views.py` keeps the two non-claim rule sets apart from the claim rules. | `starter/agent/tools.py`, `starter/tests/`; `pilot/tests/test_graph.py` line 100. | Follows from D52; now **Recorded** |
| D58 (evidence shows 12 row numbers) | The screen prints up to 12 row numbers and then "… (N rows)" with the full count. | `data.py` `ev`; `public/app.js` line 25. In the last run of all 30 emails no claim check had more than 4 evidence rows, so the cap only bites on the scheme and stock views. | Still **not recorded** why 12. The full list is not available anywhere on screen; an audit export (listed extra credit) would close this. |
| D62 (batch belongs to another SKU → a person) | The SKU on an email is the model's reading of the product words, so a mismatch may be the model's error or the sender's; rejecting would punish a reading error. | Of 3,532 register claims whose batch is in the master, none has an SKU different from the master's, so a mismatch is abnormal and worth a person's look. | Reason holds; **confirm** |
| D63 (quantity rule) | "Including free packs" is the policy's own wording. Counting earlier claims on the same batch is my reading of "the quantity claimed for a batch". Rejected claims are left out because they returned nothing; pending claims are counted. | Policy §5.5, page 3 of `data-pack/02`. Register statuses: 4,112 Credited, 360 Pending, 31 Rejected. | Free packs: **Recorded**. Cumulative count and the treatment of rejected and pending claims: interpretation, **confirm** |
| D66 (same line twice in one email → fail) | In EML-013 the first line is approved and the repeated line is rejected, which makes the email REJECT overall. | `checks/last_run_emails.json` EML-013; check set expects REJECT. Policy §5.6 only says to "check for an earlier claim on the same stockist and batch"; it does not say reject. | **Open choice 1** below |

### Open choices for you

1. **D66 vs D65.** A same-quantity repeat across two claims goes to a person ("confirm these are different goods"), but the same repeat inside one email is rejected outright. The two are inconsistent, and §5.6 does not mandate rejection. Either keep REJECT and be ready to argue that one document listing a line twice is a clerical duplicate, or change it to NEEDS A PERSON (one code line, one test, one check-set answer).
2. **Graph shape.** Either keep one `check_lines` node and argue the checks are dependent, or split the rules into separate nodes so the diagram shows each rule.
3. **Slow credit notes.** Either leave them out of the tool and say so in the deck, or show days pending against the 30-day limit in the claim view, which would use `CN_DAYS`.

### Also found in this pass

- Four values in `config.py` are used by no code: `CN_DAYS`, `VERIFY_WORKING_DAYS`, `SCHEME_STOCK_NORM_MONTHS`, `SCHEME_MOQ_MULTIPLE`. The panel may ask what a line does; each should be used, or removed, or marked as "not enforceable, see D38".
- Within one email the quantity rule checks each line on its own, not the lines added together. In EML-013 both lines pass the quantity check separately; only the repeat rule catches the second.

### Your answers (14 Nov 2026)

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D79 | The same batch and quantity written twice in one email gives NEEDS A PERSON on the repeated line, not REJECT. Replaces D66. | Consistent with D65 (a same-quantity repeat across claims goes to a person); policy §5.6 says to check for an earlier claim, not to reject; rejecting assumes a clerical duplicate, which is a guess. Alternative dropped: keep REJECT. | `pilot/agent/graph.py` `check_lines`; check set EML-013 | Recorded (your choice) |
| D80 | The graph keeps one `check_lines` node for all claim rules. Confirms D52. | The checks depend on each other: repeat, quantity and invoice only run once the stockist and the batch are resolved, so they are not the "independent checks" the brief's parallel-node pattern is for. Splitting working, tested code a week before the deadline adds risk for no gain in correctness. Alternative dropped: one node per rule. The architecture note must state this. | `pilot/agent/graph.py`, `rules.py` `check_claim_line` | Recorded (your choice) |
| D81 | The claim view shows how long a claim has waited for its credit note against the 30-day limit (§5.6). Replaces D6. | Slow credit notes are a ranked problem (45 days on average, ₹96 lakh pending) and the tool showed nothing about them; the limit was already in `config.py` unused. It is shown as a note and does not change the recommendation, because lateness is not a reason to approve or reject a claim. Alternative dropped: leave it out and say so in the deck. | `pilot/agent/rules.py`, `config.py` `CN_DAYS` | Recorded (your choice) |

Still awaiting your confirmation from section M: D52 (no tool loop), D53 (timeout arithmetic), D62, D63. Still unknown: D58 (why 12 rows).

**D79 built on 14 Nov 2026** (see `03_work_log.md`). Two new open observations from that slice, not yet decided:
a unit word that does not match the product's pack ("61 strips" of a bottled syrup in EML-013) is not noticed by
the tool (related to D70); and the two checks named `repeat` on one line could be given separate names.

**D81 built on 14 Nov 2026** (see `03_work_log.md` for the choices inside it). `config.py` now has three values
no code uses: `VERIFY_WORKING_DAYS`, `SCHEME_STOCK_NORM_MONTHS`, `SCHEME_MOQ_MULTIPLE`.

**Check-set score, 14 Nov 2026, after D79 and D81:** 20 of 20 with the real model (see `03_work_log.md` for the limits of that result). This answers open item 5 in section K for the check set; the other 12 mailbox emails still have no hand-agreed answer.

---

## N. Outside feedback pack reviewed (14 Nov 2026)

An outside review of the project zip is in `notes/feedback_report_pack/` (12 files). The analysis of it is
`notes/feedback_report_pack/12_our_analysis_of_this_pack.md`. No code or rule changed in this pass.

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D82 | The pack is judged against the brief's scoring and scope, not against a production standard. Where the two differ the brief wins. | The pack reviews for a controlled pilot handling real money (log-in, audit database, approval workflow). The brief requires a live URL with no log-in, forbids a database and scores six named criteria. Alternative dropped: adopting the pack's backlog and schedule as written, which has no research work (20 marks) and deploys the day before submission. | Analysis file §2, §3, §7 | Recorded (main session's judgement; **confirm**) |
| D83 | Pending claims are quoted as ₹95.95 lakh at master PTS, with the note that 8 claims have no value in the register. Not ₹94.37 lakh. | The lower figure is the sum of `claim_value_inr`, blank on 8 pending rows; D17 values everything at master PTS. | `notes/01` §7.4 | Recorded |
| D84 | The 21 Aug draft's 4.1% free goods is described as a forecast. FY27 Q2 actual is 2.817%, under the cap. Corrects the reading in `notes/00` §8 ("cap breach planned in advance") without rewriting it. | Verified from raw rows; the scheme view prints this quarter on screen. | `notes/01` §7.1, §7.2 | Recorded |

### Open choices for you (from the analysis file §10)

1. Replace the OpenRouter key and delete or rebuild `pfizer-fde-use-case.zip`, which contains `pilot/.env` with the live key. Recommended: today, before `git init`, with a spending limit on the new key.
2. Rename CAN RUN in the scheme view and print the policy tests not run (§4.5, Annexure B). Recommended: yes.
3. Keep APPROVE and add the steps the person must still take (§5.6 physical verification), or rename it. Recommended: keep and add.
4. Tie each quantity to its batch line in multi-line emails, or accept the gap and state it. Recommended: fix.
5. Two sizing checks: scheme excess with shelf-life-matched rates; unsupplied lines split by stock at the nearest snapshot and by re-supply within 30 days. Recommended: yes.
6. Show money by kind, with one non-overlapping "recoverable a year" range. Recommended: yes.
7. Audit export as a file. Recommended: only after the core is live.

### Added to the open items in section K

9. The live API key is inside `pfizer-fde-use-case.zip` in the project root, and that zip has been given to an outside reviewer.
10. `pilot/checks/last_run_emails.json` predates D79 and shows EML-013 as REJECT.
11. Three clause references are written in code, not in `config.py` `CLAUSES`: `"SC-AGR-CF-003 Sch 2 §2.4"` and `"CO-POL-014 §4.3"` in `views.py`, `"Overview §5.2"` in `rules.py`. This is against D51.
12. `notes/00` §19.1 item 5 said to treat an unsupplied line as stock-related only after checking the nearest snapshot. That check was never run.
13. `verify_form` accepts a quantity found anywhere in the email, not on the line of its batch.

---

## O. Slice D85: the scheme view says only what it checked (14 Nov 2026)

Your choice: open choice 2 of section N ("Scheme label fix"). The label wording was the main session's
recommendation; **confirm or change it**.

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D85 | The scheme outcome `CAN RUN` is renamed `NO OBJECTION ON STOCK OR SHELF LIFE`. `LEAVE OUT`, the reason text and every number are unchanged. Replaces the label in D73. | The view tests two things only: stock on hand and 60% shelf life on the first batch. "Can run" reads as policy-compliant when two policy rules are not tested. Rule 2 of the accuracy bar. Alternatives dropped: keep the label and add a footnote (the label alone still over-claims); the feedback pack's `CANDIDATE FOR COMMERCIAL REVIEW` with extra states `DATA INSUFFICIENT` and `RSL RISK - REVIEW` (more states than the two outcomes the code produces). | `pilot/agent/views.py` | Recorded (your choice; wording mine) |
| D86 | The scheme result carries `not_checked`: two items, each with the rule, its clause and its own reason. Shown on screen as "Not checked by this tool", above the product table. | To state plainly what the tool did not test. Each rule has a different reason, see D87. Alternative dropped: a table on screen (heavier than the existing hint lines). | `views.py` `scheme_outlook`; `public/app.js` `renderScheme` | Recorded |
| D87 | Reasons shown. §4.5 (stockist stock above 2.5 months of secondary): the extracts hold no secondary sales or stockist stock; the policy's own note says stock statements are not received and the Regional Sales Manager confirms by discussion. Annexure B (minimum order 1.5 times the average monthly purchase over the previous 3 months): the rule applies to each stockist's order, and this view is by product and C&F before any order exists. **Replaces the first wording of this slice**, which gave both rules the reason "no secondary sales or stockist stock … the National Sales Manager decides". | The verifier read the policy PDF and found the first wording untrue for the minimum order: that rule is on stockist purchases, which `primary_sales.csv` holds. It also found that §4.5 is confirmed by the RSM, not the NSM. The first wording came from the main session's plan, not from the coder. | `views.py`; policy PDF §4.5 and its note, Annexure B | Recorded |
| D88 | `config.py` gains `CLAUSES["moq"] = "CO-POL-014 Annexure B"` and `SCHEME_MOQ_LOOKBACK_MONTHS = 3`. `SCHEME_STOCK_NORM_MONTHS` and `SCHEME_MOQ_MULTIPLE`, unused until now, are used in the text. | D51: every policy number and clause on screen lives in `config.py`. Alternative dropped: writing "three months" as text in `views.py`. | `pilot/config.py` | Recorded |
| D89 | The CSS key for the label changes from `.CAN` to `.NO` (same green). | `tag()` and `head()` in `app.js` use the label's first word as the class. `.NO` is a whole-token match, so it does not touch `NOT FOUND`, `NOT A CLAIM` or `NEEDS A PERSON`. Alternative dropped: mapping whole labels to classes in `tag()` (more code). | `pilot/public/style.css` lines 14, 21 | Recorded |
| D90 | One new test, on Kolkata (CF-E01): only the two labels appear and the new one is present; `not_checked` has two items with the config numbers and clauses; the two reasons differ; §4.5's reason names the Regional Sales Manager; the minimum-order reason does not mention secondary sales. | CF-E01 has 2 passing pairs, so the new label is exercised; CF-N02 has 1. The last three assertions pin the facts the verifier corrected. | `pilot/tests/test_graph.py` `test_scheme_view_claims_only_what_it_checked` | Recorded |
| D91 | `agent/graph.py` is not changed. | Its scheme note is always the template and counts only LEAVE OUT; it never names the passing label. | `graph.py` | Recorded |

**Correction to earlier text.** Section N choice 2 and the analysis file (T2, §10 item 2) say the minimum order
cannot be checked for lack of secondary sales data. That is wrong; D87 has the right reason. The analysis file
carries a correction note; section N is left as written.

### Open after this slice
1. **Is the label wording right?** It is 35 characters, does not wrap, and is green. The verifier notes green may read as "go".
2. **Build a minimum-order check on past scheme windows?** The data allows it. The verifier's exploratory query: 533 of 1,311 stockist-SKU scheme orders in 22–30 Sep 2026 were below 1.5 times the June–August average. Unverified, with three assumptions (which months, invoiced without free packs, order = summed ordered quantity in the window). It would be a discovery finding (schemes given below the policy minimum), not a change to this view.
3. **Unknown C&F code in the scheme view** returns 15 LEAVE OUT rows saying "No stock at this C&F" instead of not found. The stock view handles the same input correctly. Not from this slice. The page's dropdown prevents it; `/api/run` does not.
4. **No test at the 60% shelf-life boundary** in the scheme view. Closest real pair: CF-E01 PFL1201 batch G2520153 at 58.3% (`cnf_stock_snapshot.csv` row 4720).
5. **More literals outside `config.py`** than item 11 of section N listed: also `"CO-POL-014 §4.4"` in `app.js` line 47, "two months" in words and `"Sch 2 §2.5"` in `views.py`.
6. **The scheme note says "because of the scheme"** (`INR 389,705 of it because of the scheme`). The analysis file (T9) recommends "above the non-scheme rate". Not changed.
7. `.card.NO` is never used (the scheme card headline starts with a number). Harmless.

**D85 label confirmed by you, 14 Nov 2026:** keep `NO OBJECTION ON STOCK OR SHELF LIFE` as built. Closes item 1 of "Open after this slice". Items 2 to 7 remain open.

---

## P. Slice D92: a quantity must sit on the same text line as its batch (14 Nov 2026)

Your choice: open choice 4 of section N ("Quantity per line").

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D92 | When the form read from an email has more than one claim line, a line's quantity is used only if it stands, as a number on its own, on a text line of the email that also contains that line's batch. Otherwise the quantity is not used, the line's quantity check goes to a person, and the note names the quantity and the batch. Extends D46. | Before this, a quantity only had to appear somewhere in the email. A fake read of EML-002 with two quantities swapped was approved on all three lines. A guess that happens to pass fails rule 2 of the accuracy bar. | `pilot/agent/graph.py` `verify_form` | Recorded |
| D93 | The rule lives in `verify_form`, in code. | Alternatives dropped: a new graph node (more surface); asking the model in the prompt to be careful (the model must not be the guard); a check in `rules.py` (rules check facts against the masters, not how the email was read). | `graph.py` | Recorded |
| D94 | It applies only to forms with more than one line. The count is of lines in the model's form, not text lines in the email. | One claim is often written as prose over several text lines, and with one line there is nothing to swap with. Alternative dropped: apply to every email. | `graph.py` `many` | Recorded |
| D95 | "Same line" means one newline-separated text line of subject plus body. | All four multi-line emails in the mailbox (EML-002, EML-009, EML-013, EML-003) write batch and quantity on one text line. Alternatives dropped: a window of N characters round the batch (an arbitrary number); parsing table columns (a new, fragile parser). **Accepted cost:** a multi-line email that wraps the quantity onto another text line sends those lines to a person. Safe, slower. | `graph.py` | Recorded |
| D96 | The batch is matched with the existing `_in_text` comparison and the quantity with the existing number test, moved into a helper `_has_number` shared by both checks. Lines with no batch, or whose quantity was already dropped, are skipped. | One definition of "the number is in the text"; such lines already go to a person and nothing is reported twice. | `graph.py` | Recorded |
| D97 | The dropped number is kept on the line as `qty_dropped`, and `check_lines` replaces the quantity check's message with "The quantity N read from the email is not on the same text line as batch B, so it was not used. Read the quantity from the email." Status, clause and recommendation do not change. A quantity that is simply absent keeps "No usable quantity was given." The email-level note now begins "Not found in the email text, or not where the form put it, so not used:". | The verifier found the old message untrue for this case (a quantity was given) and the template note repeated it twice with no reason. Alternatives dropped: change `rules.py` (it does not know how the email was read); add a second check row (it would contradict the first); reason only in the email-level note (the line and the template note would stay untrue). | `graph.py` `verify_form`, `check_lines` | Recorded |
| D98 | Six tests: EML-002 read correctly keeps every quantity; EML-002 swapped sends two lines to a person, with the new messages and the absent-quantity message; a one-line email split over text lines keeps its quantity; EML-013 drops nothing; EML-009 swapped (two lines) drops both, line 1 to a person, line 2 still REJECT. | The EML-009 test was added after the verifier showed a threshold of "more than two" passed every test, though three of the four real multi-line emails have two lines. With that threshold only this test fails. Real mailbox emails are used, not copies. | `pilot/tests/test_graph.py` | Recorded |

**Known limit, stated in `README.md`:** the rule stops quantities being swapped between lines. It does not stop
a different number on the same text line being taken as the quantity. The verifier tried every other number on
each batch's line in the four real emails: 39 of 54 would be accepted and 13 would end in APPROVE with a wrong
quantity, for example 75 from "Pregabalin 75", or 2026 from the expiry. On EML-013 a wrong quantity also removes
the repeat flag, turning NEEDS A PERSON into APPROVE. One-line emails have the same weakness across the whole
email and always did: on EML-014 a misread of 26 or 100 would turn a correct REJECT (693 claimed, 462 supplied)
into APPROVE. None of this has been seen from the real model; these are constructed misreads.

### Open after this slice
1. **Narrow which numbers can be a quantity?** Options from the verifier, each with a cost in correct quantities wrongly dropped: refuse digits that are part of the batch or invoice; refuse numbers next to `/` or `-` (dates); require a unit word after the number (strips, packs, qty) or the Qty column. Recommended as the next accuracy slice.
2. Commas: "exp 03/2026,468 strips" (no space) would drop a correct 468 and the note would wrongly say it was not found; "Panto 40,468 strips" read as 40468 would be kept. No real email is written this way. The comma handling predates this slice.
3. No test yet for the number-on-its-own property, comma handling, or a batch written with spaces or hyphens on this path.
4. The invoice reference has the same swap risk between lines. Not checked.
5. A same-line drop together with boxes or cartons in the email is untested.
6. `checks/last_run_emails.json` is still the 08:49 run: it predates D79 and this slice. It needs a run with the real model.
7. The check set has not been run with the real model since this slice. The verifier's replay of the 30 stored reads gave no change, and 18 of 18 check-set emails match; that is not a live score.

**Check-set score, 14 Nov 2026, after D85 and D92:** 20 of 20 with the real model. Full mailbox: 11 NEEDS A PERSON, 8 REJECT, 7 APPROVE, 3 NOT A CLAIM, 1 NOT FOUND; 29 of 30 emails identical to the 08:49 run, the difference being EML-013 (D79). Cost about 2,130 tokens and 3.3 seconds an email. Details and limits in `03_work_log.md`. Section P open items 6 and 7 are closed; section K item 10 is closed.

---

## Q. Slice D99: a number is a quantity only where the email writes it as one (14 Nov 2026)

Your choice: open item 1 of section P ("Narrow quantity numbers").

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D99 | A number read as a quantity is used only at a place in the email where it is written as one: (a) a pack word straight after it, (b) "qty" or "quantity" straight before it, or (c) it is the whole cell under a Qty or Quantity header in a pipe table. In an email with more than one claim line that place must be on the batch's text line (D92). Otherwise the quantity is not used and a person reads it. Narrows D46 and D92. | All 30 real emails write the quantity one of these three ways (main session, from the email text and the 18:16 run). Under the earlier rule any number in the text qualified: EML-014 misread as 26 or 100 was approved though the correct read (693 against 462 supplied) is a reject; EML-002 line 1 misread as 75 was approved. Alternatives dropped: keep the earlier rule; ask the model where it found the quantity (trusts the model); compare with the product strength in the master (only catches strengths). | `pilot/agent/graph.py` `_quantity_lines`, `verify_form` | Recorded |
| D100 | Pack words: strip(s), pack(s), bottle(s), tube(s), pcs, piece(s), nos, unit(s). Quantity words: qty, quantity, with an optional `:` `-` `=` `.` after them. Held as constants `PACK_UNITS` and `QTY_WORDS` in `graph.py`. | The product master's packs are "Strip of N" (30 SKUs), "Bottle" (4), "Tube" (1), "Pack of 5" (1); singular as well because EML-005 writes "147 strip". The rest are common count words. Left out: tablet, tab, capsule, caps (not packs); box, carton, case (already sent to a person as outer units); vial, sachet, ampoule (no such pack in the master); "no" and "pc" (ambiguous); mg, ml (follow strengths). They are reading vocabulary, not policy numbers, so not in `config.py`. **Accepted cost:** a correct quantity written another way ("50 tabs", "strips: 50", "Qty. - 50", a table without pipes) goes to a person. | `graph.py` | Recorded |
| D101 | The pack-word test fails if the number follows a letter, a digit, `/` or `-`, and if the pack word is itself followed straight away by another number. | So a number inside a batch, an invoice or a date ("Oct-26") never counts. The second part came from the verifier: in "Doxy 100 strips: 693" the first version kept the strength and dropped the true quantity, and in "exp Nov 26 strips 693" it kept 26. Now none of those numbers counts and a person reads the line. Alternative dropped: guess which of the two numbers is the quantity. | `graph.py` | Recorded |
| D102 | A number followed by an outer-unit word ("43 boxes") is kept, so the existing boxes rule (D70) and its message apply. | The verifier found the first version dropped it and replaced the accurate boxes message with "not written as a quantity", which is untrue. EML-008 is a check-set email and the prompt tells the model not to multiply, so 43 is a likely read. Alternative dropped: a separate check in `verify_form` (more code, and multi-line emails would need their own handling). | `graph.py` | Recorded |
| D103 | A table's Qty column is forgotten at the first text line with no `|`; each header line sets a new one. | The verifier found a second table was read against the first table's column. Limit: two tables with no line between them are not told apart. | `graph.py` | Recorded |
| D104 | Each dropped quantity carries its own reason sentence (`qty_why`), shown in the line's quantity check: not written as a quantity anywhere; on the batch's line but not as a quantity; not on the batch's line (the D92 case, unchanged). A number that is not in the email at all keeps the old wording. | Each message must be true for its own case. The reason for the first two was reworded after D101 to say what does count, because "no unit after it" could then be false. Alternative dropped: a reason code and a lookup table (more to explain). | `graph.py` `verify_form`, `check_lines` | Recorded |
| D105 | Tests: 71 (40 before the slice). Each of the three ways keeps a correct quantity on a real email; misreads on EML-002, EML-009, EML-013 and EML-014 go to a person; boundaries of the three tests; every pack word and quantity word, written out as fixed lists; box counts; unit followed by a number; a second table. | The fixed lists replaced a first version that read the constant itself and so could not notice a word being removed. After the follow-up every change the verifier had tried and found unnoticed fails a test. | `pilot/tests/test_graph.py` | Recorded |

**What the verifier measured.** Every other number in each claim email was substituted as the quantity: 177
substitutions over 30 claim lines in 24 emails. Before this slice 92 were accepted, some ending in a wrong
APPROVE and many in a wrong REJECT. After it 1 is accepted (the 10 in EML-008's "43 boxes (10 strips each)",
which still goes to a person because of the boxes) and none changes a result wrongly. 101 of the 176 dropped
ones move a line to NEEDS A PERSON. This was measured on the first version; the follow-up was checked by the
coder's replay and tests and by the main session's replay, not by a second verifier pass.

**Known limits, stated in `README.md`.** All found with constructed emails; none occurs in the 30 real ones.
1. A number that is not the claimed quantity but is written like one can still be used: a pack size ("pack of 10 strips" with no box word), a second count ("invoice qty 966", "2 strips damaged").
2. Outer units are only box, carton and case words. "ctn" or "shippers" are not caught.
3. The tool relies on the model returning one form line per claim line. If it merges two lines into one, the D92 rule does not apply and nothing detects the lost line.
4. The same batch on two text lines with different quantities cannot be told apart.
5. A comma with no space after it ("600,38 strips") is read as a thousands comma: 60038. Carried over from before D92.
6. Two tables with no text line between them.

### Open after this slice
1. **Not run with the real model.** The check set and mailbox were last run before this slice. A replay of the 30 stored reads gives identical results, so a change would need the model to read an email differently.
2. Whether to widen the word lists (tabs, caps, "Qty. - N", unit before number). Each addition lets more through to the rules and more wrong numbers with it.
3. Limits 1 to 6 above. Number 3 (merged lines) is the one a count of batch-like tokens in the email could catch.
4. The screen shows "qty none" in the line header for a dropped quantity; the reason is in the check row below it.

---

## R. Domain onboarding guide (14 Nov 2026)

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D106 | The guide lives in a new numbered folder, `notes/04_domain_onboarding/`, listed in `CLAUDE.md`. | You asked for a new folder; `CLAUDE.md` says new kinds of content get a new numbered entry in `notes/`. Alternative dropped: a top-level `docs/` folder (outside the notes convention). | `notes/04_domain_onboarding/`; `CLAUDE.md` | Recorded |
| D107 | Seven labels: FACT, DATA, INTERP, REQ, ASSUME, OPEN, BACKGROUND. BACKGROUND marks general industry knowledge the pack does not state and that has not been checked at source. | Your requirement to keep facts, interpretations, requirements, assumptions and open questions apart; BACKGROUND added because research at source has not been done (§K item 1) and domain terms still need explaining. | README of the folder | Recorded |
| D108 | Inbox messages are numbered IB-01 to IB-26 in export order; voice notes VN1 to VN6 by date. Page numbers are PDF pages. | The pack gives neither numbers nor a stable reference; these make every citation checkable. | README; files 06, 07 | Recorded |
| D109 | The guide adds no new numbers; rupee figures come only from client documents or `notes/01`. | Accuracy bar and the verifier rule in `CLAUDE.md`; a guide is not the place for new analysis. | All files | Recorded |
| D110 | "Scenarios" are twelve business situations grouped by the main session (S1–S12), since the pack labels none. The grouping is marked INTERP. | You asked for scenario walkthroughs; the reader's guide says no page states the problem. | File 08 | Recorded |
| D111 | For the 12 mailbox emails not in the check set, the guide shows the last stored tool output, labelled "tool output, not hand-agreed". | Showing nothing would hide what the pilot does; showing it as agreed would overstate it (§K item 5). | File 06 Part C | Recorded |
| D112 | FACT keeps one label, but for anything a person said it means "was said", not "is true"; the evidence column says whether it holds. "SC/26/12" is labelled ASSUME. | Verifier found interview claims labelled FACT could be repeated to the client as true. Alternative dropped: splitting FACT into two labels (more to learn for no gain, since every such row already has an evidence column). | Folder README; files 01, 05, 06, 09, 12 | Recorded (main session's judgement; **confirm**) |

---

## S. Slice D113 (planned, not built): a resubmission is checked against its original claim (14 Nov 2026)

Your go-ahead to plan it: 14 Nov 2026 ("Yes, plan it"). Not handed to the coder yet. Entries are **proposed**.

**Why.** EML-019, EML-020 and EML-021 say they resend an earlier claim. Today `check_lines` treats each line as a new
claim dated on the email (only a note says "The sender says this is a resubmission"), so the window rule rejects all
three. The register shows (throwaway query on `data-pack/data/expiry_claims.csv`, raw line numbers):

| Email | Line | Original in the register | Right answer, hand reasoning | Tool today |
|---|---|---|---|---|
| EML-019 | STK0143, A2530386, 206 | Line 4010, CLM-2607-02943, 20 Jul 2026, 206 packs, **Credited 05 Sep 2026** | Already credited; do not raise a second CN; tell the stockist the CN date | REJECT, for the wrong reason (window) |
| EML-020 | STK0143, A2510533, 226 | Line 4477, CLM-2605-02926, 22 Sep 2026, 226 packs, **Pending**, no invoice ref | A chase of a pending claim: show that claim's own check (no invoice → needs a person) and its wait | REJECT (wrong) |
| EML-021 | STK0102, G2420385, 79 ("3 more found") | Line 4212, CLM-2608-02250, 20 Aug 2026, 76 packs, **Credited 23 Sep 2026** | 76 already credited; the 3 extra are a new claim dated 16 Oct, 108 days after the 30 Jun 2026 expiry → reject the 3 | REJECT whole line (partly right) |
| EML-022 | STK0043, D2500228, 241 | None (extract ends 30 Sep 2026) | Check as a new claim, with a note that no original was found | APPROVE |

| # | Decision (proposed) | Why | Where | Basis |
|---|---|---|---|---|
| D113 | For each claim line of an email the model labels `resubmission`, code looks for an **original**: a non-rejected register claim with the same stockist and batch. The model only labels the email; code finds the original and decides. | The sender's own words say the goods were claimed before; §5.6 asks for the earlier claim to be found. Alternative dropped: ignore the label (keeps today's wrong rejections). | `agent/rules.py` new `match_original`; `agent/graph.py` `check_lines` | Proposed |
| D114 | Original found, **same quantity, Credited** → line REJECT with a check `original` (§5.6): "Already credited under CLM-…, CN … dated …. Do not raise a second credit note." | Paying twice is the leakage the tool exists to stop; the sender says it is the same goods. Alternative: NEEDS A PERSON as in D65 (D65 covers a repeat the sender did *not* call a resubmission). **Your choice, see below.** | `rules.py` | Proposed |
| D115 | Original found, **same quantity, Pending** → the line takes the original's own check (as `claim_status` does today, with the D81 wait note) plus a note "This email chases CLM-…; do not log a new claim." | The claim exists and is waiting; the email adds nothing to check. | `graph.py`, reusing `register_claim_line` and `check_settlement` | Proposed |
| D116 | Original found, **larger quantity** → the original's packs are shown as already claimed; only the extra packs are checked as a new claim dated on the email (window, quantity, invoice). **Smaller quantity** or **more than one original** → NEEDS A PERSON. | EML-021's "3 more found" is a new claim for 3; a smaller or ambiguous match cannot be settled by a rule. | `rules.py` | Proposed |
| D117 | **No original** → checked as a new claim as today, plus a note "No earlier claim for this stockist and batch in the register (which ends 30 Sep 2026)." | EML-022: the original may be after the extract or lost; the honest answer is to check it as new and say so. | `graph.py` | Proposed |
| D118 | A label of `resubmission` never widens the window by itself: the original's date is used only when a real register claim matches stockist **and** batch. | Email text is untrusted (D50); writing "resending" must not revive an expired claim without a real original. | `rules.py` | Proposed |

**No change** to `config.py` numbers, prompts, the frontend (`app.js` renders any check row), or other rules.

**Tests to add (coder):** `match_original` for each case (credited same qty, pending same qty, larger, smaller, two
originals, rejected original ignored, no original); graph tests with a fake reader for EML-019, 020, 021, 022 giving the
answers in the table; a test that an email labelled `resubmission` with no matching original gets no window credit;
existing 71 tests still pass; check set still 20/20 offline.

**Done when:** the four emails give the table's answers with register line numbers on screen; `pytest -q` passes;
`checks/run_checks.py` passes; the verifier reviews the diff and re-agrees EML-019 to EML-022 by hand.

**Open choices for you:**
1. EML-019 outcome: REJECT ("already credited") as proposed, or NEEDS A PERSON to stay consistent with D65?
2. Check set: the brief caps it at 20 records. Add EML-019 to EML-021 by swapping out three that test the same rule
   twice (proposed: EML-005 duplicates EML-003's no-invoice case; EML-018 duplicates EML-006's "no details"; EML-016
   duplicates EML-007's "batch not in master"), or keep the check set as it is and test these in pytest only?

### Slice D113 built (14 Nov 2026)

Your choices: same quantity + Credited original → REJECT (D114 as proposed); check set swaps EML-005, EML-016, EML-018
out and EML-019, EML-020, EML-021 in (still 20). D113–D118 move from **Proposed** to **Recorded (built)**.

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D119 | The resubmission logic lives in `rules.py` (`match_original`, `check_original`, `check_resubmitted_line`); `check_lines` only routes. `match_original` reuses `_earlier`. | AGENTS.md: rules in `rules.py`; one definition of "earlier claim" (Rejected dropped, stockist and batch together). Alternative dropped: logic inside `graph.py`. | `pilot/agent/rules.py` | Recorded (coder) |
| D120 | Credited or ambiguous match: only the party and `original` checks show. | A window fail on the email date would turn "needs a person" into REJECT with the wrong reason. Cost (verifier F2): "resending" can turn a late claim's REJECT into NEEDS A PERSON, and the screen loses the days-late fact. **Open for you.** | `rules.py` | Recorded (coder); F2 open |
| D121 | Larger quantity: checked as a new claim for the extra packs only; wording "The sender calls this a resubmission… it is treated as the same goods"; the template note says only the extra packs were checked. | `check_quantity` already counts the original, so passing the full quantity would double count. Wording fixed after verifier F3 (it had asserted the packs were the same goods). | `rules.py`; `graph.py` `template_note` | Recorded |
| D122 | Resubmission with a known stockist and batch but no comparable quantity (missing, dropped, boxes) and an original exists → NEEDS A PERSON naming the originals; the window on the email date is not applied. No original → unchanged. | Verifier F1: EML-020 written as "226 boxes" was REJECTED on the window though its original is pending and in time. | `rules.py`; `graph.py` gate | Recorded |
| D123 | `DECIDED_BY` constant in `rules.py`. | The owner string was needed in two places. | `rules.py` | Recorded (coder) |

### Open after this slice
1. **F2** (D120): show the email-date window as a note on credited/ambiguous resubmissions, or leave as is?
2. **Blank stockist code:** EML-020 with no mailbox code still gives REJECT on the window, since no original is looked for without a code. Stated in README.
3. **F6:** register line 4477 (EML-020's original) has a May claim number and "Near expiry" type but a 22 Sep 2026 date; the "8 days pending" rests on that date. Register-wide: 85 of 4,526 rows have a claim-number month that differs from the date; 81 of 1,956 "Near expiry" rows are dated after expiry (verifier count, not re-checked). **Denominator replaced by D319:** 81 of 2,652 raw "Near expiry" rows; 1,956 could not be reproduced.
4. **F4:** the three answers depend on the model labelling the email `resubmission`; with `claim`, EML-020 is REJECT. `checks/last_run_emails.json` is stale for EML-020 until a live run.
5. Not run: the check set and mailbox with the real model (needs the key; costs tokens).
6. Older items seen in review, not from this slice: `graph.py` in-email repeat clause literal outside `config.py`; three "decided by" strings in `graph.py` differ from `rules.DECIDED_BY`.

---

## T. Production simulation: plan, documents and Tier 0 (15 Nov 2026)

Scope change by the user on 15 Nov 2026: present the pilot as a **production simulation** (a simulated working day with
named users, decisions and a traceable run) instead of a one-form page. The user also asked for React, Langfuse and dummy
logins. Plan: `production_plan/07_production_simulation_plan.md` (revision 2). The user told the main session to set the
working agreement aside while writing the plan and the three documents, so those were not verified or logged at the
time; this section records them after the fact. Tier 0 code followed the agreement (coder, verifier, notes).

### Scope and approach

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D124 | The pilot is a production simulation, not a production system. Real: rules, evidence, graph, model calls, tracing. Simulated and labelled: sign-in, mail arrival, decision storage, credit-note handoff, "today". | The brief is a pilot on static extracts; a database, log-ins and writes to client systems are out of scope. The demo must show a named user deciding. | `production_plan/07` §2 | Recorded (user) |
| D125 | React for the interface (Vite, TypeScript, React Router, Vitest; nothing else). Replaces D54's "plain HTML/CSS/JavaScript" for the frontend. | User's instruction. The brief allows React and gives it no marks; it warns of build steps. Cost accepted. | `pilot/web/`; `pilot/AGENTS.md` | Recorded (user) |
| D126 | Langfuse traces every graph run. | User's instruction: "track everything with clear traceable logs and LLM costs". | `pilot/agent/trace.py` | Recorded (user) |
| D127 | Dummy logins: listed demo users, one tap, no password; role screens chosen in the browser only. | User's instruction. The brief requires a URL that opens on any phone with no log-in, so nothing may block entry. Not access control, and labelled so. | `production_plan/07` §5 (not built yet) | Recorded (user) **Source corrected by D319:** the no-log-in rule is BG p.8, not the brief. |
| D128 | No database, no queue. Decisions will live in the browser and be mirrored to Langfuse. Model readings of the 30 emails will be stored once and re-checked in code. | The build guide lists a database or queue as a warning sign; the server must stay stateless for Vercel. | `production_plan/07` §3 (not built yet) | Recorded |
| D129 | Files 02, 04 and 05 of `production_plan/` (a real production design) are kept as reference only. Earlier advice to put the live URL behind access control is withdrawn. | Written before the scope was clarified. The brief forbids a log-in on the URL. | `production_plan/README.md` | Recorded **Source corrected by D319:** the no-log-in rule is BG p.8, not the brief. |

### Documents (created outside the working agreement; not verified)

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D130 | Discovery note, architecture note and a 12-slide deck were written on 15 Nov and saved in `artifacts/`. | User's request. | `artifacts/` | Recorded (user) |
| D131 | The notes quote money by kind: "returns above the non-scheme rate", "PTS value of unsupplied orders", "stock at risk", and say the figures are not additive. | Feedback analysis T9; a panel will ask what kind of money each figure is. | `artifacts/01_discovery_note.md` | Recorded |
| D132 | Cost per claim is stated as an upper bound: mean 2,131 tokens priced wholly at the output rate ($0.60 per million), under $0.0013; ₹90 per dollar is an assumption. | The stored run holds total tokens only, not the input/output split. | `artifacts/02_architecture_note.md` | Recorded |
| D133 | Two rules were read at source and cited: Drugs Rules 1945 r.65(17) (CDSCO consolidated text) and CBIC Circular 72/46/2018-GST (GST Council copy). CGST s.34(2), the GST rate on medicines, DPCO and AIOCD norms are not quoted. | Only what was opened at the regulator's own site is cited; the CBIC s.34 page failed to load. | `artifacts/`; deck slide 12 notes | Recorded |

### Tier 0, slice T0-01: React scaffold

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D134 | Source in `pilot/web/`; build output in `pilot/public/app/`; served at `/app/` (Vite `base`). The old page stays at `/`. | The old page is the fallback until the React screens reach parity (plan T2-05 removes it). | `web/vite.config.ts` | Recorded |
| D135 | The built files are committed, not ignored. No `vercel.json` or build command. | Vercel serves `public/` from its CDN as today, so the deploy needs no Node step. Whether Vercel runs `npm` for a FastAPI project is unverified. | `pilot/.gitignore` | Recorded |
| D136 | Hash routes (`HashRouter`). | Static hosting needs no rewrite rules. | `web/src/main.tsx` | Recorded |
| D137 | Versions, pinned exactly: vite 6.4.5, @vitejs/plugin-react 4.7.0, vitest 4.1.12, react and react-dom 19.2.9, react-router-dom 7.18.5, typescript 5.9.3. | Local Node is 20.10. Vite 7 and plugin-react 5 need Node 20.19; Vitest 5 needs 22.12. Vitest 3.2.7 had two critical and one moderate advisory; 4.1.12 has none. | `web/package.json` | Recorded (coder) |
| D138 | `web/.npmrc` sets `legacy-peer-deps=true`. | npm 10.2.3 crashes resolving Vitest 4's optional peers (`edgesOut`). Verifier: needed for a fresh install, not for `npm ci`; hides no conflict today, would hide future ones. | `web/.npmrc` | Recorded (coder; verifier confirmed) |
| D139 | Local serving: `html=True` on the existing `StaticFiles` mount. The `VERCEL` guard stays. | One argument. `/` keeps its explicit route. Dropped: a separate `/app/` route (and `/app` would 404). | `pilot/app.py` | Recorded (coder) |
| D140 | `inr()` rounds to one decimal in lakh and crore, half away from zero, after rounding to paise; 100.0 L is shown as ₹1 cr; under a lakh whole rupees. **Replaces** the coder's first version, which cut the decimal. | The documents quote rounded figures (₹48.3 lakh). A card saying 48.2 beside them is a number a panellist cannot reproduce. Cutting also lost a tenth on float noise (289999.99999999994 → "₹2.8 L"). | `web/src/format.ts` | Recorded (main session, after verifier) |
| D141 | `inrExact()` shows paise only when present, then two digits; non-finite input shows "not available" in both functions. Screens must offer the exact figure beside a short one. | "₹NaN" must never appear; "not found" over a guess. | `web/src/format.ts` | Recorded |
| D142 | `api()` throws `ApiError` (with status) for an error reply or a 2xx reply that is not JSON; a network failure stays a plain error. Message order: `error`, FastAPI `detail`, then "HTTP status". | The first version returned null on a non-JSON 200 and the page went blank (verifier). The screen must tell "no answer" from "answered with an error". | `web/src/api.ts` | Recorded (main session, after verifier) |
| D143 | The route test reads the built `index.html` and checks each asset is served. | Hashed names change on each build; this catches a missing or partial build. It does not catch a build that is merely out of date. | `tests/test_web.py` | Recorded (coder) |

### Tier 0, slice T0-02: Langfuse tracing

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D144 | **Replaced by D159 (15 Nov, LangSmith).** `langfuse==5.2.0`. | Latest at install on 15 Nov 2026; no pinned package changed (verifier: `pip freeze` equals the pins). It brings in OpenTelemetry packages. | `requirements.txt` | Recorded (coder) |
| D145 | **Replaced by D161 (15 Nov, LangSmith).** Everything Langfuse is in `agent/trace.py`; imported inside functions. | With no keys it is never loaded and nothing is sent (verified with sockets blocked). | `agent/trace.py` | Recorded (coder) |
| D146 | **Replaced by D160 (15 Nov, LangSmith).** Tracing is on only when both `LANGFUSE_PUBLIC_KEY` and `LANGFUSE_SECRET_KEY` are non-empty. `.env.example` leaves them empty. | Copying the example must not switch tracing on with fake keys. | `trace.enabled`; `.env.example` | Recorded (coder) |
| D147 | **Replaced by D161 (15 Nov, LangSmith).** One new callback handler per `run()`, passed in the `config` of `graph.invoke` with metadata: view, record id, data date, model, rules version; trace name `claim-email`, `claim-register`, `scheme` or `stock`; tag = view. | Each node becomes a span and each model call a generation. Recommendation and note source are not tagged yet: they are known only after the run. | `trace.config_for` | Recorded (coder) |
| D148 | `run(*, user_id=None, session_id=None, **request)`, keyword-only. They go to the trace and never into the graph state or the result. `app.py` does not pass them yet. | Dummy logins (D127) will supply them. Keyword-only keeps `run("x")` an error, as before. | `graph.run` | Recorded |
| D149 | **Replaced by D162 (15 Nov, LangSmith).** The result gains `trace`: `{"id": ...}` or `None`. The id is `handler.last_trace_id`. No URL. | A URL needs the project id, which is a network call. Dropped: making the id first with `trace_context`, which invents a parent span. | `graph.run` | Recorded (coder) |
| D150 | `trace` is `None` unless the flush finished within the wait. | Verifier: the id is set locally at span start, so it was being returned when nothing reached Langfuse. Still not proof of arrival: a refused connection or wrong key is logged by the SDK, not raised. | `trace.flush`; README | Recorded (main session, after verifier) |
| D151 | **Replaced by D163 (15 Nov, LangSmith).** Flush before returning, bounded to 3 seconds by a daemon thread. | A serverless function is frozen after the response. The SDK's flush has no timeout (6.1 s measured unbounded). 3 s is an operating setting, not a policy number, so it is in `trace.py`. | `trace.FLUSH_WAIT_SECONDS` | Recorded (coder) |
| D152 | `cost.seconds` measures `graph.invoke` only. | Verifier: with Langfuse unreachable a stock view with no model calls showed about 3 s on screen. | `graph.run` | Recorded (main session, after verifier) |
| D153 | Rules version = first 12 hex characters of SHA-256 over `config.py`, `agent/rules.py`, `agent/views.py`, `agent/prompts.py`, `agent/graph.py`, `agent/llm.py`, in that order. Value on 15 Nov: `ebc2f2b47e1b`. `data/` is not included; the data date is sent. | The first version left out `graph.py`, which holds the quantity and verification logic (verifier). | `trace.rules_hash` | Recorded (main session, after verifier) |
| D154 | A Langfuse failure never changes a result: handler build, config, flush and id read are each inside `try/except`; no re-run without tracing. | A re-run would double model calls. Callback errors are caught by LangChain. | `graph.run` | Recorded (coder) |
| D155 | **Replaced by D165 (15 Nov, LangSmith).** `tests/conftest.py` removes both Langfuse keys for every test. | `llm.py` calls `load_dotenv()`, so real keys in `.env` would otherwise make tests trace. | `tests/conftest.py` | Recorded (coder) |
| D156 | The README states what leaves for Langfuse: every node's input and output (email body, sender, stockist code, the form, the result) and both prompts and replies. | Verifier: the first text listed only the metadata. The data is fictional; production would self-host or mask. | `pilot/README.md` | Recorded (main session, after verifier) |

### Open after Tier 0

1. Nothing is committed. The user reads the diffs and commits: one commit for T0-01, one for T0-02.
2. Not verified, needs the user's accounts: a trace arriving in Langfuse with spans, tokens and cost; the price definition for `openai/gpt-4o-mini`; Langfuse cost against OpenRouter's; Vercel serving `/app/`; whether `pilot/web/package.json` changes Vercel's build.
3. The follow-up fixes (D140, D142, D150 to D153, D156) were checked by the coders' tests and a re-run by the main session (107 pytest, 17 Vitest), not by a second verifier pass.
4. A stale committed build cannot be detected by tests: rebuild after any change in `web/src`.
5. Both notes in `artifacts/` are over two pages (5 and 6 as exported). No figure in them went through the verifier. They describe the React interface, demo sign-in and tracing as designed.
6. The deck's slide layouts were not viewed rendered.
7. The brief lists "log-ins" as out of scope; D127 has no password and blocks nobody, but a panellist could ask.
8. Reason not recorded: why the user wants React and Langfuse beyond the instruction itself. Ask.

### 15 Nov 2026: tracing tool, LangSmith or Langfuse (pending)

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D157 | **Pending the user.** Proposal: replace Langfuse with LangSmith for pilot tracing, keeping D145–D156's behaviour (off without keys, one trace per run, bounded flush, failure never changes a result, tests send nothing). If taken, D126 and D144–D156 get "replaced by" entries. | User asked on 15 Nov. Analysis in work log, same date: LangSmith is native to LangGraph, already installed, has a documented public trace link; Langfuse is stronger only on free self-hosting for production. | `pilot/agent/trace.py` and the files listed in the work log | Reason for the user's request: not recorded. Ask. |

| D158 | **D157 decided: switch tracing to LangSmith.** | User's instruction in chat, 15 Nov 2026: "Yes, switch", after the analysis in the work log. D126's "Langfuse traces every graph run" now reads LangSmith. | `pilot/`; docs below | Recorded (user). Reason for preferring LangSmith: not recorded. Ask. |

### Tier 0, slice T0-02b: LangSmith tracing (replaces the Langfuse parts of T0-02)

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D159 | `langsmith==0.14.17` pinned; `langfuse` and 11 packages it brought (backoff, wrapt, protobuf, googleapis-common-protos, 7 OpenTelemetry packages) uninstalled. `opentelemetry-api` kept. | Our tracer is built on it; it was already installed at that version by `langchain-core`, so no version changed. `opentelemetry-api` is required by fastapi and predates langfuse (14 Nov). | `requirements.txt` | Recorded (coder) |
| D160 | Tracing is on only when `LANGSMITH_API_KEY` is non-empty after stripping spaces. `.env.example` leaves it empty and does not set `LANGSMITH_TRACING`. Dropped: LangChain's global `LANGSMITH_TRACING` switch. | Copying the example must not switch tracing on; the global switch would trace every runnable outside our gate, tests included. | `trace.enabled`; `.env.example` | Recorded (coder) |
| D161 | One `LangChainTracer(project_name=LANGSMITH_PROJECT or "sankalp-pilot")` per run, imported inside `make_tracer`; config carries `run_name` (claim-email, claim-register, scheme, stock, other), `tags` [view or "no-view"], metadata (view, data date, model, rules version, record ids when present). `langsmith` itself is always loaded (langchain_core imports it); the guarantee is now "no tracer or client built, no socket opened" with no key. | Same trace shape as D147. Confirmed in `langchain_core/tracers/langchain.py` (client defaults to the cached shared client; tracing not gated on the env switch) and `langgraph/pregel/main.py` (root run takes `run_name` and `run_id` from config). | `trace.make_tracer`, `trace.config_for` | Recorded (coder) |
| D162 | Trace id = `uuid.uuid4()` made in `run()` before the graph runs, passed as config `run_id`, returned as `str`. | No reliance on tracer state after the run. Shown by a test (one root run carrying our id) and by a local capture server whose payload held the id. Side effect: a tracer whose callbacks fail can still return an id (LangChain swallows the errors). | `graph.run` | Recorded (coder) |
| D163 | Flush = `tracer.client.flush()` in a daemon thread, joined for at most 3 s (D150, D151 behaviour kept). Dropped: `Client.flush(timeout=)` (gives up silently, so we could not tell) and `wait_for_all_tracers()` (shared client, no limit, cannot be stubbed). | Measured against a closed port: `trace None`, `seconds` 0.61, about 3.6 s total; against a local capture server: id returned, `seconds` 0.65. | `trace.flush` | Recorded (coder) |
| D164 | Session goes in trace metadata as `thread_id`, user as `user_id`; never in graph state or result (D148 kept). | LangSmith's own integrations set `metadata["thread_id"]` and list-threads groups on it (package source). That LangSmith also accepts `session_id` is inferred from docs, not checked. | `trace.config_for` | Recorded (coder) |
| D165 | **Replaced by D173.** `tests/conftest.py` clears `LANGSMITH_API_KEY`, `LANGSMITH_TRACING`, `LANGCHAIN_TRACING_V2`, `LANGCHAIN_API_KEY`, `LANGSMITH_PROJECT`, `LANGSMITH_ENDPOINT` for every test. | `load_dotenv()` would otherwise let a local `.env` make tests trace. | `tests/conftest.py` | Recorded (coder) |
| D166 | Env vars: `LANGSMITH_API_KEY`, `LANGSMITH_PROJECT` (default `sankalp-pilot`), `LANGSMITH_ENDPOINT` (default `https://api.smith.langchain.com`). EU host: "see the LangSmith docs". | Default from `langsmith/utils.py` `get_api_url`; the exact EU API host is not in the package. | `.env.example` | Recorded (coder) |
| D167 | **Replaced by D174.** The "langfuse never loaded" `sys.modules` test is dropped; the socket-blocked no-key test carries the guarantee. One assertion dropped: a failing tracer no longer must give `trace None` (see D162). | `langsmith` is always imported by langchain_core, so a module check cannot work. | `tests/test_trace.py` (18 tests) | Recorded (coder) |
| D168 | **Replaced by D177.** Rules version now `d11d055583c0` (was `ebc2f2b47e1b`); only `graph.py` changed among the hashed files. | D153 method unchanged. | `trace.RULES_VERSION` | Recorded (coder) |
| D169 | Documents: `production_plan/07` §6 kept as written with an opening substitution note (and a note under the revision header); `production_plan/README.md` gets a "read Langfuse as LangSmith" note; architecture note's tracing row and build status say LangSmith, with "production would self-host it (Enterprise) or mask email bodies"; `artifacts/README.md` notes the change. Deck had no Langfuse mention. | Never rewrite history; the architecture note is a deliverable and must be current. | files named | Recorded (main session) |

### T0-02b follow-up after verifier (15 Nov 2026)

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D170 | **Code guard.** A run with no tracer of ours (gate off, or tracer build failed) runs inside `trace.off()` = `langsmith.tracing_context(enabled=False)`, so no environment switch traces anything. Narrows D160/D161: the gate is now enforced in code, not only documented. Dropped: documentation alone (leaves the leak); deleting every switch from `os.environ` at import (fragile: `get_env_var` is lru-cached and tests set env after import). | Verifier F1: with the key empty, any of four switch names (possibly loaded from `.env` by `load_dotenv`) made LangChain POST every node's input and output. Confirmed in `langsmith/utils.py` `tracing_is_enabled`, `langchain_core/tracers/context.py`, `langchain_core/callbacks/manager.py`. | `trace.off`; `graph.run` | Recorded (coder, after verifier) |
| D171 | **Replaced by D178.** `off()` deletes `LANGCHAIN_TRACING` and `LANGCHAIN_HANDLER` from the process environment. Dropped: catch-and-re-run (D154 forbids); a do-nothing tracer in the context var (too clever to defend). | With tracing disabled in context, LangChain raises `RuntimeError` ("LangChainTracerV1 is no longer supported") when either is set; reproduced. | `trace.off` | Recorded (coder) |
| D172 | Gate on with a switch also on: not wrapped. | LangChain adds no tracer when a `LangChainTracer` is already attached, so there is no duplicate; wrapping would disable ours. Shown with the capture server. | `graph.run` | Recorded (coder) |
| D173 | conftest clears 11 variables (`LANGSMITH_`/`LANGCHAIN_` API key, all four switches, `LANGCHAIN_HANDLER`, project and endpoint in both namespaces) and `langsmith.utils.get_env_var`'s cache before each test. Replaces D165. | Verifier F2; the cache would otherwise carry a value across tests. | `tests/conftest.py` | Recorded (coder, after verifier) |
| D174 | No-network proof is a local capture server with a positive control per switch, then `wait_for_all_tracers()` and 0.2 s. Replaces D167's socket test. | Verifier F3: a patched socket cannot see the client's background thread. | `tests/test_trace.py` (23 tests) | Recorded (coder, after verifier) |
| D175 | If `graph.invoke` raises with tracing on, the error goes up at once; the queued trace is not flushed and may be lost on serverless. | Simpler; the error is not delayed up to 3 s. | `graph.run`; README | Recorded (coder) |
| D176 | Wording: the id is returned for a wrong key (401) and for a failed tracer; a refused connection gave `None` after ~3 s; an outage adds ~3 s per traced request. App shows "Tracing and token counts in LangSmith (cost once a price entry is set)". Enterprise-only self-hosting cites the LangSmith pricing page (read by the main session on 15 Nov). | Verifier F4, F5. | README; `trace.flush`; `App.tsx` | Recorded (main session, after verifier) |
| D177 | **Replaced by D181.** Rules version now `18332c3f1453`, replacing D168's `d11d055583c0`. | `graph.py` changed again. | `trace.RULES_VERSION` | Recorded (coder) |

### T0-02b second follow-up (15 Nov 2026)

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D178 | `trace.drop_retired_switches()` is the first line of `graph.run()`: removes `LANGCHAIN_TRACING` and `LANGCHAIN_HANDLER` from the process environment, permanently, on every run. `off()` keeps only `tracing_context(enabled=False)`. Dropped: removal only in `off()` (traced path still crashed; order-dependent); removal at import (`.env` and tests set env later); catch-and-re-run (D154). | Second verifier N1: LangChain raises "LangChainTracerV1 is no longer supported" whenever either is set and its v2 check is false (exact string "true"), which includes traced runs with our key; that was a 500. | `trace.drop_retired_switches`; `graph.run` | Recorded (coder, after verifier) |
| D179 | `drop_retired_switches()` and `off()` are outside try/except: if either ever failed, the run fails rather than traces against the gate (fail closed). Env deletion is process-wide and permanent; nothing else in the app reads those two names (verifier). | Safer direction; the alternative is a silent trace without our gate. | `graph.run` | Recorded (coder) |
| D180 | Tests: gate-on test over the 4 switches and the 4 retired-switch cases (one root in `sankalp-pilot`, our id); failed tracer build with a switch on sends nothing; `LANGCHAIN_API_KEY` + `LANGCHAIN_TRACING_V2` without our key sends nothing. README and test docstring wording fixed (N3). | Second verifier N2, N3 and gaps. | `tests/test_trace.py` (32 tests) | Recorded (coder, after verifier) |
| D181 | Rules version now `80d73632030c`, replacing D177. | `graph.py` changed again. | `trace.RULES_VERSION` | Recorded (main session, recomputed) |

### 15 Nov 2026: LangSmith reverted, then rebuilt

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D182 | **LangSmith stays the tracing tool (D158 stands).** The main session reverted `pilot/`, `artifacts/`, `production_plan/` to the committed Langfuse version after the user wrote "I want you to change to Langfuse !! Don't use Langsmith"; the user then said it was "the other way round" and chose "Rebuild LangSmith". D159–D181 are rebuilt as recorded; any difference is logged below when the coder reports. | User's instructions in chat, 15 Nov 2026. The revert discarded uncommitted work; the rebuild restores it from the coder's context and these notes. | `pilot/`; docs per D169 | Recorded (user) |

### 15 Nov 2026: LangSmith deprecated read endpoints (SmithDB migration)

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D183 | **No code migration and no SDK upgrade.** LangSmith reported `GET /runs/{run_id}` and `POST /runs/query` calls from `langsmith-py/0.14.x`; both stop working on 31 Jan 2027 (Cloud). No file in the repo calls them or any other deprecated method or path; the recorded calls came from the main session's unsaved read-back scripts on 15 Nov (`read_run`, `list_runs`, `get_run_url`). `langsmith` 0.14.17 is the latest release and above the guides' minimum 0.10.15. Dropped: upgrading or editing code with no call site. | Inventory (work log, same date). | none | Recorded (user approved decision 1) |
| D184 | `pilot/AGENTS.md` tracing rule: reading from LangSmith uses only `client.runs.*` / `client.traces.*`; never `read_run`, `list_runs`, `get_run_url` or `tracer.get_run_url()`. | Planned slices T0-03, T1-06, T1-07 will read traces back; the coder must not write code that dies on 31 Jan 2027. `LangChainTracer.get_run_url()` calls the deprecated `client.get_run_url` (`langchain_core/tracers/langchain.py:343`). | `pilot/AGENTS.md` | Recorded (user approved decision 3) |
| D185 | `production_plan/07` §6 note: T0-03, T1-06, T1-07 use the SmithDB-backed methods, with their behaviour changes (fields only via `selects`; `min_start_time` defaults to one day; run cost excludes children, trace totals via `traces.query`; project by ID). Before planning T0-03 and T1-06, read at source: a non-async Python form, and whether `create_feedback` needs the project ID. | Guides' behaviour changes; the feedback point appears only in the overview's built-in migration prompt, not its sections. | `production_plan/07` §6 | Recorded (user approved decisions 4, 5) |

### 15 Nov 2026: Vercel preview checked

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D186 | `pilot/AGENTS.md` current task: the "still to check with a real account" line now says traces with tokens arrive in LangSmith from local runs and from Vercel, and `/app/` works on the Vercel URL; left open: the function region (iad1 seen, bom1 wanted). | Live checks, work log same date. AGENTS.md must stay true. | `pilot/AGENTS.md` | Recorded (main session) |
| D187 | **Vercel functions run in bom1 (Mumbai)**: set by the project setting (`serverlessFunctionRegion`, PATCHed with the CLI) and by `pilot/vercel.json` `{"regions": ["bom1"]}`. Dropped: `vercel deploy --regions bom1` or `vercel deploy` from this checkout, because it uploads `pilot/.env` and untracked files (`.env` is not on the CLI's default ignore list, and it does not read `.gitignore`); a dashboard-only setting, because it is not visible in the repo. | The user asked to deploy in bom1, and the client's users are in India. The live header showed `bom1::iad1`. The docs say `regions` overrides the dashboard. Checked after the redeploy: `bom1::bom1`. | Vercel project settings; `pilot/vercel.json` | Recorded (user instruction; coder report with doc URLs in the work log) |
| D188 | `pilot/AGENTS.md`: the region lines say bom1 is set in the project and in `vercel.json` and was checked by header. This replaces D186's "Still open: iad1" line, and the coder's entry labelled "T0-03" (which clashed with plan 07's T0-03 cost check). | AGENTS.md must stay true; task labels must not collide. | `pilot/AGENTS.md` | Recorded (main session) |
| D189 | The Vercel CLI is installed user-scoped in `~/.npm-global` (not on PATH), not globally with sudo. The guide's plugin and MCP steps are left to the user. | npm's global folder belongs to root. The auto-mode classifier refused the plugin and MCP installs, and an agent must not work around that. | this machine | Recorded (main session) |
| D190 | Correction to the work-log finding that GitHub pushes do not deploy: `createDeployments: disabled` only stops Vercel posting deployment records to GitHub; push deploys follow `git.deploymentEnabled` (default `true`, not set by us). No setting changed. | Vercel REST API and git-configuration docs, read 15 Nov 2026; the user confirmed they did not change it. | none | Recorded (user + docs) |

### 15 Nov 2026: T1-03+ (demo sign-in and role screens), from the coder's report

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D191 | Built T1-03 early, plus role screens on the existing APIs, instead of waiting for Mon 16. | User: "I still didn't like the UI and UX !! And also I don't see dummy login too !!" | `pilot/web/`, `app.py` | Recorded (user) |
| D192 | `/` gives a 307 redirect to `/app/`. The old page moves to `public/classic.html` at `/classic`; no `public/index.html`, so no static file can answer `/` before FastAPI on Vercel. Dropped: a `vercel.json` redirect (second mechanism); StaticFiles `index.html`. | The new app should be what the URL opens. | `app.py`, `public/classic.html`, `tests/test_web.py` | Recorded (coder) — Vercel not yet verified |
| D193 | Headers `X-Demo-User` and `X-Session-Id`. `app.demo_header` keeps 1–64 characters of `[A-Za-z0-9_.:-]`, anything else becomes None (no 400 error). Passed to `run(user_id=, session_id=)` → trace metadata only. 64 is input hygiene, not policy, so it lives in `app.py`. | Plan 07 §5. A bad header must not block a run. | `app.py` | Recorded (coder) |
| D194 | Demo session in `localStorage` key `sankalp.demo-session` = `{userId, sessionId}`, try/catch everywhere, in memory if storage is blocked. Session id = `s-` + 16 base-36 characters from `Math.random`. `crypto.randomUUID` dropped: it needs a secure context. Not a secret. | Works in every browser context. | `web/src/session.ts` | Recorded (coder) |
| D195 | User ids in kebab case. Panel members first. Names from `05_stakeholders.md`; the claims executive is labelled by role. | Plan 07 §5. | `session.ts` | Recorded (coder) |
| D196 | Menus: claims executive and Neha → Claims; Arjun → Schemes; Kavita → Stock (all C&Fs); Subhajit → Stock opening on CF-E01 Kolkata (RDM East); **Rohan → Schemes, Claims, Stock**. Gating is browser-only and says so. | Plan gave landings only; Rohan's full menu chosen because he is sponsor. | `session.ts`, `App.tsx` | Rohan's menu: inferred (coder) — ask user |
| D197 | Hash routes `#/signin`, `#/claims`, `#/claims/:id`, `#/schemes`, `#/stock`, `#/about`; no `#/log` until T1-08. After sign-in, a deep link is followed only if it is in the user's menu. | Plan 07 §4. | `App.tsx` | Recorded |
| D198 | API results are cached in memory per tab; failures are dropped; the cache is cleared on switch user. | No repeated model cost on back; each user's runs are traced under that user. | `web/src/api.ts` | Recorded (coder) |
| D199 | Stock "All C&Fs" sends six parallel `view: stock` requests; no API change. | The API takes one C&F; file 03 §7 wants all by default. | `Stock.tsx` | Recorded (coder) |
| D200 | Display only: check names from file 03 §5.2; days counted from the response's `as_of`; 20 cards then "Show all"; C&F city names hard-coded in `words.ts` (as the old `app.js` did). The value headline uses the server's own sentence; nothing in the browser computes money. Scheme template note hidden (finding 1). Inbox oldest first. The health card moves to About. | No figure is computed in the browser. | `web/src/` | Recorded (coder) |

### 15 Nov 2026: wording fixes M1 and M2 (user: "Fix both first")

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D201 | M1 fixed by wording only: the scheme template note and `/classic` say the expected-back figure covers every pair with stock, including the short-shelf-life leave-outs; "because of the scheme" refers to that same all-pairs figure. Dropped: adding the ₹19,52,005 no-objection figure (a new number, not asked for). | Verifier M1: ₹24,30,719 was called "the rest". | `agent/graph.py` `template_note`, `public/app.js` | Recorded (user + verifier) |
| D202 | `/classic` label changes from "Decided by:" to "Decision owner:". | The tool recommends; the owner decides. | `public/app.js` | Recorded |
| D203 | EXPLAIN prompt: name the rule behind the recommendation; the tool recommends and the owner decides; never say decided / approved / rejected / a decision was made. | Verifier M2; live EML-017 note. | `agent/prompts.py` | Recorded |
| D204 | Code guard `graph.DECIDED` (regex; any match falls back to the template). "decides" is blocked only after rule/check/tool/system/model, so "the decision owner decides" passes; "should be rejected" passes. Dropped: a model-based check (costs tokens, and the model would judge itself); relying on the prompt alone. Known over-block: a note saying an earlier claim "was rejected" falls back (the safe side). | Code does facts and rules; the model only explains. | `agent/graph.py` | Recorded (coder; narrowness is the coder's choice within the brief) |
| D205 | The model's facts key changes from `decided_by` to `decision_owner`. The API's `decided_by` is unchanged. | The old key invited "decision was made by…". | `agent/graph.py` `_facts` | Recorded (coder addition, not in brief) |
| D206 | The template-guard test samples every 25th register claim, covering all three outcomes; a single full run over all 4,503 passed. | The full run takes 50 s; the suite stays at about 32 s. | `tests/test_graph.py` | Recorded (coder) |


## U. Artifact feedback review applied to the two notes (15 Nov 2026)

Source: `Project_Sankalp_Artifact_Feedback.md` (outside review of `artifacts/01_discovery_note.md` and `02_architecture_note.md`, dated 15 Nov 2026, verdict "revise before submission"; the file is in the user's Downloads folder, not in the project). User instruction: "Go through it and make the changes wherever feedback makes sense." Work, coder report and verifier report are in `03_work_log.md`, same date.

### Taken

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D207 | The scheme figure is now stated as a range, **₹2.1 to 3.8 cr a year**, with its method beside it, and called an association, not proof of cause. Replaces the single ₹3.79 cr in the discovery note's headline and problem 1. | Feedback A-P1 (critical). The verifier showed ₹3.8 cr is the upper reading (a whole stockist-batch counts as scheme stock if any pack was on a scheme line, though about half its value was not) and the invoice-line method gives ₹2.1 to 2.4 cr and understates. The data cannot say which is nearer. Dropped: keeping ₹3.79 cr alone with a caveat (overstates certainty); calling the line method "a floor" (verifier: a fully line-consistent version gives ₹1.1 to 1.3 cr, so it is not one). | `artifacts/01_discovery_note.md` | Recorded (verifier) |
| D208 | A matched comparison was run and saved as `discovery/12_scheme_excess_matched.py`. Matched on product and shelf-life band at stockist-batch level: ₹3.7 to 3.9 cr. | Feedback asked for a product- and shelf-life-matched comparison "if feasible". It was feasible, and the gap survives it. The note's rule is that every figure is printed by a saved script. | `discovery/12_scheme_excess_matched.py` | Recorded (coder, verifier) |
| D209 | The note names quarter-end timing as the confounder that cannot be removed (every scheme line is dated from the 22nd of a quarter's last month; holding quarter-end share equal gives about ₹3.0 cr on a thin base), and says stockist, stockist size and C&F were tested and do not explain the gap (₹3.6 to 3.9 cr). | Verifier finding. My first draft said other differences between stockists "cannot be tested"; that was wrong. | `artifacts/01_discovery_note.md` | Recorded (verifier) |
| D210 | Each row of the ranked table now says what kind of money it is (estimate, realised, opportunity, exposure, timing), and the paragraph under it says the figures must not be added. The ₹8.5 cr is called a possible exposure, not a booked liability. No separate category table was added. | Feedback A-P2. The column "Size and what kind of money" already existed; labelling inside it costs less space than the reviewer's extra table, and both notes are over the two-page limit. | same | Recorded |
| D211 | ₹5.15 cr is labelled an opportunity, not a confirmed loss; open question 1 now asks for the status and reason code of each order line. | Feedback A-P3. The extract's blank batch only means "not supplied". | same | Recorded |
| D212 | Kolkata's ₹59.9 lakh is labelled an exposure at full PTS value, not risk-weighted, with ₹6.0 lakh reaching the block by March 2027 and ₹43.0 lakh by September 2027. | Feedback A-P4. ₹43.0 lakh replaces ₹42.9 lakh in `01_discovery_findings.md` (truncation of 42.958; verifier). | same; findings note | Recorded (verifier) |
| D213 | Decision rights: one sentence under the views table (owners as the documents name them, to be confirmed; the C&F moves stock; §5.4 Area Manager approval) and a new open question 7. The reviewer's accountable/supporting table was not copied. | Feedback A-P5 says to validate roles with the client and not imply authority beyond the sources. I could not source its "supporting role" column from the documents. | same | Recorded |
| D214 | A "Terms" section of seven definitions. Stockist sells to "retailers and sub-stockists" (not hospitals); a C&F dispatches on the company's invoice (it does not invoice); expiry claims run from 90 days before to 90 days after expiry. | Feedback A-P6. The three corrections are the verifier's, against overview §2.1 and §3, agreement §1.1 and §1.2, policy §5.2. | same | Recorded (verifier) |
| D215 | The graph text is redrawn from `pilot/agent/graph.py`: nine nodes, three conditional edges named on the arrows, the START to `not_a_claim` edge shown, `explain` shown as model for claim and email results and template for scheme and stock, and the `decide` table row corrected to `rules.decide`, a function and not a node. | Feedback B-P1 (critical): diagram, table and prose disagreed. The code was not changed to match the note. | `artifacts/02_architecture_note.md` | Recorded (verifier D1) |
| D216 | The accuracy paragraph is now a section: 138 pytest and 40 interface tests; the check set's make-up (18 emails, 2 register claims; 6 / 9 / 1 / 3 / 1); "matched" means the final recommendation only; 3 of 20 answers independently re-agreed; the same records were used in development; the model name is not a dated version. Replaces "89 automated tests". | Feedback B-P2 and B-P5; counts and history from the verifier. | same | Recorded (verifier) |
| D217 | A new section "Who decides, and what is recorded" separates what is built (owner named, nothing recorded) from what is designed (override reason, second approval, insert-only record, re-check at approval). The value limit for second approval is left to the client. | Feedback B-P3. The design is from `production_plan/02` and plan 07 (T1-06, T1-08, T3-02). | same | Recorded |
| D218 | The "Around the graph" table and build status are corrected to the state on disk: React interface, demo sign-in and tracing built locally and not deployed; stored readings, decision recording and the decision log not built. Replaces the old status, which said the React interface was not built and described decision buttons that do not exist. | Feedback C and B-6.4; the verifier found the live URL still serves the earlier plain page and that the 20 of 20 ran on local code. | same | Recorded (verifier) |
| D219 | The proposed validation plan and the production-requirements table go in a new file, `artifacts/03_controls_validation_and_readiness.md`, not in the architecture note. | Feedback B-P2 and B-P4 want both tables; the note is already over two pages. The file is labelled as proposed work. | new file | Recorded |
| D220 | Cost section: one bullet saying the cost is model inference only and the times are pilot runs, not a service level. | Feedback B-P6. | `artifacts/02_architecture_note.md` | Recorded |

### Adapted or dropped

| Feedback item | What was done | Why |
|---|---|---|
| Part D: a seven-file package (README, 03 validation, 04 limitations, 05 demo guide, diagrams, evidence) | One supporting file (D219). The rest not created. | The brief asks for two notes of two pages each; the reviewer itself says not to create files to look complete. Limits are already in each note. |
| Demo guide (item 10) | Not done. | The demo plan is in `production_plan/07`; the screens are not deployed yet. |
| Source-to-calculation summary (item 11) | Not done as a new file. | `notes/01_discovery_findings.md` already holds method, script and rows for each figure, and the note's Sources section points to it. |
| Indicative scores | Ignored. | The reviewer says they are not validated. |

### Open after this review

1. **The PDFs and the online copies of both notes are not regenerated**, and the drawn graph in `02_architecture_note.pdf` is the old one.
2. **The deck was not changed.** Three slides say ₹3.79 cr and the risks slide says the matched range is still to be computed.
3. **Both notes are still over two pages**, and this revision made them longer (about 2,400 and 2,300 words).
4. **The live URL is behind the local code.** Nothing is committed or deployed from this turn.
5. 17 of 20 check-set answers have never been re-agreed independently (section K item 3, still open).
6. The decision owners (open question 7 in the discovery note) are not confirmed by anyone.
7. Not verified by the verifier: `discovery/12_scheme_excess_matched.py` itself (its figures equal the verifier's independent ones), the other lookup-table row counts in the architecture note, and three `config.py` values (listed in the work log).
| D224 | Any script or check that calls `run()` in bulk clears `LANGSMITH_API_KEY` and `OPENROUTER_API_KEY` in its environment unless it means to trace or call the model. | `llm.py` `load_dotenv()` loads `pilot/.env`, so a sweep traced up to about 136 junk runs (F5). | process; agent briefs | Recorded (verifier incident) |
| D225 | Deck money slide: "On the rest, ₹24.3 lakh" becomes "Across every pair with stock, ₹24.3 lakh …; ₹19.5 lakh of it on the 35 pairs not left out." | Verifier F1. ₹19,52,005 was derived twice independently from raw. The no-objection figure is the one a manager acts on. | `artifacts/deck/slides/money.html`, `artifacts/deck/preview.html` | Recorded (main session) |
| D226 | The scheme note's short-shelf-life clause shows only when a shown row is LEAVE OUT with stock (`first_batch`). Same in `/classic`; React is unchanged because it is always all C&Fs. Dropped: a new summary count in `views.py` (a new figure); matching reason text (brittle). | Verifier F2: the fixed clause was false for 5 of 6 C&Fs. | `agent/graph.py`, `public/app.js` | Recorded (coder) |
| D227 | `DECIDED` widened to actor + verb, "we (have)" + past tense, and "claim/it" + past tense. Dropped: bare `approved|rejected` (it would block "should be rejected"). | Verifier F3. | `agent/graph.py` | Recorded (coder) |

### Online copies and deck updated (15 Nov 2026, user: "Yes, update them")

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D221 | The online discovery and architecture notes were edited in place, change by change, not rewritten whole. | They are live documents; targeted edits keep the unchanged blocks, links and any comments. The online architecture note was older than the `.md` (it still said Langfuse and 89 tests), so its status table and build paragraph were replaced whole. | Online copies (links in `artifacts/README.md`) | Recorded |
| D222 | The graph drawing keeps its shape; only its words changed: title "Code works out every recommendation; the model reads and explains", and a key saying `explain` uses a template for scheme and stock and `route` is an edge, not a node. The START to `not_a_claim` edge for an unknown view is in the text under the drawing, not drawn. | The boxes and arrows already matched `graph.py` (nine nodes, the three branches after `verify_form`). The undrawn edge cannot be reached through the API (the verifier: an unknown view gets a 400 first). Dropped: a full redraw. | Online architecture note | Recorded |
| D223 | Deck: scheme figure shown as ₹2.1–3.8 cr a year and labelled an estimate (problems, money, cover notes); risks bullet replaced with the range and the quarter-end caveat; accuracy slide says 138 tests, 3 of 20 answers re-agreed, and that "matched" is the final recommendation; graph slide title and footer match the note. The demo slide was left alone. | Cross-artifact consistency (feedback Part C). The demo slide describes the planned demo (decision log, stored readings), which is a build question, not a wording one. | `artifacts/deck/slides/`, `artifacts/deck/preview.html`, online deck | Recorded |

Open after this: the two PDFs are still the old export; the deck's new wording was not viewed rendered (the "Estimate: returns above normal rate" cell and the longer risks bullet could wrap); the demo slide promises screens that are not built; both notes are still over two pages.
| D228 | The verifier sweep's junk traces are deleted from LangSmith: 1,195 `claim-register` roots with no user, 13:05–13:17 UTC 15 Nov, through the documented `POST /api/v1/runs/delete`. The check-set email traces and the one unexplained `neha-bansal` trace are kept. Dropped: deleting the whole project (would lose the real traces); deleting by time window alone (would catch the check-set runs). | User: "Delete them". | LangSmith project `sankalp-pilot` | Recorded (user) |
| D229 | `/classic` redirects (307) to `/classic.html` instead of reading the file. Replaces the coder's `FileResponse` route (D192). | Live: on Vercel `public/` is CDN-only and not in the function bundle, so the file read raised a 500. | `pilot/app.py`, `pilot/tests/test_web.py` | Recorded (main session; Vercel log) |
| D230 | Free goods (₹6.63 cr a year) are labelled "free goods at PTS value", not "realised cost", with a line that it is the price-to-stockist value of packs given free, not their cost to the company. Not-additive line changed to match. Deck `why.html` says "valued at PTS". | User feedback point 1, checked valid: `09_final_sizing.py` line 41 is `free_qty × pts_inr`; the extracts hold no cost. | `artifacts/01_discovery_note.md`, online discovery note, deck `why.html` | Recorded (user) |
| D231 | The QBR reconciliation is described as a check on totals, not on rows: it holds after removing 746 repeated sales and 23 repeated claim rows, and does not show each row is right. Limits bullet names both checks made (totals, re-run from raw) and that neither checks single rows. Deck problems note says the same. Replaces "so the source rows can be trusted". | User feedback point 2, checked valid against `notes/01_discovery_findings.md` §1. | Same files; deck `problems.html` | Recorded (user) |
| D232 | The graph drawing is redrawn from `pilot/agent/graph.py`: START and END; the three conditional edges as diamonds with their names; route → `not_a_claim` drawn (with a line hop over the `after_form` lines); solid lines into `explain` for the model-note paths and dashed for the scheme and stock template path; `rules.decide` named in the key. **Replaces D222**, which kept the shape and left the unknown-view edge undrawn. | User feedback point 3. The old drawing had no START/END, no route → `not_a_claim` edge, and showed every path into `explain` as "model, checked". One crossing cannot be avoided: two nodes are reached from both `route` and `after_form`. | Online architecture note (widget pub 4); `artifacts/02_architecture_note.pdf` | Recorded (user) |
| D233 | The check set is "20 case records" (and "18 case emails" on the deck), not "real". | User feedback point 4: the case is fictional. | Architecture note (both copies), deck `accuracy.html`, `pilot/README.md` | Recorded (user) |
| D234 | File paths in the notes are written from the repository root (`discovery/…`, `pilot/…`, `artifacts/…`); data files keep bare names, with the folder stated once (`data-pack/data/`; the pilot reads cleaned copies in `pilot/data/` made by `pilot/scripts/prepare_data.py`). Each note says paths are from the repository root. Dropped: prefixing every CSV name (longer table cells for no gain). | User feedback point 5. All referenced files exist and are tracked; the weakness was three path styles. Found on the way: `pilot/data/` files differ from `data-pack/data/` (cleaned copies, D9, D55), so the note says which the row counts are. | Both notes, both copies | Recorded (user) |
| D235 | Both PDFs are re-exported from the online notes through the Claude Docs export (A4), not by a local renderer. | It is how the earlier PDFs were made, so the PDF and the online copy stay one source. The `.md` files are kept in step by hand. | `artifacts/01_discovery_note.pdf` (9 pages), `artifacts/02_architecture_note.pdf` (8 pages) | Recorded (main session) |
| D259 | `graph.DECIDED` also blocks "decision" as the subject of the recommendation ("This decision is…", "The decision is to reject…"); the EXPLAIN prompt says to call it a recommendation. "The decision owner decides" stays allowed. Dropped: blocking every "decision" (too broad). | Live EML-017 note on 15 Nov: "This decision is based on rule CO-POL-014 §5.5"; the stored notes show 22 of 30 used this wording. | `agent/graph.py`, `agent/prompts.py`, `tests/test_graph.py` | Recorded (user "Go ahead"; coder) |

## V. App guide (16 Nov 2026)

| ID | Decision | Why | Where | Reason |
|---|---|---|---|---|
| D236 | A new folder `notes/05_app_guide/` explains the pilot screen by screen (README + 01–09: sign-in, shared elements, inbox, claim review, scheme, stock, about, classic, demo script). Listed in `CLAUDE.md`. | User asked for detailed notes on how to read, use and explain every tab, in a new folder. One file per screen so each can be read alone. Dropped: one long file (hard to use in a demo); adding to `04_domain_onboarding/` (that is the business, not the app). | `notes/05_app_guide/` | Recorded (user request; layout main session) |
| D237 | Example check messages in the guide are the pilot's own output for two check-set claims (CLM-2607-02627, CLM-2605-04488), and figures are ones the verifier re-derived; illustrative figures are labelled as such. | "Every number sourced"; a first draft had made-up example messages and was corrected before finishing. | `04_claim_review.md`, `02_reading_any_screen.md` | Recorded (main session) |
| D238 | The guide states open points rather than smoothing them: the 60-day block boundary (code expiry − 60; clause "less than 60" gives one day later), the shorter period behind "other batches invoiced", the missing under-6-months rate, the duplicate-removal effect, and Kolkata ₹59.9 L (31 Aug) vs ₹48.3 L (30 Sep). | Verifier 16 Nov; the user must be able to answer these on the panel. The block boundary and the rows 25051/25052 duplicate are not decided: **needs the user**. | `05_scheme_outlook.md`, `06_stock_at_risk.md`, `09_demo_script_and_questions.md` | Recorded (verifier); decision on both open points not recorded |

### 16 Nov 2026: T1-02 stored readings and inbox (coder report; verifier pending)

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D240 | `data/email_readings.json` stores the model's **raw** form (before `verify_form`) for each of the 30 emails, with model and date. Dropped: storing verified forms or results. | The inbox re-runs `verify_form` and every rule, so stored readings never freeze old outcomes (plan 07 §3). | `scripts/read_emails.py`, `data/email_readings.json` | Recorded (plan) |
| D241 | A reading the model fails on is stored as an error form, so the inbox shows "reader failed". | Shown, not skipped. | `scripts/read_emails.py` | Inferred (coder) |
| D242 | The readings script is never traced (`T.off()`, retired switches dropped first). | AGENTS tracing rules; D224. | `scripts/read_emails.py` | Inferred (coder) |
| D243 | Code node `use_stored_form` with the same `after_read` edge as a live read. Replaces the plan's "route straight to `verify_form`". | `verify_form` and `reader_failed` unchanged; the trace shows which path ran. | `agent/graph.py` | Coder's choice |
| D244 | `template_only` state flag: `explain` uses the template, kept separate from `stored_form`. | Zero model calls in the inbox. | `agent/graph.py` | Recorded (brief) |
| D245 | `value_inr` = round(qty × PTS, 2), computed once in `rules.value_at_pts` evidence and copied to the line results; the message text is unchanged. | The number and the sentence come from one source. | `agent/rules.py`, `agent/graph.py` | Recorded (brief); placement is the coder's |
| D246 | The email's total value is set only when every line has a value. Dropped: a partial sum. | A partial total would understate the claim; "not found" over a guess. | `graph.check_lines` | Inferred (coder) |
| D247 | The inbox is one trace (`claims-inbox` root, 30 graph children) via `run_many`. Dropped: one config for 30 invokes (run-id clash). | Plan 07 T1-02. | `agent/graph.py`, `agent/trace.py` | Recorded (brief) |
| D248 | One email that raises becomes a row note; the other 29 still return. | The inbox must not fail as a whole. | `agent/graph.py`, `agent/inbox.py` | Inferred (coder) |
| D249 | The inbox logic lives in its own module, `agent/inbox.py`. | `app.py` is routes only; `views.py` cannot import `graph`. | `agent/inbox.py` | Coder's choice |
| D250 | Deciding check: the first `fail` check (REJECT), or the first `person` / `not_found` check (NEEDS A PERSON), shown by a plain name and its clause; APPROVE shows "All checks met". The plain names are labels, not policy, so not in `config.py`. | File 03 §5.1 "Why" column. | `agent/inbox.py` | Recorded (brief); wording is the coder's |
| D251 | `credit_note_due` = received + `CN_DAYS` (POL 5.6), for claim and resubmission only; no "today", no days left. | "Days left" would need an invented today. | `agent/inbox.py` | Recorded (main session plan) |
| D252 | The inbox stockist is the mailbox rule's code with its `stockist_master` name, not the code the rules resolved. | The resolved code can be empty; the Stockist check shows that. | `agent/inbox.py` | Coder's choice |
| D253 | Inbox response = `{rows, cost, trace}`, with ISO dates. | Cost (0 calls) and the trace id travel with the rows; dates sort. | `app.py`, `agent/inbox.py` | Coder's choice |
| D254 | `run_checks.py` not re-run for T1-02. | The live-read routing did not change. | — | Recorded (brief) |
| D239 | The stock view shows the **last day a lot can be picked** (expiry − 60 days) instead of "Blocked from" that date. The date arithmetic is unchanged; the API field, the card label, the reason sentence, the list heading and the classic table say "last pick day". A boundary test pins it. **Decides the block-boundary point in D238.** | All three clauses say stock with *less than* 60 days to expiry is blocked (POL §7.1 "must not dispatch stock with less than 60 days to expiry", §7.2 "falls below 60 days", AGR Sch 2 §2.3 item 4 "less than 60 days … must not be picked"); on expiry − 60 exactly 60 days remain, so that day is the last pickable day, not the first blocked one. Dropped: keep the label and shift the date to expiry − 59 (reads like a typo in code; the client thinks in "last day to ship"). | `pilot/agent/views.py`, `pilot/web/src/Stock.tsx`, `types.ts`, `screens.test.ts`, `pilot/public/app.js`, a new test | Recorded (user chose, 16 Nov 2026) |
| D255 | Inbox rows for status queries carry no recommendation; they carry a `status_answer` (register claim, status, credit-note due = register receipt + `CN_DAYS`, days over at `DATA_AS_OF`) and the register value. | Verifier D1: "APPROVE / All checks met" on a stockist's chaser reads as the tool approving an email. | `agent/inbox.py` | Recorded (main session) |
| D256 | `credit_note_due` only where a credit note may still be raised (APPROVE or NEEDS A PERSON, not already credited); a matched resubmission uses the original's register receipt date. | Verifier D2: a due date on rejected or already-credited claims contradicts the recommendation; §5.6 runs from receipt of the claim. | `agent/inbox.py` | Recorded (main session) |
| D257 | The inbox `value_inr` = what the email claims (qty as read × PTS, via `rules.value_at_pts`), whatever the outcome, with a `value_note` when the checked amount differs (extra packs, already credited, possible duplicate). The review's line values stay as the value check gives them. | Verifier D3/D5: ₹223.80 shown as the value of a 79-pack claim. | `agent/inbox.py` | Recorded (main session) |
| D258 | `OUTER_UNITS` counts an outer-unit word only when it is attached to a number. | Verifier D6: "cartons are already sealed" made a "168 strips" email read as not in packs. | `agent/graph.py` (or wherever the regex lives) | Recorded (main session) |

### 16 Nov 2026: T1-02 inbox row fixes (this session numbers from D300)

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D300 | EML-026 and EML-027 (status queries with no claim number / not in the register) keep NEEDS A PERSON / NOT FOUND; only status queries found in the register show no recommendation. Refines D255. | Their outcome describes the email itself; nulling them would break the check-set agreement. | `agent/inbox.py` | Recorded (coder; accepted by the main session) |
| D301 | A blank register `claim_value_inr` is shown as null with a note, not valued at PTS. | "Not found" over a guess (135 of 4,503 register rows are blank). | `agent/inbox.py` | Recorded (coder) |
| D302 | `claim_status` returns `claim_value_inr`, `credit_note_no` and `credit_note_date` from the register row it already loads, added after `decide`. | Facts D255 needs; no outcome changes. | `agent/graph.py` | Recorded (coder) |
| D303 | Status-query lateness is computed from the result's dates (register receipt + `CN_DAYS`, measured at `DATA_AS_OF` if Pending, at the CN date if Credited), the same formula as `check_settlement`. Dropped: parsing the number out of the message text. | Parsing text is fragile; tests pin 6 and 14 days. | `agent/inbox.py` | Recorded (coder) |
| D304 | This session's commit includes only its own `pilot/` files; the other session's uncommitted stock-view work stays out. | Two sessions share one checkout; `git add -A` would commit unfinished work. | git | Recorded (main session) |
| D260 | Each lot not moving shows the 60-day clauses beside its last pick day: `config.CLAUSES["block"]` becomes "CO-POL-014 §7.1–7.2; SC-AGR-CF-003 Sch 2 §2.3" (was "CO-POL-014 §7.2", unused), returned as a lot field `last_pick_clause` and shown as a clause tag after the date (React card and classic column). The snapshot evidence also carries the expiry date the day is counted from. The label text is built by one small function with a Vitest test; the FEFO clause stays on the reason. | Verifier finding on D239: the date rested on clauses not on screen ("every number sourced to file + row or clause"). Both POL and AGR are named because the policy blocks dispatch and the contract blocks picking. Dropped: replace the FEFO clause (it is the reason the lot is flagged); a free-text clause in the sentence (not checkable). Numbering: this session continues from D255–D259; the other session uses D300 up. | `pilot/config.py`, `pilot/agent/views.py`, `pilot/web/src/Stock.tsx`, `types.ts`, a format/label function + test, `pilot/public/app.js`, `pilot/tests/test_views.py` | Recorded (user: "Yes, add it", 16 Nov 2026) |
| D261 | `pilot/tests/test_views.py` asserts the exact block clause string, not only the §7.1 and AGR substrings. Small test edit made by the main session. | Verifier mutation on D260: dropping §7.2 (the "blocked, then destroyed" clause) passed every test. | `pilot/tests/test_views.py` | Recorded (verifier finding; main session) |

### 16 Nov 2026: route crash, T1-04 inbox screen, sign-in return, light theme (this session, D300+)

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D305 | Every `useEffect` has a block body; a Vitest guard scans the source for the concise-arrow form. Dropped: `void …` (easy to undo); an ESLint rule (not installed). | Live crash: Chrome's `scrollIntoView` now returns a Promise, which React called as the effect's cleanup and blanked the app. | `web/src/Schemes.tsx`, `web/src/effects.test.ts` | Recorded (user report; main-session reproduction) |
| D306 | `ScreenErrorBoundary` (plain class, no library) around the routed screen, signed in and signed out; the header stays outside; it resets on a path change through `resetKey`, not `key`, so the pager does not remount. | The user: "no blank route views". | `web/src/components.tsx`, `App.tsx` | Recorded |
| D307 | The inbox summary is computed on the server (`inbox.summary`); the browser adds no money. The total covers only the rows with a value; `without_value` says how many are missing. | Code does facts; D200. | `agent/inbox.py` | Recorded |
| D308 | The inbox is split into tabs by kind (Claims vs Status queries and other). Default order: credit-note due ascending, then value descending, nulls last. Dates only, no days left (D242). | File 03 §5.1; plan 07 T1-04. | `web/src/inbox.ts`, `Claims.tsx` | Recorded |
| D309 | Cards below 760 px (one markup; CSS `data-label`), not 375 px. | Tablets get cards too. | `web/src/styles.css` | Inferred (coder) |
| D310 | The crash fix and T1-04 were built in an isolated git worktree and pushed to `main` from its branch. | Another session was editing `pilot/` in the main checkout at the same time. | git | Recorded (main session) |
| D311 | `HashRouter useTransitions={false}`; the signed-in `/signin` route follows `pathAfterSignIn` via `session.fromState`. Dropped: `startTransition` around `setUser` (relies on router internals); a ref flag (hidden state); fixing only `/signin` (left Switch user broken). | React Router 7's default transitions rendered the user change on the old path: deep-link return lost, previous user's page carried to the next user. No Suspense or loaders here, so synchronous navigation costs nothing. | `web/src/main.tsx`, `App.tsx`, `session.ts` | Recorded (coder; browser-checked) |
| D312 | The React app is light-only: the `prefers-color-scheme: dark` override is removed. Replaces the coder's "dark via prefers-color-scheme" from T1-03+. | User: "make the UI in light mode.. currently it is dark mode". | `web/src/styles.css` | Recorded (user) |
| D313 | `notes/feedback_report_pack/` removed from the repository, and its line removed from CLAUDE.md; recoverable from git at `da58b67`. Earlier references stay as history. | User: "Delete it". Reason for removing it: not recorded. | `notes/`, `CLAUDE.md` | Recorded (user instruction); reason not recorded |

### 16 Nov 2026: models

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D314 | Fable 5.2 is no longer used. The main session, `verifier` and `researcher` run on Opus 5.5 at high effort; `coder` stays on Opus 5.5 at medium effort. Replaces D76. | User: "remove fable 5.2 usage … Use Opus 5.5 High in place of Fable 5.2". Reason for the switch: not recorded. | `.claude/agents/verifier.md`, `researcher.md`, `CLAUDE.md`; the main session's model is chosen in the app | Recorded (user instruction); reason not recorded |

### 16 Nov 2026: onboarding guide brought up to date

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D315 | `notes/04_domain_onboarding/` is updated in place, not rewritten. Each changed passage cites the decision behind it and keeps or names the text it replaces; superseded notes stay as marked history (06 Part C). The README gets an "Update of 16 Nov 2026" table. | The guide was last touched on 14 Nov (log at D112). Its pilot status, money wording and open points were behind D113–D314. Standing rule: never delete history. Alternative dropped: a separate "what changed" file only, which would leave wrong text in the body. | `notes/04_domain_onboarding/` 01, 06–12, README | Recorded (user: "Yes, update them") |
| D316 | The 12 non-check-set outcomes in file 06 Part C now come from the claims inbox on stored readings, run on 16 Nov 2026 with the keys cleared (no model call). Replaces the 14 Nov 18:16 run (`checks/last_run_emails.json`), which predates D99 and D113. | That run is stale, and the inbox is what a user sees. They are still labelled tool output, not hand-agreed (D111). | file 06 Part C | Recorded (main session) |
| D317 | The guide adds no new figures (D109 still holds). Every changed figure is taken from `notes/01`, `artifacts/01_discovery_note.md` or the decision log. The verifier was not run, because no new number was derived. | Money wording had to match the revised discovery note (D207–D212, D230). | files 08–11 | Recorded (main session). **Ask:** whether you want a verifier pass on the updated guide anyway **"Verifier not run" superseded by D318.** |

### 16 Nov 2026: verifier pass on the onboarding update

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D318 | The verifier was run on the onboarding update after all. This supersedes D317's "verifier not run"; D317's other points stand. | User: "Verify first". | work log, same date | Recorded (user) |
| D319 | Corrections taken from the verifier, each listed in the guide README:<br>• R-G10 is sourced to BG p.8 "Opens anywhere", with PB p.4 and p.6 as support. D127 and D129 named "the brief", and are marked.<br>• F6's denominator 1,956 is replaced by 2,652 raw "Near expiry" rows. 1,956 could not be reproduced.<br>• Decision storage is "not built", not "simulated" (About screen).<br>• Status answers are dated at the 30 Sep data date.<br>• "First block 30 Jan 2027" is the last pick day under D239.<br>• EML-020 cites D115.<br>• §K item 6 covers only Q1–Q18.<br>• ₹8.5 cr in file 05 is labelled per D210.<br>• The real-model 20/20 predates D258; current code gives 20/20 on stored readings. | Every claim sourced, and no over-claiming. The verifier re-derived the figures from raw. | `notes/04_domain_onboarding/` 01, 05–12, README; markers on D127, D129, §S F6 | Recorded (main session, after verifier) |

### 16 Nov 2026: claim window by claim type (CO-POL-014 §5.2)

Started from a verifier aside on the onboarding guide: CLM-2607-02627 (Near expiry, expiry 30 Sep 2026) showed "inside the window 02 Jul 2026 to 29 Dec 2026". §5.2 (data-pack/02_trade_terms_and_returns_policy.pdf, table "Claim types and windows") gives Near expiry "From 90 days before expiry to the expiry date" and Expired "From the expiry date to 90 days after expiry", and says "A claim received outside its window is rejected." Both the wording and the rule were wrong. The old code applied one combined 180-day window to both types.

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D320 | `check_window(expiry, claim_date, claim_type=None)` applies each type's own §5.2 window. Near expiry runs from expiry−`NEAR_EXPIRY_DAYS_BEFORE` to the expiry date; Expired runs from the expiry date to expiry+`EXPIRED_DAYS_AFTER`. The pass message prints the type's own window and takes the 90 from config. `check_claim_line` passes `line.get("claim_type")`. No new constants. | §5.2 defines two windows. The old message showed an end date the policy does not give a Near-expiry claim. | `pilot/agent/rules.py` | Recorded (main session plan) |
| D321 | A register claim whose type disagrees with its date, but whose date is within 90 days either side of expiry, gets window status **person** (NEEDS A PERSON), not fail. The message names both windows and asks for the type and date to be confirmed. This covers Near expiry dated after expiry, and Expired dated before expiry. Dropped: **fail**, the literal reading of §5.2. | 14 of the 45 affected rows have a claim-number month (CLM-YYMM) earlier than the claim-date month (§S F6, line 4477), so the date may be what is wrong. The client credited 19 of the 45. The goods are inside the 90-day "not accepted under any circumstances" cap. A wrong register date would otherwise become a wrong reject. **Open for you:** keep person, or make it fail as §5.2 literally says. | `rules.py` `check_window` | Inferred (main session judgment); user to confirm |
| D322 | Outside both windows still fails, whatever the type: the fail branches run before the type branches. On the expiry day itself, both types pass. With no claim type, the date decides the kind, labelled Near expiry on day 0 as before. | §5.2's hard cap. The expiry date ends one window and starts the other. | `rules.py` | Recorded |
| D323 | Emails carry no claim type, so the email path changes only in wording. Dropped: having the model classify the claim type from the email text. | The model reads; it does not decide policy facts. Classifying the type would be a new model task, outside this slice. | `rules.py` | Recorded (coder; accepted) |
| D324 | The EML-020 graph test now asserts window "person" for its original, CLM-2605-02926 (line 4477: Near expiry, dated 22 Sep 2026, 84 days after the 30 Jun 2026 expiry). EML-020 stays NEEDS A PERSON (ledger §5.4). | That original is one of the 45 rows. | `pilot/tests/test_graph.py` | Recorded (coder) |
| D325 | The check set was run offline with a throwaway script (stored readings + `template_only`; 0 model calls), not by adding a flag to `checks/run_checks.py`. `checks/last_run_emails.json` was not regenerated; it was already stale before this change (old window wording, and EML-020 shown as REJECT from before the resubmission handling). | `run_checks.py` always calls the model; a flag would be a second change in this slice. | scratchpad `checks_offline.py` | Recorded (coder) |

Effect on the register (4,503 rows as loaded):
- 45 "Near expiry" rows are dated 1–90 days after their batch-master expiry. Their status: 19 Credited, 16 Pending, 10 Rejected.
- All 45 now get window status "person".
- 12 of them move from APPROVE to NEEDS A PERSON: CLM-2507-04457, CLM-2510-04408, CLM-2604-01611, CLM-2604-01914, CLM-2605-02499, CLM-2606-01574, CLM-2606-02423, CLM-2606-02867, CLM-2606-02902, CLM-2607-01662, CLM-2608-02585, CLM-2608-02792.
- The other 33 were already NEEDS A PERSON. No other row changes.
- 0 "Expired" rows are dated before expiry.
- 35 more "Near expiry" rows (80 in all dated after expiry) are more than 90 days late and fail, as before. §S F6's count of 81 came from the verifier and was not re-checked; see the verifier entry in the work log.
| D326 | After the verifier pass, typed fail messages name the type's own window and the hard limit, e.g. "The near-expiry window closed on 30 Sep 2026, and no claim is accepted more than 90 days after expiry (29 Dec 2026)". Untyped wording is unchanged. On the expiry day, an Expired claim passes with the Expired wording. A `_days(n)` helper gives "1 day", not "1 days". Status is unchanged in every case. Dropped: four separate sentences, one per case. | Verifier findings 2, 3 and 5: the day-0 Expired message named the near-expiry window, and typed fail messages named the combined window. The early-side phrase "no claim is accepted earlier than 90 days before expiry" is the coder's wording for where the near-expiry window starts; §5.2's "under any circumstances" covers only the late side. | `pilot/agent/rules.py` | Recorded (verifier finding; coder) |
| D327 | Tests pin the mismatch edges at ±90 for both types, and CLM-2605-02499 (line 4505, Near expiry, exactly +90) → NEEDS A PERSON. AGENTS.md's "Done" line now lists the edges that are actually tested. | Verifier finding 1: mutations N1 and N2 (limiting the person branch to under 90 days) survived every test, and AGENTS.md claimed the 90-day edges were tested. Now caught (N1 fails 2 tests, N2 fails 1). | `pilot/tests/test_rules.py`, `pilot/AGENTS.md` | Recorded (verifier finding) |
| D328 | The `check_set.csv` EML-020 reason now also names the §5.2 window reason for its original (CLM-2605-02926, line 4477, +84 days). The expected answer stays NEEDS A PERSON. | Verifier finding 4: the hand-agreed reason should show every reason the screen gives. | `pilot/checks/check_set.csv` | Recorded (verifier finding) |

Open after this slice:
1. **D321 policy call (yours):** keep "person" for a type/date mismatch, or "fail" as §5.2 literally says. The verifier's view is that person fits the "needs a person over a guess" rule: 10 of the 12 changed claims have a claim number issued at or before their expiry month. The 12 claims total INR 387,100.20 in the register's own `claim_value_inr`, not recomputed.
2. The window check carries no evidence rows of its own (existing gap).
3. `agent/views.py` hard-codes `MATURED = 2026-06-30`, which is derived from policy but sits outside `config.py` (existing gap, outside this slice).
4. `checks/run_checks.py` has no offline mode; `checks/last_run_emails.json` is stale (old wording, and EML-020 shown as REJECT from before the resubmission work).

### 17 Nov 2026: D321 confirmed

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D329 | D321 stands. A register claim whose type disagrees with its date, within 90 days of expiry, stays NEEDS A PERSON rather than REJECT. This closes open item 1 above. Dropped: "fail", the literal reading of §5.2. | User: "Keep needs a person". The reasons given to the user were D321's: the date may be the error (14 of 45 rows), the client credited 19 of 45, and the goods are inside the 90-day cap. The user gave no further reason. | `pilot/agent/rules.py` `check_window` (no code change) | Recorded (user decision) |

### 17 Nov 2026: submission documents brought in line with the deployed pilot

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D330 | Before finishing, the main checkout was fast-forwarded from `d71ba53` to `origin/main` `de16de5` (the deployed code). Uncommitted work was saved first on branch `backup/main-checkout-2026-11-17` (`4983456`, made with `git stash create`). The two conflicts kept both sides: decision log in number order (D315–D319, then D320–D329); work log with the upstream entries first. | The verifier found the live URL runs `de16de5`, one commit ahead of the checkout, so the first draft of this update described the wrong code (184 tests instead of 196). Dropped: writing the documents against the local checkout and noting the gap. | git; notes 02 and 03 | Recorded (main session, after verifier F1; user: "Yes, update them") |
| D331 | The architecture note's graph shows 10 nodes, with `use_stored_form`. It says "three routing functions" and explains that the code registers four conditional edges because `after_read` is on both readers. The text diagram was generated by a script that checks every junction column. The online drawing was edited in place, keeping every label and its id, and checked from a screenshot. | `graph.py` gained `use_stored_form` with T1-02. "3 conditional edges" invites a recount that gives 4 (verifier F4). Hand-drawn, the first redraw was out of line (F3). Dropped: redrawing the online figure from scratch, which would change its label ids. | `artifacts/02_architecture_note.md`; online doc; graph slide | Recorded (main session) |
| D332 | The figures and status are taken from the deployed commit `de16de5`: 196 pytest and 54 Vitest. The check set is 20 of 20 with the model (15 and 16 Nov, before stored readings) and 20 of 20 offline with no model call (18 emails on stored readings, 2 register claims). The inbox is 22 claims, 5 / 10 / 7, ₹4,83,134 over 17 with a value, worked out as packs × PTS. Interface, sign-in and inbox are "live", the decision log is "not built", and the live URL is named. | Every number re-derived by the verifier from code, raw masters and the live `/api/inbox`. "State a value" was wrong because the emails carry no rupee value (F6). | architecture note; accuracy and demo slides | Recorded (main session, verifier) |
| D333 | Deck: the cover's `[Your name]` is now "Syamsruthin Kaliki", the git user name. The demo slide's `[LIVE URL]` is the Vercel address. The Controller "decision log" bullet is replaced by the inbox summary, and "decision storage simulated" becomes "recording a decision is not built" (as D319). The accuracy aside says five approvals, not seven. | The placeholders were open to-dos. The decision log is not built, so it cannot be demoed. Seven came from the stale 14 Nov run. **The name on the cover is inferred from git; confirm it is the one you want.** | `artifacts/deck/slides/`, `preview.html`, online deck | Inferred (name); recorded (rest) |
| D334 | The online copies were changed in place, not overwritten: targeted text edits in the architecture doc, and only the four changed slide files sent to the deck. The architecture PDF was re-exported from the online doc (A4, 8 pages). The discovery note and its PDF are unchanged. | The online doc's wording differs a little from the `.md` in places, so pasting the `.md` would have lost those edits. The discovery note has no status claims. | online doc and deck; `artifacts/02_architecture_note.pdf` | Recorded (main session) |

Left open on purpose (recorded, not changed):
1. The note's opening says "under 15 paise" a claim; the cost section and graph slide say "under 12 paise" (mean). Both are true (verifier F8). **Replaced by D335** (only the mean was under 15 paise; the largest claim is 17.9 paise).
2. **Replaced by D336.** `preview.html`'s money slide differs from `slides/money.html`. The slide's "On the rest, ₹24.3 lakh" is inaccurate: ₹24.3 lakh covers every pair with stock. The preview's ₹19.5 lakh could not be verified (F9).
3. Both notes are still over the two-page limit.
4. Demo: on the deployed code, EML-020's deciding check is the §5.2 window, not §5.4 (D324). The recommendation is unchanged.

### 18 Nov 2026: the two open items fixed (user: "Yes, fix both")

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D335 | The architecture note's opening now says "under 12 paise of model cost on average", matching its cost section, D132 and the graph slide. Replaces D334 open item 1. | "Under 15 paise" has no recorded source, and as a figure for every claim it was wrong: the largest claim (EML-002, 3,312 tokens) is 17.9 paise at the output-rate bound. Verifier: mean 2,130.77 tokens × $0.60/M = $0.0012785, which is 11.51 paise at ₹90 (`checks/last_run_emails.json`, 14 Nov). Dropped: also quoting the largest figure, as the opening is a summary and the cost table already gives it. | `artifacts/02_architecture_note.md` line 5; online doc; PDF | Recorded (user; verifier) |
| D336 | D225 restored on `slides/money.html` and the online deck: "Across every pair with stock, ₹24.3 lakh expected back, ₹18.8 lakh of it because of the scheme; ₹19.5 lakh of it on the 35 pairs not left out." Replaces D334 open item 2. | D225's fix reached `preview.html` but not the slide file, nor the online deck. The figures were re-derived on `de16de5` from `views.scheme_outlook()` and by the verifier from the raw extracts: ₹24,30,719; ₹18,80,655; ₹19,52,005 on 35 pairs; ₹4,78,714 on the 6 short-dated pairs left out. All 12 slide files now match `preview.html`. | `artifacts/deck/slides/money.html`; online deck version 11 | Recorded (user; verifier) |

### 19 Nov 2026: short versions, and the production architecture on AWS (user: "I need a 2-3 page versions too.. Keep existing and create a 2-3 page versions" and "a section telling future scope and have a proper production architecture with all the db, memory, user authentications, cache etc... with proper visual considering AWS tech stack")

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D337 | The full notes are kept unchanged in scope, and 3-page short versions sit beside them as new files and new online docs. The short notes add no new figures: every figure comes from the full note, as the verifier confirmed. To fit 3 pages, wording was cut and tables merged into prose. These caveats were restored after the verifier pass: "picked oldest-first"; "each still needs a person"; "not their cost to the company"; "per the demand planner"; the quarter-end timing confound; "valid claims are still paid"; and the full check-set caveat. Two things were dropped on purpose: the Lucknow share-shift bullet, and the counts of de-duplicated and pre-October-2023 rows. "Those nine days" became "those windows" (March and December windows are 10 days). | User instruction. The verifier found that the first short drafts lost caveats that change meaning. Dropped: replacing the full notes with the short ones (the user said keep them), and pasting the full text and hiding sections (that does not give a 2–3 page document). | `artifacts/01_discovery_note_short.md`/`.pdf`, `artifacts/02_architecture_note_short.md`/`.pdf`; online docs 3WwiDvzrUzg69LSmtnBFct and RxSivJFqNyFdBcTe1eNABb | Recorded (user; verifier) |
| D338 | The production design is a new final section of the full architecture note, "Future scope and production architecture". It maps the cloud-neutral `production_plan/02` onto AWS in one region (Mumbai, ap-south-1, 3 AZs, private VPC). Web: CloudFront and WAF. API: ALB to ECS Fargate (FastAPI). Workers: Fargate behind SQS with a dead-letter queue to a person. Database: Aurora PostgreSQL as the record of truth. Files: S3. Ingestion: scheduled Fargate tasks. Recovery: backups copied to Hyderabad (ap-south-2, opt-in). Phases follow `production_plan/05`, without Phase 0. | The user asked for AWS. Containers over serverless, human review in the database and no microservices all come from `production_plan/02` §3, §10 and §12. Aurora over an RDS Multi-AZ DB cluster: AWS Backup has no continuous backup or cross-region copy for Multi-AZ DB clusters (research 9). The reason for preferring Aurora over a Multi-AZ RDS instance is **not recorded**; ask the user. | full note, online doc, drawing node 6bb57988-9f5c, PDF | Recorded (user); Aurora choice partly inferred |
| D339 | Model: Amazon Bedrock over a VPC endpoint. If prompts must stay in India, use the India-only `in.` profile (Claude Sonnet 5, Opus 5 or Haiku 4.5, routing only Mumbai and Hyderabad), and confirm its routing with `GetInferenceProfile` at start-up. The 5.5 models are global-only from Mumbai. Which applies is the client's decision. `production_plan/02` §7 (Haiku 5.5 and Sonnet 5.5) is marked "Replaced 19 Nov 2026 (D339)". | Researcher at source, 19 Nov 2026 (research 1a–1h), and verifier spot-check. Caveats are stated: limited model selection for Sonnet 5 and Opus 5; Haiku 4.5 is past its "EOL no sooner than 16 Oct 2026" date. AWS model cards were trusted over Anthropic's Bedrock page, because Anthropic's page calls the AWS list authoritative. | full and short architecture notes; `production_plan/02` §7 | Recorded (researcher, verifier) |
| D340 | Memory is in three layers. Run memory is LangGraph `PostgresSaver` checkpoints in Aurora, keyed by case. Case memory is the decision and audit rows. Long-term memory is past decisions and known stockist name variants, read by code, with `PostgresStore` available if needed. There is no vector store. The cache is ElastiCache for Valkey, holding only values that can be rebuilt: counts, summaries, hot lookups, rate limits and the model budget. The model's reading of an email is stored durably in Aurora, keyed by a hash of the message. | Exact-key lookups (architecture note "Choices not taken"). A case can wait days without a paused graph (`production_plan/02` §3). Dropped: Valkey as the store for model readings, because a cache can be lost and a re-read costs money and can change the result. | full note, table rows Memory and Cache | Recorded (main session) |
| D341 | Sign-in uses a Cognito user pool federated to the client's identity provider by SAML or OIDC. Roles are Cognito groups, and there are 7, as in `production_plan/02` §8. **How the client's groups map into Cognito groups was not verified, and is to be designed with the client.** Segregation of duties is enforced in the API and database. Audit exports go under S3 Object Lock in compliance mode, so no one can delete a locked object version. The DPDP point cites Act s.16(1) for the transfer rule and Rules 13(4) and 15, which apply from about May 2027. | Verifier failures 1, 2 and 6 corrected the first wording. The first draft said IdP groups "arrive" as `cognito:groups`, credited the transfer rule to the Rules, and said "locked object" instead of "version". | full note; short note table | Recorded (verifier; researcher) |

Left open:
1. Whether the client requires inference in India. This decides between the `in.` profile and the 5.5 models.
2. The identity provider and group mapping; retention periods; recovery time and recovery point; whether Hyderabad is needed.
3. The full discovery note says "those nine days". The policy window runs from the 22nd to month-end, which is 9 days in June and September and 10 in March and December. Whether the 29.6% used the full windows was not re-derived. The full note is unchanged.
4. Both PDFs carry the author handle in the header line, from the doc's byline. Whether it belongs on a submission is the user's call.

### 22 Nov 2026: EDA notebooks (user: "Create an EDA folder and create detailed EDA ipynb files on the data that we have")

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D342 | New top-level folder `eda/` with 7 executed notebooks (00 inventory and quality, 01 masters, 02 primary sales, 03 C&F stock, 04 expiry claims, 05 claim emails, 06 cross-dataset links), a README and `eda/requirements.txt`. Outputs are saved in the files. Dropped: scripts in `discovery/`; HTML exports. | The user asked for ipynb files in an EDA folder. With saved outputs, the notebooks can be read without running them. | `eda/` | Recorded (user) |
| D343 | The notebooks are read-only. They clean data by importing `discovery/load.py` unchanged, and read policy numbers from `pilot/config.py` with `importlib`. `sys.dont_write_bytecode` is on, so no `__pycache__` is written. Their one extra step, normalising `INV-` to `INV/` in claim invoice refs, is local to 00 and 05 and is labelled. Dropped: changing `load.py`. | One cleaning path and one source for policy numbers, so EDA figures cannot drift from the discovery figures. `load.py` feeds the discovery figures, so it stays unchanged. | `eda/*.ipynb` setup cell | Recorded |
| D344 | jupyter, nbformat, nbconvert, ipykernel and matplotlib are installed into `.venv`, with versions pinned in `eda/requirements.txt`. `pilot/requirements.txt` is not touched. Charts are matplotlib only, with one 7-colour palette, at 90 dpi. | The venv had no notebook or plotting tools. The pilot deploy must not carry them. After the install, the 196 pilot tests still pass. | `eda/requirements.txt` | Recorded |
| D345 | The notebooks were generated from percent-format `.py` sources and a ~20-line converter in the coder's scratchpad. These were not kept. Dropped: jupytext (a new dependency); keeping the sources in `eda/` (two copies of every cell). | Quick to edit, and the notebooks rerun on their own. Trade-off: further edits go into the notebooks directly. | — | Recorded |
| D346 | Method choices follow the discovery scripts: fill rate per order line, with unsupplied = ordered − invoiced − free (`02_fillrate.py`); shelf life left = days ÷ (months × 30.4375) (`07`); months of cover weighted by value at C&F level (`03_supply.py`); scheme return rate per stockist-batch, rejected claims left out and returns capped at the value supplied (`06_schemes.py`). | The first versions used pack-based cover (Lucknow 0.2, Kolkata 3.8/6.5, against 0.3/3.3/6.2) and an uncapped return rate (7.13% against 7.0%). Both disagreed with `notes/01` because the method differed. The uncapped return rate is still printed beside the capped one. | `eda/03`, `eda/06` | Recorded |
| D347 | Display-only thresholds. Days-to-expiry buckets: <60 and 60–90 from `config.py`; 180/270/365/545 for about 6, 9, 12 and 18 months. Cover bins: 0, 0.5, 1, 2, 3, 6. Shelf-life bands: <50/50–60/60–70/70–80/≥80%. Scheme-share bands as in the 15 Nov cut. The first bucket set (180/365/>365) was replaced because no C&F lot is under 182 days, so it showed a single block. | For reading the charts only; no rule or figure depends on them. | `eda/03`, `eda/06` | Recorded |
| D348 | Products are found in email bodies with plain regex on a 4-letter stem of the generic name, and shown by SKU code and generic description. Raw bodies are not printed. | Code does facts, so no LLM. Bodies use trade names (D8). Known limit: the "ator" stem matches 2 SKUs. | `eda/05` | Recorded |
| D349 | `pilot/AGENTS.md` was not updated for this slice. | The slice was outside `pilot/`, and the brief said nothing outside `eda/` may change. | — | Recorded |
| D350 | The claim-window count is reported two ways: 242 outside the outer ±90-day band (the pilot's fail set), and 287 outside the per-type POL §5.2 windows (242 + 45 mistyped claims the pilot sends to a person). Dropped: quoting 242 alone under "§5.2". | The verifier found that the 242 ignores claim type, so labelling it "§5.2" overstated what it measures. Both figures are true for different rules. | `notes/01` E4; `eda/04` | Recorded |
| D351 | The lower-case-code cleaning step, and the other EDA findings, are added as a new dated section of `notes/01` (E1–E14). §1 is not rewritten. | The rule is never to rewrite history. `load.py` already upper-cases codes, so no figure in §1 changes; only the list of cleaning steps was incomplete. | `notes/01` E6 | Recorded |

### 24 Nov 2026: personal demo preparation folder (user: "Create a new folder for this and add it in gitignore. This is just for my preparation.")

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D352 | New top-level folder `demo_prep/` with six plain-language files (README, 01 cheat sheet, 02 pharma basics, 03 demo story and action items, 04 app explained, 05 panel questions and answers by stakeholder, 06 demo run sheet with a code map). Added to `.gitignore` as `demo_prep/`. Dropped: a new numbered file in `notes/` (the user wants it out of the repository); a Claude Doc or Artifact (the user asked for a folder). | The user asked for a gitignored folder for their own preparation. It is not a deliverable, so the `notes/` numbering rule in `CLAUDE.md` does not apply to it. | `demo_prep/`, `.gitignore` | Recorded (user) |
| D353 | The prep files quote only figures already in `notes/01`, `notes/05_app_guide`, `notes/04_domain_onboarding` and the deck. No new number was computed. The screen figures were re-read from the live app on 24 Nov 2026 before writing. | Every number must have a source; the prep pack must not drift from what the deck and notes say. | `demo_prep/*` | Recorded |
| D354 | The hidden hover titles on the inbox (`value_how` on the total, the sku rows on a Value cell, both masked by `Money`'s own title: `Claims.tsx:64,137`, `components.tsx:21`) are described as they behave in the guide; the code is **not** changed. | The user asked for the guides to be updated, not for code. A code fix is a coder slice and a redeploy before the demo. Open for the user. | `notes/05_app_guide/03` | Recorded (main session); code fix not decided |
| D355 | When a guide page is rewritten, the old text is kept word for word under "Replaced" and changed table rows keep their old sentence with "Replaced … by:" after it. | The verifier found the first version of this update paraphrased the old 03 and overwrote rows in 02 and README, against the never-rewrite-history rule in `CLAUDE.md`. | `notes/05_app_guide/02`, `03`, `README` | Recorded (verifier) |
| D356 | Architecture note, "What comes next", phase 4: "transfers between C&Fs" replaced by "requests to return spare stock to the CDC so it can be sent on to a C&F at zero (the agreement allows no C&F-to-C&F transfers, SC-AGR-CF-003 §6.4 and Sch 2 §2.5)". Changed in the local `.md`, the online doc (rev 48, edited directly, not as a suggestion: an exact fix of a stated fact) and the PDF (re-exported, A4, now 15 pages; was 14). `production_plan/03` (the "Transfers show both ends" bullet) and `05` (P4-07) keep their words, with a dated note saying "transfer" means a return via the CDC. Dropped: rewording the production plan files (history kept). | The wording contradicted the client's contract, which the pilot already follows ("Request return to CDC"). User: "Yes, do both". | `artifacts/02_architecture_note.md`, `.pdf`, online doc JxZuq7p4UHdpZAs6u9BLi5; `production_plan/03`, `05` | Recorded (user) |
| D357 | `demo_prep/07_artifact_term_decoder.md`: every pharma and trade term in the deck (slide by slide), the short and full discovery notes and the architecture notes, with a one-line meaning, plus a table of policy clause numbers. The artifacts themselves keep the client's words. | The user is new to the pharma domain and fine with technical terms. The deck's audience is the client, so its words stay; the user needs the decoder, not a change to the deliverables. | `demo_prep/07` (gitignored) | Recorded (user) |

### 24 Nov 2026: charts on deck slides 2, 4, 5 and 10 (user: "Can you make the artifacts more interesting?" then "Deck charts first")

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D358 | Four slides get charts: slide 2 two split bars (unsupplied orders; expiry claims), slide 4 a dumbbell of return rate by shelf life, slide 5 two slope charts (share of sales against share of stock, Lucknow and Kolkata), slide 10 two bars (≈ ₹8.5 cr still to arrive against the ₹2.45 cr provision). Dropped: a monthly Tier A fill line on slide 2 (needs a new series, so a coder script and a verifier pass); a quarter-end spike chart (same); a line chart on slide 4 (labels collided; the dumbbell shows the gap directly). | The review found the deck had no charts and its strongest shapes were hidden in tables and speaker notes. Only figures already in `notes/01` or re-derived by the verifier are drawn. | `artifacts/deck/slides/ask, why, place, money.html`; online deck version 25 | Recorded (user chose the order) |
| D359 | Colour meaning: orange #A8480C = the scheme or the leak, blue #2456A6 = the baseline, grey #A3ABB8 = the rest. Charts are inline SVG with labels as text over them (the Slides format loads no fonts in SVG). Shared chart classes and a 500 ms rise-in are added to `deck.css`. | Blue/orange passed the dataviz palette validator on the slide background (CVD ΔE 22.5, contrast ≥ 3:1). One colour per meaning across slides makes "scheme" readable without a legend. | `artifacts/deck/deck.css` | Recorded |
| D360 | Slide 4 title changed from "A scheme adds two to five points…" to "Stock sold on a scheme comes back two to five points more often at every shelf life"; "because of the scheme" removed from slides 4 and 10. | The verifier flagged causal wording against the 15 Nov "association, not proof of cause" rule. | slides 4, 10 | Recorded (verifier) |
| D361 | Slide 4: 12–15 months off-scheme shown as 3.3% (was 3.4%); gaps stay from unrounded rates, footnoted; "eight times" becomes "nearly eight times"; "nine days" becomes "those windows"; "CGST Act s.34" removed from the citation. | Verifier: 3.349% rounds to 3.3 and the pilot shows 3.3; 7.7×; March and December windows are 10 days; s.34 was never read at source (D133). | slide 4; `notes/01` D1, D2, D12 | Recorded (verifier) |
| D362 | Slide 2: rests shown as ₹5.7 cr and ₹0.46 cr (were 5.6 and 0.47); "nine-day" becomes "quarter-end"; claims described as "on batches the stockist bought at least partly on a scheme line"; title says "at PTS". Free packs (~₹5.2 cr, inferred) are named in the speaker notes, not on the slide. | Verifier: the old rests were differences of rounded totals; "bought on a scheme line" overstated (₹2.78 cr pro rata). Free packs are an inference, so they go in the notes with the 83% alternative. | slide 2; `notes/01` D4, D5 | Recorded (verifier); free-pack treatment is the main session's call, open for the user |
| D363 | Slide 5 Kolkata card now shows the 30 Sep 2026 list (₹48.3 lakh in 37 lots, first last pick day 1 Mar 2027), the same as slide 10 and the live pilot. The 31 Aug figure (₹59.9 lakh, 41 lots) moves to the speaker notes with how the two lists differ. "Blocked on" becomes "must be picked by". | The two slides disagreed with no explanation; the pilot a panellist can open shows 30 Sep. 30 Jan 2027 was a last pick day, not a block date (D239, D319). | slide 5, slide 10; `notes/01` D6 | Recorded (verifier) |
| D364 | Slide 5: "51% to 67% of Kolkata's lines" becomes "A third to two-thirds of Kolkata's lines"; the three method readings go in the speaker notes. | The range depends on how a lot counts as "not moving" (28–67% across three definitions); 0% elsewhere under all. The discovery notes keep 51–67% for now *(replaced by D368)*. | slide 5; `notes/01` D7 | Recorded (verifier); wording chosen by the main session |
| D365 | Slide 10: title "Six of seven problems in reach of the pilot" (was "…; the money in each view's reach"); the scheme row now says 49 of the 55 pairs are left out for no stock and ₹19.5 lakh of the ₹24.3 lakh is on the 35 kept; "₹65.9 lakh no invoice" and the method detail move to the speaker notes; "block date" becomes "last pick date". | Space for the bars. The verifier found the old row read as money avoided by leaving pairs out, which it is not. | slide 10; `notes/01` D9 | Recorded (verifier) |
| D366 | `artifacts/deck/preview.html` is not regenerated. | It is a hand-made approximation; the online deck is the copy to present from. | `artifacts/deck/preview.html` | Recorded |

### 24 Nov 2026: discovery notes brought in line with the chart corrections (user: "Yes, fix the notes")

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D367 | Both discovery notes take the corrections in `notes/01` D1–D13: 12–15 months off-scheme 3.3%; "Stock sold on a scheme comes back two to five points more often … an association, not proof of cause" (was "A scheme adds"); "batches the stockist bought at least partly on a scheme line" (was "bought on a scheme line" / "scheme-bought"); Kolkata first lot's "last pick day is 30 Jan 2027" plus the 30 Sep list (37 lots, ₹48.3 lakh) in the full note; windows "the 22nd to month-end: 9 days in June and September, 10 in March and December"; "under section 34 of the CGST Act" removed; "quarter-end scheme windows" (was "nine-day"). Changed in the local `.md`, the online docs (full rev 34–35, short rev 15–17, written directly as exact fixes of stated facts) and both PDFs (re-exported, A4: full 9 pages, short 3 pages). | The user asked to bring the notes in line with the verified deck. History is kept in `notes/01` "Added 24 Nov 2026" and its "replaced" markers. | `artifacts/01_discovery_note.md`, `.pdf`, online JyFYw3hPvcgGZZiaDRyKcZ; `artifacts/01_discovery_note_short.md`, `.pdf`, online 3WwiDvzrUzg69LSmtnBFct | Recorded (user) |
| D368 | FEFO range in the full note and on slide 5: "a quarter to two-thirds" (28% to 67% across the three definitions; 0% at every other C&F under each). Replaces D364's "A third to two-thirds" and its "discovery notes keep 51–67%". | The second verifier pass found "a third" overstated the 28% low end. | full note row 4; slide 5 card and speaker notes (all three readings now listed) | Recorded (verifier) |
| D369 | The short note drops two of the added phrases: the "(37 lots, ₹48.3 lakh at 30 Sep)" aside on problem 4 and "batches stockists" becomes "stock" in the ₹8.5 cr sentence. | With them the PDF ran to 4 pages (its last section spilled); without them it is back to 3. The full note and the deck carry the 30 Sep list. | `artifacts/01_discovery_note_short.md`, `.pdf`, online doc | Recorded |
| D370 | Second-round slide fixes: slide 3 face "Stock at risk, 41 lots at 31 Aug" (dated, as slides 5 and 10 show 30 Sep); slide 3 speaker note "last pick day" and the 30 Sep list; slide 10 speaker note "scheme-bought" replaced; slide 2 speaker note "the scheme explains most of both problems" replaced by "most of both totals falls on scheme products, windows or batches … an association, not proof of cause". Online deck version 26. | Second verifier pass. The slide 2 sentence was a causal claim added in D358's work. | `artifacts/deck/slides/problems, money, ask, place.html` | Recorded (verifier) |
| D371 | Not changed, open for the user *((a) replaced by D372)*: (a) the low end "₹2.1 cr" of the scheme range rests on the 15 Nov verifier's product-level variant, which no saved script prints (`12_scheme_excess_matched.py` prints 2.21–2.39), while the footers say every figure is printed by a script in `discovery/`; (b) older causal phrasing that predates this work: slide 2 lead "The cause is how stock is sold and where it is sent", the full note's "the cause is where stock is sent and how it is sold" and "The fill-rate fall is a scheme effect" (both notes). | (a) Either a coder saves the variant as a script or the headline range becomes ₹2.2 to 3.8 cr everywhere; that is a change to the main number, so the user decides. (b) These are the deck's and notes' central thesis, not figures; rewording them is a judgement for the user. | `artifacts/01_discovery_note*.md`; slides 2, 3, 10 | Not decided (user) |

### 24 Nov 2026: the ₹2.1 cr low end gets a script (user: "Save it as a script")

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D372 | `discovery/12_scheme_excess_matched.py` Block 2 (invoice-line level) now also reports the product-only cut `["tier", "sku_code"]`, placed as in Block 1. It prints Rs 2.05 cr a year; every other printed line is unchanged (before/after diff is one added line). The headline range stays ₹2.1 to 3.8 cr. Slide 10's speaker note now cites the script (deck version 27). Dropped: a separate script (more code for one line of output); changing the range to ₹2.2 to 3.8 cr (the user chose to source the existing figure). | The low end rested on a 15 Nov verifier query that no saved script printed, while the footers say every figure is printed by a script in `discovery/`. The method is unchanged: same `report()`, filters and data. The figure matches that verifier's independent 2.052. | `discovery/12_scheme_excess_matched.py` last line; `artifacts/deck/slides/money.html` | Recorded (user) |

### 24 Nov 2026: chart in the discovery notes (user: "now do the notes charts")

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D373 | Both discovery notes get one drawn chart: a dumbbell of expiry-return rate by shelf life left at invoice, off scheme (grey) against on scheme (blue accent), gap in points at the right, "thin base: 28 lines" on 6–9 months on scheme, and a footnote: "Gaps and ratio use unrounded rates. Returns are spread pro rata over each batch's invoice lines. An association, not proof of cause." Rows are the script's unrounded rates (12–15 off scheme 3.349 per D1), line counts and supplied value (hover). Caption: `discovery/11_return_drivers.py`. Dropped: a chart in the architecture notes (both online copies already draw the graph as a widget; the full one also draws the AWS design; only their `.md` copies show text); a Lucknow/Kolkata chart in the notes (one chart per note was the plan); the first 400 px version (too tall for the short note's page 2). | The return-rate pattern is the "why" of the main problem and reads at a glance as a picture. The footnote answers the verifier's three presentation risks (printed 3.3/6.8 against +3.4; 5.6/0.7 against 7.7×; the caveat was on the page before the chart) and its fourth (rates are allocated pro rata, not observed per line). | Online full note (JyFYw3hPvcgGZZiaDRyKcZ, widget 256587cb-dbf4), online short note (3WwiDvzrUzg69LSmtnBFct, widget d5aca5d4-d5b8); `artifacts/01_discovery_note.pdf` (9 pages, chart on page 5); `.md` copies carry a one-line pointer | Recorded (user asked; verifier) |
| D374 | Full note keeps its return-rate table under the chart; the short note's table is removed (the chart carries the same numbers). | The user chose "Drop the table" for the short note. In the full note the table stays as the reference copy. | online short note; `artifacts/01_discovery_note_short.md` keeps the table with a pointer line, since the `.md` cannot hold the chart | Recorded (user) |
| D375 | Seven cuts to the short note proposed as suggestions (not applied) *(replaced by D376: all seven accepted)*: a clause in the QBR sentence; problem 5's cell; the "not additive" paragraph; "How the scheme range is worked out" (drops "about ₹3.0 cr holding timing equal", which stays in the full note); the CFO paragraph (drops "is a scheme effect" and "Returns follow scheme purchases", see D371 b); "Left out"; "Limits" and sources. | With the chart the short PDF ran to 4 pages even after the table was removed and the chart shortened; the user chose to trim words to stay at 3. They decide each card. | online short note | Proposed, user to decide |
| D376 | The short note's seven cards (D375) accepted on the user's word ("Accept all 7"), one call each; the online short note is at rev 62. | The user reviewed them and chose to accept all. | online short note; `artifacts/01_discovery_note_short.md` mirrors the text | Recorded (user) |
| D377 | Short note only: the chart moved below the three "Why it happens" bullets and redrawn compact (226 px; rows 25 px apart; the 7.7× line dropped, the footnote now "Gaps use unrounded rates; returns are spread pro rata over each batch's invoice lines. An association, not proof of cause."; the 28-line base printed beside the 15.6% label; gap column moved right after the renderer reported an overlap). The full note keeps the 300 px version with the 7.7× line. | Even after the seven cuts the short PDF was 4 pages: the chart did not fit at the foot of page 2. User chose "Compact chart + table as a sentence". | online short note, widget d5aca5d4-d5b8 | Recorded (user) |
| D378 | Short note: the "Problems and users chosen" table becomes three sentences with the same views, owners, timing and problem numbers ("Three views, one per owner. **Scheme outlook:** …"). Proposed as a card, accepted on the user's word ("Accept it"). The full note keeps its table. | Needed for 3 pages. Result: short PDF re-exported, A4, 3 pages, chart on page 3. | online short note (rev 68); `artifacts/01_discovery_note_short.md`, `.pdf` | Recorded (user) |

### 25 Nov 2026: the other eight slides verified and fixed (user: "Verify other 8 slides")

| # | Decision | Why | Where | Basis |
|---|---|---|---|---|
| D379 | Slide 9 demo step "Drop the C&Fs with no stock and watch expected returns move" replaced by "55 of 90 pairs to leave out; open a cell to see why (49 for no stock, 6 on shelf life). The header shows ₹24.3 lakh expected back across the pairs with stock." "by days left before they are blocked" becomes "by the last day each can be picked". Dropped: the verifier's "₹19.5 lakh on the 35 kept" (the screen does not show that figure; `Schemes.tsx:44–50` shows 55 of 90 and ₹24.3 lakh). | The screen has no such control, and pairs with no stock carry ₹0, so the step would fail live. | slide 9 | Recorded (verifier; wording checked against the screen code) |
| D380 | Slide 12's script table rebuilt by slide, scripts by number, with "worked from" for arithmetic on script output; the model price moves to "read 25 Nov 2026" with the rate; "Read at source, 15 Nov 2026" becomes "Read at source" with the two legal sources dated 15 Nov; Doc 01 added to client documents. | The old table pointed slide 3 at `03_supply.py`, which prints none of its figures, and left out most scripts; no record shows openrouter.ai read on 15 Nov. | slide 12 | Recorded (verifier) |
| D381 | Slide 3 footer "printed by, or worked from, a script"; speaker notes cite 07 for problem 2 and 3, 08 for the ₹0.6 cr basis, the hand addition for ₹21–23 lakh, the ₹95.9 / ₹95.95 lakh bases, and 04 for breakage. | ₹21–23 lakh, ~₹0.6 cr, ₹8.5 cr and ₹95.95 lakh are arithmetic on script output. | slide 3 | Recorded (verifier) |
| D382 | Wording fixes: cover notes ₹5.15 cr (was ₹5.2 cr); slide 6 "the last day each can be picked" (was "when they are blocked") and the Controller quote "against the billing history"; slide 7 "Every policy number" and "tokens an email", notes give 2,131 per email over 30 emails and about 2,240 per claim email, about 12 paise at most; slide 8 "9 of the 20 hand answers have been agreed independently; the other 11 only in the same work that built the rules"; slide 11 "₹9.78 cr of Tier A and B orders". Deck version 28. | Verifier findings F1, F7, F9, F10 and D239/D363 (last pick day). | slides 1, 6, 7, 8, 11 | Recorded (verifier) |
| D383 | Not changed, open for the user: (a) "₹5.2 cr" in the leads of both discovery notes and `notes/01` §2, and "a claim from an email … about 2,100 tokens, under 12 paise on average" in both architecture notes (both need online edits and PDF re-exports; the short notes must stay at 3 pages); (b) no `notes/research/` file exists for Rule 65(17), the CBIC circular or the model price (a researcher task); (c) the pilot's scheme screen says "₹18.8 lakh of it because of the scheme" (`Schemes.tsx:50`), causal wording in code (a coder slice and a redeploy); (d) `views.py` hard-codes analysis values (matured date, bands, 30.44 days, frozen threshold) outside `config.py`. | Each is outside the eight slides or needs a coder or researcher. | notes; `pilot/` | Not decided (user) |

### 25 Nov 2026: Excalidraw drawings in the local architecture notes (user: "check the artifacts and see if we can replace with beautiful excalidraw diagrams", then "Yes, notes only", then "Local .md only")

| ID | Decision | Why | Where | Reason |
| --- | --- | --- | --- | --- |
| D384 | The ASCII graph in `02_architecture_note.md` and `02_architecture_note_short.md`, and the ASCII AWS diagram in `02_architecture_note.md`, are replaced by Excalidraw drawings (`artifacts/diagrams/langgraph_graph.svg`, `aws_production.svg`). The ASCII stays in a `<details>` fold under each as the text version. | User asked for Excalidraw diagrams in the notes. The fold keeps the notes readable as plain text and keeps the line-for-line trace to `graph.py`. | `artifacts/02_architecture_note*.md`, `artifacts/diagrams/` | Recorded (user); fold inferred |
| D385 | The online copies of both architecture notes and their PDFs are not changed: they keep their widget diagrams. | Found while doing it: the online copies already have drawn diagrams (not ASCII), with editable labels, comments on parts and dark mode. A ~1,230-unit-wide Excalidraw image in the doc's 672 px column would show its text at about 9–11 px. Asked; user chose "Local .md only". Alternative dropped: replacing the widgets and re-exporting the PDFs. | online notes, PDFs | Recorded (user) |
| D386 | The graph drawing carries everything the online widget carries: all 10 nodes, the 3 routing functions as diamonds, every edge label (email, inbox, no known view, claim number, scheme, stock; read failed; claim, neither, status), solid vs dashed into `explain`, and the four reading notes. Edges re-checked against `pilot/agent/graph.py` lines 56–333. The AWS drawing carries the same boxes, sub-lines and arrows as the online widget, plus the "checked loads" S3-to-Aurora arrow from the ASCII "(to S3, then Aurora)". | The first draft lacked the edge labels and the inbox-row note, so it said less than the diagram it would replace. | `artifacts/diagrams/` | Recorded |
| D387 | Export route: Excalidraw 0.18.0 (`convertToExcalidrawElements`, `exportToSvg`, loaded from esm.sh) in the app's browser pane, from a page and a small save server kept in the session scratchpad; the SVG embeds the Excalifont subset as base64, so it needs no network to render. The `.excalidraw` scene beside each SVG is the editable source. Node label text is set to near-black (#1e1e1e) instead of the box colour. | A headless Chromium run from the shell was refused by the permission check; the browser pane is the allowed route. Label text in the box colour was hard to read. The export tools are not saved to the repo: they are a one-off, and `discovery/`/`pilot/` hold project code only. | scratchpad (not kept); `artifacts/diagrams/` | Recorded |

### 26 Nov 2026: the "91%" wording tightened (user: "yes, tighten the 91% wording in deck and notes")

| ID | Decision | Why | Where | Reason |
| --- | --- | --- | --- | --- |
| D388 | "91% of last year's expiry claims are on scheme-bought stock / stock bought on a scheme" becomes "on batches the stockist bought at least partly on a scheme (line)", with "about ₹2.78 cr, about half, on the scheme-line packs themselves" where there is room. Old wording in `notes/01` and D1 kept and marked "replaced"; guides (`notes/04`), `demo_prep/` and `deck/preview.html` edited in place. Spoken line "Nine in ten returns are scheme stock" becomes "Nine in ten claims are on batches bought at least partly on a scheme". The 91% figure itself does not change (₹4.94 cr ÷ ₹5.41 cr, re-printed by `09_final_sizing.py` on 26 Nov). | The ₹4.94 cr counts a stockist's whole purchase of a batch if any of it came on a scheme line; ₹2.04 cr of it is on stockist-batches under half on scheme, and pro rata only ₹2.78 cr sits on scheme-line packs (D4). The short wording would not survive "were those exact packs scheme packs?". The live slide 2 (`ask.html`) and both discovery notes already used the strict wording, so the online deck and notes need no republish. Alternative dropped: quoting 51% (₹2.78 cr) as the headline; it rests on pro-rata spreading, which the data cannot confirm either. | `notes/01` §3, D1, `notes/04` (01, 05, 08, 11, 12), `demo_prep/` (01, 03, 05, 06), `artifacts/deck/preview.html` | Recorded (user asked; wording chosen by main session) |
