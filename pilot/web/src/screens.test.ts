// The pure helpers inside the screens. No rendering, no DOM.
import { describe, expect, it } from 'vitest';
import { splitChecks } from './ClaimReview';
import { matchesFilter, preview, sortEmails } from './Claims';
import { toGrid } from './Schemes';
import { lotsByBlockDate } from './Stock';
import type { Check, Email, SchemeRow, StockResult } from './types';
import { checkName, recTone, recWord } from './words';

const mail = (id: string, date: string, extra: Partial<Email> = {}): Email => ({
  email_id: id, received_date: date, from_name: 'New Medicos', stockist_code_by_mailbox_rule: 'STK0043', subject: 'Claim', body: 'batch D2500228', ...extra,
});

describe('inbox', () => {
  const list = [mail('A', '05-10-2026'), mail('B', '01-10-2026'), mail('C', '20-09-2026')];
  it('sorts by received date, oldest or newest first', () => {
    expect(sortEmails(list, false).map((e) => e.email_id)).toEqual(['C', 'B', 'A']);
    expect(sortEmails(list, true).map((e) => e.email_id)).toEqual(['A', 'B', 'C']);
  });
  it('filters on every word typed, in any case, across sender, code, subject and body', () => {
    expect(matchesFilter(mail('X', '01-10-2026'), 'medicos d2500228')).toBe(true);
    expect(matchesFilter(mail('X', '01-10-2026'), 'stk0043')).toBe(true);
    expect(matchesFilter(mail('X', '01-10-2026'), 'medicos kolkata')).toBe(false);
    expect(matchesFilter(mail('X', '01-10-2026'), '  ')).toBe(true);
  });
  it('previews the body on one line, cut with an ellipsis', () => {
    expect(preview('Sir,\n\nplease  check')).toBe('Sir, please check');
    expect(preview('a'.repeat(200), 10)).toBe('aaaaaaaaa…');
  });
});

const chk = (check: string, status: string): Check => ({ check, status, clause: '', message: '', evidence: [] });

describe('claim checks', () => {
  it('shows failed first, then needs a person, then notes; folds the passed ones', () => {
    const { open, passed } = splitChecks([chk('party', 'pass'), chk('value', 'note'), chk('quantity', 'person'), chk('window', 'fail'), chk('batch', 'pass')]);
    expect(open.map((c) => c.check)).toEqual(['window', 'quantity', 'value']);
    expect(passed.map((c) => c.check)).toEqual(['party', 'batch']);
  });
  it('names checks in plain words, and falls back for a new one', () => {
    expect(checkName('quantity')).toBe('Supplied to this stockist');
    expect(checkName('billing_cfa')).toBe('Billing cfa');
  });
  it('words recommendations for badges', () => {
    expect(recWord('NO OBJECTION ON STOCK OR SHELF LIFE')).toBe('No objection');
    expect(recTone('REJECT')).toBe('bad');
    expect(recWord('SOMETHING NEW')).toBe('Something new');
  });
});

describe('scheme grid', () => {
  it('groups rows into one entry per product with a cell per C&F', () => {
    const row = (cnf: string, sku: string) => ({ cnf_code: cnf, sku_code: sku, product: 'P' + sku, tier: 'A' }) as SchemeRow;
    const g = toGrid([row('CF-E01', '1'), row('CF-E01', '2'), row('CF-N01', '1')]);
    expect(g.map((p) => p.sku)).toEqual(['1', '2']);
    expect(Object.keys(g[0].cells)).toEqual(['CF-E01', 'CF-N01']);
  });
});

describe('stock board', () => {
  it('merges lots from every C&F, soonest block date first, keeping each lot\'s C&F', () => {
    const res = (cnf: string, dates: string[]) => ({
      cnf_code: cnf, as_of: '2026-09-30', frozen_lots: dates.map((d) => ({ blocked_from: d, batch_no: cnf + d })),
    }) as unknown as StockResult;
    const lots = lotsByBlockDate([res('CF-E01', ['2027-04-01', '2027-03-01']), res('CF-N01', ['2027-03-15'])]);
    expect(lots.map((l) => [l.cnf, l.blocked_from])).toEqual([['CF-E01', '2027-03-01'], ['CF-N01', '2027-03-15'], ['CF-E01', '2027-04-01']]);
  });
});
