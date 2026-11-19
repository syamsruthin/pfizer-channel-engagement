# 02. Target architecture

> Reference only. This describes a real production system, which is not being built. Use it for
> the architecture note's "path to production". The plan to build from is
> [07_production_simulation_plan.md](07_production_simulation_plan.md).

## 1. Principles

Carried over from the pilot:

1. Code decides. The model reads and explains.
2. Nothing the model writes is used until it is found in the source.
3. Every figure links to its source rows or its clause.
4. "Needs a person" beats a guess.

Added for production:

5. **The decision is the record.** The system stores what was recommended, on what evidence,
   who decided, and why, and can replay it.
6. **Everything is dated.** Rules, policy numbers, data loads, prompts and models have versions,
   and a result names the versions it used.
7. **The interface never waits for the model.** Reading runs in the background; people open
   work that is already prepared.
8. **A modular monolith, not services.** One deployable, clear modules, one database. The team
   and the load are small.

## 2. Shape

```
  Claims mailbox ──┐                                        ┌── Web app (React, TypeScript)
  ERP: invoices,   │   ┌───────────┐    ┌──────────────┐    │    queue · claim review ·
  batches, stock ──┼──▶│ Ingestion │───▶│  PostgreSQL  │◀──▶│    scheme planner · stock board
  Policy admin  ───┘   │  + loads  │    │  (record of  │    └──────────▲──────────────────
                       └─────┬─────┘    │  truth)      │               │ HTTPS, SSO session
                             │          └──────▲───────┘        ┌──────┴───────┐
                             ▼                 │                │  API         │
                       ┌───────────┐    ┌──────┴───────┐        │  (FastAPI)   │
                       │  Job queue│───▶│   Workers    │◀───────│  auth, RBAC, │
                       └───────────┘    │  read email  │        │  validation  │
                                        │  run rules   │        └──────────────┘
                                        │  write note  │
                                        └──────┬───────┘
                                               ▼
                                        ┌──────────────┐   Object store: raw emails,
                                        │ Model gateway│   attachments, load files
                                        └──────────────┘   Telemetry: logs, traces, metrics
```

## 3. Modules

| Module | Responsibility | Comes from |
|---|---|---|
| `domain/rules` | The claim rules as pure functions over a repository interface. | `agent/rules.py`, nearly unchanged |
| `domain/schemes`, `domain/stock` | Scheme outlook and stock-at-risk calculations, taking an as-of date. | `agent/views.py` |
| `domain/policy` | Effective-dated policy values and clauses. | `config.py`, moved to a versioned table |
| `extraction` | Read an email into a form, verify it against the text. | `graph.read_email`, `graph.verify_form` and the text helpers |
| `workflow` | Case states, assignment, maker-checker, the 30-day clock. | New |
| `ingestion` | Mailbox connector, ERP loads, load manifest and reconciliation. | Replaces `scripts/prepare_data.py` |
| `repository` | SQL access behind the interface the rules use. | Replaces `agent/data.py` |
| `llm` | Provider gateway, prompts, caching, budgets. | `agent/llm.py`, `agent/prompts.py` |
| `audit` | Append-only event log. | New |
| `api` | Routes, schemas, auth. | `app.py` |
| `web` | The interface. | Replaces `public/` |

LangGraph stays as the orchestration for the read, verify, check, explain pipeline, run by a
worker instead of inside a web request. Its checkpointing gives resumable runs. The human
review step is modelled in the `workflow` module and the database, not as a paused graph,
so that a case can sit for days without holding a run open.

## 4. Data model

Reference data, loaded from the ERP and never edited in the app:

- `sku`, `batch`, `stockist`, `cnf`
- `invoice_line` (primary sales), `stock_snapshot`
- `data_load` (source, file hash, row counts, control totals, loaded at, status)

Every reference row keeps its `data_load_id` and source row or key, which preserves the pilot's
file-and-row evidence.

Policy:

- `policy_version` (document, version, effective from, effective to, approved by)
- `policy_value` (key, value, clause, policy version)
- `scheme_circular` (quarter, tier lists, window, approved by)

Work:

- `message` (raw email reference, received at, sender, hash)
- `extraction` (message, model id, prompt version, form as returned, form as verified, dropped fields, tokens)
- `claim_case` (source message or register entry, stockist, state, assignee, due date, value)
- `claim_line` (case, product, batch, quantity, invoice reference, each with its source span in the email)
- `rule_run` (case, rules version, policy version, data load ids, as-of time)
- `check_result` (rule run, line, check, status, message, clause, evidence)
- `decision` (case, line, recommended, decided, decided by, reason code, free text, override flag, second approver)
- `credit_note_request` (decision, amount, sent to ERP at, ERP reference)
- `audit_event` (append-only: who, when, what, before, after)

Two rules the schema enforces:

- **No double claiming.** A unique reservation per stockist, batch and claimed quantity is taken
  inside the transaction that records an approval, so two approvals cannot both use the same
  supplied packs (finding A4).
- **No silent change.** `decision`, `check_result` and `audit_event` rows are insert-only. A
  re-check creates a new `rule_run`; the old one stays.

## 5. Claim lifecycle

```
received ─▶ reading ─▶ ready for review ─▶ decided ─▶ credit note requested ─▶ settled
               │              │   ▲            │
               ▼              ▼   │            ▼
          could not read   waiting on      second approval
          (to a person)    stockist / AM   (above a value limit or on override)
```

- **Reading** is automatic and takes seconds. Failure sends the case to a person with the raw email.
- **Ready for review** always involves a person. The system recommends; it never approves money.
- **Waiting** covers the ledger route (§5.4): the case is parked with a named dependency and a date.
- **Second approval** applies when the decision differs from the recommendation, or the value
  exceeds a limit the Controller sets. The limit is a policy value, not code.
- The **30-day clock** (§5.6) starts at `received` and is shown on every case.

## 6. Rules and policy

- Rule functions take `(line, repository, policy, as_of)`. No module-level data, no global date.
  This removes `DATA_AS_OF`, `MATURED` and the `month - 2` arithmetic in one move.
- Policy values are read for the claim's date, so a claim from before a policy revision is
  judged by the policy that applied.
- A rule change is a code change with a version tag, reviewed and tested. A policy number
  change is a data change with an approver. Both appear in the audit log.
- The return-rate table becomes a nightly computed table with its own version, replacing the
  cached function with a fixed maturity date.

## 7. Model gateway

- One interface, two jobs (read, explain), as now.
- **Provider under an enterprise agreement** with stated region and no-training, no-retention
  terms. Replace the aggregator. Candidates should be chosen by the evaluation in file 04, not
  by default; a current small Claude model (`claude-haiku-5-5`) for reading with a larger one
  (`claude-sonnet-5-5`) as fallback is a sensible starting pair to test against the incumbent.
  **Replaced 19 Nov 2026 (D339):** on AWS Bedrock the 5.5 models are offered from Mumbai only on a global
  profile. If prompts must stay in India, the candidates are Claude Sonnet 5, Opus 5 or Haiku 4.5 on the India-only
  (`in.`) profile. See the architecture note's production section and `notes/research/aws_production_facts_2026-11-19.md`.
- Model id and prompt version are pinned and stored on every extraction.
- **Cache by message hash**: a message is read once. Re-reading is an explicit, logged action.
- Timeouts, retries with backoff, fallback model, a per-day budget, and a circuit breaker that
  routes cases to "could not read" rather than failing.
- The explain step is skipped where a template says it exactly (not found, not a claim, scheme,
  stock), as the pilot already does for two of these.
- The number guard is tightened to exact token matching (finding C3).

## 8. Identity and access

- Single sign-on through the client's identity provider (OIDC). No local passwords.
- Roles: claims executive, controller, sales manager (scheme), distribution manager (stock),
  head of supply chain, auditor (read-only), administrator.
- Scope by region or C&F where the organisation requires it.
- Segregation of duties: the person who decides a case cannot be its second approver.
- Every read of a stockist email and every decision is an audit event.

## 9. Interface

React with TypeScript, built with Vite, served as static files by the API host. A typed API
client generated from the OpenAPI schema. Server state through a query library; tables through
a headless table library; a small accessible component set. Reasoning: the redesign in file 03
needs a queue, split views, sortable and filterable grids, keyboard handling and optimistic
updates. Plain JavaScript string templates do not scale to that safely (finding S6).

The pilot's `AGENTS.md` rules out a framework. This plan reverses that deliberately; see
decision P-03 in file 06.

## 10. Hosting and operations

- Containers in the client's cloud account, in an India region. One API service, one worker
  service, managed PostgreSQL, a managed queue, object storage.
- Three environments: development, staging with masked data, production.
- Infrastructure as code. Deploys from CI with a migration step and a rollback path.
- Structured logs with request and case IDs, traces through the API and workers, metrics and
  alerts. Detailed in file 04.
- Backups with a tested restore; a stated recovery time and recovery point.

Serverless hosting is dropped: pandas cold starts, background work, and a database with
long-lived connections all fit containers better (finding E4).

## 11. Integrations

| System | Direction | Phase | Note |
|---|---|---|---|
| Claims mailbox | In | 2 | Graph API or IMAP, read-only service account; attachments stored, not parsed, at first. |
| ERP invoices, batch master, stockist master | In | 2 | Nightly files or database views; each load reconciled to control totals before use. |
| C&F stock | In | 2 | Month-end snapshots first, daily if the WMS can supply them. |
| ERP credit notes | Out | 3 | A request file or API call after approval; the ERP reference comes back to close the case. |
| Secondary sales, stockist stock | In | Later | Would let the tool check the §4.5 stock norm it currently lists as not checked. |
| Email reply to stockist | Out | 3 | Drafted by the system, sent by the person from their own mailbox. |

## 12. What is deliberately not in the design

- No automatic approval of any claim.
- No vector store or retrieval: lookups are exact keys.
- No microservices, no event bus beyond one job queue.
- No model fine-tuning.
- No mobile app: the web interface is responsive, and the stock board is the only view likely
  to be used on a phone.
