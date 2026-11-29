# Project Sankalp: Pfizer channel engagement (FDE Academy Project 1)

Discovery on the client's channel data, sized in rupees, and a deployed decision-support pilot (FastAPI, LangGraph,
React). Fictional teaching case; Pfizer Limited is not involved. Submitted 29 Nov 2026 (revised from 22 Nov 2026).

- **Live pilot:** https://pfizer-channel-engagement.vercel.app (no log-in; the sign-in screen is a labelled simulation)
- **Start here:** `pilot/README.md` (how the pilot works and runs) and `pilot/AGENTS.md` (rules for any coding agent)

## Where things are

| Folder | What it holds |
|---|---|
| `pilot/` | The pilot. `agent/graph.py` is the LangGraph graph; `agent/rules.py` and `agent/views.py` are the rules, in plain Python; `config.py` holds every policy number with its clause; `web/` is the React source, built into `public/app/`; `tests/` runs without an API key; `checks/` holds the 20-record check set |
| `discovery/` | Analysis scripts `01`–`14`, numbered in the order they run (`load.py` cleans the raw extracts). Run from the repo root with `python discovery/NN_name.py`; they write to `discovery/out/` |
| `artifacts/` | The discovery and architecture notes as Markdown and PDF, the steering deck's slides (`deck/slides/`), the diagrams. `artifacts/README.md` lists each file |
| `notes/` | The project record: findings with method and rows (`01`), every decision with its reason (`02`), the work log (`03`), a domain guide for newcomers (`04`), a screen-by-screen guide to the pilot (`05`) |
| `data-pack/`, `starter/`, the three PDFs | The learner pack as received (below) |

## The seven problems, sized

"A year" is 1 Oct 2025 to 30 Sep 2026. Values are at PTS (price to stockist). The figures overlap and are not additive.

| # | Problem | Size | Printed by |
|---|---|---|---|
| 1 | Scheme stock returns as expiry | ₹3.6 cr a year (₹3.4–3.9 cr) of last year's ₹5.41 cr expiry claims: about ₹10 extra per ₹100 supplied on scheme. An association, not proof of cause | `discovery/13_scheme_dose_response.py` |
| 2 | Stock sits in the wrong C&F | ₹5.15 cr a year of orders unsupplied outside scheme windows; an opportunity, not a confirmed loss | `discovery/07_stock_fefo_rsl.py` |
| 3 | Short-dated stock dispatched | ₹0.3–1.0 cr a year of extra returns; directional, overlaps 1 | `discovery/14_short_dated_sizing.py` |
| 4 | Kolkata not picking oldest-first | ₹59.9 lakh in 41 lots at 31 Aug 2026; ₹48.3 lakh in 37 lots at 30 Sep 2026 (the pilot) | `discovery/out/kolkata_frozen_lots.csv`; pilot stock view |
| 5 | Claims credited against policy | about ₹22 lakh a year (₹22.07 lakh) on claims that break a clear rule; each needs a person to confirm | `discovery/05_claims_size.py` |
| 6 | Credit notes take 45 days, not 30 | 360 claims, ₹95.95 lakh pending at 30 Sep 2026 | `discovery/05_claims_size.py` |
| 7 | Breakage in transit | ₹8 lakh over 30 months; not pursued | `discovery/04_claims.py` |

How each figure is worked out, with its rows and limits: `notes/01_discovery_findings.md`.

## Tests

```bash
cd pilot && python -m pytest -q          # 229 passed (29 Nov 2026), no API key needed
cd pilot/web && npm install && npm test -- --run   # Vitest: 63 passed
```

---

# The Pfizer Channel Engagement: learner pack

Start with `01_readers_guide.pdf`, then read `02_project_brief.pdf`.

**Submissions open on Fri 20 Nov. The deadline is Sun 22 Nov, end of day. Projects submitted after the deadline will not be considered for evaluation.**

*Revised submission date: 29 Nov 2026 (last modified 29 Nov 2026).*

| File | What it is |
|---|---|
| `01_readers_guide.pdf` | What is in the pack, what is missing on purpose, and how to work through it |
| `02_project_brief.pdf` | The goal, what you hand in, what you can use, limits, and how you are evaluated |
| `03_build_and_deploy_guide.pdf` | Building with an AI coding agent, folder layout, frontend, and deploying on Vercel step by step |
| `data-pack/01` to `06` | Six client documents |
| `data-pack/data/` | Seven raw extracts from the client's systems |
| `data-pack/voice-notes/` | Six recordings forwarded by field, CFA and office staff |
| `starter/` | Optional skeleton app for the recommended path |

Fictional teaching case created by FDE Academy. Pfizer Limited is not involved. Keep your repository private.
