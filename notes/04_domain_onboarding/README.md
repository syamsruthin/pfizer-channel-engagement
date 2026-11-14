# Pharma Domain Onboarding and Business Understanding Guide — Project Sankalp

Written 14 Nov 2026 for a reader with **no pharma background**. Read it in order. By the end you should be able
to explain how this business works, what is going wrong and why, what every person and message in the pack is
really saying, and what the solution has to do, using the words the client uses.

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
