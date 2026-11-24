# 02 · Reading any screen: badges, money, dates, evidence, cost

Code: `pilot/web/src/components.tsx`, `words.ts`, `format.ts`. These pieces look the same on every screen.

## Badges: icon, word and colour together

Meaning is never carried by colour alone: every badge has an icon and a word. Four tones:

| Icon | Tone (colour) | Means |
|---|---|---|
| ✓ | ok (green) | Fine: approve, met, no objection |
| ✕ | bad (red) | Against a rule: reject, not met, leave out |
| ! | warn (amber) | A person must look: needs a person, not found, pick first |
| i | info (blue/grey) | For information, or an action that is not a yes/no: note, not a claim, request return to CDC |

### Recommendation badges (the answer for a claim, a line, a cell, a lot or a product)

| Badge | Full server wording (hover the badge) | Screen | Meaning |
|---|---|---|---|
| ✓ Approve | APPROVE | Claims | Every rule checked was met. The executive may raise the credit note |
| ✕ Reject | REJECT | Claims | At least one rule was broken (a check "Not met") |
| ! Needs a person | NEEDS A PERSON | Claims, Stock | The data cannot settle it: something is missing, unclear or outside the extracts. No rule was broken, but no approval either |
| ! Not found | NOT FOUND | Claims | A claim number asked about is not in the claims register |
| i Not a claim | NOT A CLAIM | Claims | The email is not a return claim (a price question, a complaint…). Forward it |
| ✕ Leave out | LEAVE OUT | Schemes | Do not put this product at this C&F on the scheme |
| ✓ No objection | NO OBJECTION ON STOCK OR SHELF LIFE | Schemes | Nothing in stock or shelf life argues against the scheme. Not "approve the scheme": only those two things were checked |
| ! Pick first | PICK FIRST | Stock | This lot is not being picked; tell the C&F to ship it before newer lots |
| i Request return to CDC | REQUEST RETURN TO CDC | Stock | Another C&F has spare stock; ask it to send the spare back to the Central Distribution Centre so it can reach the C&F at zero |

### How a claim recommendation is chosen (code, `rules.decide`)

1. Any check **Not met** → **Reject**.
2. Otherwise any check **Needs a person** or **Not found** → **Needs a person**.
3. Otherwise → **Approve**.

An email with several lines takes its **worst** line: Reject > Needs a person > Approve.
**Note** checks never change the recommendation.

### Check outcome badges (inside a claim line)

| Badge | Code | Meaning | Effect |
|---|---|---|---|
| ✕ Not met | `fail` | The rule is broken | Line → Reject |
| ! Needs a person | `person` | The data cannot settle it; a named person must look | Line → Needs a person (unless another check fails) |
| ! Not found | `not_found` | The record is not in the extracts (batch, invoice) | Line → Needs a person |
| i Note | `note` | Shown to the reader for context | None |
| ✓ Met | `pass` | The rule is met | None |

Checks are listed in that order: what needs attention first. Met checks are folded under **"N checks met"**; click to open.

## Money

- Indian grouping: ₹48,29,770 (last three digits, then pairs).
- Under ₹1 lakh: the full figure, e.g. ₹34,415.
- ₹1 lakh and over: short form to one decimal, **₹5.4 L** (lakh = 1,00,000); ₹1 crore and over, **₹2.4 cr** (crore = 1,00,00,000).
- **Hover** a short figure (or use a screen reader) for the exact amount. The short form is rounded; the exact one is not.
- Every rupee value is **at PTS** (price to stockist), not cost and not MRP.
- Sentences written by the server (check messages, scheme and stock reasons) say "INR" and use **international grouping**: "INR 68,004.30", "INR 956,831" (= ₹9,56,831). Tiles, cards and the Money figures use ₹ and Indian grouping. Same currency, two writers; read the digits, not the commas.

## Dates

One style everywhere: **01 Oct 2026**. The mailbox extract writes dates as 01-10-2026 and the API as 2026-10-01; the
screens convert both. A date that cannot be read is shown as it came.

## The Evidence drawer

Under a check, a scheme cell, a lot or a product: **"Evidence: N rows in file.csv"** (or "in K extracts"). Click to open.
Each item shows:

- the **file** (one of the seven extracts: `stockist_master.csv`, `sku_master.csv`, `batch_master.csv`,
  `primary_sales.csv`, `cnf_stock_snapshot.csv`, `expiry_claims.csv`, `claim_emails.csv`);
- the **row numbers**: the line in the raw extract, header = line 1, so you can open the CSV and go to that line.
  At most 12 are listed; "(first 12 of 1,234)" means more rows were used;
- the **values** read from those rows, e.g. "packs supplied incl free: 441".

How to explain it: "Every figure is one click from its source rows. If you doubt a number, open the drawer, open the
file, go to the row."

## The cost line (bottom of a claim review)

Shape (the figures here are illustrative, not from a run): *"Closing note: model. 2 model calls · 3,412 tokens · 4.1 s"*

| Part | Meaning |
|---|---|
| **Closing note: model** | The model wrote the closing note and it passed the code checks |
| **Closing note: template (model note rejected: …)** | The model's note was thrown away because it used a number not in the facts, contradicted the recommendation, or said a decision was made (words listed). A fixed template wrote the note instead |
| **Closing note: template (model unavailable: …)** | The model could not be reached (no key, timeout). The recommendation is unaffected: it never came from the model |
| **Closing note: template (asked for, no model call)** | Only from `GET /api/inbox` (T1-02), which re-checks all 30 emails without the model. No screen shows it yet. *Replaced 24 Nov 2026 by:* the inbox screen uses that API (since T1-04) but shows no cost line per row, so this wording is still not seen on a screen |
| **Closing note: template (no model needed)** | Scheme and stock: their notes are all numbers, so a template says them exactly at no cost |
| **model calls** | 0, 1 (reading the email) or 2 (reading and explaining) |
| **tokens** | Model tokens used by this run |
| **s** | Seconds the graph took on the server (not page load) |

## Loading and error boxes

- A spinner with a sentence ("Reading the email and checking the rules. This usually takes about 4 seconds.") while the server works.
- A red box: **"The server returned an error: …"** (the server answered with an error) or **"Could not reach the server."**
  (no answer). Under it, always what did not happen: *"Nothing was checked and nothing was decided."*
- A failed request is forgotten, so revisiting the screen tries again.
- Added 24 Nov 2026 (commit `abd2764`, live since 16 Nov): if a screen itself breaks while drawing, a red card says
  **"This screen hit an error."** with the message and **Go to your start page** or **Reload**, instead of a blank page.
  The top bar keeps working, and moving to another screen clears the card.
