"""Clean the seven raw extracts and write them to data/. Run: python scripts/prepare_data.py

Load and clean the seven extracts once. Every frame keeps `src_row`, the line number in
the raw CSV (header = line 1), so any figure can be traced back to file and rows.

Cleaning steps (each one is counted and printed by `report()`):
  - codes: strip spaces, upper-case, normalise 'PFL-1303' -> 'PFL1303', 'CFE01' -> 'CF-E01'
  - dates: three formats (dd-mm-yyyy, yyyy-mm-dd, dd-Mon-yyyy) parsed explicitly
  - numbers: strip thousands separators
  - exact duplicate rows (after normalising) removed, keeping the first
  - scheme_code: '', 'NA', '-' -> None
"""
from pathlib import Path

import pandas as pd

RAW = Path(__file__).resolve().parent.parent.parent / "data-pack" / "data"   # raw extracts, never edited
OUT = Path(__file__).resolve().parent.parent / "data"                       # cleaned copies the app loads
STATS: dict = {}


def _read(name: str) -> pd.DataFrame:
    df = pd.read_csv(RAW / name, dtype=str, keep_default_na=False)
    df.insert(0, "src_row", range(2, len(df) + 2))
    return df


def _date(s: pd.Series) -> pd.Series:
    s = s.str.strip()
    out = pd.to_datetime(s, format="%d-%m-%Y", errors="coerce")
    for fmt in ("%Y-%m-%d", "%d-%b-%Y"):
        out = out.fillna(pd.to_datetime(s, format=fmt, errors="coerce"))
    bad = int((out.isna() & (s != "")).sum())
    assert bad == 0, f"{bad} unparseable dates"
    return out


def _num(s: pd.Series) -> pd.Series:
    return pd.to_numeric(s.str.replace(",", "").str.strip().replace("", None), errors="raise")


def _code(s: pd.Series) -> pd.Series:
    return s.str.strip().str.upper()


def _dedupe(df: pd.DataFrame, name: str) -> pd.DataFrame:
    cols = [c for c in df.columns if c != "src_row"]
    before = len(df)
    df = df.drop_duplicates(subset=cols, keep="first").reset_index(drop=True)
    STATS[name] = {"raw_rows": before, "exact_duplicates_removed": before - len(df), "rows": len(df)}
    return df


def skus() -> pd.DataFrame:
    df = _read("sku_master.csv")
    for c in ("shelf_life_months", "pts_inr", "mrp_inr"):
        df[c] = _num(df[c])
    return df


def batches() -> pd.DataFrame:
    df = _read("batch_master.csv")
    df["batch_no"] = _code(df["batch_no"])
    df["mfg_date"], df["expiry_date"] = _date(df["mfg_date"]), _date(df["expiry_date"])
    df["batch_qty_packs"] = _num(df["batch_qty_packs"])
    return df


def stockists() -> pd.DataFrame:
    df = _read("stockist_master.csv")
    df["appointed_on"] = _date(df["appointed_on"])
    return df


def sales() -> pd.DataFrame:
    df = _read("primary_sales.csv")
    for c in ("stockist_code", "sku_code", "batch_no", "cnf_code", "invoice_no"):
        df[c] = _code(df[c])
    df["invoice_date"] = _date(df["invoice_date"])
    for c in ("ordered_qty", "invoiced_qty", "free_qty", "pts_inr", "net_value_inr"):
        df[c] = _num(df[c])
    df["scheme_code"] = df["scheme_code"].str.strip().replace({"": None, "NA": None, "-": None})
    df = _dedupe(df, "primary_sales")
    df["fy_q"] = df["invoice_date"].apply(fy_quarter)
    return df


def snapshots() -> pd.DataFrame:
    df = _read("cnf_stock_snapshot.csv")
    df["cnf_code"] = _code(df["cnf_code"]).str.replace(r"^CF-?", "CF-", regex=True)
    df["batch_no"] = _code(df["batch_no"])
    df["snapshot_date"], df["expiry_date"] = _date(df["snapshot_date"]), _date(df["expiry_date"])
    for c in ("qty_on_hand_packs", "avg_monthly_outward_packs"):
        df[c] = _num(df[c])
    return _dedupe(df, "cnf_stock_snapshot")


def claims() -> pd.DataFrame:
    df = _read("expiry_claims.csv")
    for c in ("stockist_code", "batch_no", "cnf_code", "original_invoice_ref", "claim_no"):
        df[c] = _code(df[c])
    df["sku_code"] = _code(df["sku_code"]).str.replace("-", "")
    for c in ("claim_date", "expiry_date_as_claimed", "credit_note_date"):
        df[c] = _date(df[c])
    for c in ("qty_claimed", "claim_value_inr", "credit_value_inr"):
        df[c] = _num(df[c])
    df = _dedupe(df, "expiry_claims")
    df["fy_q"] = df["claim_date"].apply(fy_quarter)
    return df


def fy_quarter(d) -> str:
    """Indian financial year quarter, e.g. 2026-05-10 -> 'FY27Q1'."""
    fy = d.year + 1 if d.month >= 4 else d.year
    q = (d.month - 4) % 12 // 3 + 1
    return f"FY{fy % 100}Q{q}"


def rows(df: pd.DataFrame, n: int = 8) -> str:
    """Compact source-row reference for the hypothesis log."""
    r = sorted(df["src_row"].tolist())
    return f"{len(r)} rows, e.g. {r[:n]}"


if __name__ == "__main__":
    import shutil
    OUT.mkdir(exist_ok=True)
    for name, f in (("sku_master", skus), ("batch_master", batches), ("stockist_master", stockists), ("primary_sales", sales),
                    ("cnf_stock_snapshot", snapshots), ("expiry_claims", claims)):
        df = f().drop(columns=["fy_q"], errors="ignore")
        df.to_csv(OUT / f"{name}.csv", index=False, date_format="%Y-%m-%d")
        print(name, len(df))
    shutil.copy(RAW / "claim_emails.csv", OUT / "claim_emails.csv")   # untrusted text, kept exactly as received
    print(STATS)
