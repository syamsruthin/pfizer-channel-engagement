// The pure helpers inside the screens. No rendering, no DOM.
import { describe, expect, it } from 'vitest';
import { splitChecks } from './ClaimReview';
import { toGrid } from './Schemes';
import { lotsByLastPickDay } from './Stock';
import type { Check, SchemeRow, StockResult } from './types';
import { checkName, recTone, recWord } from './words';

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
  it('merges lots from every C&F, soonest last pick day first, keeping each lot\'s C&F', () => {
    const res = (cnf: string, dates: string[]) => ({
      cnf_code: cnf, as_of: '2026-09-30', frozen_lots: dates.map((d) => ({ last_pick_day: d, batch_no: cnf + d })),
    }) as unknown as StockResult;
    const lots = lotsByLastPickDay([res('CF-E01', ['2027-04-01', '2027-03-01']), res('CF-N01', ['2027-03-15'])]);
    expect(lots.map((l) => [l.cnf, l.last_pick_day])).toEqual([['CF-E01', '2027-03-01'], ['CF-N01', '2027-03-15'], ['CF-E01', '2027-04-01']]);
  });
});
