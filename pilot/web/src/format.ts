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
