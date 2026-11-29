# 10 — Problems, root causes, requirements and the proposed solution

Labels and source keys: see [README](README.md).

---

## 1. The problem stated properly

**What the client says the problem is (FACT):** "If we are short and long at the same time, our forecast is wrong."
[D1 App. A p.5]

**What the problem actually is (INTERP, supported by DATA in F01):** the company is losing money at both ends of the
channel because of **how stock is sold** (quarter-end schemes into a channel it cannot see, with expiry take-back as a
safety net), **where stock is sent** (allocation shares frozen at FY25), **how one warehouse picks it** (Kolkata
without FEFO since ~Feb 2026), and **how returns are checked and paid** (no history check, unverifiable approvals,
45-day credit notes). The national forecast is not the driver.

---

## 2. Ranked problems with root causes

Ranking by rupees a year (decision D3). Sizes are DATA from `notes/01` §2 (first-pass; row-by-row hand check not yet
done — decision log §K item 2). **Updated 16 Nov 2026:** the wording of each size follows the discovery note as revised
on 15 Nov after outside feedback (`artifacts/01_discovery_note.md`; decisions D207–D212, D230). The figures are
**different kinds of money and must not be added** into one benefit (decision D210).

| Rank | Problem | Size | Immediate cause | Root cause (INTERP) | Owner | Key evidence |
|---|---|---|---|---|---|---|
| 1 | Scheme stock returns as expiry | **Estimate:** ₹3.6 cr/yr (₹3.4–3.9 cr) of expiry claims above the normal rate: about ₹10 back per ₹100 supplied on scheme, one method — an association, not proof of cause (decision D483; replaces ₹2.1–3.8 cr from D207–D209). Plus ₹6.6 cr/yr **free goods at PTS value**, not their cost to the company (decision D230). About ₹9.8 cr still to come back is a **possible exposure**, not a booked liability (decision D210; re-based by D487, was ₹8.5 cr) | Quarter-end 10+2 schemes load stockists beyond demand | Incentive paid on quarterly primary only (100% or nothing [VN3]); expiry take-back removes stockist risk; no secondary data to enforce §4.5; cap exceptions routinely approved | NSM | D6 §2, §4; IB-11–13, IB-25; VN2, VN3; F01 Problem 1 |
| 2 | Stock in the wrong C&F | ₹5.15 cr/yr unsupplied outside scheme windows — an **opportunity**, not a confirmed loss, until order-line status and reason codes show which lines were stock-outs (decision D211; OPEN Q17) | Allocation shares not reviewed since FY25 | Planning capacity diverted to Cipla transition; no accuracy tracking by C&F; return-to-CDC too slow to use | Head SC, Demand Planning | D4 §2, §6; VN5; IB-02–05, IB-16–17; F01 Problem 2 |
| 3 | Short-dated dispatch | ~₹0.3–1.0 cr/yr (directional, overlaps 1; was ~₹0.6 cr, replaced by D519) | Batches under 60% RSL billed | FEFO vs 60% RSL rules conflict; no check at dispatch | Head SC, C&Fs | D2 §7.1; IB-01; F01 Problem 3 |
| 4 | Kolkata stranded lots | ₹59.9 lakh in 41 lots at 31 Aug 2026 (37 lots, ₹48.3 lakh at 30 Sep in the app) — an **exposure** at full PTS value, not risk-weighted; ₹6.0 lakh reaches the block by Mar 2027 and ₹43.0 lakh by Sep 2027 (decision D212) | WMS proposes front-rack bins, no batch rule | WMS change without contract §4.3 confirmation (OPEN Q4); self-declared KPIs trusted | Head SC, RDM East | VN6; D3 §4.3, §6.3, p.4; F01 Problem 4 |
| 5 | Claims credited against policy | ₹22 lakh/yr (was ₹21–23 lakh, replaced by D518) clear-cut; ₹66 lakh/yr needs a person | No check against billing history; register search skipped | Two-person team; monthly consolidation; C&F fee per claim line; one-word approvals | Controller | D4 §4; IB-06, IB-07, IB-15, IB-21; VN4; F01 Problem 5 |
| 6 | Slow credit notes | ₹95.95 lakh pending; cash withheld | Manual process, backlog | Staffing; resubmissions add load | Controller | D6 §1; IB-19, IB-21; VN4; F01 Problem 6 |
| 7 | Breakage / transport | ₹8 lakh in 30 months | Long routes | — | — | D6 §2; F01 Problem 7 — **not pursued** (decision D4) |
| — | Forecasting (CFO's hypothesis) | Not supported | — | — | — | VN5; D6 §5; F01 §3 (decision D1) |

**Challenges in fixing them (INTERP):**
- Rank 1 is politically sensitive: the NSM owns schemes and the incentive design that drives them is outside the
  project's scope [N00 §14 H2].
- No secondary data: any stockist-level stock estimate is unreliable (back-test, decision D38); stockists will not
  upload data (DMS failed [D4 §3]).
- Charter: read-only, recommend only; credit notes, write-offs, returns to CDC and scheme approvals stay with owners
  [D1 §6].
- Deadline: 22 Nov 2026 [PB p.1]; revised submission date 29 Nov 2026.

**Expected outcomes (INTERP, to be stated with method in the deck):** lower claims % of primary (the CFO's one number);
free goods within cap; fewer cancelled lines in the North; no avoidable write-offs at Kolkata; claims leakage stopped
before credit; CN wait visible.

---

## 3. Derived requirements (REQ) and their evidence

Each requirement is something the solution **must** do because the evidence demands it. "Status" says whether the
current pilot does it (from `pilot/AGENTS.md` and the decision log; brought up to date on 16 Nov 2026, to decision D314).

| ID | Requirement | Evidence | Status in pilot |
|---|---|---|---|
| R-G1 | Every number on screen carries its file and row, or policy clause | PB p.6 rule 1; D1 §6 | Done (decisions D10, D51) |
| R-G2 | Never guess: "not found" / "needs a person" | PB p.6 rule 2 | Done (decisions D59, D61, D46, D92, D99) |
| R-G3 | Show a hand-agreed check set of 10–20 real records | PB p.6 rule 3 | Built: 20 case records, 18 emails and 2 register claims (decision D75; called "case records", not "real", since the case is fictional — decision D233). With slice D113, EML-019–021 replaced EML-005, 016 and 018 (decision log §S). **20/20 with the real model on 16 Nov 2026** (work log, 16 Nov, "Go ahead"), a run made before decision D258 changed the reading checks; on the current code, 20/20 on stored readings (verifier, 16 Nov; decision D319); "matched" means the final recommendation only. 11 of the 20 answers have been agreed independently by 29 Nov 2026 (replaces 10 by 26 Nov, D512; decisions D216, D400; §K item 3) |
| R-G4 | Read-only; owner decides; tool recommends | D1 §6 | Done (decisions D36, D41). Every screen names the **decision owner**; the tool records no decision (decision D217). The closing note may not say a claim "was decided", "approved" or "rejected"; code falls back to a template if it does (decisions D203, D204, D227, D259) |
| R-G5 | One LangGraph system serving several users with shared data | PB p.3–4 | Done (decision D35) |
| R-G6 | Code does facts and rules; model only reads, classifies, explains | PB p.5 | Done (decisions D43, D44) |
| R-G7 | Email text is untrusted; cannot change a rule | D1 §5.7; EML-017 | Done (decision D50) |
| R-G8 | Generic descriptions and SKU codes, no brand names | D1 §2.1 | Done (decision D8) |
| R-G9 | No dependence on stockists uploading data | D4 §3 (DMS failed) | Done (decision D40) |
| R-G10 | A live URL that opens on any phone with no log-in | BG p.8 "Opens anywhere" ("The URL works on a phone that has never seen it, with no log-in"); PB p.4 deliverable 4 (live URL on a device you have never used) and PB p.6 (log-ins out of scope). Decision D127 attributed this to the brief; corrected 16 Nov 2026 (decision D319) | Done: live on Vercel, functions in Mumbai (bom1); demo sign-in is one tap with no password and blocks nobody (decisions D127, D187, D191) |
| R-CFO-1 | Show expiry impact of the next scheme before December | IB-13; D4 §1; D6 §5 Item 1 | Scheme outlook (decision D73) |
| R-CFO-2 | Express in his KPI and rupees | D4 §1 | Discovery note, architecture note and 12-slide deck written 15 Nov 2026 in `artifacts/` (decision D130), revised after feedback (decision log §U) |
| R-CFO-3 | Evidenced answer on the forecasting tool | D1 App. A; PB p.4 ("Your view on the CFO's ask") | Decision D1; F01 §3 |
| R-NSM-1 | Which SKU × C&F pairs to leave out of a scheme, and why | D4 §3; D2 §4.5, §7.1 | Scheme outlook (decisions D73, D85) |
| R-NSM-3 | Explain why no stockist-level overstock list | D4 §3; F01 §6 | Decision D39; "not checked" list (D86–D87); deck to say so |
| R-SC-1 | Lots that will hit the 60-day block, with dates | D4 §2, §5; VN6 | Stock at risk: PICK FIRST, showing the **last day the lot can be picked** (expiry − 60 days) with its clauses CO-POL-014 §7.1–7.2 and SC-AGR-CF-003 Sch 2 §2.3 (decisions D74, D239, D260; D239 replaced "Blocked from") |
| R-SC-2 | SKUs at zero and where spare stock is | D4 §3; IB-16; VN1 | Stock at risk: REQUEST RETURN TO CDC (decision D74) |
| R-SC-3 | Early enough for a 10–14-day return | D3 Sch 2 §2.5; D4 §2 | Monthly cadence; last pick day shown (decision D239) |
| R-SC-4 | Evidence for a contract conversation with Kolkata | D3 §2.2, §4.3, §6.3, §7.2 | Data in stock view; contract argument not built (OPEN Q4) |
| R-FIN-1 | Check each claim on arrival: window, quantity, repeat, invoice, transit, party | D2 §5.2–5.6, §8.3; D4 §4 | Claim check (decisions D59–D72, D79) |
| R-FIN-2 | No-invoice claims to a person | D2 §5.4; IB-15; D4 §4 | Done (decision D67) |
| R-FIN-3 | Show CN wait vs 30 days | D2 §5.6; IB-19; D6 §1 | Done as a note (decision D81). The claims inbox also shows a **credit-note due date** (received + 30 days) where a credit note may still be raised, and answers a status query from the register: status, due date, days past §5.6 at 30 Sep 2026 (decisions D251, D255, D256, D303) |
| R-FIN-4 | Find the earlier claim when an email is a resubmission | IB-07, IB-08; VN4; EML-019–022 | **Built 14 Nov 2026 (slice D113; decisions D113–D122)**, replacing the earlier gap. When the model labels a line a resubmission, code looks for the original in the register (same stockist and batch, not rejected). Same quantity and credited → REJECT, "already credited" (EML-019). Original pending → its own check and wait (EML-020: no invoice → NEEDS A PERSON). Larger quantity → only the extra packs checked as new (EML-021: 3 extra packs, out of window → REJECT). No original → checked as new, with a note (EML-022). The label alone never widens the window (decision D118). EML-019–021 are now hand-agreed in the check set. Still open: decision D120 (F2) and the client's answer to Q8 |

---

## 4. The proposed solution — what it is and why

**Shape (decision D35):** one LangGraph graph, one shared data layer over the seven extracts, three views.

| View | User and decision | Cadence | Recommendations it produces | Evidence for building it |
|---|---|---|---|---|
| **Claim check** | Commercial Finance claims executive: approve / reject / needs a person before a CN | Every claim | APPROVE · REJECT · NEEDS A PERSON · NOT FOUND · NOT A CLAIM, each with rule, clause and rows; CN wait note | Neha's ask [D4 §4]; S4, S5, S7, S12 |
| **Scheme outlook** | NSM (CFO for cap exceptions): which SKU × C&F pairs to include | Before each quarter-end circular | LEAVE OUT · NO OBJECTION ON STOCK OR SHELF LIFE, expected returns, free goods vs cap, "not checked" list | CFO [IB-13], NSM [D4 §3]; S1, S6 |
| **Stock at risk** | RDM and Head SC: pick, hold, return to CDC, raise with agent | Monthly | PICK FIRST (with the last day it can be picked, decision D239) · REQUEST RETURN TO CDC (naming source C&F) · NEEDS A PERSON | Kavita [D4 §2], Subhajit [D4 §5]; S2, S3 |

**How it handles a claim email (decisions D42–D50, D92, D99, D113, D204), in plain words:**
1. The model reads the email and fills a fixed form. It decides nothing.
2. Code throws away anything in the form that is not actually in the email (or not written as a quantity).
3. Code finds the stockist from name **and** invoice, never the name alone.
4. If the email says it resends an earlier claim, code looks for that original in the register (decision D113).
5. Code checks each line against the batch master, sales history, claims register and policy clauses.
6. Code picks the recommendation; the worst line sets the email's answer.
7. The model writes a short explanation. A template replaces it if it adds a number that isn't in the facts,
   contradicts the recommendation, or says the claim was decided (decision D204).

**How it is presented (added 16 Nov 2026).** Since 15 Nov the pilot is shown as a **production simulation**
(decision D124). The rules, evidence, graph, model calls and tracing are real. Sign-in and mail arrival are simulated and labelled; decision storage is **not built**, and the About screen says
nothing records a decision (`pilot/web/src/About.tsx`). The credit-note handoff and "today" are simulated by plan
(decision D124) but have no line of their own on screen (corrected 16 Nov 2026, decision D319).
- React screens (decision D125).
- One-tap demo sign-in, with a menu per role (decisions D127, D196).
- A claims inbox of all 30 emails, run from model readings stored once. The inbox makes no model call, and every
  rule is re-run on each load (decisions D240, D244).
- LangSmith tracing of every run (decision D158).
- A live URL (decision D187).

Screen-by-screen detail is in [`notes/05_app_guide/`](../05_app_guide/README.md).

**What it deliberately does not do (decision log §J):** forecast demand (decision D1); list overstocked stockists
(decision D38); write to SAP (D1 §6); use a database, vector store or trained model (PB p.6).

**Known limits and open choices** are listed in the decision log §K, §N–§Q (e.g. constructed misreads, merged lines,
money by kind), §S–§V (resubmissions, the simulation, the feedback review, the app guide's open points) and file 12.
