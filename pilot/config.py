"""Every policy number the pilot uses, in one place, with the document and clause it comes from.

POL = CO-POL-014 v4.2, Trade Terms, Schemes and Returns Policy (data-pack/02).
AGR = SC-AGR-CF-003, C&F Agency Agreement (data-pack/03).
No policy number may appear anywhere else in the code or in a prompt.
"""
from datetime import date

# --- Claims (POL section 5)
NEAR_EXPIRY_DAYS_BEFORE = 90      # POL 5.2: near-expiry claims from 90 days before expiry
EXPIRED_DAYS_AFTER = 90           # POL 5.2: expired claims up to 90 days after expiry, never later
TRANSIT_CLAIM_DAYS = 7            # POL 5.2: breakage / short supply within 7 days of invoice
LEDGER_ROUTE_FROM = date(2025, 4, 1)  # POL 5.4 (added in v4.2): no-invoice claims via ledger + Area Manager approval
CN_DAYS = 30                      # POL 5.6: credit note within 30 days of receipt
VERIFY_WORKING_DAYS = 10          # POL 5.6: physical verification within 10 working days

# --- Schemes (POL section 4)
SCHEME_CAP_PCT = 3.0              # POL 4.4: free goods at PTS <= 3% of the quarter's primary sales
SCHEME_STOCK_NORM_MONTHS = 2.5    # POL 4.5: no scheme where stockist stock > 2.5 months of average secondary
SCHEME_MOQ_MULTIPLE = 1.5         # POL Annexure B: minimum order 1.5x average monthly purchase, previous 3 months
SCHEME_MOQ_LOOKBACK_MONTHS = 3   # POL Annexure B: average monthly purchase over the previous three months
SCHEME_WINDOW_START_DAY = 22      # POL Annexure B: valid from the 22nd of the quarter's last month
TIER_A = ("PFL1001", "PFL1002", "PFL1003", "PFL1101", "PFL1102", "PFL1103", "PFL1105", "PFL1202", "PFL1301", "PFL1303")  # POL Annexure B
TIER_B = ("PFL1004", "PFL1104", "PFL1201", "PFL1302", "PFL1401")                                                          # POL Annexure B

# --- Stock at the C&F (POL section 7, AGR Schedule 2)
MIN_RSL_SHARE = 0.60              # POL 7.1: at least 60% of shelf life left on the invoice date
BLOCK_DAYS_TO_EXPIRY = 60         # POL 7.1 / AGR Sch 2 2.3: under 60 days to expiry is blocked, then destroyed (POL 7.2)
TOP_UP_MONTHS = 2.0               # AGR Sch 2 2.2: C&F stock topped up to two months of allocated volume
RETURN_TO_CDC_DAYS = 14           # AGR Sch 2 2.5: a return to the CDC takes 10 to 14 days
FROZEN_MIN_UNCHANGED_MONTH_ENDS = 3  # method choice, not a policy clause: a lot with the same quantity at 3 or more
                                     # month-end snapshots in a row is listed as not moving (stock view)

# --- Data limits (data-pack/01 section 5)
SALES_EXTRACT_START = date(2024, 4, 1)   # primary_sales.csv starts here; supplies before it cannot be seen
BATCH_MASTER_START = date(2023, 10, 1)   # batch_master.csv covers batches made from Oct 2023; older ones were archived
DATA_AS_OF = date(2026, 9, 30)           # last day of the sales, stock and claims extracts

CLAUSES = {
    "window": "CO-POL-014 §5.2", "invoice": "CO-POL-014 §5.3", "ledger": "CO-POL-014 §5.4", "quantity": "CO-POL-014 §5.5",
    "repeat": "CO-POL-014 §5.6", "settlement": "CO-POL-014 §5.6", "value": "CO-POL-014 §5.7", "billing_cfa": "CO-POL-014 §5.1", "party": "CO-POL-014 §8.3",
    "stock_norm": "CO-POL-014 §4.5", "moq": "CO-POL-014 Annexure B", "cap": "CO-POL-014 §4.4", "rsl": "CO-POL-014 §7.1", "block": "CO-POL-014 §7.1–7.2; SC-AGR-CF-003 Sch 2 §2.3",
    "fefo": "SC-AGR-CF-003 §6.3", "return_cdc": "SC-AGR-CF-003 Sch 2 §2.5",
}
