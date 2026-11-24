# 03 · Claims inbox (`#/claims`)

Code: `pilot/web/src/Claims.tsx`, `pilot/web/src/inbox.ts`. Data: `GET /api/inbox` (`pilot/agent/inbox.py`).
Seen by: Claims executive, Neha Bansal (Controller), Rohan Mehta (CFO).

**Rewritten 24 Nov 2026** to describe the screen as built in T1-04 (commit `e4d5293`, live since 16 Nov 2026). The
earlier description, of the inbox before T1-04, is kept at the end under "Replaced".
Figures below were read from the live `/api/inbox` on 24 Nov 2026.

## How to read it in one minute

This is the claims mailbox, **already checked**. Each of the 30 emails was read by the model once (16 Nov 2026) and
that reading is stored. Each time the inbox is fetched, the rules run again on the stored readings, with **no model call**. The result is kept for the life of the browser tab: moving to another screen and back does not re-run it; a page reload or Switch user does.
The work queue is sorted by when the credit note falls due. Open a row to see the full check.

The mail feed is **simulated**: the 30 emails in the extract stand in for mail as it arrives.

## Every element, top to bottom

| Element | What it shows / does |
|---|---|
| **Claims inbox** and the line under it | "Readings stored on 16 Nov 2026 by openai/gpt-4o-mini; the checks re-run live on every load. No model call. The mail feed is simulated." The date and model come from the stored readings; "No model call" comes from the run's own cost count |
| **Two tabs** | **Claims 22**: claims and resubmissions. **Status queries and other 8**: 5 status questions and 3 emails that are not claims |
| **Summary line** (Claims tab) | "22 claims · ₹4.8 L claimed (5 without a value) · 5 approve · 10 need a person · 7 reject". Worked out on the server (`inbox.summary`), not in the browser. Hover the money for the exact figure, ₹4,83,134. (The code also sets a "how it is made" title on it, but the money's own hover title hides it, so it is not seen; found by the verifier, 24 Nov 2026) |
| **Summary line** (other tab) | "8 emails · 5 status queries · 3 not a claim" |
| **Chips** | All, then one chip per recommendation in the tab with its count (e.g. Approve 5, Needs a person 10, Reject 7). Click to show only those |
| **Filter box** | "Filter by stockist, code, email id, reason…". Every word typed must appear in the row: email id, sender, stockist name or code, kind, the Why words, the value note, the status answer or the row's note. It does **not** search the email body, the clause tag, the recommendation word, or a status row's "Claim … in the register" text, so typing a register claim number does not find EML-023 or EML-024 |
| **Order** | **Credit note due, earliest first** (default; ties go to the higher value), Received oldest first, Received newest first, Value highest first. Rows with no date or value go last |
| Count line | "22 emails", or "4 of 22 emails shown" when a chip or filter is on |
| **Table** (cards on a phone, at 760 px wide or narrower) | One row per email: the columns below. Click anywhere on a row to open the claim review |

### The columns

| Column | Meaning | How it is worked out |
|---|---|---|
| **Stockist** | Stockist name (or the sender's name if none), then "code · email id" | Code from the mailbox rule; "no stockist code" if none was found |
| **Received** | Date the email arrived, e.g. 16 Oct 2026 | `claim_emails.csv`. This is the claim date the rules use |
| **Value** | What the email claims, at PTS | Packs as read × PTS (`rules.value_at_pts`). Hovering the number shows the exact rupees; the `sku_master.csv` rows show only when hovering elsewhere in the cell. "—" if any line has no known batch, no quantity, or a count in boxes: a part-total would understate, so no total is shown |
| Value note (small, under the value) | Why the checked amount differs from what the email claims | e.g. "206 packs already credited under CLM-2607-02943 (credit note CN/S02/2609/84578)." (EML-019); "Line 2 repeats an earlier line (batch L2430266, 61 packs)…" (EML-013); "76 packs already credited under CLM-2608-02250; 3 extra packs checked as new (₹223.80)." (EML-021) |
| **Recommended** | The badge: Approve, Reject, Needs a person, Not found, Not a claim. For a status question found in the register: a grey-blue **Status** badge and the register's answer | Code (`rules.decide`); the worst line decides |
| **Why** | The check that set the recommendation, in a few words, with its clause | The first failing check for Reject; the first needs-a-person or not-found check for Needs a person; "All checks met" for Approve. Words seen on today's data: Stockist, Batch, Claim window, Quantity, Possible duplicate, No invoice quoted, Earlier claim, Not a claim, Claim not in register, No claim number. The code can also show Invoice, Email not read, No line to check, or a raw check id (e.g. `transit`) |
| **Credit note due** | Received + 30 days (CO-POL-014 §5.6) | Only where a credit note may still be raised: Approve or Needs a person, and nothing on the line already credited. A line chasing a Pending original counts from the original's register date (EML-020: due 22 Oct 2026). "—" for Reject, Not a claim and status rows |

### Status rows (other tab)

For a status question that quotes a claim number found in the register, the row shows what the register says and the
wait against §5.6, measured at the data date 30 Sep 2026:

| Email | Register claim | Shown |
|---|---|---|
| EML-023 | CLM-2608-02444, Pending | "pending, 14 days past §5.6" |
| EML-024 | CLM-2609-02606, Pending | "pending, within §5.6 (due 03 Oct 2026)" |
| EML-025 | CLM-2608-02345, Pending | "pending, 6 days past §5.6"; value note "The register has no claim value for CLM-2608-02345." |

EML-026 (no claim number) shows Needs a person; EML-027 (CLM-2609-99999) shows Not found. Note on EML-024: the email
arrived 08 Oct 2026, after the 03 Oct due date, but the wait is measured at 30 Sep, the data date (found 16 Nov 2026;
wording not changed).

## The 30 emails as the inbox shows them

| Recommendation | Emails | Why column |
|---|---|---|
| ✓ Approve (5) | EML-001, 002, 004, 012, 022 | All checks met |
| ✕ Reject (7) | EML-009, 010, 015 | Claim window (too late / too late / too early) |
| | EML-014, 017 | Quantity (more claimed than supplied; EML-017 also carries text aimed at an AI, which is ignored) |
| | EML-019 | Earlier claim (already credited) |
| | EML-021 | Claim window (the 3 extra packs are 108 days after expiry) |
| ! Needs a person (10) | EML-006, 007, 016 | Batch (no batch / letter O for zero / batch L2200185 not in the batch master, which the email calls "old stock") |
| | EML-008 | Quantity (43 boxes, not packs) |
| | EML-011, 018 | Stockist (no stockist code) |
| | EML-013 | Possible duplicate (same line twice in one email) |
| | EML-003, 005 | No invoice quoted (§5.4 ledger route) |
| | EML-020 | Claim window (its original is typed Near expiry but dated after expiry; it also has no invoice, which a person must check too) |
| Status (3) | EML-023, 024, 025 | Claim … in the register |
| ! Needs a person (1) | EML-026 | No claim number |
| ! Not found (1) | EML-027 | Claim not in register |
| i Not a claim (3) | EML-028, 029, 030 | Not a claim |

The 5 claims without a value: EML-006, 007, 008, 016, 018 (no batch or an unknown batch, no quantity, or a count in boxes). The stockist does not matter for the value: EML-011 has no stockist code and is still valued at ₹7,639.80.

## Opening a row

Clicking a row opens the claim review (`#/claims/EML-…`, file 04). There the email **is read again by the model, live** (the first time it is opened in that browser tab; the result is then kept for the tab)
(about 4 seconds, 1–2 model calls), and every check is shown with its evidence. The review's **‹ ›** pager follows the
order the inbox was showing, including any chip or filter. On a deep link it follows that email's tab in the default order.

So the inbox and the review use two readings of the same email: the stored one (inbox) and a fresh one (review).
Normally they agree; if the model reads an email differently on the day, the review can differ from the inbox row.

## Loading and errors

- While loading: "Checking the claims mailbox from the stored readings…".
- If the API fails: a red box, "The inbox could not be loaded. Nothing was checked."
- "No email in this tab matches …" when a filter or chip finds nothing.

## How to explain it

> "This is the mailbox your team works today, already checked. It is sorted by when the credit note falls due. Five can
> be approved, seven break a rule, and ten need a person because something is missing that the data cannot settle.
> The rules run fresh every time; the model is not called to show this list."

---

## Replaced (24 Nov 2026): the inbox before T1-04

The text below is the file as it stood at commit `ba7cd78` (written 16 Nov 2026), word for word except that its
headings are one level lower and its title line is dropped. It no longer matches the screen.

Code: `pilot/web/src/Claims.tsx`. Data: `GET /api/emails` → the 30 messages of `claim_emails.csv`.
Seen by: Claims executive, Neha Bansal (Controller), Rohan Mehta (CFO).

### How to read it in one minute

This is the claims mailbox as the executive would see it each morning. Nothing has been checked yet on this screen.
Open an email to run the checks on it. The mail feed is **simulated**: the 30 emails in the extract stand in for mail as it arrives.

### Every element

| Element | What it shows / does |
|---|---|
| **Claims inbox** and the line under it | "30 emails in the claims mailbox extract. The mail feed is simulated…" |
| **Filter** box | Type any words; an email is shown only if **every** word appears somewhere in it (sender, stockist code, subject, body or email id), in any case. Useful filters: a stockist name, a batch number, an invoice number, "resubmission", "status" |
| **Oldest first / Newest first** | Sort by received date. Oldest first is the default because it is the work queue: the oldest claim is the one closest to the 30-day credit-note limit (CO-POL-014 §5.6). Ties keep the extract's order |
| Count line | "30 emails", or "4 of 30 emails match" when filtered |
| Each row: **date** | Received date, e.g. 16 Oct 2026. This becomes the **claim date** the rules use |
| Each row: **sender** (bold) | `from_name` as the mailbox recorded it |
| Each row: **stockist code · email id** | The code the mailbox rule matched from the sender's name, or "no stockist code" if it found none. Treat it as a guess: names repeat across territories, so the claim check confirms it against the invoice (see 04, "Stockist identified") |
| Each row: **subject** and preview | Subject, and the first ~120 characters of the body |
| **Open to check →** | Opens the claim review for that email and runs the checks |
| "No email matches …" | The filter found nothing |

### What the 30 emails are (so you can pick good examples)

From `pilot/checks/check_set.csv` (answers agreed by hand) and `notes/04_domain_onboarding/06_emails_explained.md`:

| Kind | Emails | Expected recommendation |
|---|---|---|
| Claims inside every rule | e.g. EML-001, 002, 004, 012 | Approve (from the stored run `pilot/checks/last_run_emails.json`; these four are not in the hand-agreed check set) |
| Claim window broken | EML-009, 010 (too late), 015 (too early) | Reject |
| More packs claimed than supplied, plus text aimed at an AI | EML-017 | Reject |
| Same line twice in one email | EML-013 | Needs a person |
| Batch typed wrong (letter O for zero) | EML-007 | Needs a person |
| No batch | EML-006 | Needs a person |
| Personal email address, no stockist code | EML-011 | Needs a person |
| No invoice quoted | EML-003 | Needs a person (ledger route) |
| Quantity in boxes | EML-008 | Needs a person |
| Resubmission already credited | EML-019 | Reject |
| Resubmission chasing a pending claim | EML-020 | Needs a person |
| Resubmission with 3 extra packs | EML-021 | Reject |
| Status question with a claim number | EML-023, 024, 025 | The register claim's own check |
| Status question, no number | EML-026 | Needs a person |
| Status question, number not in register | EML-027 | Not found |
| Not claims (MRP, transit complaint, scheme question) | EML-028, 029, 030 | Not a claim |

### How to explain it

> "This is the mailbox your team works today. The tool does nothing until a claim is opened; then it reads the email,
> checks it against the policy and the extracts, and tells the executive what it recommends and why."

### Coming next: the checked inbox (backend built, screen not yet)

Since T1-02 (commit `bfae226`) the server has `GET /api/inbox`. It re-runs every rule on all 30 emails from the model's
stored readings (`pilot/data/email_readings.json`, written by `pilot/scripts/read_emails.py`), with no model call, and
returns one row per email: kind, recommendation, the check that decided it and its clause, the value the email claims
(packs as read × PTS, with a note where the checked amount differs), the credit note due date (receipt + 30 days, §5.6;
only on Approve / Needs a person), and for a status query whose claim is in the register a **status answer** (register
status, credit note, days past §5.6) instead of a recommendation. The inbox screen described above does **not** use it yet:
it still lists the emails and checks one only when opened. When a screen shows these rows, this file needs a new section.
