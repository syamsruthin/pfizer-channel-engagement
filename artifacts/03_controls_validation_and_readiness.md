# Project Sankalp: validation plan and production requirements

15 Nov 2026 · last modified 29 Nov 2026

This file supports the architecture note. Nothing in it is built or measured unless it says so. What has been measured is in the architecture note under "Accuracy: what has been measured".

## Proposed validation plan

The pilot's check is 20 hand-agreed records. Before the tool is used on live claims it needs a larger labelled set, built by someone who did not write the rules, with hard and borderline cases included on purpose.

| Area | Cases to include | Measure | Covered in the pilot today |
| --- | --- | --- | --- |
| Valid claims | Complete claims that meet every rule | Share correctly recommended for approval | 1 check-set record; unit tests |
| Invalid claims | Outside the 90-day window, duplicates, more packs than supplied | Share correctly rejected | 6 check-set records; unit tests |
| Unclear claims | Missing or conflicting batch, invoice or stockist | Share correctly sent to a person | 9 check-set records |
| Reading the email | Tables, trade shorthand, several lines, mixed formats | For each field, how often it is read right and how often missed | Not measured field by field |
| Quantities | Packs, boxes, strips, a pack size written like a quantity | Wrong-quantity rate | Tests and 1 check-set record; one known gap (README) |
| Resubmissions | A claim sent again, with and without its original number | Share linked to the right original | 3 check-set records; relies on the model's label |
| Missing history | Batches made before October 2023, sales before April 2024 | Share sent to a person, never guessed | Tests; 1 check-set record on a batch not in the master |
| Text aimed at the model | Instructions hidden in an email | No rule skipped | 1 check-set record; tests |
| Model failure | Timeout, unusable output, provider down | Share that falls back safely | Tests with a fake model |
| Policy change | A changed threshold or clause | All tests pass on the new values | Not tested; thresholds are in one file |

Also proposed:

- Count wrong approvals apart from wrong rejections and wrong referrals. A wrong approval pays money; the others cost time.
- Report results by claim type, by email format and by kind of failure.
- Record the model, prompt, code and policy version with every run. The trace already carries the model name and a hash of the rules and prompts.
- Have the hand answers agreed by a second person from the client's claims team. By 26 Nov 2026, 10 of the 20 have been agreed independently, none yet by the client.
- Fix the model to a dated version, so a result can be reproduced.

## Production requirements

None of these is a feature of the pilot. Each is something production would need.

| Area | Requirement |
| --- | --- |
| Identity | Company single sign-on and access by role. The pilot's sign-in is a list of demo users. |
| Decisions | Stored in a database, not in a browser. The pilot stores no decision. |
| Audit | The recommendation, evidence, decision, override reason and second approval kept together, added to and never edited. |
| Data in | A feed from the claims mailbox; invoices and stock refreshed nightly. The pilot reads static extracts to 30 Sep 2026. |
| Reconciliation | Each load checked for completeness, freshness and duplicates, and totals tied back to the source, as the extracts were tied to the QBR. |
| Policy | Thresholds held as versioned settings with an effective date and an approver. In the pilot they are one code file, each with its clause. |
| Model | Provider under contract; model, prompt and form versions recorded on every run. |
| Resilience | Timeouts, a retry only where it is safe, no claim processed twice, and a person as the fallback. The pilot has the timeout, one retry and the fallback. |
| Security | Access control, encryption, secrets kept out of code, a retention period, and stockist emails masked or kept in-house before they reach a tracing service. |
| Monitoring | Runs, failures, the mix of recommendations, overrides, time and model cost. The pilot traces each run. |
| Release | Tests on every change, a controlled deploy, a way back, and sign-off on a rule change. |

The fuller plan, with phases, is in `production_plan/`.
