// The claims inbox's pure helpers: tabs, sort, filter and words. Display only: nothing here makes a number or a
// recommendation; every count and total comes from GET /api/inbox (agent/inbox.py).
import { dateText } from './format';
import type { InboxRow } from './types';
import { recWord } from './words';

export type Tab = 'claims' | 'other';
export type Order = 'due' | 'received-old' | 'received-new' | 'value';

// The same split as agent/inbox.py summary(): claims and resubmissions; everything else (status query, not a claim,
// reader failed, not checked) is the other tab.
export const tabOf = (r: InboxRow): Tab => (r.kind === 'claim' || r.kind === 'resubmission' ? 'claims' : 'other');

// What the Recommended column and the filter chips call a row: "STATUS" for a status query answered from the register,
// "NOT CHECKED" for a row the checks did not run on, else the server's recommendation.
export const recKey = (r: InboxRow): string => (r.status_answer ? 'STATUS' : r.recommendation ?? 'NOT CHECKED');
export const recKeyWord = (key: string) => (key === 'STATUS' ? 'Status' : key === 'NOT CHECKED' ? 'Not checked' : recWord(key));

// Dates are yyyy-mm-dd, so text order is date order. Missing values go last in every order; ties keep the server's order.
const byDateAsc = (a: string | null, b: string | null) => (a === b ? 0 : a === null ? 1 : b === null ? -1 : a < b ? -1 : 1);
const byValueDesc = (a: number | null, b: number | null) => (a === b ? 0 : a === null ? 1 : b === null ? -1 : b - a);

export function sortRows(rows: InboxRow[], order: Order): InboxRow[] {
  const cmp: Record<Order, (a: InboxRow, b: InboxRow) => number> = {
    due: (a, b) => byDateAsc(a.credit_note_due, b.credit_note_due) || byValueDesc(a.value_inr, b.value_inr),
    'received-old': (a, b) => byDateAsc(a.received_date, b.received_date),
    'received-new': (a, b) => byDateAsc(b.received_date, a.received_date),
    value: (a, b) => byValueDesc(a.value_inr, b.value_inr),
  };
  return [...rows].sort(cmp[order]);
}

// Every word typed must appear in the row: id, sender, stockist name and code, kind, reason, note or status answer.
export function matchesRow(r: InboxRow, filter: string): boolean {
  const hay = [r.email_id, r.from_name, r.stockist_name, r.stockist_code, r.kind, r.deciding_check, r.value_note, r.status_answer?.said, r.note]
    .filter(Boolean).join(' ').toLowerCase();
  return filter.toLowerCase().split(/\s+/).filter(Boolean).every((w) => hay.includes(w));
}

// One tab's rows as shown: chip (a recKey, or '' for all), text filter, then order.
export function shownRows(rows: InboxRow[], tab: Tab, chip: string, filter: string, order: Order): InboxRow[] {
  return sortRows(rows.filter((r) => tabOf(r) === tab && (!chip || recKey(r) === chip) && matchesRow(r, filter)), order);
}

// The chips for a tab: each recKey present, with its count, in first-seen order of the server's rows.
export function chipCounts(rows: InboxRow[], tab: Tab): [string, number][] {
  const counts = new Map<string, number>();
  rows.filter((r) => tabOf(r) === tab).forEach((r) => counts.set(recKey(r), (counts.get(recKey(r)) ?? 0) + 1));
  return [...counts];
}

// The review page's ‹ › order: the order the inbox showed when the row was opened (router state), if it holds this email;
// else (a deep link) this email's tab in the default order. Empty if the email is not in the inbox.
export function pagerOrder(rows: InboxRow[], id: string, fromInbox: unknown): string[] {
  if (Array.isArray(fromInbox) && fromInbox.includes(id)) return fromInbox as string[];
  const row = rows.find((r) => r.email_id === id);
  return row ? shownRows(rows, tabOf(row), '', '', 'due').map((r) => r.email_id) : [];
}

// "5 approve · 10 need a person · 7 reject", from the summary's counts (Approve, Needs a person, Reject first).
const REC_ORDER = ['APPROVE', 'NEEDS A PERSON', 'REJECT'];
export function recCountsText(byRec: Record<string, number>): string {
  const keys = Object.keys(byRec).sort((a, b) => (REC_ORDER.indexOf(a) + 1 || 99) - (REC_ORDER.indexOf(b) + 1 || 99));
  return keys.map((k) => {
    const n = byRec[k];
    const word = k === 'NEEDS A PERSON' ? (n === 1 ? 'needs a person' : 'need a person') : recKeyWord(k).toLowerCase();
    return `${n} ${word}`;
  }).join(' · ');
}

// "5 status queries · 3 not a claim", from the summary's counts by kind.
const PLURAL: Record<string, string> = { 'status query': 'status queries' };
export const kindCountsText = (byKind: Record<string, number>) =>
  Object.entries(byKind).map(([k, n]) => `${n} ${n === 1 ? k : PLURAL[k] ?? k}`).join(' · ');

// "Readings stored on 16 Nov 2026 by openai/gpt-4o-mini" (each distinct date and model once); undefined if none stored.
export function readingsText(rows: InboxRow[]): string | undefined {
  const on = [...new Set(rows.map((r) => r.read_on).filter((x): x is string => !!x))].map(dateText);
  const by = [...new Set(rows.map((r) => r.read_by).filter((x): x is string => !!x))];
  return on.length ? `Readings stored on ${on.join(', ')} by ${by.join(', ') || 'an unrecorded model'}` : undefined;
}
