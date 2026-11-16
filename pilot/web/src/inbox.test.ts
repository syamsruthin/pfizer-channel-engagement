// The inbox's pure helpers (inbox.ts). No rendering, no DOM, no network.
import { describe, expect, it } from 'vitest';
import {
  chipCounts, kindCountsText, matchesRow, pagerOrder, readingsText, recCountsText, recKey, recKeyWord, shownRows, sortRows, tabOf,
} from './inbox';
import type { InboxRow } from './types';

const row = (id: string, extra: Partial<InboxRow> = {}): InboxRow => ({
  email_id: id, received_date: '2026-10-01', from_name: 'New Medicos', stockist_code: 'STK0043', stockist_name: 'New Medicos, Bareilly',
  kind: 'claim', recommendation: 'APPROVE', decided_by: 'Claims executive', value_inr: null, value_source: null, value_note: null,
  deciding_check: 'All checks met', deciding_clause: null, credit_note_due: null, credit_note_clause: null, status_answer: null,
  read_by: 'openai/gpt-4o-mini', read_on: '2026-11-16', note: null, ...extra,
});
const ids = (rows: InboxRow[]) => rows.map((r) => r.email_id);
const status = { claim_no: 'CLM-1', register_status: 'Pending', credit_note_due: '2026-09-24', clause: 'CO-POL-014 §5.6', said: 'Status query: pending, 6 days past §5.6' };

describe('tabs', () => {
  it('puts claims and resubmissions in the claims tab, everything else (and an unchecked row) in the other', () => {
    expect(['claim', 'resubmission', 'status query', 'not a claim', 'reader failed', null].map((k) => tabOf(row('A', { kind: k }))))
      .toEqual(['claims', 'claims', 'other', 'other', 'other', 'other']);
  });
  it('calls a status query answered from the register "Status", and a row with no result "Not checked"', () => {
    expect(recKey(row('A', { kind: 'status query', recommendation: null, status_answer: status }))).toBe('STATUS');
    expect(recKey(row('A', { recommendation: null }))).toBe('NOT CHECKED');
    expect(recKey(row('A', { kind: 'status query', recommendation: 'NOT FOUND' }))).toBe('NOT FOUND');
    expect(['STATUS', 'NOT CHECKED', 'NEEDS A PERSON'].map(recKeyWord)).toEqual(['Status', 'Not checked', 'Needs a person']);
  });
});

describe('sort', () => {
  const list = [
    row('A', { credit_note_due: null, value_inr: 90000, received_date: '2026-10-05' }),
    row('B', { credit_note_due: '2026-11-04', value_inr: 100, received_date: '2026-10-05' }),
    row('C', { credit_note_due: '2026-10-31', value_inr: null, received_date: '2026-10-01' }),
    row('D', { credit_note_due: '2026-10-31', value_inr: 500, received_date: '2026-10-02' }),
  ];
  it('defaults to credit note due, earliest first with none last, then value high to low with none last', () => {
    expect(ids(sortRows(list, 'due'))).toEqual(['D', 'C', 'B', 'A']);
  });
  it('sorts by received date either way, ties keeping the server order', () => {
    expect(ids(sortRows(list, 'received-old'))).toEqual(['C', 'D', 'A', 'B']);
    expect(ids(sortRows(list, 'received-new'))).toEqual(['A', 'B', 'D', 'C']);
  });
  it('sorts by value, highest first, no value last', () => {
    expect(ids(sortRows(list, 'value'))).toEqual(['A', 'D', 'B', 'C']);
  });
});

describe('filter', () => {
  it('needs every word typed, in any case, across stockist, code, id, kind and reason', () => {
    const r = row('EML-010', { deciding_check: 'Claim window' });
    expect(matchesRow(r, 'bareilly window')).toBe(true);
    expect(matchesRow(r, 'stk0043 eml-010')).toBe(true);
    expect(matchesRow(r, 'bareilly kolkata')).toBe(false);
    expect(matchesRow(r, '  ')).toBe(true);
  });
  it('shows one tab, one chip and the filter, in the chosen order', () => {
    const rows = [row('A', { recommendation: 'REJECT' }), row('B'), row('C', { kind: 'not a claim', recommendation: 'NOT A CLAIM' }), row('D')];
    expect(ids(shownRows(rows, 'claims', '', '', 'due'))).toEqual(['A', 'B', 'D']);
    expect(ids(shownRows(rows, 'claims', 'APPROVE', '', 'due'))).toEqual(['B', 'D']);
    expect(ids(shownRows(rows, 'other', '', '', 'due'))).toEqual(['C']);
    expect(ids(shownRows(rows, 'claims', '', 'kolkata', 'due'))).toEqual([]);
    expect(chipCounts(rows, 'claims')).toEqual([['REJECT', 1], ['APPROVE', 2]]);
  });
});

describe('review pager', () => {
  const rows = [row('A', { credit_note_due: '2026-11-04' }), row('B', { credit_note_due: '2026-10-31' }), row('C', { kind: 'not a claim' })];
  it('follows the order the inbox showed, when it holds the email', () => {
    expect(pagerOrder(rows, 'A', ['A', 'B'])).toEqual(['A', 'B']);
  });
  it('falls back to the email\'s tab in the default order (a deep link), and is empty for an unknown email', () => {
    expect(pagerOrder(rows, 'A', undefined)).toEqual(['B', 'A']);
    expect(pagerOrder(rows, 'A', ['C'])).toEqual(['B', 'A']);
    expect(pagerOrder(rows, 'C', 'junk')).toEqual(['C']);
    expect(pagerOrder(rows, 'EML-999', undefined)).toEqual([]);
  });
});

describe('words', () => {
  it('words the summary counts', () => {
    expect(recCountsText({ REJECT: 7, 'NEEDS A PERSON': 10, APPROVE: 5 })).toBe('5 approve · 10 need a person · 7 reject');
    expect(recCountsText({ 'NEEDS A PERSON': 1, 'NOT CHECKED': 2 })).toBe('1 needs a person · 2 not checked');
    expect(kindCountsText({ 'status query': 5, 'not a claim': 3 })).toBe('5 status queries · 3 not a claim');
    expect(kindCountsText({ 'status query': 1 })).toBe('1 status query');
  });
  it('says when and by which model the readings were stored, or nothing if none were', () => {
    expect(readingsText([row('A'), row('B')])).toBe('Readings stored on 16 Nov 2026 by openai/gpt-4o-mini');
    expect(readingsText([row('A', { read_on: null, read_by: null })])).toBeUndefined();
  });
});
