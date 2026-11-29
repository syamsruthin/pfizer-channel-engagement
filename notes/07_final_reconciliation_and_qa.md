# Final numerical reconciliation and QA report

29 Nov 2026, before submission. Decisions D516–D525 in `notes/02_decision_log.md`; work log entry of the same date in
`notes/03_work_log.md`. Every figure below was re-derived from the raw CSVs by an independent verifier with its own code
(not the changed scripts), unless marked otherwise.

## 1. Numerical reconciliation

### 1.1 Problem 5: claims credited against policy (D482 → D517, D518)

**What was wrong.** 216 invoice references in the claims register are written half with dashes, half with slashes
(`INV-S01/2502/029606`); the sales file writes `INV/S01/2502/029606`. `discovery/04_claims.py` did not match them, so the
late-transit rule missed 13 claims. The pilot had already been fixed for this (D476); the discovery script had not. 217 such refs
are in the raw file; one sits on an exact duplicate row that cleaning drops.

**The figure, built up** (`discovery/05_claims_size.py`, first match wins; "12 months" = claims dated 1 Oct 2025–30 Sep 2026):

| Rule broken | Claims | Credited, 30 months | Credited, 12 months | Pending |
|---|---|---|---|---|
| A. Repeat claim, same stockist, batch and quantity (§5.6) | 58 | ₹9.60 lakh | ₹8.70 lakh | 11 |
| B. Claimed more than supplied (§5.5): excess packs only | 44 | ₹1.79 lakh | ₹0.68 lakh | 4 |
| C. Expiry claim more than 90 days after expiry (§5.2) | 71 | ₹9.86 lakh | ₹9.19 lakh | 12 |
| F. Transit claim more than 7 days after invoice (§5.2) | 232 (was 219) | ₹9.25 lakh (was ₹8.85) | ₹3.50 lakh (was ₹3.27) | 17 (was 14) |
| **Clear-cut total** | **405** (was 392) | **₹30.50 lakh** (was ₹30.1) | **₹22.07 lakh** | **44** (was 41) |

**Reconciliation to the old "₹21–23 lakh".** 8.70 + 9.19 + 3.27 = 21.16 was the low end. The high end added "up to 1.8",
which is B's excess over 30 months, not 12 (its 12-month part is 0.68). With the 12-month B and the 7 late-transit claims the
fix adds in the 12 months (₹0.23 lakh: CLM-2603-04151, CLM-2604-04281, CLM-2604-04364, CLM-2607-04314 credited;
CLM-2608-04381, CLM-2608-04240, CLM-2609-04169 pending): 8.70 + 0.68 + 9.19 + 3.50 = **₹22.07 lakh**. It sits inside the old
range, so the message is unchanged; the figure is now printed by a script instead of added by hand.

Not in the total, as before: B's whole claims (₹57.66 lakh over 30 months; only the packs above supply break §5.5), claims
more than 90 days *before* expiry (mostly timing) and pre-April-2025 claims without an invoice (§5.4 not yet in force).

Side effects: stockists credited on a failing claim 151 → 152 of 156 (153 have any failing claim); share of credited value
failing a hard rule 17.5% → 17.6%. Unchanged: R7c/R7d 0; ₹65.9 lakh a year with no invoice quoted; 360 pending, ₹95.95 lakh.
Every other discovery script's output (06, 09–13) is byte-identical before and after, so ₹3.6 cr, ₹9.8 cr and the rest stand.

### 1.2 Problem 3: short-dated dispatch (D414(a) → D519)

**What was wrong.** "About ₹0.6 cr a year" was ₹1.474 cr of extra returns on matured short-dated supply divided by 2.5 years.
That supply was invoiced 1 Apr 2024–31 Aug 2025, 17 months.

**Method** (`discovery/14_short_dated_sizing.py`). Matured stockist-batches (batches expiring by 30 Jun 2026), banded by the
lowest share of shelf life left at any dispatch:

| Shelf life left at dispatch | Not on scheme: supplied, returned | On scheme: supplied, returned |
|---|---|---|
| Under 60% | ₹10.00 cr, 4.23% | ₹23.69 cr, 9.91% |
| 60–75% (comparison) | ₹65.88 cr, 0.43% | ₹48.54 cr, 5.29% |
| Extra points | 3.79 | 4.62 |

Extra on the under-60% supply: ₹1.474 cr. Three readings of a year:

| Reading | Base | ₹ cr a year |
|---|---|---|
| (a) whole short-dated stockist-batches | ₹33.69 cr over 17 months | 1.04 |
| (b) the short-dated lines only | 3,414 lines, ₹15.81 cr over 17 months | 0.49 |
| (c) last year's short-dated dispatch | 1,171 lines, ₹6.28 cr × 4.375 points | 0.27 |
| Old basis, replaced | ₹1.474 cr ÷ 2.5 years | 0.59 |

**Stated as about ₹0.3–1.0 cr a year, directional.** Assumptions: the 60–75% band is the right comparison; (a) is an upper
reading (it counts lines dispatched at 60% or more); (c) assumes last year's batches return like the matured ones; short-dated
dispatch has fallen (₹0.93 cr a month on matured lines, ₹0.52 cr a month last year). It is an association and overlaps
problem 1 (short-dated stock also went more often on scheme). No causal claim is made.

### 1.3 Pilot: the ₹1 on the free-goods card (D520)

**What was wrong.** On the Scheme outlook's "Free goods by C&F" card the six C&Fs' free goods summed to ₹1,41,64,303 against
an All India figure of ₹1,41,64,302. The exact value is **₹1,41,64,302.50**; the computer stored the sum a hair below .50
(14164302.4999…), which rounded down, while the six parts rounded to …303.

**Fix.** The card's values (by C&F and All India, primary and free goods) are now exact to the paisa, so the parts add up by
arithmetic: free goods ₹1,41,64,302.50, primary ₹50,27,91,448.30. Nothing forced. The short forms on screen (₹28.5 L) are
rounded and still need not add; the hover and evidence give the exact values.

| C&F | Primary (₹) | Free goods (₹) | % |
|---|---|---|---|
| Gurugram CF-N01 | 9,31,61,910.60 | 28,47,307.70 | 3.06 |
| Lucknow CF-N02 | 9,43,81,798.00 | 22,62,645.90 | 2.40 |
| Kolkata CF-E01 | 7,48,89,525.10 | 26,19,616.60 | 3.50 |
| Bhiwandi CF-W01 | 8,01,40,327.20 | 27,28,293.20 | 3.40 |
| Chennai CF-S01 | 8,73,85,320.50 | 22,65,076.20 | 2.59 |
| Hyderabad CF-S02 | 7,28,32,566.90 | 14,41,362.90 | 1.98 |
| **All India** | **50,27,91,448.30** | **1,41,64,302.50** | **2.82** |

**Tried and dropped:** rounding every money value half-up. It moved the ₹1 to the primary column and changed Kolkata's
₹48,29,770 to ₹48,29,773. Rounded parts cannot be guaranteed to add to a rounded total.

### 1.4 Figures checked unchanged

₹3.6 cr (₹3.4–3.9 cr) of ₹5.41 cr expiry claims; ₹9.8 cr still to arrive; ₹5.15 cr unsupplied; ₹59.9 lakh / 41 lots (31 Aug)
and ₹48.3 lakh / 37 lots (30 Sep); ₹95.95 lakh / 360 claims; ₹65.9 lakh a year; ₹8 lakh breakage; scheme view 55 of 90,
₹24,30,719 and ₹18,80,655, 2.82%; inbox 22 claims (5 approve / 10 person / 7 reject), ₹4,83,134.

### 1.5 Where each changed figure now appears

| Place | Problem 3 | Problem 5 |
|---|---|---|
| Discovery note, full (`.md`, online doc, PDF 10 pp.) | ₹0.3 to 1.0 cr, directional, with the three readings | about ₹22 lakh (₹22.07 lakh), with its four parts |
| Discovery note, short (`.md`, online doc, PDF 3 pp.) | ₹0.3–1.0 cr, directional | about ₹22 lakh |
| Deck slide 3 (and notes), slide 10, slide 12 sources | ₹0.3–1.0 cr, directional; script 14 | ₹22 lakh; script 05 |
| Root `README.md`, `SUBMISSION.md` | ₹0.3–1.0 cr | about ₹22 lakh (₹22.07 lakh) |
| `notes/01`, onboarding 08–12, demo_prep | new figure, old one marked "was …, replaced by" | same |

The architecture notes carry neither figure and were not changed.

## 2. Final QA report

### 2.1 Fixes completed

| # | Asked | Done | Where |
|---|---|---|---|
| 1 | Fix D482 | Refs normalised in 04; late transit 219 → 232; verified from raw rows | D517 |
| 2 | Validate ₹21–23 lakh | One script-printed figure, ₹22.07 lakh; composition above | D518 |
| 3 | Review ₹0.6 cr | Basis wrong (2.5 years vs 17 months); restated ₹0.3–1.0 cr, directional, assumptions stated | D519 |
| 4 | Rate transparency and the ₹1 | "How each rate is worked out" on the card and `/classic`; card to the paisa; leave-out reason no longer says "short-dated" for long-shelf-life stock | D520–D522 |
| 5 | README and decision log | Root README project section; eight stale "open" entries closed with pointers; known limits listed | D516, D524 |
| 6 | Sync deliverables | Notes, deck, README, SUBMISSION, onboarding, app guide, demo prep; PDFs re-exported | 1.5 above |
| 7 | Tests | See 2.2 | |
| 8 | Deployment | See 2.3 | |
| — | Bundle | Removed speaker notes, HTML source, repo zip, `.svg`; no claude.ai links or panel deck in SUBMISSION.md; repo link added | D523 |

### 2.2 Test results (29 Nov 2026, model keys unset)

- `pytest` in `pilot/`: **229 passed** (main session, coder and verifier, separately).
- Vitest in `pilot/web/`: **63 passed**, 6 files. `tsc --noEmit`: clean. Fresh `vite build` byte-identical to the committed bundle `index-BTAdCNrT.js`.
- Check set on stored readings: **20 of 20** (throwaway runner; `pilot/` has no saved command). Live-model `run_checks.py` not re-run (last 20/20 on 15–16 Nov).
- Each new assertion fails when its fix is reverted (verifier, scratch copy).
- Discovery scripts 04–14 run, exit 0. They have no automated tests.

### 2.3 Deployment

**After deploy (commit `6e8ccff`, 29 Nov 2026):** `/` 307 → `/app/`; `/app/`, `/classic.html` and the bundle `index-BTAdCNrT.js` 200 (bundle contains `rate_method`); `/api/health` ok, model key set; inbox 22 claims, 5/10/7, ₹4,83,134; scheme 90 pairs, 55 leave out, ₹24,30,719 / ₹18,80,655, 2.82%; national free goods 14164302.5 = sum of C&Fs, primary 502791448.3 = sum; `rate_method` served; 6 reasons with the new wording, 0 with the old; Kolkata 37 lots ₹48,29,770; CLM-2607-02627 APPROVE, CLM-2608-02250 APPROVE, CLM-2605-04488 NEEDS A PERSON.

**Before (commit `8f1f064`):**

`/` → 307 to `/app/`; `/app/` 200; bundle 200; `/api/health` ok, model key set; `/classic` 307 to `/classic.html` 200.
Inbox, scheme view, Kolkata stock view and two register claims return the expected figures. **The fixes in `pilot/` are not
live until committed and pushed** (a push to `main` deploys). Re-check after the push: `/app/` should serve `index-BTAdCNrT.js`
and the scheme view's national free goods should read 14164302.5.

### 2.4 Remaining risks

1. ~~**Not yet committed or deployed.** The commit must include the new bundle `pilot/public/app/assets/index-BTAdCNrT.js` and the deletion of `index-34yrOmvE.js`, or `/app/` breaks. `SUBMISSION.md` line 3 still says `COMMIT`, and the zip is not yet rebuilt.~~ **Resolved 29 Nov 2026: committed `6e8ccff` (new bundle included), pushed, deployed in about 60 s; SUBMISSION.md names `6e8ccff`; zip rebuilt.**
2. ~~**Stale files in the public repository:** `artifacts/panel_deck/`, `artifacts/Project Sankalp Panel deck.pptx` and `artifacts/deck/preview.html` still show old figures (₹2.1–3.8 cr, ~₹0.6 cr, ₹21–23 lakh). They are marked superseded in `artifacts/README.md` but will be visible once the repo is public.~~ **Resolved 29 Nov 2026 (D526): deleted from the repository at the user's request.**
3. **Online deck not updated** (publish refused by the permission check): it still shows ~₹0.6 cr and ₹21–23 lakh. It is no longer linked from the submission.
4. **Repository privacy:** the learner pack's README and `pilot/README.md` say "keep this repository private", and the repo holds the client data pack. Making it public goes against that line; your call.
5. **Known limits, unchanged:** problem 1 and problem 3 are associations, not proof of cause; the rate table is pooled over all products (D416); `check_transit` edge cases (D466e); no research file for Rule 65(17), the CBIC circular or the model price; discovery scripts have no tests, and the ref regex is copied in 04 and the pilot; check set is 20 records, 11 agreed independently.
6. **Short notes** run 3 pages against the 2-page guide (full notes attached as appendices).
