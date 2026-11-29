# Pharma Domain Onboarding and Business Understanding Guide — Project Sankalp

Written 14 Nov 2026 for a reader with **no pharma background**. Read it in order. By the end you should be able
to explain how this business works, what is going wrong and why, what every person and message in the pack is
really saying, and what the solution has to do, using the words the client uses.

**Brought up to date on 16 Nov 2026** to decision D314 (see "Update of 16 Nov 2026" at the end). The pack-based
content did not change; the money wording, the pilot status and the open points did.

> The case is fictional teaching material by FDE Academy. Pfizer Limited is not involved. Every person, number,
> partner and record is invented, except a few public facts marked as such in the pack
> ([D1 §2 p.1], [RG p.2]). This guide talks about "the company" and "Pfizer" because the pack does.

---

## Reading order

| # | File | What you get | Time |
|---|---|---|---|
| 01 | [01_project_overview.md](01_project_overview.md) | The project in plain words: the client, the CFO's request, why it matters, what we hand in | 10 min |
| 02 | [02_pharma_domain_fundamentals.md](02_pharma_domain_fundamentals.md) | How a medicine gets from factory to patient in India, and how the money, prices, schemes and returns work | 40 min |
| 03 | [03_glossary.md](03_glossary.md) | Every term and abbreviation, its plain meaning, how to use it in a sentence, and where it appears | reference |
| 04 | [04_source_documents_explained.md](04_source_documents_explained.md) | Each of the six client documents and seven data files: what it is, what matters in it, what is noise | 30 min |
| 05 | [05_stakeholders.md](05_stakeholders.md) | Each person: role, what they said, what they mean, what they want, how they will behave on the panel | 30 min |
| 06 | [06_emails_explained.md](06_emails_explained.md) | All 26 inbox messages, the CFO's note, and all 30 claim-mailbox emails, one by one | 45 min |
| 07 | [07_calls_voice_notes_and_meetings.md](07_calls_voice_notes_and_meetings.md) | All six voice notes and call recordings, the interview sessions and the QBR meeting | 30 min |
| 08 | [08_scenarios.md](08_scenarios.md) | Twelve business scenarios walked through end to end, each with its own traceability table | 60 min |
| 09 | [09_end_to_end_workflow.md](09_end_to_end_workflow.md) | How it all connects: one flow from factory to credit note, and where each problem enters | 20 min |
| 10 | [10_problems_requirements_and_solution.md](10_problems_requirements_and_solution.md) | The problems, root causes, sizes, derived requirements, and what the proposed solution does | 30 min |
| 11 | [11_traceability_matrix.md](11_traceability_matrix.md) | The central matrix: any concept, claim or requirement back to its source | reference |
| 12 | [12_conflicts_gaps_and_open_questions.md](12_conflicts_gaps_and_open_questions.md) | Where sources disagree, what is missing, what is ambiguous, what to ask the client | 20 min |
| 13 | [13_faq_and_stakeholder_language.md](13_faq_and_stakeholder_language.md) | FAQ, a phrasebook for talking to each stakeholder, and words to avoid | 20 min |

If you only have 30 minutes: read 01, the "short version" at the top of 02, then 09.

---

## How to read the labels

Every important statement carries one of these labels, so you always know how much weight it can bear.

| Label | Meaning | Can you state it to the client as fact? |
|---|---|---|
| **FACT** | Written in a client document, email, transcript or data file. The source is cited. For something a person *said* (interview, email, voice note), FACT means it was said — not that it is true; the DATA or "Evidence" column says whether it holds. | Yes, quoting the source and who said it |
| **DATA** | A number our discovery scripts computed from the raw data files. The script and note are cited. First-pass: `notes/01` says the row-by-row hand check is not finished. | Yes, as "our analysis of your extract shows…", with the method |
| **INTERP** | Our reading of what a statement or number means for the business | No — present it as "our reading is…" |
| **REQ** | A requirement we derive for the solution from the evidence | No — present it as "we propose…" |
| **ASSUME** | A reasonable conclusion the sources do not confirm | No — flag it as an assumption |
| **OPEN** | A question only the client can answer | Ask it |
| **BACKGROUND** | General knowledge about Indian pharma that the pack does **not** state. Not yet checked at source (the regulatory research step has not been done — decision log §K item 1). | Only after it is checked; until then say "as we understand the trade practice…" |

---

## Source keys used in every file

Page numbers are **PDF page numbers** (the page you land on when you open the PDF). For the data-pack documents
these equal the printed "Page X of Y". For the reader's guide and project brief the cover is PDF page 1, so the
printed footer number is one less.

| Key | Source | File |
|---|---|---|
| **RG** | Reader's Guide (5 pp.) | `01_readers_guide.pdf` |
| **PB** | Project Brief (9 pp.) | `02_project_brief.pdf` |
| **BG** | Build and Deploy Guide (8 pp.) — about building the pilot, not about the business | `03_build_and_deploy_guide.pdf` |
| **D1** | Company and Domestic Channel Overview, CE-BRF-2026-07 v1.0, owner Anita Desai, dated 20 Oct 2026 (5 pp.). Includes the CFO's note (Appendix A) and the charter (§6). | `data-pack/01_company_and_channel_overview.pdf` |
| **D2** | Trade Terms, Schemes and Returns Policy, CO-POL-014 v4.2, effective 01 Apr 2025 (6 pp.) | `data-pack/02_trade_terms_and_returns_policy.pdf` |
| **D3** | Carrying and Forwarding Agency Agreement, SC-AGR-CF-003, 2024 edition rev. 1, effective 01 Jul 2024 (4 pp.) | `data-pack/03_cnf_agreement_and_sop.pdf` |
| **D4** | Stakeholder Interview Notes, CE-SNK-NOTE-01, by Priya Nair, interviews 21–23 Oct 2026 (3 pp.) | `data-pack/04_stakeholder_interview_notes.pdf` |
| **D5** | Inbox Export, Commercial Operations shared mailbox, CE-SNK-EXP-02, export of 16 Oct 2026 (6 pp., 26 messages). This guide numbers the messages **IB-01 to IB-26** in the order exported (oldest first). | `data-pack/05_inbox_export.pdf` |
| **D6** | Quarterly Business Review Q1 FY27, FIN-QBR-FY27Q1-GM, with minutes of 24 Jul 2026 (4 pp.) | `data-pack/06_qbr_finance_and_mis_pack.pdf` |
| **VN1–VN6** | The six voice notes and call recordings, numbered here by date (see file 07 for the mapping to file names) | `data-pack/voice-notes/*.m4a, *.ogg` and the `.md` transcripts beside them |
| **EML-nnn** | One of the 30 claim-mailbox emails | `data-pack/data/claim_emails.csv` |
| **DATA file row n** | Line n of a raw CSV (the header is line 1) | `data-pack/data/*.csv` |
| **F01** | Our discovery findings, every number produced by a script in `discovery/` | `notes/01_discovery_findings.md` |
| **N00** | Our full picture of the pack | `notes/00_project_picture.md` |
| **decision Dn** (e.g. decision D35) | An entry in our decision log. Always written with the word "decision" in front; a bare **D1–D6** always means a client document. | `notes/02_decision_log.md` |

**About the voice-note transcripts.** The pack itself contains only the audio files and a README listing them.
The `.md` files beside them hold a transcript, an English translation, and an "analysis" section. They were
created after the pack arrived (file dates 12 Nov, 21:59–22:25); who made them and with which tool is **not
recorded** (OPEN). This guide treats **only the translated speech** as evidence (decision D20) and points out
where the analysis sections go beyond what was said.

---

## What this guide does not do

- It does not add new numbers. Every rupee figure is either in a client document or already in `notes/01`, with
  its script.
- It does not replace the regulatory research. Terms the pack cites only by number (DPCO, Schedule H1, Ind AS 115,
  GST credit-note rules) are explained from general knowledge and marked **BACKGROUND** until a researcher reads
  them at the source.
- It does not change the pilot or the decisions. Where it describes the proposed solution it cites the decision
  log and `pilot/AGENTS.md`.

---

## Update of 16 Nov 2026

The guide was written on 14 Nov, when the decision log reached D112. By 16 Nov it ran to D314. Nothing in the pack
changed, so files 02–05, 13 and most of 06–08 stand as written. The rest was brought up to date in place. Each change
says where it came from and keeps the old text or names what it replaces.

| File | What changed | Source |
|---|---|---|
| 01 | "Where it stands": live URL, production simulation, `artifacts/`, link to the app guide | decisions D124, D125, D127, D130, D187 |
| 06 Part C | Outcome column rebuilt from the claims inbox on stored readings (16 Nov, no model call) | decisions D113–D122, D240, D244, D255 |
| 06 Part C | EML-019–021 are now hand-agreed; EML-005, 016 and 018 are marked as swapped out of the check set | decision log §S |
| 06 Part C | EML-023–025 now show a status answer, not a recommendation | decision D255 |
| 06 Part C | The 14 Nov note on resubmissions kept as history under a new note | — |
| 07, 08 | "Block date" now reads "last day it can be picked" | decision D239 |
| 08 | S12 workflow gains the resubmission step and the 16 Nov 20/20 run | decision D113; work log |
| 08, 09, 10 | Money wording: scheme figure as the ₹2.1–3.8 cr range (replaced 29 Nov by ₹3.6 cr, one method, D483); ₹5.15 cr as an opportunity; ₹59.9 lakh as an exposure; ₹43.0 lakh (was ₹42.9); free goods at PTS value; the figures are not to be added | decisions D207–D212, D230 |
| 10 | Requirement status updated: R-G3 (check set), R-G4, new R-G10 (live URL), R-CFO-2 (notes and deck written), R-SC-1/3, R-FIN-3, R-FIN-4 (resubmissions built, no longer a gap) | as cited in each row |
| 10 | Claim steps add the resubmission match and the decision-wording guard | decisions D113, D204 |
| 10 | "How it is presented" paragraph added | decisions D124, D125, D127, D158, D187, D196, D240, D244 |
| 11 | A24 (two rules read at source), B7, B10 and B11 (kind of money) updated; new rows B24 and B25; table D updated | decisions D133, D207–D212, D230 |
| 12 | G12, G15 and G16 updated; new G17–G19 (re-agreement, F2, register date oddities); new Q25 (decision owners) | decisions D113, D120, D133, D213, D216; decision log §S |

**Not re-checked in this update:** the pack-based statements in files 02–05, 07 and 13. Nothing they rely on has
changed.

**Verifier pass, 16 Nov 2026 (decisions D318, D319).** Every figure matched its source, and all 30 file-06 outcomes
matched the pilot. EML-019 to EML-021 were re-agreed by hand. Fixes made after it:

| File | Fix |
|---|---|
| 10, 11 | R-G10 now cites BG p.8 (and PB p.4, p.6), not PB |
| 12 | G19's "81 of 1,956" is now "81 of 2,652" |
| 01, 10 | Decision storage is called not built, not simulated |
| 06 | EML-023 to EML-025 status answers are dated at the 30 Sep data date |
| 10 | Stale "block date" fixed |
| 07, 08, 09, 11 | "First block 30 Jan 2027" now reads as the last pick day (D239) |
| 06 | EML-020 cites D115, not D122 |
| 12 | §K item 6 scope corrected |
| 05 | ₹8.5 cr labelled a possible exposure (D210; re-based to ₹9.8 cr on 29 Nov, D487) |
| 08, 10 | The 16 Nov real-model 20/20 is placed before D258, beside the 20/20 on stored readings with current code |
