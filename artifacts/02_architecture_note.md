# Project Sankalp: Architecture note

15 Nov 2026

One LangGraph graph serves three users. Code makes every decision and carries the evidence; the model does two jobs, reading an email and writing a note, and code checks both. A claim uses about 2,100 tokens, under 15 paise.

## The graph

The drawn version is in `02_architecture_note.pdf`. The same graph in text:

```
START -> route -+-> read_email (MODEL) -+-> reader_failed (code) -------------------------+
                |                       +-> verify_form (code) -+-> check_lines (code) ---+
                |                                               +-> not_a_claim (code) ---+
                |                                               +-> claim_status (code) --+-> explain (MODEL, checked) -> result with evidence
                +-> claim_status (code) --------------------------------------------------+
                +-> scheme (code) --------------------------------------------------------+
                +-> stock (code) ---------------------------------------------------------+
```

Conditional edges choose the view, and after an email is read choose between a claim, a status question and not a claim. All six branches end in `explain`, which writes the note. The scheme and stock branches use a template there and never reach the model. Nine nodes, two model calls.

## Code and model

If a formula can do it, the model does not. The model never chooses a recommendation.

| Step | Done by | Why |
| --- | --- | --- |
| `route` | Code | The view is a fact of the request. |
| `read_email` | Model, structured output to a fixed form | Stockist emails are free text: trade shorthand for products, tables, mixed formats. No formula reads them. |
| `verify_form` | Code | Nothing the model wrote is used unless it is found in the email. A batch, invoice or claim number must appear in the text. A quantity must be written as a quantity and sit on its batch's line. Anything else is dropped and shown. |
| `check_lines`, `claim_status` | Code | Every claim rule has a number in it: the 90-day window, the 7-day transit limit, packs supplied against packs claimed, earlier claims on the batch. Windows, sums and joins. |
| `decide` | Code | Approve, reject or refer moves money. Any failed rule rejects; anything unsettled goes to a person. |
| `scheme`, `stock` | Code, no model at all | Stock on hand, shelf-life share, a return-rate lookup from past claims, free goods against the cap. All arithmetic. |
| `explain` | Model, guarded | A two-sentence note for the claims executive. Code replaces it with a template if it contains a number that is not in the facts or contradicts the recommendation. |
| The decision | A named person | Credit notes, scheme circulars and stock returns stay with their owners. |

Every policy number lives in `config.py` with its clause. None appears in a prompt.

## Lookups and the data each reads

There is no tool loop: every lookup a rule needs is known in advance, so each is a plain function in `agent/data.py`. Each returns the file and row numbers it used, which is the evidence shown on screen. The files are loaded once into memory; no CSV is ever put in a prompt.

| Lookup | File (rows) | Used for |
| --- | --- | --- |
| `stockist`, `stockists_named` | `stockist_master.csv` (156) | Who is claiming; names shared by more than one stockist |
| `batch`, `sku` | `batch_master.csv` (663), `sku_master.csv` (36) | True product, expiry date, shelf life, price to stockist |
| `supplied`, `invoice_lines` | `primary_sales.csv` (93,063) | Packs invoiced to this stockist on this batch; the invoice quoted; scheme volumes |
| `earlier_claims`, `claim` | `expiry_claims.csv` (4,503) | Duplicates, packs already claimed, a resubmission's original, days waiting |
| Stock snapshots | `cnf_stock_snapshot.csv` (5,015) | Lots that are not moving, products at zero, spare stock elsewhere |
| `emails` | `claim_emails.csv` (30) | The claims mailbox extract |

## Failure handling

A failure never produces a guess. It produces "needs a person" or "not found", with the reason.

| What goes wrong | What the system does |
| --- | --- |
| The model cannot read the email (no key, timeout, unusable output) | `reader_failed`: NEEDS A PERSON, nothing checked, the reason shown. |
| The model writes a batch, quantity or invoice that is not in the email | The field is dropped and listed on screen; that line goes to a person. |
| The model's note contains a number not in the facts, or contradicts the result | The note is replaced by a template built from the checks. The screen says which wrote it. |
| The model is down when the note is due | The recommendation stands; the template note is used. |
| A batch, invoice or claim is not in the extracts | NOT FOUND, or NEEDS A PERSON where an older record could exist (batches made before October 2023, sales before April 2024). |
| The email contains text addressed to an AI, or says checks may be skipped | Flagged by the model and by a word pattern in code, reported, and ignored. Every rule still runs. |
| The sender's name matches more than one stockist, or the invoice is from another C&F | No stockist is assumed; a person resolves it. |
| The quantity is in boxes, not packs | Not converted; a person confirms the pack count. |

Known limits, stated in the README: a pack size written like a quantity ("10 strips each") can be read as the claimed quantity, and the resubmission path relies on the model labelling the email as one.

Accuracy is checked three ways: 89 automated tests on the rules and the graph, which need no model; a check set of 20 real records with answers agreed by hand, 20 of 20 matched on a live run on 15 Nov 2026 with no wrong approval; and file and row evidence on every figure.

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
- **Why it is cheap:** two short calls on a small model, no tool loop, no document in the prompt beyond the 36-line product list, and no model at all in two of the three views.

## Around the graph

The pilot is presented as a simulated working day so the panel sees a user deciding, not a form. The rules, evidence and graph are real; the parts a client system would supply are simulated and labelled.

| Part | What it is | Real or simulated |
| --- | --- | --- |
| Interface | React pages built into static files, served beside the FastAPI function on Vercel (Mumbai). Inbox, claim review, decision log, scheme grid, stock board. | Real |
| Sign-in | A list of demo users from the case, one tap, no password. Each lands on their own screen. | Simulated; not access control |
| Inbox | The model's reading of the 30 emails is stored once; the rules re-run on it in code each time, with no model call. "Read again, live" runs the full graph. | Real rules on stored readings |
| Decisions | Approve, reject or refer, with a reason on any override. Kept in the browser and attached to the run's trace. | Simulated storage; no database |
| Tracing | LangSmith records every run: a run per node, both model calls with tokens, the user, the decision; cost once a price entry is set. Production would self-host it (Enterprise) or mask email bodies before sending. | Real |

**Build status on 15 Nov 2026:** the graph, rules, tests and check set above are built and measured. The React interface, demo sign-in and LangSmith tracing are designed and not yet built; today's interface is one plain HTML page.

Choices not taken, and why:

- **No tool loop, parallel nodes or `interrupt()`.** No lookup depends on the model's last answer, the checks are quick joins on one line, and the person decides outside the graph because the host is stateless.
- **No forecasting or trained model.** Expected returns come from a lookup table of past return rates by shelf life and scheme, shown with its sample sizes.
- **No retrieval or vector store.** Lookups are exact keys; the policy numbers are in code.
- **No database or writes to client systems.** A pilot on static extracts to 30 Sep 2026.

For production the client would need to provide a mailbox feed, nightly invoice and stock data, single sign-on, a store for decisions with second approval, and a model provider under contract.
