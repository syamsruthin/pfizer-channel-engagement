// Rupee formats with Indian grouping: last three digits, then pairs (₹48,29,770).
const LAKH = 1_00_000;
const CRORE = 1_00_00_000;
const NOT_AVAILABLE = 'not available';

// Round to paise first, so float noise (289999.99999999994) cannot change a digit.
const toPaise = (n: number) => Math.round(n * 100) / 100;

// Full amount. Paise only when there are any, then always two digits: ₹48,29,770 or ₹1,234.50.
export function inrExact(n: number): string {
  if (!Number.isFinite(n)) return NOT_AVAILABLE;
  const p = toPaise(n);
  const sign = p < 0 ? '-' : '';            // -0 and -0.004 are not below zero, so they show ₹0
  const a = Math.abs(p);
  const digits = Number.isInteger(a) ? 0 : 2;
  return sign + '₹' + a.toLocaleString('en-IN', { minimumFractionDigits: digits, maximumFractionDigits: digits });
}

// Short form: ₹34,415 under a lakh; ₹5.4 L from a lakh; ₹2.4 cr from a crore.
// Lakh and crore figures are rounded to one decimal (half away from zero, trailing ".0" dropped),
// so screens must offer the exact figure (inrExact) beside them.
export function inr(n: number): string {
  if (!Number.isFinite(n)) return NOT_AVAILABLE;
  const p = toPaise(n);
  const sign = p < 0 ? '-' : '';
  const a = Math.abs(p);                     // round the size; the sign is added back, so halves go away from zero
  const rupees = Math.round(a);
  if (rupees < LAKH) return inrExact(p < 0 ? -rupees : rupees);
  const lakhs = Math.round(a / (LAKH / 10)) / 10;
  if (lakhs < 100) return `${sign}₹${lakhs} L`;   // 99,99,999 rounds to 100 L, so it falls through to ₹1 cr
  return `${sign}₹${Math.round(a / (CRORE / 10)) / 10} cr`;
}

const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];

// '2026-10-01' (API dates) or '01-10-2026' (claim_emails.csv) -> [2026, 10, 1]; undefined if neither.
function parts(s: string): [number, number, number] | undefined {
  let m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s);
  if (m) return [+m[1], +m[2], +m[3]];
  m = /^(\d{2})-(\d{2})-(\d{4})$/.exec(s);
  if (m) return [+m[3], +m[2], +m[1]];
  return undefined;
}

// One date style on every screen: 01 Oct 2026. Anything unreadable is shown as it came.
export function dateText(s: string): string {
  const p = parts(s);
  if (!p || p[1] < 1 || p[1] > 12) return s;
  return `${String(p[2]).padStart(2, '0')} ${MONTHS[p[1] - 1]} ${p[0]}`;
}

// A number for sorting dates in either style (yyyymmdd); 0 if unreadable, so those sort first.
export function dateKey(s: string): number {
  const p = parts(s);
  return p ? p[0] * 10000 + p[1] * 100 + p[2] : 0;
}

// Whole days from one date to another (negative if the second is earlier); undefined if either is unreadable.
export function daysBetween(from: string, to: string): number | undefined {
  const a = parts(from), b = parts(to);
  if (!a || !b) return undefined;
  return Math.round((Date.UTC(b[0], b[1] - 1, b[2]) - Date.UTC(a[0], a[1] - 1, a[2])) / 86_400_000);
}

export const count = (n: number) => n.toLocaleString('en-IN');

// The lot card's date line: "Last day it can be picked: 01 Mar 2027 · 152 days after the data date".
// The day count is left off if either date is unreadable.
export function lastPickText(lastPickDay: string, asOf: string): string {
  const days = daysBetween(asOf, lastPickDay);
  return `Last day it can be picked: ${dateText(lastPickDay)}` + (days === undefined ? '' : ` · ${count(days)} days after the data date`);
}
