// Plain words for what the API returns as codes. Display only: nothing here changes a result.

// Check names, as in production_plan/03_ui_ux_redesign.md §5.2.
const CHECK_NAMES: Record<string, string> = {
  party: 'Stockist identified',
  batch: 'Batch and product',
  window: 'Claim window',
  quantity: 'Supplied to this stockist',
  repeat: 'Earlier claims',
  original: 'Original claim',
  invoice: 'Invoice quoted',
  ledger: 'No invoice: ledger route',
  value: 'Value',
  settlement: 'Wait for credit note',
};

export function checkName(code: string): string {
  if (CHECK_NAMES[code]) return CHECK_NAMES[code];
  const s = code.replace(/_/g, ' ');
  return s.charAt(0).toUpperCase() + s.slice(1);
}

export type Tone = 'ok' | 'bad' | 'warn' | 'info';

// Check outcomes, in the order they are shown: what needs attention first.
const STATUS: Record<string, { word: string; tone: Tone; order: number }> = {
  fail: { word: 'Not met', tone: 'bad', order: 0 },
  person: { word: 'Needs a person', tone: 'warn', order: 1 },
  not_found: { word: 'Not found', tone: 'warn', order: 1 },
  note: { word: 'Note', tone: 'info', order: 2 },
  pass: { word: 'Met', tone: 'ok', order: 3 },
};

export const statusWord = (s: string) => STATUS[s]?.word ?? s;
export const statusTone = (s: string): Tone => STATUS[s]?.tone ?? 'info';
export const statusOrder = (s: string) => STATUS[s]?.order ?? 2;

// Recommendations: a short word for badges, and a tone. The full server wording stays available as a title.
const RECS: Record<string, { word: string; tone: Tone }> = {
  APPROVE: { word: 'Approve', tone: 'ok' },
  REJECT: { word: 'Reject', tone: 'bad' },
  'NEEDS A PERSON': { word: 'Needs a person', tone: 'warn' },
  'NOT FOUND': { word: 'Not found', tone: 'warn' },
  'NOT A CLAIM': { word: 'Not a claim', tone: 'info' },
  'LEAVE OUT': { word: 'Leave out', tone: 'bad' },
  'NO OBJECTION ON STOCK OR SHELF LIFE': { word: 'No objection', tone: 'ok' },
  'PICK FIRST': { word: 'Pick first', tone: 'warn' },
  'REQUEST RETURN TO CDC': { word: 'Request return to CDC', tone: 'info' },
};

export const recWord = (r: string) => RECS[r]?.word ?? r.charAt(0) + r.slice(1).toLowerCase();
export const recTone = (r: string): Tone => RECS[r]?.tone ?? 'info';

// Icon, word and colour together, so meaning is never carried by colour alone.
export const TONE_ICON: Record<Tone, string> = { ok: '✓', bad: '✕', warn: '!', info: 'i' };

// The six C&Fs in the extracts (cnf_stock_snapshot.csv). The scheme view returns codes only.
export const CNFS: { code: string; city: string }[] = [
  { code: 'CF-N01', city: 'Gurugram' },
  { code: 'CF-N02', city: 'Lucknow' },
  { code: 'CF-E01', city: 'Kolkata' },
  { code: 'CF-W01', city: 'Bhiwandi' },
  { code: 'CF-S01', city: 'Chennai' },
  { code: 'CF-S02', city: 'Hyderabad' },
];
export const cityOf = (code: string) => CNFS.find((c) => c.code === code)?.city ?? code;

// 'packs_supplied_incl_free' -> 'packs supplied incl free', for the evidence drawer.
export const fieldLabel = (key: string) => key.replace(/_/g, ' ');
