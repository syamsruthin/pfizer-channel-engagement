// Shapes of what the API returns. Only the fields the screens use are listed.

export type Evidence = { file: string; rows: number[]; row_count: number; values?: Record<string, unknown> };

export type Email = {
  email_id: string;
  received_date: string;                 // dd-mm-yyyy, as in claim_emails.csv
  from_name: string;
  stockist_code_by_mailbox_rule: string;
  subject: string;
  body: string;
};

export type Cost = { model_calls: number; tokens: number; seconds: number };

type RunCommon = { decided_by?: string; note: string; note_by: string; cost: Cost };

export type Check = { check: string; clause: string; status: string; message: string; evidence: Evidence[] };

export type ClaimLine = {
  line: { product_text?: string; sku_code?: string | null; batch_no?: string | null; qty?: number | null; invoice_ref?: string | null };
  recommendation: string;
  checks: Check[];
};

export type ClaimResult = RunCommon & {
  view: 'email' | 'claim';
  recommendation: string;
  claim_no?: string;
  claim_date?: string;
  source?: { file: string; email_id?: string; rows?: number[] };
  notes?: string[];
  lines: ClaimLine[];
};

export type SchemeRow = {
  cnf_code: string;
  sku_code: string;
  product: string;
  tier: string;
  stock_packs: number;
  last_scheme_packs: number;
  first_batch?: string;
  months_left_first_batch?: number;
  rsl_first_batch_pct?: number;
  expected_return_pct?: number;
  expected_return_inr?: number;
  recommendation: string;
  reason: string;
  clause: string;
  evidence: Evidence[];
};

// One C&F's share of the quarter's free goods (information only: the POL 4.4 cap is on the whole portfolio).
export type FreeGoodsByCnf = {
  cnf_code: string;
  primary_inr: number;
  free_goods_inr: number;
  free_goods_pct: number;
  above_cap_rate: boolean;
  evidence: Evidence[];
};

export type SchemeResult = RunCommon & {
  view: 'scheme';
  as_of: string;
  summary: {
    pairs: number;
    leave_out: number;
    expected_return_inr: number;
    extra_from_scheme_inr: number;
    free_goods_last_quarter_inr: number;
    primary_last_quarter_inr: number;
    free_goods_pct: number;
    cap_pct: number;
    free_goods_window_from: string;     // ISO date, first day of the quarter
    free_goods_window_to: string;       // ISO date, last invoice date in it
    free_goods_by_cnf: FreeGoodsByCnf[];
  };
  not_checked: { test: string; clause: string; why: string }[];
  rate_table: { months_left: string; on_scheme: boolean; return_pct: number; invoice_lines: number }[];
  rate_source: string;
  rate_method: string;                // how return_rates() works, written by the API from its own constants
  rows: SchemeRow[];
};

export type FrozenLot = {
  sku_code: string;
  product: string;
  batch_no: string;
  packs: number;
  last_pick_day: string;
  last_pick_clause: string;
  value_inr: number;
  recommendation: string;
  reason: string;
  clause: string;
  evidence: Evidence[];
};

export type ZeroStock = {
  sku_code: string;
  product: string;
  monthly_outward_packs: number;
  recommendation: string;
  reason: string;
  clause: string;
  source_cnf?: string;
  spare_packs?: number;
  evidence: Evidence[];
};

export type StockResult = RunCommon & {
  view: 'stock';
  found: boolean;
  message?: string;
  cnf_code: string;
  city: string;
  as_of: string;
  summary: {
    stock_value_inr: number;
    months_of_cover: number | null;
    skus_at_zero: number;
    skus_total: number;
    frozen_lots: number;
    frozen_value_inr: number;
  };
  frozen_lots: FrozenLot[];
  zero_stock: ZeroStock[];
};

// GET /api/inbox (agent/inbox.py): one row per mailbox email, re-checked from its stored reading. No model call.
export type StatusAnswer = { claim_no: string; register_status: string; credit_note_due: string; clause: string; said: string };

export type InboxRow = {
  email_id: string;
  received_date: string;                 // yyyy-mm-dd
  from_name: string;
  stockist_code: string | null;
  stockist_name: string | null;
  kind: string | null;                   // claim, resubmission, status query, not a claim, reader failed; null if not checked
  recommendation: string | null;
  decided_by: string | null;
  value_inr: number | null;
  value_source: { file: string; rows: number[]; how: string } | null;
  value_note: string | null;
  deciding_check: string | null;
  deciding_clause: string | null;
  credit_note_due: string | null;        // yyyy-mm-dd
  credit_note_clause: string | null;
  status_answer: StatusAnswer | null;
  read_by: string | null;
  read_on: string | null;
  note: string | null;
};

export type InboxSummary = {
  claims: { rows: number; by_recommendation: Record<string, number>; value_inr: number; with_value: number; without_value: number; value_how: string };
  other: { rows: number; by_kind: Record<string, number> };
};

export type Inbox = { rows: InboxRow[]; summary: InboxSummary; cost: Cost };
