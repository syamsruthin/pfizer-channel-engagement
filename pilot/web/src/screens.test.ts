// The pure helpers inside the screens. No rendering, no DOM.
import { describe, expect, it } from 'vitest';
import { splitChecks } from './ClaimReview';
import { aboveCapText, barWidth, capNote, EXTRA_TEXT, meterCaption, FREE_GOODS_EVIDENCE, freeGoodsLines, RATE_CAVEAT, toGrid, windowText } from './Schemes';
import { lotsByLastPickDay } from './Stock';
import type { Check, SchemeResult, SchemeRow, StockResult } from './types';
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

describe('scheme wording', () => {
  it('words the scheme part of expected back as an association above the off-scheme rate, never as a cause', () => {
    expect(EXTRA_TEXT).toBe('of it above the off-scheme rate (an association; on the low side, see "Return rates used")');
    expect(EXTRA_TEXT).not.toMatch(/because of the scheme|caused by/i);
  });
  it('says on the rates card that line-level rates blur the gap and the rupee figures are on the low side', () => {
    expect(RATE_CAVEAT).toContain('by invoice line');
    expect(RATE_CAVEAT).toContain('about ₹10 extra per ₹100');
    expect(RATE_CAVEAT).toContain('on the low side');
    expect(RATE_CAVEAT).not.toMatch(/because of the scheme|caused by/i);
  });
  it('says the rates feed only the expected-back figures: no leave-out depends on them and nothing is ranked', () => {
    expect(RATE_CAVEAT).toContain('no leave-out depends on them');
    expect(RATE_CAVEAT).not.toMatch(/rank/i);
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

describe('free goods by C&F', () => {
  const c = (code: string, pct: number, above: boolean) =>
    ({ cnf_code: code, primary_inr: 100, free_goods_inr: pct, free_goods_pct: pct, above_cap_rate: above, evidence: [] });
  const sm = {
    cap_pct: 3, free_goods_pct: 2.82, free_goods_window_from: '2026-07-01', free_goods_window_to: '2026-09-30', primary_last_quarter_inr: 600, free_goods_last_quarter_inr: 17,
    free_goods_by_cnf: [c('CF-E01', 3.5, true), c('CF-N01', 3.06, true), c('CF-N02', 2.4, false), c('CF-S01', 2.59, false),
                        c('CF-S02', 1.98, false), c('CF-W01', 3.4, true)],
  } as unknown as SchemeResult['summary'];
  const lines = freeGoodsLines(sm);

  it('lists the six C&Fs in the grid\'s column order whatever the API order, then All India with the national figures', () => {
    expect(lines.map((l) => l.name)).toEqual(['Gurugram', 'Lucknow', 'Kolkata', 'Bhiwandi', 'Chennai', 'Hyderabad', 'All India']);
    expect(lines[6]).toMatchObject({ name: 'All India', code: '', primary: 600, free: 17, pct: 2.82, marker: null, evidence: [] });
  });
  it('marks exactly the C&Fs the API flags, with words built from the cap', () => {
    expect(lines.filter((l) => l.marker).map((l) => l.code)).toEqual(['CF-N01', 'CF-E01', 'CF-W01']);
    expect(lines[0].marker).toBe('above 3% on its own');
    expect(aboveCapText(2.5)).toBe('above 2.5% on its own');
  });
  it('says the cap is on the whole portfolio, and never calls a C&F over the cap', () => {
    expect(capNote(3)).toContain('The 3% cap applies to the whole portfolio (CO-POL-014 §4.4), not to each C&F.');
    const words = [capNote(3), ...lines.map((l) => l.marker ?? ''), ...FREE_GOODS_EVIDENCE, meterCaption(3), 'All six C&Fs together', 'By C&F below',
                   windowText('2026-07-01', '2026-09-30')].join(' ').toLowerCase();
    expect(words).not.toMatch(/over the cap|exceed|violation/);
    expect(words.replace('is not a breach', '')).not.toContain('breach');
  });
  it('scales the bar so the cap mark sits two thirds along and stays within the bar', () => {
    expect(barWidth(3, 3)).toBeCloseTo(66.67, 1);
    expect(barWidth(4.5, 3)).toBe(100);
    expect(barWidth(9, 3)).toBe(100);
  });
  it('captions the bar from the cap: the line is the cap, the bar runs to 1.5 x cap', () => {
    expect(meterCaption(3)).toBe('Line = 3% cap · bar runs to 4.5%');
    expect(meterCaption(2)).toBe('Line = 2% cap · bar runs to 3%');
  });
  it('names the window from the API dates', () => {
    expect(windowText('2026-07-01', '2026-09-30')).toBe('01 Jul 2026 – 30 Sep 2026');
  });
});
