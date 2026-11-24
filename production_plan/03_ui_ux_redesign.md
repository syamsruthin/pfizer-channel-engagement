# 03. UI and UX redesign

## 1. Who uses it and what they need

| Person | Frequency | Their real question | What the pilot gives |
|---|---|---|---|
| Claims executive | All day, about 150 claims a month (4,503 in the 30-month register) | "What is next, what should I do with it, and can I close it?" | A dropdown of 30 emails and a table of checks |
| Controller | Weekly, plus approvals | "What is waiting on me, what was overridden, are we inside 30 days?" | Nothing |
| National Sales Manager, CFO | Before each quarter-end circular | "If I run this scheme, what comes back, and what should I drop?" | A 90-row table |
| Regional Distribution Manager | Weekly to monthly, sometimes on a phone | "What must I move this week, and from where?" | A long table per C&F |
| Auditor | Occasionally | "Show me why this credit note was raised." | Nothing |

The pilot answers "what does the rule say about this one record". Production must answer
"what should I do next" and then let the person do it.

## 2. What was observed

From a browser session on 15 Nov 2026, desktop and 375 px.

### Across all views

- **O1. The verdict reads as final.** The card says "APPROVE" with "Decided by: Commercial
  Finance claims executive". Nobody has decided anything. It should say what is recommended
  and who will decide.
- **O2. No action is possible.** The page ends at the evidence table.
- **O3. Results are not addressable.** Switching tabs clears the output. No URL points at a
  claim or a view, so nothing can be shared, bookmarked or reopened.
- **O4. Internal vocabulary.** Check names are code identifiers (`party`, `repeat`, `window`).
  Statuses include `person` and `note`. Evidence prints as
  `primary_sales.csv rows 44141, 46983, 48795 · packs_supplied_incl_free=1914`.
- **O5. Engineering telemetry in the headline card.** "Note written by: model · 2 model call(s),
  2244 tokens, 4.79s" sits directly under the recommendation.
- **O6. Money is formatted inconsistently.** The Kolkata card shows "INR 4,829,770" in the
  sentence and "INR 48,29,770" in the tile beside it. Nothing uses lakh or crore, which is
  how every stakeholder in the notes talks.
- **O7. Dates in three styles**: `01-10-2026`, `2026-10-01` and `01 Oct 2026` on one screen.
- **O8. Waiting is a line of grey text.** A claim check took 4.8 s with no progress indication,
  and the button stays live, so a second click starts a second run.
- **O9. Tabs are not exposed as tabs** to assistive technology (plain buttons, no selected
  state), tables have no captions or header scope, and evidence text is 12 px.

### Claim check

- **O10. No queue or priority.** Claims are chosen from a list sorted by nothing useful.
- **O11. The money is buried.** The claim's value (INR 34,414.80 in the test) appears in row
  six of the checks table.
- **O12. The email is in a 180 px scrolling box**, disconnected from the fields read from it.
  The system knows exactly which words produced each field and does not show it.
- **O13. Passing checks get the same weight as failing ones.** Eight rows of equal height; the
  one that matters is not first.
- **O14. Two inputs, one button.** Email picker and claim-number box share a form; which one
  wins is not stated (the claim number does).

### Scheme outlook

- **O15. 90 rows, 14,015 px of page**, no sort, filter, search, grouping or export.
- **O16. The data is a grid but is shown as a list.** Fifteen products by six C&Fs is a matrix;
  the pattern (Kolkata and Lucknow empty of the same products) is invisible in a list.
- **O17. No "what if".** The decision is which pairs to include; the screen cannot answer what
  happens to expected returns when a product or C&F is dropped.
- **O18. The long label** "NO OBJECTION ON STOCK OR SHELF LIFE" is accurate and unreadable as a
  tag in a narrow column.
- **O19. Nothing loads until a button is pressed**, although there is only one sensible default.

### Stock at risk

- **O20. Broken at phone width.** The table is 660 px wide inside a 343 px column. The "Why"
  column is pushed off-screen and wraps so narrowly that each row is about 300 px tall and
  mostly blank. The page is 11,531 px long.
- **O21. No sense of time.** "Blocked from 2027-03-01" is a date in a column. The decision is
  about how many days are left; nothing shows that or sorts the eye to it.
- **O22. One C&F at a time.** A transfer involves two C&Fs; the giving and receiving ends are
  never on screen together.

## 3. Design principles

1. **Lead with the action and the rupees.** The first thing on any screen is what to do and
   what it is worth.
2. **Exceptions first.** Show what failed or needs a person; fold away what passed.
3. **Evidence one click away, never zero and never ten.** Plain sentence first, source rows on
   demand, the raw record behind that.
4. **Say "recommended", then record "decided".** The two are different objects with different
   names on screen.
5. **Speak finance and supply chain, not Python.** Lakh and crore, `30 Sep 2026`, "Supplied
   to this stockist?" instead of `quantity`.
6. **Fast for the person who does this 150 times a month.** Keyboard first, next-item flow,
   no page reloads.
7. **Accessible by default.** WCAG 2.2 AA: contrast, focus, keyboard, screen-reader names,
   no meaning carried by colour alone.

## 4. Structure

The wireframes below show layout only. Names, counts, percentages and rupee figures in them
are placeholders, except where they repeat a figure from the browser session.

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ Sankalp     Claims   Schemes   Stock   Reports        Data to 14 Nov ▾  NB ▾ │
└─────────────────────────────────────────────────────────────────────────────┘
```

- Four areas, each with its own URL. A person lands on the one for their role.
- "Data to …" is always visible and opens the load history: what was loaded, when, and whether
  it reconciled. It replaces the sentence "Static extracts to 30 Sep 2026".
- Search (claim number, stockist, batch, invoice) from anywhere with one shortcut.

## 5. Claims

### 5.1 Queue

```
 Claims                                    [ Mine ][ Unassigned ][ Waiting ][ All ]
 ┌──────────────────────────────────────────────────────────────────────────────┐
 │ 23 to review · ₹4.1 lakh · 3 due within 5 days · 1 over 30 days               │
 ├────┬───────────────────────┬──────────┬─────────────────┬────────┬───────────┤
 │    │ Stockist              │ Value    │ Recommended     │ Due in │ Why       │
 ├────┼───────────────────────┼──────────┼─────────────────┼────────┼───────────┤
 │ ●  │ New Medicos, Bareilly │ ₹34,415  │ Approve         │ 16 d   │ All met   │
 │ ●  │ Shree Pharma, Guntur  │ ₹1.2 L   │ Needs a person  │  4 d   │ No invoice│
 │ ●  │ Apex Dist., Kolkata   │ ₹18,900  │ Reject          │ 21 d   │ 142 d late│
 └────┴───────────────────────┴──────────┴─────────────────┴────────┴───────────┘
```

- Default sort: due date, then value. Filters for recommendation, C&F, value band, age.
- The "Why" column is the single deciding check in a few words.
- Rows that pass every check can be selected together and approved in one action, each still
  recorded individually. This is where the time saving is.
- Status questions and non-claims are a separate tab so they do not dilute the queue.

### 5.2 Claim review

```
 ← Queue    CLM-2610-00412 · New Medicos, Bareilly (STK0043)         3 of 23   ‹ ›
 ┌─────────────────────────────────┬────────────────────────────────────────────┐
 │ EMAIL  1 Oct 2026               │ RECOMMENDED: APPROVE          ₹34,415      │
 │                                 │ You decide. Due in 16 days.                │
 │ Sir, resending our claim,       │                                            │
 │ please check: [Amox-Clav 625],  │ All seven checks met. The sender calls     │
 │ batch [D2500228], exp           │ this a resubmission; no earlier claim is   │
 │ [Sep 2026], [241 strips],       │ in the register.                           │
 │ inv [INV/N02/2506/039882]       │                                            │
 │                                 │ ▸ Line 1 · Amox-Clav 625 · D2500228 · 241  │
 │ Highlighted words are what      │   ✓ 7 met   ⓘ 2 notes        Show all      │
 │ was read. Click one to see      │                                            │
 │ the check it feeds.             │ ⚠ Two stockists are named "New Medicos"    │
 │                                 │   (STK0043, STK0078). Matched by invoice.  │
 │                                 ├────────────────────────────────────────────┤
 │                                 │ [ Approve ]  [ Reject ]  [ Send to… ]      │
 │                                 │ A · R · S          Reason (if you differ)  │
 └─────────────────────────────────┴────────────────────────────────────────────┘
```

- **Email and reading side by side.** Each field read from the email is highlighted in the
  text; hovering a check highlights the words it used. The verification step already has the
  positions. A dropped field ("quantity 100 was in the email but not written as a quantity")
  is highlighted in a different style with the reason.
- **Value in the header**, in rupees, with lakh notation above ₹1 lakh.
- **Checks folded by outcome.** Failed and needs-a-person checks are open; passed ones are a
  count that expands. The deciding check is stated first, in a sentence.
- **Plain names**: Stockist identified · Batch and product · Claim window · Supplied to this
  stockist · Earlier claims · Invoice quoted · Value. Clause numbers stay, as links that open
  the policy text.
- **Evidence drawer.** "3 invoice lines" opens a side panel with those rows as a table, and a
  link to the full invoice. No file names or `key=value` in the main view.
- **Actions with consequences stated.** Approve says "requests credit note for ₹34,415".
  Deciding against the recommendation requires a reason code and a sentence, and above the
  value limit goes to a second approver.
- **Corrections.** If the reading is wrong, the person edits the field; the rules re-run at
  once; the correction is recorded and feeds the evaluation set.
- **Reply draft.** For a rejection or a request for an invoice, a drafted reply to the stockist
  citing the clause, which the person edits and sends from their own mailbox.
- **History tab**: every run, reading, decision and view of this case.
- **Keyboard**: `J`/`K` next and previous, `A`/`R`/`S` to act, `E` to open evidence, `/` to search.
- **How it was produced** (model, prompt version, tokens, time) lives in the History tab, not
  the header.

### 5.3 Controller view

- Approvals waiting on me. Overrides this month with reasons. Ageing against the 30-day limit.
  Rejections and recoveries in rupees, month by month. Claims by C&F and by rule broken.

## 6. Schemes

A planner, not a report.

```
 Scheme planner · Q3 FY27 circular                     Data to 14 Nov · Draft 2
 ┌───────────────────────────────────────────────────────────────────────────┐
 │ Included 35 of 90 pairs   Expected back ₹24.3 L   of which scheme ₹18.8 L │
 │ Free goods 2.82% of primary (cap 3%) ▓▓▓▓▓▓▓▓▓░                           │
 └───────────────────────────────────────────────────────────────────────────┘
              N01 Gurugram  N02 Lucknow  E01 Kolkata  W01 Bhiwandi  S01  S02
 Azithro 500      ■ 72%        □ none      □ none       ■ 81%       ■    ■
 Amox-Clav 625    ■ 68%        □ none      □ none       ▣ 55%       ■    ■
 Methylcobal.     ▣ 58%        ■ 74%       ▣ 55%        ■ 77%       ■    ▣
 ■ no objection   ▣ short shelf life   □ no stock      click a cell to toggle
```

- **Matrix of product by C&F.** Each cell shows the recommendation by shape and colour and the
  shelf life of the batch that ships first. The geographic pattern is visible at once.
- **Toggle cells, rows or columns** in or out; the totals at the top update immediately. This
  is the "what if" the pilot lacks.
- **Cell detail** in a side panel: stock on hand, batches in shipping order, expected return
  with the rate used and its sample size, cancelled orders in the last window.
- **"Not checked by this tool"** stays, as a persistent panel with a named owner for each item
  and a tick-box for the Regional Sales Manager's confirmation, so the gap becomes a recorded
  step and not a paragraph.
- **Drafts are saved and comparable.** The approved draft is recorded with its approver and
  exports to the circular's annexure and to a spreadsheet.
- **After the quarter**: predicted against actual returns for the last circular, which is how
  the return-rate table earns trust.

## 7. Stock

A board of things to move, ordered by time left.

```
 Stock at risk · All C&Fs                               [ Board ][ By C&F ][ Map ]
 ┌── Blocked within 60 days ──┬── 60 to 120 days ──────┬── Later ───────────────┐
 │ Etoricoxib 90 · E2520531   │ Pregabalin 75 · F25…   │ …                      │
 │ Kolkata · 3,705 packs      │ Kolkata · 1,894 packs  │                        │
 │ ₹5.3 L · 47 days left      │ ₹2.5 L · 78 days       │                        │
 │ Not picked for 4 months    │                        │                        │
 │ [ Raise pick-first ]       │                        │                        │
 └────────────────────────────┴────────────────────────┴────────────────────────┘
 Out of stock: Lucknow 7 products · spare at Kolkata for 5 of them  [ Plan transfer ]
```

- **Days left, not a date.** Cards sorted by the block date, grouped into bands.
- **Transfers show both ends**: what the receiving C&F lacks, what the giving C&F holds above
  two months, the transit time, and the request to the Head of Supply Chain as an action with
  a status that is tracked to completion. *(Note added 24 Nov 2026: "transfer" here means a return of spare stock to the CDC, which then supplies the C&F at zero; the C&F agreement allows no C&F-to-C&F transfer, SC-AGR-CF-003 §6.4 and Sch 2 §2.5. See D356.)*
- **All C&Fs by default**, filter to one. A summary row per C&F: value, months of cover, value
  not moving, products at zero.
- **Alerts** by email or chat when a lot enters the 60-day band or a product reaches zero, so
  the screen is not something a person must remember to open.
- **Phone layout**: cards stack in one column. No horizontal tables.

## 8. Shared components

| Component | Behaviour |
|---|---|
| Money | `₹34,415`, `₹5.3 L`, `₹2.4 cr`; exact figure on hover; one formatter for server and client text. |
| Date | `30 Sep 2026`; relative ("in 16 days") where the decision is about time. |
| Recommendation badge | Icon, word and colour together. Approve, Reject, Needs a person, Not found, Leave out, No objection. |
| Evidence link | A count and a noun ("3 invoice lines") that opens the drawer. |
| Clause link | Opens the clause text beside the work. |
| Data freshness | Always in the top bar; amber if a load is late or failed reconciliation. |
| Empty, loading, error states | Designed for every screen. Skeletons for loading; errors say what happened and what was not done. |

## 9. Visual direction

- Dense but calm: this is a work tool used for hours. A neutral surface, one accent colour,
  and status colours reserved strictly for status.
- A type scale with a minimum of 14 px for body and 13 px for secondary text; tabular numerals
  in every number column, right-aligned.
- Light and dark themes from the same tokens.
- Tables: sticky headers, column sort, saved filters, export. Text columns wrap; number
  columns never do.

## 10. How to know it is better

Measured before and after, on the staging system with the real users:

| Measure | Pilot | Target |
|---|---|---|
| Time to decide a claim that passes every check | Not measured; 4.8 s of waiting alone | Under 20 s including reading |
| Share of claims decided without leaving the screen | 0% (cannot decide) | Over 90% |
| First-attempt task success in a usability session (find the reason, find the evidence, name the decider) | Not tested | 5 of 5 users per role |
| Scheme planner: time to answer "what if I drop Kolkata" | Not possible | Under 10 s |
| Accessibility audit | Not done | No AA failures |

Method: five sessions per role with a clickable prototype before any screen is built, and
again on staging. The prototype is the first deliverable of the design work, ahead of code.
