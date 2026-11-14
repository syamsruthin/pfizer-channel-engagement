# Source inventory and evidence traceability

> **Fictional-case disclaimer.** All supplied records are fictional FDE Academy teaching material and are not evidence about Pfizer Limited.

## Review boundary

**[SOURCE FACT]** The supplied ZIP passed an integrity test. It contains 251 entries: 108 substantive files and 143 package/metadata artifacts. Its SHA-256 is `7dbcbe81d0a67a67e7fbc5a4c676f3625405952f3c21cb722bcc0bd027cbbc9d`.

“Reviewed” means content was opened/read, code was statically examined, or visual content was inspected. It does **not** mean a claim was proven correct, an audio transcript was independently verified, or an executable program was successfully run.

## Evidence handling rules

1. Cite a document by its supplied filename plus PDF page/section, or a CSV by filename plus raw `src_row` where available.
2. Treat interview comments, mailbox emails, and translated speech as claims to test, not conclusions.
3. Treat `notes/` and `discovery/` results as **[PRIOR ANALYSIS]** until recomputed from raw or cleaned data.
4. Do not load unknown pickle artifacts. Their content is not trusted merely because they are in the ZIP.
5. Cite decisions at the right level: a source fact can support an operational hypothesis; it does not alone establish root cause, benefit, or legal liability.

## Complete substantive-file inventory

| Group | Files reviewed | Review status / use |
|---|---|---|
| Root guidance | `README.md`; `CLAUDE.md`; `01_readers_guide.pdf` (5 pages); `02_project_brief.pdf` (9 pages); `03_build_and_deploy_guide.pdf` (8 pages) | Read. Establishes fictional status, rubric, required LangGraph workflow, accuracy bar, and intended build/deploy practice. |
| Case/client PDFs | `data-pack/01_company_and_channel_overview.pdf` (5); `02_trade_terms_and_returns_policy.pdf` (6); `03_cnf_agreement_and_sop.pdf` (4); `04_stakeholder_interview_notes.pdf` (3); `05_inbox_export.pdf` (6); `06_qbr_finance_and_mis_pack.pdf` (4) | Text extracted and reviewed. Direct authority for case policy/contract/QBR rules. |
| Project notes | `notes/00_project_picture.md`; `01_discovery_findings.md`; `02_decision_log.md`; `03_work_log.md` | Read. These are project-owned interpretation/history, not original client facts. |
| Raw masters | `data-pack/data/sku_master.csv` (36 rows); `batch_master.csv` (663); `stockist_master.csv` (156) | Structurally inspected and used for independent counts/joins. |
| Raw operational data | `primary_sales.csv` (93,809 data rows); `cnf_stock_snapshot.csv` (5,015); `expiry_claims.csv` (4,526); `claim_emails.csv` (30) | Structurally inspected. Cleaned copies used for independent recomputation stated below. |
| Supplied transcripts | `voice-notes/README.md`; `AUD-20261001-WA0004.md`; `AUD-20261003-WA0011.md`; `AUD-20261013-WA0003.md`; `AUD-20261014-WA0007.md`; `CALL_REC_8662xxxx_20261007.md`; `CALL_REC_9935xxxx_20260930.md` | Read. Only translated/original transcript speech is evidence; their “analysis” sections are prior commentary. |
| Original audio | Four `.ogg` and two `.m4a` files named in the transcript README | Format/metadata identified; **not played or re-transcribed**. `ffprobe` was unavailable. |
| Discovery code | `discovery/load.py`; `01_reconcile.py`; `02_fillrate.py`; `03_supply.py`; `04_claims.py`; `05_claims_size.py`; `06_schemes.py`; `07_stock_fefo_rsl.py`; `08_cases.py`; `09_final_sizing.py`; `10_scheme_backtest.py`; `11_return_drivers.py` | Read line by line. Logic reviewed; no pandas execution in this environment. |
| Discovery outputs | `out/kolkata_frozen_lots.csv`; `out/kolkata_stranded_batches.csv` | Read structural/header/sample content. |
| Serialized outputs | `out/claims_checked.pkl`; `dispatch_rsl.pkl`; `kolkata_stranded.pkl`; `mature.pkl`; `order_lines.pkl`; `projected_writeoff.pkl`; `stock.pkl`; `stockist_batch.pkl` | Identified as pickle protocol 5/pandas artifacts via safe header inspection; **not deserialised**. |
| Pilot application | `pilot/config.py`; `app.py`; `agent/__init__.py`; `agent/data.py`; `agent/graph.py`; `agent/llm.py`; `agent/prompts.py`; `agent/rules.py`; `agent/views.py`; `scripts/prepare_data.py` | Read line by line; all Python sources syntax-compiled. |
| Pilot UX | `pilot/public/index.html`; `app.js`; `style.css` | Read line by line. |
| Pilot assurance/config | `pilot/README.md`; `AGENTS.md`; `requirements.txt`; `.python-version`; `.gitignore`; `.env.example`; `.env`; `checks/check_set.csv`; `checks/run_checks.py`; `checks/run_emails.py`; `checks/last_run_emails.json`; `tests/__init__.py`; `tests/test_rules.py`; `tests/test_graph.py` | Read. The `.env` value was not disclosed. JSON was aggregated without executing it. |
| Pilot cleaned data | Seven `pilot/data/*.csv` copies of the raw extracts | Structurally inspected and used for independent recomputation. |
| Images | `Deliverables.png`; `demo_plan.png`; `how_are_you_evaluated.png` | Visually inspected; they restate required deliverables, panel time-box, and evaluation weights. |

## Non-authoritative package artifacts

| Artifact | Count | Treatment |
|---|---:|---|
| `__MACOSX/` resource-fork entries | 125 files | Ignored; packaging metadata. |
| Python bytecode | 18 `.pyc` files | Not reviewed as source; use `.py` source. |
| pytest cache artifacts | 10 files | Not test evidence. |
| `.DS_Store` | 1 file | Ignored. |

## Source data reconciliation record

### Cleaning/reproducibility facts

| Item | Project claim | Independent check | Conclusion |
|---|---|---|---|
| Sales duplicate removal | 746 exact rows removed | Raw has 93,809 rows; cleaned pilot copy has 93,063 rows. | **[INDEPENDENT REVIEW] Confirmed by counts.** |
| Claims duplicate removal | 23 exact rows removed | Raw has 4,526 rows; cleaned pilot copy has 4,503 rows. | **[INDEPENDENT REVIEW] Confirmed by counts.** |
| Master sizes | 36 SKUs, 663 batches, 156 stockists | Same counts in cleaned copies. | **[INDEPENDENT REVIEW] Confirmed.** |
| Q1 FY27 primary | ₹51.36 crore | ₹51.3572 crore from cleaned pilot sales. | **[INDEPENDENT REVIEW] Reconciles after rounding.** |
| Q1 FY27 FOC % | 3.69% | 3.690%. | **[INDEPENDENT REVIEW] Reconciles.** |
| Q1 FY27 fill | 90.9% | 90.848%, grouping by invoice+SKU and using `ordered - invoiced - free`. | **[INDEPENDENT REVIEW] Reconciles.** |
| Q1 FY27 claims-to-CN TAT | 46 days in QBR | 45.18 days over all cleaned credited claims; project notes cite quarter comparison. | **[INDEPENDENT REVIEW] Directionally consistent; scope must be stated.** |

### Independent calculation notebook specification

The independent checks used only standard-library CSV parsing against `pilot/data/`. They did not load the untrusted pickles, invoke the LLM, or mutate the archive. Calculations used:

- `FY quarter`: Indian fiscal quarter, April-start.
- `FOC value`: `free_qty × pts_inr`.
- `Fill`: group by `(invoice_no, sku_code)`; use maximum nonblank ordered quantity and sum batch-split invoiced/free quantities; short = `max(ordered - invoiced - free, 0)`.
- `Zero stock`: latest snapshot, aggregated by CFA×SKU.
- `TAT`: `credit_note_date - claim_date` for credited claims with a date.

## File-to-claim traceability map

| Claim area | Primary authority | Supporting evidence | Avoid using as sole proof |
|---|---|---|---|
| Claim eligibility | Policy §§5.1–5.7; raw claims/sales/batch/stockist data | C&F SOP, claim emails | Interview recollection, LLM-generated text. |
| FOC/scheme rules | Policy §4 and Annexure B | sales data, QBR, scheme-email draft | Stockist stock estimate; SSS is unavailable. |
| Allocation/service | Contract Schedule 2; sales/snapshots | QBR, Vaishali/Tiwari communications | Inferred stock transfer quantities; CDC data is missing. |
| FEFO/write-off | Contract §§4.3/6.3, Schedule 2, snapshot/sales data | Tapasi transcript; E01 self-assessment | Legal liability or exact WMS failure without WMS logs. |
| Financial value | QBR, policy PTS basis, master/sales/claims | discovery scripts/notes | Summed “ROI” across revenue, inventory, and leakage categories. |

## Known evidence gaps

**[SOURCE FACT]** The pack does not provide allocation shares, the planning workbook, CDC-to-CFA shipments, secondary sales, stockist stock, WMS pick/override logs, destruction certificates/write-offs, AM approval evidence, credit-limit/block data, or the actual scheme circular PDFs. These are material gaps, not minor implementation details. See report 11 for the exact client questions and report 04 for the effect on monetary claims.

