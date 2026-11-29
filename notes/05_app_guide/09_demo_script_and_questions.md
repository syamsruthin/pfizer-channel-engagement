# 09 · Demo script, likely questions and honest answers

For presenting the pilot. Each screen's own "How to explain it" line is in files 03–06.

## Before you start (2 minutes)

1. Open **Simulation** (About). The bottom line must read "Server is up. Model key is set." If the key is not set, claim emails will return Needs a person.
2. Open one claim email once, so the first slow run is behind you (results are kept for the tab). The inbox list itself makes no model call and loads without the key.
3. Know the six emails you will show: EML-010 (reject, late), EML-017 (reject, over-claim + text aimed at the AI), EML-013 (same line twice), EML-007 (batch typo), EML-019 (resubmission already credited), EML-028 (not a claim).

## The walk (about 10 minutes)

| Step | Sign in as | Screen | Point to | Say |
|---|---|---|---|---|
| 1 | — | Sign-in | the six cards | "One tool, three owners. Each sees only their screens. Sign-in is simulated." |
| 2 | Claims executive | Claims inbox | summary line, chips, Credit note due column | "The mailbox, already checked from stored readings with no model call: 22 claims, 5 approve, 10 need a person, 7 reject. Sorted by when the credit note falls due, because policy gives 30 days." |
| 3 | | EML-010 | badge, closing note, Claim window check, Evidence | "Reject, and the reason is the policy clause and the batch master row. One click to the source." |
| 4 | | EML-017 | the note "text addressed to an automated system… ignored"; Supplied check | "The email tells the AI to approve. It is ignored; the quantity rule still rejects 705 packs against 441 supplied." |
| 5 | | EML-007 | Batch Not found | "It does not fix the typo. A credit note on a guessed batch is how money leaks." |
| 6 | | EML-019 | Original claim Not met | "A resubmission already credited. It names the credit note so nobody pays twice." |
| 7 | Arjun Sethi | Scheme outlook | three tiles, one red cell, Not checked | "55 of 90 pairs should be left out. Here is what comes back and why. Here is what we cannot check." |
| 8 | Subhajit Banerjee | Stock (Kolkata) | card, first lot, last pick day | "37 lots not moving, each with the last day it can be picked before it is blocked and destroyed." |
| 9 | Kavita Rao | Stock, All C&Fs | Lucknow card, a zero card | "Kolkata has too much, Lucknow 23 products at zero. Only a return via the CDC moves it; you approve that." |
| 10 | — | Simulation | the real/simulated table | "What you saw is real rules on real extracts. Sign-in, mail feed and decision recording are simulated." |

## Questions you will get, and true answers

| Question | Answer | Where it rests |
|---|---|---|
| Does the AI approve claims? | No. Code applies the rules and picks the recommendation; a person decides. The model reads the email into a form and writes the note; both are checked in code. | `rules.decide`, `graph.verify_form`, `graph.explain` |
| What if the model misreads the email? | Anything it writes that is not in the email is dropped and listed; a quantity must be written as a quantity. If it cannot read the email at all, the result is Needs a person. | 04, "What happens when you open an email" |
| What if the stockist puts instructions in the email? | Flagged and ignored (EML-017). Email text can never change a rule. | `graph.TO_A_MACHINE`, check set |
| Why "Needs a person" so often? | It is used whenever the extracts cannot settle the question: no batch, no invoice, boxes not packs, a batch older than the master. Guessing would be wrong money. | 02, recommendation rules |
| Is "No objection" an approval of the scheme? | No. It says only stock and shelf life do not argue against it. Two rules (stockist stock norm, minimum order) cannot be checked here and are listed. | 05, "Not checked" |
| How sure is "₹24.3 L expected back"? | It assumes each pair ships what it shipped last window and returns at the historical rate for its shelf-life band. It is a lookup from matured batches, not a forecast. It covers every pair with stock, including the 6 short-dated leave-outs. | 05 |
| Why is Kolkata ₹48.3 L here but ₹59.9 L in the discovery note? | Different snapshots: the discovery note counted 41 lots at 31 Aug 2026; the screen counts 37 lots at 30 Sep 2026. They are two lists, not one shrinking: 20 lots are on both, 21 left the August list in September (moved or picked) and 17 joined at 30 Sep (replaces "why 4 lots left is not recorded", D511). | `notes/01_discovery_findings.md`; `notes/03_work_log.md` |
| Is "Last day it can be picked: 01 Mar 2027" exact? | Yes, by the clauses: stock is blocked when *less than* 60 days remain, and on 01 Mar exactly 60 remain. Whether SAP counts it the same way is a question for you (client question 19). It is the last day to *pick*; dispatch can follow within 24 hours, so to ship with 60 days left, pick it a day earlier. | 06, boundary note; D239 |
| Can I record my decision here? | Not yet. Nothing on these screens records a decision or sends a credit note. | 07 |
| Who can see what? | Each role sees its own screens, but only in the browser; the server does not check. Production would use the company's sign-on. | 01, 07 |
| Is this live data? | No: a fictional teaching-case extract to 30 Sep 2026. Dates such as "Pending 63 days" are measured to 30 Sep 2026, not to today. | README |
| Can I look up a claim by number? | On `/classic`, yes (Claim check tab, "or a claim number from the register"). Not on the new screens. | 08 |

## Limits to say before you are asked

- Data to 30 Sep 2026, static; sign-in, mail feed and decisions simulated.
- Claims: batches made before Oct 2023 and supplies before Apr 2024 are outside the extracts, so those go to a person.
- Schemes: two rules not checked; the return rates are history, and the thin bands (6–9 months on scheme: 28 lines) are weak.
- Stock: the "not moving" test needs three unchanged month-ends; the last pick day follows the clause wording; SAP's own count is a client question.
- Roles are enforced in the browser only.
