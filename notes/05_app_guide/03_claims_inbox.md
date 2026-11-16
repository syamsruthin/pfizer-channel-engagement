# 03 · Claims inbox (`#/claims`)

Code: `pilot/web/src/Claims.tsx`. Data: `GET /api/emails` → the 30 messages of `claim_emails.csv`.
Seen by: Claims executive, Neha Bansal (Controller), Rohan Mehta (CFO).

## How to read it in one minute

This is the claims mailbox as the executive would see it each morning. Nothing has been checked yet on this screen.
Open an email to run the checks on it. The mail feed is **simulated**: the 30 emails in the extract stand in for mail as it arrives.

## Every element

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

## What the 30 emails are (so you can pick good examples)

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

## How to explain it

> "This is the mailbox your team works today. The tool does nothing until a claim is opened; then it reads the email,
> checks it against the policy and the extracts, and tells the executive what it recommends and why."

## Coming next: the checked inbox (backend built, screen not yet)

Since T1-02 (commit `bfae226`) the server has `GET /api/inbox`. It re-runs every rule on all 30 emails from the model's
stored readings (`pilot/data/email_readings.json`, written by `pilot/scripts/read_emails.py`), with no model call, and
returns one row per email: kind, recommendation, the check that decided it and its clause, the value the email claims
(packs as read × PTS, with a note where the checked amount differs), the credit note due date (receipt + 30 days, §5.6;
only on Approve / Needs a person), and for a status query whose claim is in the register a **status answer** (register
status, credit note, days past §5.6) instead of a recommendation. The inbox screen described above does **not** use it yet:
it still lists the emails and checks one only when opened. When a screen shows these rows, this file needs a new section.
