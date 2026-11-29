# 08 · The classic page (`/classic`)

Code: `pilot/public/classic.html`, `pilot/public/app.js`. Reached at `/classic`, which redirects to `/classic.html` (D229).
It is the first, plain-JavaScript version of the pilot, kept while the React screens settle. No sign-in and no roles.
The same API and the same graph answer it, so **every recommendation and figure is the same** as on the new screens.

## Layout

Title "Project Sankalp pilot" and the line: "Static extracts to 30 Sep 2026. The tool recommends; the named owner decides. Every figure shows its file and rows."
Three tab buttons: **Claim check · Scheme outlook · Stock at risk**. Switching tab clears the result.

### Claim check tab

- **"Email from the claims mailbox"**: a drop-down of all 30 emails ("EML-010 · sender · subject"); the email body and
  "Received … · mailbox code …" show under it.
- **"or a claim number from the register"**: type a claim number (e.g. CLM-2607-02627). If filled, it is used instead of
  the email. **This register lookup is not on the new screens**; it is the way to show `claim_status` directly.
- **Check claim** runs it.
- Result: a coloured card with the recommendation in capitals, "Decision owner: …", the closing note, and
  "Note written by: … · N model call(s), N tokens, N s". Then "Source: … · claim date …", the notes, and for each line a
  heading "Line 1: SKU · batch · qty [tag]" and a **table: Check | Result | What was found (+ evidence rows) | Rule**.
  Check names are the raw codes (`party`, `batch`, `window`, `quantity`, `repeat`, `invoice`, `ledger`, `value`,
  `original`, `settlement`); see 04 for what each means. Every check is shown; none is folded.

### Scheme outlook tab

- **C&F** drop-down: "All six" or one C&F. (The new screen always shows all six.) **Show scheme outlook**.
- Result: headline "55 of 90 product and C&F pairs: LEAVE OUT" (for All six), three figures in full rupees ("INR 24,30,719
  expected back across every pair with stock, including those to leave out for short shelf life", "INR 18,80,655 of that,
  above the off-scheme rate (an association; on the low side)" (said "because of the scheme" until 29 Nov 2026, D503); under the return-rate table: "The pilot uses these rates only for the expected-back figures, which are therefore on the low side; no leave-out depends on them." (D506), "2.82% free goods last quarter (cap 3%)"), "Not checked by this tool", then a **long table**
  C&F | Product (Tier) | Recommendation | Why (+ evidence) | Rule, one row per pair, then the return-rate table.

### Stock at risk tab

- **C&F** drop-down, preset to CF-E01 Kolkata (one C&F at a time; no "all"). **Show stock at risk**.
- Result (lots listed soonest last pick day first): "CF-E01 Kolkata: 37 lots not moving, 7 of 36 products at zero", figures (stock at PTS, months of cover, in lots
  not moving), a table of lots (Product | Batch | Packs + value | Last pick day (with the 60-day clauses under it) | Action | Why | Rule), and a table of products at zero.
- An unknown code shows NOT FOUND.

## When to use it

- To show a register claim by number (`CLM-…`), which the new screens cannot do.
- As a fallback if the React app fails to load.
- To show every check in one table, including the met ones, for a reviewer who wants it all at once.

Errors show as "Error: … Nothing was decided. Check /api/health."
