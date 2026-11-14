# Architecture, security, and governance assessment

> **Fictional-case disclaimer.** This is a control design for a fictional case. It is not a statement of Pfizer’s systems, policies, or compliance posture.

## Current pilot architecture

```text
Browser (plain HTML/JS)
  -> FastAPI /api/run
    -> LangGraph route
       -> claim email: LLM structured extraction -> code verification -> deterministic rules -> guarded explanation
       -> claim lookup: deterministic rules -> guarded explanation
       -> scheme/stock: deterministic views -> template explanation
    -> JSON with evidence, policy clauses, recommendation, cost/time

Static cleaned CSVs <- prepare_data.py <- raw case extracts
```

**[INDEPENDENT REVIEW]** This is an appropriate demo architecture. It is not an operational architecture because it assumes static files, has no identity/approval state/audit persistence, and relies on an external LLM/provider for email intake.

## Design principles to preserve

| Principle | Current implementation | Preserve / strengthen |
|---|---|---|
| Deterministic authority | Rules and routing are Python, not LLM | Never allow model output to change policy, approval status, numerical facts, or ERP actions. |
| Evidence-first | Source file/row/values are returned | Add source-data hash/version and full evidence IDs to the immutable audit event. |
| Safe uncertainty | Unknown/missing cases route to a person | Add a queue/SLA/owner and reason taxonomy; measure “needs person” rate. |
| Named human owner | Views name a decision owner | Implement RBAC and sign-off/override capture. |
| Small, explainable stack | One graph and few files | Resist adding frameworks until a specific control/scale need is evidenced. |

## Target state by maturity

### Demonstration-ready

- Clean static dataset with manifest/hash and source-row lineage.
- Provider key only in environment/secret store, never package/source.
- Deterministic or pinned test reader plus transparent live-LLM evaluation.
- No mutations of financial, inventory, or customer systems.
- One decision displayed with policy clause, evidence, known limitation, and named human next step.

### Controlled pilot

- Read-only approved interfaces or scheduled validated extracts from ERP/claims/WMS/planning.
- SSO, role-based access, least privilege, and entity/territory authorization.
- Append-only decision/audit events with reviewer/override/attachment evidence.
- Data quality gate: freshness, schema, row counts, referential integrity, duplicate change, and reconciliation to control totals.
- Human approval queues, SLA escalation, and separation of requestor/reviewer/approver where appropriate.
- Data retention, consent/classification, incident response, monitoring, and rollback/runbook.

### Production decision support

- Governed data model and reconciled snapshots; source system identifiers immutable.
- Workflow states separated from suggestions; ERP write-back only through an approved, idempotent, human-approved integration.
- Model monitoring, prompt/model versioning, red-team tests, degraded-mode operation, and vendor risk review.
- Change control for policies, calculation rules, allocation logic, and source-data schemas.
- Benefit realization controlled by Finance with no-double-count ledger.

## Security findings and controls

| Risk | Current condition | Required control |
|---|---|---|
| Secret exposure | Populated `.env` shipped in ZIP | Revoke/rotate; secret manager; secret scan in pre-commit/CI/release packaging. |
| Unauthorized access | No auth/RBAC | SSO/OIDC; role/territory/decision permissions; privileged-operation logging. |
| Data disclosure | CSVs served/process-local; unknown deployment posture | Encrypt in transit/at rest; restrict extracts; minimize fields; environment segregation. |
| Prompt injection | Email is external/untrusted | Current guards are helpful; also isolate model tool access, use structured schema, field spans, size limits, output validation, and no action tools. |
| Data poisoning/drift | Static extraction/cleaning; no provenance monitor | Signed/hashed data manifests, reconciliation, freshness/schema thresholds, quarantine. |
| API abuse/error leakage | Arbitrary pasted email and raw exception output | Pydantic bounds, body-size limits, rate limit/WAF, safe errors, correlation IDs. |
| Auditability | Result is transient JSON | Immutable event log and report/export; record data/rules/model versions. |
| Segregation of duties | No persisted approval | Role-specific queues; maker-checker/Finance approval before CN or return. |

## Data governance model

| Dataset | System of record in case | Classification/quality decision | Operational owner |
|---|---|---|---|
| Sales / batch / stockist masters | SAP extracts | Reconcile totals and master referential integrity; version daily/monthly extract. | Finance / Commercial Ops data owner |
| Claims register | Monthly CFA consolidation | Treat as incomplete until status, verification, invoice/ledger evidence, and duplicate search are recorded. | Controller |
| CFA stock snapshots | CFA/ERP snapshot | Snapshot date/lot aggregation and WMS-vs-ERP reconciliation needed. | Head SC/RDM |
| Planning/allocation | Planning workbook (missing) | Obtain share history, forecast, overlay changes, CDC supply. | Demand Planning |
| WMS pick data | CFA WMS (missing) | Required to prove FEFO/override behaviour. | CFA/Distribution |
| LLM data | Claim email text | Minimize, redact where possible, restrict provider/data-use terms; capture purpose and retention. | Security/privacy owner |

## Governance for rule and model change

1. Each policy rule has: policy citation, effective date, business owner, code location, test IDs, expected evidence, and change history.
2. A policy change is reviewed by Commercial Finance/Legal/Operations before implementation, and launched with back-test impact and rollback path.
3. Each analytic assumption (maturity cut-off, shelf-life bands, return-rate cohort, no-stock definition) is explicitly separate from policy.
4. The model’s role is approved narrowly: schema extraction and explanatory language only. A model/version/prompt change is evaluated against multilingual and adversarial fixtures before release.
5. All human overrides capture decision, reason, attachment/reference, owner, and downstream result; overrides feed a periodic error/threshold review.

## Minimum non-functional acceptance criteria

| Domain | Criterion |
|---|---|
| Security | No secrets in repo/archive/logs; all endpoints authenticated in controlled pilot; least privilege verified. |
| Traceability | 100% of numeric display values carry source/calculation ID; audit event includes data and rule version. |
| Reliability | Data-quality gate blocks stale/incomplete extracts; deterministic fallback leaves no automatic action. |
| Performance | Target/measure p95 by view; no unbounded prompt/input or tool loop; cold-start result documented. |
| Resilience | Provider failure, malformed email, missing data, and schema drift produce safe user-visible states and alerts. |
| Compliance | No claim/CN/stock movement is executed without the case-required human approval/evidence. |

## Explicit non-goals for the next phase

Do not add a vector store, autonomous multi-agent workflow, direct ERP write-back, prediction model, database solely for fashion, or a generalized chatbot. The priority is correct rules, traceable data, safe human approval, and measured business outcomes.

