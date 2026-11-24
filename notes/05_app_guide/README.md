# The Sankalp pilot, screen by screen: how to use it, read it and explain it

Written 16 Nov 2026 from the code as committed at `eae3595` (`pilot/web/src/*`, `pilot/agent/*`, `pilot/config.py`).
Re-checked the same day against `102c050` (T1-02) plus the uncommitted stock changes D239 and D260: see
"Changes since the guide was written" at the end.
It covers every screen, every label, every badge and every number in the pilot, what each one means, how it is worked
out, and how to explain it to a client. Paths are from the repository root.

- Live: https://pfizer-channel-engagement.vercel.app (opens the React app at `/app/`)
- Local: `cd pilot && uvicorn app:app --reload`, then http://127.0.0.1:8000
- The data is the fictional teaching-case extract, to **30 Sep 2026**. Nothing on any screen is live data.

## The one sentence to say first

> "The tool recommends; a named person decides. Code applies the client's own policy clauses to the client's own
> extracts, and every figure on screen opens to the file and row it came from. The model only reads the email and
> writes the closing note, and both are checked in code."

## Reading order

| # | File | Screen | Who uses it |
|---|---|---|---|
| 01 | [01_sign_in_menu_and_roles.md](01_sign_in_menu_and_roles.md) | Sign-in, top bar, menu, Switch user, role gating | everyone |
| 02 | [02_reading_any_screen.md](02_reading_any_screen.md) | Shared pieces: badges and colours, money and date formats, the Evidence drawer, the cost line, loading and error boxes | everyone: read before the screens |
| 03 | [03_claims_inbox.md](03_claims_inbox.md) | Claims inbox (`#/claims`) | claims executive, Controller, CFO |
| 04 | [04_claim_review.md](04_claim_review.md) | One claim email, checked (`#/claims/EML-…`): every check, every outcome, every special case | claims executive, Controller, CFO |
| 05 | [05_scheme_outlook.md](05_scheme_outlook.md) | Scheme outlook (`#/schemes`): the three headline figures, the grid, cell detail, "not checked", return rates | National Sales Manager, CFO |
| 06 | [06_stock_at_risk.md](06_stock_at_risk.md) | Stock at risk (`#/stock`): C&F chips and cards, lots not moving, products at zero | Regional Distribution Manager, Head of Supply Chain, CFO |
| 07 | [07_about_page.md](07_about_page.md) | Simulation / About (`#/about`): what is real and what is simulated, server check | everyone |
| 08 | [08_classic_page.md](08_classic_page.md) | The older one-page version (`/classic`) and what it can do that the new screens cannot | presenter, fallback |
| 09 | [09_demo_script_and_questions.md](09_demo_script_and_questions.md) | How to walk a client through it, what to say on each screen, likely questions and true answers, limits to admit | presenter |

If you have ten minutes: this README, then 02, then the "How to read it in one minute" box at the top of 04, 05 and 06.

## The map of the app

```
Sign in (pick a demo person)
  └─ Top bar:  Sankalp · [menu: Claims | Schemes | Stock, only the ones this role sees] · Simulation · name, role · Switch user
       ├─ Claims  → Claims inbox (30 emails) → one email → Claim review (recommendation, checks, evidence)
       ├─ Schemes → Scheme outlook (3 figures, product × C&F grid, cell detail, not checked, return rates)
       ├─ Stock   → Stock at risk (C&F chips, one card per C&F, lots not moving, products at zero)
       └─ Simulation → About (real vs simulated, roles, server status)
/classic → the older single page: three tabs, and a claim-number lookup the new screens do not have
```

## Words used on every screen

| Word on screen | Meaning |
|---|---|
| **Recommended** / a badge | What the code's rules say. It is never a decision. |
| **Decision owner** | The named role at the client who decides. The tool never records a decision ("Recording a decision is not part of this screen yet"). |
| **C&F** | Carrying and Forwarding agent: one of the six warehouses that bill stockists. Codes CF-N01 Gurugram, CF-N02 Lucknow, CF-E01 Kolkata, CF-W01 Bhiwandi, CF-S01 Chennai, CF-S02 Hyderabad (`pilot/web/src/words.ts`). |
| **Stockist** | The wholesaler the company invoices; the one who sends claims. Codes STK…. |
| **SKU / product** | One product in one pack (codes PFL….). 36 products in `sku_master.csv`. |
| **Batch / lot** | One manufacturing run of a product, with one expiry date (`batch_master.csv`). |
| **Pack** | The unit everything is counted in (a strip, bottle or tube). Never boxes or cartons. |
| **PTS** | Price to stockist: the price the company bills the stockist. Every rupee value in the tool is packs × PTS. |
| **Clause** (small grey tag, e.g. `CO-POL-014 §5.2`) | The policy or contract clause the line is checked against. CO-POL-014 = Trade Terms, Schemes and Returns Policy v4.2; SC-AGR-CF-003 = C&F Agency Agreement. Every policy number lives in `pilot/config.py` with its clause. |
| **Simulation** (link, top bar) | Opens the About page. Sign-in, mail arrival and decision storage are simulated; rules, evidence and the graph are real. |

For pharma terms in depth, see `notes/04_domain_onboarding/03_glossary.md`.

## Source of each statement in this guide

| What | Where it comes from |
|---|---|
| Screen text, labels, order, colours | `pilot/web/src/*.tsx`, `words.ts`, `format.ts`, `components.tsx` |
| What each recommendation means and how it is worked out | `pilot/agent/rules.py` (claims), `pilot/agent/views.py` (scheme, stock), `pilot/agent/graph.py` (routing, email reading, closing note) |
| Every threshold (90 days, 60%, 3%, 2 months …) | `pilot/config.py` and the clause beside it |
| Worked examples for claims | `pilot/checks/check_set.csv` (20 hand-agreed answers) |
| Scheme and stock figures | the pilot's views run on 16 Nov 2026; headline figures checked by the verifier on 15 Nov (`notes/03_work_log.md`, "55 of 90 pairs…") and the rest on 16 Nov (see `notes/03_work_log.md`, 16 Nov entry "App guide") |

Not covered: how the code is built or deployed (see `pilot/AGENTS.md`, `pilot/README.md`) and the business case
(see `notes/01_discovery_findings.md`).

## Changes since the guide was written (re-checked 16 Nov 2026 against `102c050` + uncommitted D239/D260)

| Change | On a screen today? | Where the guide covers it |
|---|---|---|
| Stock: "Blocked from" → "Last day it can be picked", same date (D239) | Yes: Stock, classic | 06, 08, 09 |
| Stock: the 60-day clauses beside the date; expiry in the evidence (D260) | Yes: Stock, classic | 06, 08 |
| Claims: boxes, cartons or cases count as "not in packs" only when a number is written before them ("43 boxes"), not "the cartons are sealed" (T1-02, `graph.OUTER_COUNT`) | Yes: claim review | 04, "Supplied to this stockist" |
| Claims: the Value check's evidence carries the value as a number (`value inr`), and each result carries line and email totals (T1-02) | Only the drawer's extra "value inr" line | 04, "Value" |
| New `GET /api/inbox`: all 30 emails re-checked from stored model readings (`pilot/data/email_readings.json`), no model call, one trace; each row with recommendation, deciding check, claimed value, credit-note due date, and for a status query found in the register a status answer instead of a recommendation (T1-02, `pilot/agent/inbox.py`) | **No.** The inbox screen still lists emails from `/api/emails` and runs each one live when opened. *Replaced by the 24 Nov 2026 table below: T1-04 put the inbox on `/api/inbox`* | Not described screen by screen until a screen uses it; the backend is summarised in 03, "Coming next" |
| New closing-note source "template (asked for, no model call)" | No (only `/api/inbox` uses it) | 02, cost line |

Nothing else under `pilot/web/src` changed, so 01, 05 and 07 stand as written.

## Changes re-checked 24 Nov 2026 (against `de16de5`, the latest pilot code, live on Vercel)

| Change | On a screen today? | Where the guide covers it |
|---|---|---|
| T1-04 (`e4d5293`): the Claims inbox runs on `GET /api/inbox`: tabs "Claims 22" / "Status queries and other 8", a server-side summary, recommendation chips, a filter that no longer searches email bodies, sort by credit note due, columns Value, Recommended, Why, Credit note due; cards on a phone. **Replaces the row above** that said no screen used `/api/inbox` | Yes: Claims inbox | 03, rewritten; the old description kept under "Replaced" |
| The review's ‹ › pager follows the inbox order (T1-04) | Yes: claim review | 04 |
| Screen error boundary: "This screen hit an error." card instead of a blank page (`abd2764`) | Only if a screen breaks | 02 |
| Sign-in returns to a deep-linked screen; Switch user starts clean (`4aa65ce`) | Yes | 01 already says so |
| Claim window by claim type (D320–D329, `de16de5`) | Yes: claim review | 04 already covers it; 04 now also notes EML-020's Why column |
| Light theme only (D312) | Yes | Not a content change |

Not checked: the rendered pages were read from the code and the live API, not inspected by eye on 24 Nov 2026.
