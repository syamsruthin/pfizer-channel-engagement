# Project Sankalp: Architecture note (short version)

15 Nov 2026; short version 19 Nov 2026 · last modified 29 Nov 2026. The full note, with the lookups, failure handling, cost basis and production design, is `artifacts/02_architecture_note.md`.

One LangGraph graph serves three users. Code works out every recommendation and carries the evidence. The model does two jobs, reading an email and writing a note, and code checks both. A named person makes the decision. Live at https://pfizer-channel-engagement.vercel.app.

## The graph

Drawn from `pilot/agent/graph.py`: 10 nodes and 3 routing functions, all code.

![LangGraph workflow: 10 nodes, 3 routing functions, at most 2 model calls](diagrams/langgraph_graph.svg)

<details><summary>Text version of the graph</summary>

```
START -(route)-+-> read_email (MODEL) -------+-(after_read)-+-> reader_failed ------------------------------+
               +-> use_stored_form (code) ---+              +-> verify_form -(after_form)-+-> check_lines --+
               |                                                                          +-> claim_status -+
               |                                                                          +-> not_a_claim --+
               +-> claim_status, scheme, stock, not_a_claim (code) -----------------------------------------+-> explain -> END
```

</details>

- **`route`** picks the view: an email, a register claim, scheme or stock. An inbox row takes its stored reading instead of a model call.
- **`verify_form`** uses nothing the model wrote unless it is found in the email. A batch, invoice or claim number must appear in the text, and a quantity must sit on its batch's line.
- **`check_lines` and `claim_status`** apply every numbered rule: the 90-day window, the 7-day transit limit, packs supplied against packs claimed, and earlier claims. Inside them, the function `rules.decide` turns the checks into APPROVE, REJECT or NEEDS A PERSON.
- **`explain`** writes a two-sentence note. Code replaces it with a template if it adds a number, contradicts the result or says the claim was decided. Scheme, stock and inbox rows always get the template.

## Rules that hold the design

- If a formula can do it, the model does not. Every policy number lives in `pilot/config.py` with its clause.
- Every figure on screen carries its file and row numbers.
- A failure never produces a guess. It produces NEEDS A PERSON or NOT FOUND, with the reason. This covers a failed read, a field not in the email, an unclear quantity, a missing record, and a name shared by two stockists.
- Text in an email aimed at the model is flagged and ignored, and every rule still runs.

## Accuracy and cost

- **Tests:** 229 on the rules, the graph and the API, plus 63 on the interface. None needs a model key.
- **Check set:** 20 records agreed by hand (6 REJECT, 9 NEEDS A PERSON, 1 NOT FOUND, 3 NOT A CLAIM, 1 APPROVE). With the model the result was 20 of 20, on 15 and 16 Nov, before the stored-reading change. The deployed code gives 20 of 20 with no model call. There was no wrong approval either time. "Matched" scores the final recommendation only. 10 of the 20 answers were agreed only in the same work that built the rules, and 10 independently, so this is a pilot check, not a reliability figure.
- **Cost:** an email is 2 model calls and about 2,100 tokens on average; a claim email costs about 12 paise. Scheme and stock make no model call. At 150 to 193 claims a month, the model bill is about ₹18 to ₹23 a month.

## Built today

On 19 Nov 2026 these are built and live on Vercel (Mumbai): the graph, rules, tests and check set; the React interface (claims inbox, claim review, scheme grid, stock board); and the inbox on stored readings, with no model call. The demo sign-in is a simulation, not access control. Tracing (LangSmith) is on when a key is set. Recording a decision, the decision log and second approval are designed, not built.

## Path to production

Designed, not built. The full note has the drawing, the reasons and the client's open decisions.

| Layer | On AWS, in Mumbai (ap-south-1) |
| --- | --- |
| Web and sign-in | CloudFront and WAF; Cognito single sign-on with the client's identity provider; roles as Cognito groups, with the mapping from the client's groups still to be designed |
| API and workers | ECS Fargate: a FastAPI service, and LangGraph workers fed by an SQS queue with a dead-letter queue to a person |
| Data and memory | Aurora PostgreSQL holds cases, decisions, an insert-only audit log and LangGraph checkpoints. ElastiCache for Valkey caches counts and budgets. S3 holds files, with Object Lock for audit. |
| Model | Bedrock over a private endpoint, with an India-only profile (Claude Sonnet 5, Opus 5 or Haiku 4.5, routing confirmed at start-up) unless the client allows global routing |
| Operations | CloudWatch, CloudTrail, traces, Secrets Manager and KMS; backups copied to Hyderabad (ap-south-2) |

**Next:** foundation, the claims workplace (recorded decisions, second approval, the 30-day clock), live feeds, the scheme planner and stock board, rollout. **Not taken, on purpose:** a tool loop, a vector store, a trained model, automatic approval of any claim.
