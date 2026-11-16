"""Loads the cleaned extracts once and answers exact lookups. Every result carries its evidence:
the raw file name and the line number(s) in that file (`src_row`, header = line 1).

The files in data/ are written by scripts/prepare_data.py from the raw extracts. Nothing here guesses:
a lookup that finds nothing returns None or an empty list.
"""
import json
from functools import lru_cache
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"
DATES = {"batch_master": ["mfg_date", "expiry_date"], "primary_sales": ["invoice_date"], "stockist_master": ["appointed_on"],
         "cnf_stock_snapshot": ["snapshot_date", "expiry_date"], "expiry_claims": ["claim_date", "expiry_date_as_claimed", "credit_note_date"]}


@lru_cache(maxsize=None)
def table(name: str) -> pd.DataFrame:
    df = pd.read_csv(DATA / f"{name}.csv", parse_dates=DATES.get(name, []), keep_default_na=False, na_values=[""],
                     dtype={"batch_no": str, "original_invoice_ref": str, "scheme_code": str})
    for col in ("batch_no", "original_invoice_ref"):
        if col in df:
            df[col] = df[col].fillna("")
    return df


def ev(file: str, rows, **values) -> dict:
    """One evidence item: where a fact came from and the values used."""
    rows = sorted(int(r) for r in (rows if hasattr(rows, "__iter__") else [rows]))
    return {"file": f"{file}.csv", "rows": rows[:12], "row_count": len(rows), "values": values}


def sku(sku_code: str) -> dict | None:
    df = table("sku_master")
    hit = df[df.sku_code == sku_code]
    return None if hit.empty else hit.iloc[0].to_dict()


def batch(batch_no: str) -> dict | None:
    df = table("batch_master")
    hit = df[df.batch_no == batch_no.strip().upper()]
    return None if hit.empty else hit.iloc[0].to_dict()


def stockist(code: str) -> dict | None:
    df = table("stockist_master")
    hit = df[df.stockist_code == code.strip().upper()]
    return None if hit.empty else hit.iloc[0].to_dict()


def stockists_named(name: str) -> list[dict]:
    df = table("stockist_master")
    return df[df.stockist_name.str.lower() == name.strip().lower()].to_dict("records")


def supplied(stockist_code: str, batch_no: str) -> pd.DataFrame:
    """Invoice lines that supplied this batch to this stockist (billed and free packs)."""
    df = table("primary_sales")
    return df[(df.stockist_code == stockist_code) & (df.batch_no == batch_no)]


def batch_in_sales(batch_no: str) -> bool:
    return bool((table("primary_sales").batch_no == batch_no).any())


def invoice_lines(invoice_no: str) -> pd.DataFrame:
    df = table("primary_sales")
    return df[df.invoice_no == invoice_no]


def earlier_claims(stockist_code: str, batch_no: str) -> pd.DataFrame:
    """Claims already in the register for this stockist and batch, oldest first."""
    df = table("expiry_claims")
    return df[(df.stockist_code == stockist_code) & (df.batch_no == batch_no)].sort_values("claim_date")


def claim(claim_no: str) -> dict | None:
    df = table("expiry_claims")
    hit = df[df.claim_no == claim_no.strip().upper()]
    return None if hit.empty else hit.iloc[0].to_dict()


def emails() -> list[dict]:
    return pd.read_csv(DATA / "claim_emails.csv", dtype=str, keep_default_na=False).to_dict("records")


def readings() -> dict:
    """The model's stored readings of the mailbox emails, {email_id: {form, model, read_on}}, written by scripts/read_emails.py.
    {} if the file is not there."""
    p = DATA / "email_readings.json"
    return json.loads(p.read_text()) if p.exists() else {}
