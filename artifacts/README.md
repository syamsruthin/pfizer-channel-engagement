# Submission documents

Written 15 Nov 2026; last modified 29 Nov 2026 (revised submission date). Local copies of the three documents created as Claude artifacts.

| File | What it is | Online copy |
|---|---|---|
| `01_discovery_note.md` | Discovery note, editable source | [Discovery note](https://claude.ai/artifact/JyFYw3hPvcgGZZiaDRyKcZ) |
| `01_discovery_note.pdf` | The same, exported from the online copy (A4, 10 pages as re-exported 29 Nov 2026 with the one scheme figure, D483–D497) | |
| `02_architecture_note.md` | Architecture note, editable source. ~~The graph is in text form.~~ Since 25 Nov 2026 the graph and the AWS diagram are Excalidraw drawings from `diagrams/`, with the text version kept in a fold under each (D384) | [Architecture note](https://claude.ai/artifact/JxZuq7p4UHdpZAs6u9BLi5) |
| `02_architecture_note.pdf` | The same, exported with the drawn graph (A4, 15 pages as re-exported 29 Nov 2026, D460, D466) | |
| `01_discovery_note_short.md`, `.pdf` | Short version of the discovery note (3 pages as exported), added 19 Nov 2026. Same figures, no new ones | [Discovery note (short)](https://claude.ai/artifact/3WwiDvzrUzg69LSmtnBFct) |
| `02_architecture_note_short.md`, `.pdf` | Short version of the architecture note (3 pages as exported), added 19 Nov 2026, with the graph and a one-table summary of the AWS design | [Architecture note (short)](https://claude.ai/artifact/RxSivJFqNyFdBcTe1eNABb) |
| `diagrams/*.svg`, `diagrams/*.excalidraw` | Added 25 Nov 2026: the LangGraph graph and the AWS production diagram, drawn in Excalidraw, used by both local architecture notes. The `.svg` carries its font, so it renders anywhere; the `.excalidraw` opens at excalidraw.com for editing. The online copies and PDFs keep their own drawn diagrams (D385) | |
| `03_controls_validation_and_readiness.md` | Supports the architecture note: proposed validation plan and production requirements. Proposed work only; local file, no online copy | |
| `deck/slides/*.html` | The 12 slides, one file each, with speaker notes in `<aside>`. Slides 8, 10 and 11 corrected 29 Nov 2026 (online version 32, D456–D458) | [Steering group deck](https://claude.ai/artifact/2dqvZ28YFYfFAWq3B1PKZG) |
| `deck/deck.json`, `deck/deck.css` | Slide order and shared styles | |
| `deck/preview.html` | *Left out of the submission bundle (29 Nov 2026, D515).* All 12 slides on one page for a quick local look. **Stale, do not use** (D401, D455; it still shows the old ₹2.1–3.8 cr). The submission PDF is built from `deck/slides/` in `deck.json` order |
| `panel_deck/slides/*.html`, `panel_deck/deck.json`, `panel_deck/deck.css` | *Superseded; left out of the submission bundle (29 Nov 2026, D514).* Added 26 Nov 2026: a separate 10-slide panel deck built to the FDE Academy Project 1 template (cover, context, three discovery slides, solution, demo, cost and guardrails, impact, close), with speaker notes. **Superseded 29 Nov 2026:** it still carries the old scheme figures (₹2.1–3.8 cr, 91%, ₹8.5 cr), was left out of the submission (D454) and was not updated for D483–D487; use the steering deck (D499) | [Panel deck](https://claude.ai/artifact/QjksMvbt6tfqMWTXw8vUY9) |
| `panel_deck/preview.html` | *Superseded; left out of the submission bundle (29 Nov 2026, D514).* The ten slides on one page; arrows on the solution slide do not show in a plain browser | | |
| `Project Sankalp Panel deck.pptx` | *Superseded; left out of the submission bundle (29 Nov 2026, D514).* Added 26 Nov 2026: the panel deck exported from the online copy (version 5) as PowerPoint, "Current fonts" option: 10 editable slides with speaker notes, Arial throughout; the solution slide's arrows and icon come through as pictures (D402). Re-export after any change to the online deck | |

## To do before submitting

- ~~**Both notes are over the two-page limit** (9 and 8 pages as exported). They need cutting.~~ Replaced 19 Nov 2026: the full notes are kept, and 3-page short versions sit beside them (D337). The full architecture note grew to 14 pages with the new "Future scope and production architecture" section (D338 to D341).
- **The online copies of both notes and the deck were brought in line with the revised `.md` files on 15 Nov 2026** (`notes/02_decision_log.md` section U, D221 to D223). On the same day the five follow-up feedback points (free goods at PTS value, totals versus rows, the graph, "case records", paths) went into the `.md` files, the online copies and the deck (D230 to D235); the graph drawing was redrawn from `pilot/agent/graph.py`, and both PDFs were re-exported from the online copies.
- Deck: six slides changed (cover notes, problems, graph, accuracy, money, risks). ~~The demo slide still describes a decision log, a "reject" action and stored readings, which are not built.~~ Replaced 17 Nov 2026: the demo slide now shows the inbox on stored readings and its summary, and says recording a decision is not built.
- ~~The live URL still serves the earlier plain page.~~ Replaced 17 Nov 2026: the React pilot is live at https://pfizer-channel-engagement.vercel.app (since 16 Nov; the code live on 17 Nov is commit `de16de5`), and the architecture note's status column says so.
- ~~The cover has `[Your name]` and the demo slide has `[LIVE URL]`.~~ Filled in 17 Nov 2026.
- **17 Nov 2026 status update** (`notes/02_decision_log.md` D330 to D334): the architecture note's graph (now 10 nodes, with `use_stored_form`), test counts, check-set result and build status; the deck's cover, graph, accuracy and demo slides; and the online copies of both. The architecture PDF was re-exported.
- The deck's slide layouts were sized by estimate and have not been viewed rendered. Page through the online copy for overflow.
- `deck/preview.html` is an approximation: arrows and table rules are drawn by the page's own styles, not by the slide viewer. Present and export from the online copy.
- The `.md` files were written from the same text as the online copies. If you edit one, the other does not follow.
- The figures added or changed in the 15 Nov revision of the two notes went through the verifier (work log, same date). The deck's figures have not.
- **24 Nov 2026:** slides 2, 4, 5 and 10 redrawn with charts (D358–D366), with every figure on them re-derived by the verifier; online deck version 25. The other eight slides' figures are still not verified. ~~The discovery notes still carry four figures the verifier corrected~~ Replaced the same day: both discovery notes (.md, online copies and PDFs) now carry the corrections (D367–D369).
