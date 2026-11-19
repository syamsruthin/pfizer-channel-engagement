# Project Sankalp: Architecture note

15 Nov 2026; graph and build status updated 17 Nov 2026

One LangGraph graph serves three users. Code works out every recommendation and carries the evidence; the model does two jobs, reading an email and writing a note, and code checks both. A named person makes the decision. A claim from an email uses about 2,100 tokens, under 12 paise of model cost on average.

## The graph

Drawn from `pilot/agent/graph.py` as it stands. Names in brackets on an arrow are the conditional edges.

```
START -(route)-+-> read_email (MODEL) -------+-(after_read)-+-> reader_failed (code) ------------------------------+
               +-> use_stored_form (code) ---+              +-> verify_form (code) -(after_form)-+-> check_lines --+
               |                                                                                 +-> claim_status -+
               |                                                                                 +-> not_a_claim --+
               +-> claim_status (code) ----------------------------------------------------------------------------+-> explain -> END
               +-> scheme (code) ----------------------------------------------------------------------------------+
               +-> stock (code) -----------------------------------------------------------------------------------+
               +-> not_a_claim (code), for a request with no known view -------------------------------------------+

explain:  claim and email results (every outcome) -> MODEL writes the note; code checks it and falls back to a template
          scheme, stock and inbox-row results      -> template only; the model is never called
```

- **Ten nodes:** `read_email`, `use_stored_form`, `verify_form`, `check_lines`, `claim_status`, `not_a_claim`, `reader_failed`, `scheme`, `stock`, `explain`.
- **`use_stored_form`** takes the model's earlier reading of an email, stored once in `pilot/data/email_readings.json`, in place of `read_email`. The same checks follow, so the inbox re-checks all 30 emails in code with no model call.
- **Three routing functions, all code** (`after_read` is attached to both readers, so the code registers four conditional edges): `route` picks the view, or the stored reading; `after_read` sends a failed read to a person; `after_form` chooses between a claim, a status question and not a claim.
- **Every path ends in the `explain` node, but not every path calls the model.** Model calls per run: two for an email read live, one for a claim from the register, none for an inbox row on its stored reading, none for scheme or stock.
- **The recommendation is not a node.** It is the function `rules.decide`, called inside `check_lines` and `claim_status`.

## Code and model

If a formula can do it, the model does not. The model never chooses a recommendation.

| Step | Done by | Why |
| --- | --- | --- |
| `route` | Code | The view is a fact of the request. |
| `read_email` | Model, structured output to a fixed form | Stockist emails are free text: trade shorthand for products, tables, mixed formats. No formula reads them. |
| `use_stored_form` | Code | The inbox uses the reading stored for each email, so listing 30 emails costs no model call. It goes through the same `verify_form` checks as a live reading. |
| `verify_form` | Code | Nothing the model wrote is used unless it is found in the email. A batch, invoice or claim number must appear in the text. A quantity must be written as a quantity and sit on its batch's line. Anything else is dropped and shown. |
| `check_lines`, `claim_status` | Code | Every claim rule has a number in it: the 90-day window, the 7-day transit limit, packs supplied against packs claimed, earlier claims on the batch. Windows, sums and joins. |
| `rules.decide` (a function inside the two steps above, not a node) | Code | It turns the checks into a recommendation: APPROVE, REJECT or NEEDS A PERSON. Any failed rule rejects; anything unsettled goes to a person. |
| `scheme`, `stock` | Code, no model at all | Stock on hand, shelf-life share, a return-rate lookup from past claims, free goods against the cap. All arithmetic. |
| `explain` | Model for a claim or email result, guarded; template for scheme, stock and inbox rows | A two-sentence note for the claims executive. Code replaces it with a template if it contains a number that is not in the facts, contradicts the recommendation, or says the claim has been decided. |
| The decision | A named person | Credit notes, scheme circulars and stock returns stay with their owners. A recommendation is not a credit note and posts nothing. |

Every policy number lives in `pilot/config.py` with its clause. None appears in a prompt.

## Lookups and the data each reads

The pilot reads cleaned copies of the extracts in `pilot/data/`, written by `pilot/scripts/prepare_data.py` from the raw files in `data-pack/data/`, which are never edited; row counts below are of the cleaned copies. File paths in this note are from the root of the project repository. There is no tool loop: every lookup a rule needs is known in advance, so each is a plain function in `pilot/agent/data.py`. Each returns the file and row numbers it used, which is the evidence shown on screen. The files are loaded once into memory; no CSV is ever put in a prompt.

| Lookup | File (rows) | Used for |
| --- | --- | --- |
| `stockist`, `stockists_named` | `stockist_master.csv` (156) | Who is claiming; names shared by more than one stockist |
| `batch`, `sku` | `batch_master.csv` (663), `sku_master.csv` (36) | True product, expiry date, shelf life, price to stockist |
| `supplied`, `invoice_lines` | `primary_sales.csv` (93,063) | Packs invoiced to this stockist on this batch; the invoice quoted; scheme volumes |
| `earlier_claims`, `claim` | `expiry_claims.csv` (4,503) | Duplicates, packs already claimed, a resubmission's original, days waiting |
| Stock snapshots | `cnf_stock_snapshot.csv` (5,015) | Lots that are not moving, products at zero, spare stock elsewhere |
| `emails` | `claim_emails.csv` (30) | The claims mailbox extract |
| `readings` | `email_readings.json` (30) | The model's stored reading of each mailbox email, for the inbox |

## Failure handling

A failure never produces a guess. It produces "needs a person" or "not found", with the reason.

| What goes wrong | What the system does |
| --- | --- |
| The model cannot read the email (no key, timeout, unusable output) | `reader_failed`: NEEDS A PERSON, nothing checked, the reason shown. |
| The model writes a batch, quantity or invoice that is not in the email | The field is dropped and listed on screen; that line goes to a person. |
| The email is unclear or contradicts itself (two numbers beside a unit, a quantity not on its batch's line, the same line twice) | The tool does not choose. The value is not used, the reason is shown, and the line goes to a person. |
| The model's note contains a number not in the facts, contradicts the result, or says the claim is decided | The note is replaced by a template built from the checks. The screen says which wrote it. |
| The model is down when the note is due | The recommendation stands; the template note is used. |
| A batch, invoice or claim is not in the extracts | NOT FOUND, or NEEDS A PERSON where an older record could exist (batches made before October 2023, sales before April 2024). |
| The email contains text addressed to an AI, or says checks may be skipped | Flagged by the model and by a word pattern in code, reported, and ignored. Every rule still runs. |
| The sender's name matches more than one stockist, or the invoice is from another C&F | No stockist is assumed; a person resolves it. |
| The quantity is in boxes, not packs | Not converted; a person confirms the pack count. |

Known limits, stated in the README: a pack size written like a quantity ("10 strips each") can be read as the claimed quantity, and the resubmission path relies on the model labelling the email as one.

## Accuracy: what has been measured

- **Automated tests:** 196 on the rules, the graph and the API, with the model replaced by a fake, so they need no key; 54 on the interface (17 Nov 2026, deployed commit `de16de5`).
- **Check set:** 20 case records, 18 emails from the case's claims mailbox and 2 claims from the register. The expected answers are 6 REJECT, 9 NEEDS A PERSON, 1 NOT FOUND, 3 NOT A CLAIM and 1 APPROVE. Each answer was agreed by hand from the source rows and is in `pilot/checks/check_set.csv` with its reason; 3 of the 20 have been re-agreed by an independent check.
- **Result:** 20 of 20 with the model on 15 and 16 Nov 2026, with no wrong approval. "Matched" means the final recommendation equals the hand answer; it does not score each field the model read. The model was `openai/gpt-4o-mini` at temperature 0; that name is not a dated version, so the provider can change what it serves. Those runs came before the stored-reading change; on the code as deployed, the check set gives 20 of 20 with no model call: the 18 emails from their stored readings, the 2 register claims from the register (17 Nov 2026, commit `de16de5`).
- **File and row evidence** on every figure, so a person can check any result.

What this does not show. Twenty records are a pilot check, not a reliability figure. The same records were used while the rules were built, 17 of the hand answers were agreed in that same work, the set holds one approval, and awkward records were chosen on purpose, so it says little about the ordinary claim. The other 12 mailbox emails have no hand answer. A larger labelled set, field-level scoring, and wrong approvals counted apart from wrong rejections and referrals are proposed, not done; the plan is in `artifacts/03_controls_validation_and_readiness.md`.

## Cost per run

| Run | Model calls | Tokens | Time | Model cost |
| --- | --- | --- | --- | --- |
| Claim from an email | 2 | 2,131 mean, 3,312 largest | 3.3 s mean | Under $0.0013 mean, under $0.0020 largest |
| Claim from the register | 1 | Fewer; one note only | Not measured separately | Lower than an email |
| Scheme outlook, all six C&Fs | 0 | 0 | 0.8 s | Nil |
| Stock at risk, one C&F | 0 | 0 | 0.5 s | Nil |

- **Basis:** all 30 mailbox emails, run on 14 Nov 2026; scheme and stock timed locally on 15 Nov 2026. Model `openai/gpt-4o-mini` through OpenRouter at $0.15 per million input tokens and $0.60 per million output ([listing](https://openrouter.ai/openai/gpt-4o-mini), read 15 Nov 2026).
- **The cost column is an upper bound:** it prices every token at the output rate, because the run recorded total tokens only. At an assumed ₹90 to the dollar the mean is under 12 paise a claim.
- **At about 150 claims a month** (4,503 claims in 30 months) the model bill is under ₹20 a month. Cost is not a constraint on this design; the constraint is accuracy.
- **What these figures are not:** the cost is the model bill alone, not the cost of running the application, and the times are single runs on the pilot's data, local or on the pilot host, not a service level.
- **Why it is cheap:** two short calls on a small model, no tool loop, no document in the prompt beyond the 36-line product list, and no model at all in two of the three views.

## Around the graph

The pilot is presented as a simulated working day so the panel sees a user at work, not a form. The rules, evidence and graph are real; the parts a client system would supply are simulated and labelled.

| Part | What it is | Status on 17 Nov 2026 |
| --- | --- | --- |
| Interface | React pages built into static files, served beside the FastAPI function on Vercel (Mumbai). Claims inbox, claim review, scheme grid, stock board. | Built, tested and live |
| Sign-in | A list of demo users from the case, one tap, no password. Each lands on their own screen. | Live as a simulation; it is not access control |
| Inbox | The 30 mailbox emails in one request, each re-checked in code from its stored reading, with no model call. The server adds the counts and the claimed total. Opening one runs the full graph live, with the model. | Built and live |
| Decisions | The screen shows the recommendation and the decision owner. Recording approve, reject or refer, a reason on any override, and a decision log for the Controller are designed. | Not built |
| Tracing | LangSmith records every run: a run per node, both model calls with tokens, and the demo user. Production would self-host it (Enterprise) or mask email bodies before sending. | Built; on only when a key is set |

**Build status on 17 Nov 2026:** the graph, rules, tests, check set, React interface, demo sign-in, the inbox on stored readings and tracing are built and live at https://pfizer-channel-engagement.vercel.app. Recording a decision and the decision log are designed and not built. No database, no real sign-in and no write to any client system exist.

## Who decides, and what is recorded

Built today: every result names its decision owner and says it is a recommendation. The tool raises no credit note and changes no record. Designed for the next slices and for production, to be confirmed with the client:

- **Who:** the Commercial Finance claims executive approves, rejects or refers a claim. A claim with no invoice also needs the Area Manager's written approval (policy §5.4).
- **Override:** a decision that differs from the recommendation needs a written reason.
- **Second approval:** an override, or a claim above a value limit the client sets, waits for a second person who is not the one who decided.
- **Record:** the recommendation, its evidence, the decision, the person, the time and the rule version are stored together. Rows are added, never edited; a changed decision is a new row.
- **No double payment:** the earlier-claim check runs on every claim today. In production it must run again inside the step that records an approval, so two approvals cannot use the same packs.

Choices not taken, and why:

- **No tool loop, parallel nodes or `interrupt()`.** No lookup depends on the model's last answer, the checks are quick joins on one line, and the person decides outside the graph because the host is stateless.
- **No forecasting or trained model.** Expected returns come from a lookup table of past return rates by shelf life and scheme, shown with its sample sizes.
- **No retrieval or vector store.** Lookups are exact keys; the policy numbers are in code.
- **No database or writes to client systems.** A pilot on static extracts to 30 Sep 2026.

For production the client would need to provide a mailbox feed, nightly invoice and stock data, single sign-on, a store for decisions with second approval, and a model provider under contract. The full list of production requirements, none of them built, is in `artifacts/03_controls_validation_and_readiness.md`.
