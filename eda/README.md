# EDA notebooks

Exploratory data analysis of the seven raw extracts in `data-pack/data/`, with outputs (tables and charts) saved in
each notebook. Read-only: the notebooks read the raw CSVs through `discovery/load.py` (the project's single cleaning
module) and policy numbers from `pilot/config.py`, and write nothing anywhere.

| Notebook | What it covers |
|---|---|
| `00_data_inventory_and_quality.ipynb` | All seven files: rows, columns, blanks, date and code formats, numeric parsing, duplicates, joins between files, date ranges, raw against clean row by row, summary quality table. |
| `01_master_data.ipynb` | SKU master (therapy, shelf life, storage, NLEM, PTS/MRP), batch master (batches per SKU, shelf life against master, expiry calendar), stockist master (per C&F and state, appointment dates, GSTIN and licence checks). |
| `02_primary_sales.ipynb` | Sales by quarter, month, C&F, therapy, SKU and stockist; fill rate; free goods and scheme lines; quarter-end loading; shelf life left at invoice; invoice-level checks. |
| `03_cnf_stock.ipynb` | C&F stock over time and by C&F, months of cover, stock by days to expiry, multi-lot batches, stock that does not move, stock-outs. |
| `04_expiry_claims.ipynb` | Claims by quarter and as % of sales, type, status, verifier, time to credit, partial credits, invoice references and remarks, timing against expiry, claim numbers, likely resubmissions, top C&Fs/SKUs/stockists. |
| `05_claim_emails.ipynb` | The 30 claim emails: dates, sender against mailbox rule, subjects, regex extraction of batch, quantity, invoice, claim number and product (no language model), match to masters, sales and the register. |
| `06_cross_dataset_links.ipynb` | Exploratory only, no rupee sizing: return rate on scheme and non-scheme purchases, by shelf life at purchase and by C&F; short-dated C&F stock beside claims; time from scheme purchase to claim. |

Each notebook opens with what the file is, the question and the link to `notes/01_discovery_findings.md`, explains
each table or chart under "What this shows", and closes with "Key observations" whose numbers are all printed by
cells above. Where a figure overlaps a headline in `notes/01`, the computed value is printed beside the notes value.
Row-level tables keep `src_row` (line number in the raw CSV, header = line 1); emails are identified by `email_id`.

## Rerun

```
.venv/bin/pip install -r eda/requirements.txt      # once
cd eda && ../.venv/bin/jupyter nbconvert --to notebook --execute --inplace *.ipynb
```

The notebooks must be run from `eda/` (they find `discovery/` and `pilot/` one level up). A full run takes about
20 seconds.
