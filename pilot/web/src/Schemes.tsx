import { useEffect, useRef, useState } from 'react';
import { errorText, runScheme } from './api';
import { ErrorBox, EvidenceDrawer, Loading, Money, RecBadge } from './components';
import { count, dateText } from './format';
import type { Evidence, SchemeResult, SchemeRow } from './types';
import { cityOf, CNFS, recTone, recWord, TONE_ICON } from './words';

type Load = { state: 'loading' } | { state: 'ok'; data: SchemeResult } | { state: 'error'; message: string };

// Rows grouped into a product-by-C&F grid: one entry per product, in the order the API lists them.
export function toGrid(rows: SchemeRow[]): { sku: string; product: string; tier: string; cells: Record<string, SchemeRow> }[] {
  const out: ReturnType<typeof toGrid> = [];
  for (const r of rows) {
    let p = out.find((x) => x.sku === r.sku_code);
    if (!p) out.push((p = { sku: r.sku_code, product: r.product, tier: r.tier, cells: {} }));
    p.cells[r.cnf_code] = r;
  }
  return out;
}

// Free goods by C&F: one line per C&F in the order the API lists them, then All India. Information only: the cap
// (CO-POL-014 §4.4) is on the whole portfolio, so a C&F above it is marked in plain words, as information only.
export type FreeGoodsLine = { key: string; name: string; code: string; primary: number; free: number; pct: number; marker: string | null; evidence: Evidence[] };
export const aboveCapText = (cap: number) => `above ${cap}% on its own`;
export const capNote = (cap: number) =>
  `The ${cap}% cap applies to the whole portfolio (CO-POL-014 §4.4), not to each C&F. A C&F above it is not a breach; this shows where the free goods went.`;
// '01 Jul 2026 – 30 Sep 2026', from the API's window dates.
export const windowText = (from: string, to: string) => `${dateText(from)} – ${dateText(to)}`;
// The drawer label for each evidence item the API sends with a C&F, in the same order.
export const FREE_GOODS_EVIDENCE = ['Rows with free goods', 'All rows in the window'];
// The scheme part of the expected-back figure is an association, not a cause, and on the low side (D483–D502).
export const EXTRA_TEXT = 'of it above the off-scheme rate (an association; on the low side, see "Return rates used")';
// Under the source line of the "Return rates used" card: why those rates understate the scheme gap.
export const RATE_CAVEAT = 'These rates are by invoice line, which blurs the scheme gap: counted per stockist and batch, where returns are recorded, '
  + 'stock bought on a scheme comes back about ₹10 extra per ₹100 (discovery note). The pilot uses these rates only for the expected-back figures, '
  + 'which are therefore on the low side; no leave-out depends on them.';
// The caption under the bars: '3' -> 'Line = 3% cap · bar runs to 4.5%'.
export const meterCaption = (cap: number) => `Line = ${cap}% cap · bar runs to ${cap * 1.5}%`;
// The bar's full width is 1.5 times the cap, so the cap mark sits two thirds along and a C&F above it still fits.
export const barWidth = (pct: number, cap: number) => Math.min(100, (100 * pct) / (cap * 1.5));

export function freeGoodsLines(sm: SchemeResult['summary']): FreeGoodsLine[] {
  const cap = sm.cap_pct;
  // the grid's column order (CNFS); a code not in CNFS goes last
  const at = (code: string) => { const i = CNFS.findIndex((c) => c.code === code); return i < 0 ? CNFS.length : i; };
  const lines = [...sm.free_goods_by_cnf].sort((a, b) => at(a.cnf_code) - at(b.cnf_code)).map((c) => ({
    key: c.cnf_code, name: cityOf(c.cnf_code), code: c.cnf_code, primary: c.primary_inr, free: c.free_goods_inr, pct: c.free_goods_pct,
    marker: c.above_cap_rate ? aboveCapText(cap) : null, evidence: c.evidence,
  }));
  lines.push({ key: 'all', name: 'All India', code: '', primary: sm.primary_last_quarter_inr, free: sm.free_goods_last_quarter_inr,
               pct: sm.free_goods_pct, marker: null, evidence: [] });
  return lines;
}

export default function Schemes() {
  const [s, setS] = useState<Load>({ state: 'loading' });
  const [picked, setPicked] = useState<SchemeRow | null>(null);

  useEffect(() => {
    runScheme().then((data) => setS({ state: 'ok', data })).catch((err) => setS({ state: 'error', message: errorText(err) }));
  }, []);

  if (s.state === 'loading') return <Loading text="Working out the scheme outlook for all six C&Fs…" />;
  if (s.state === 'error') return <ErrorBox text={s.message} what="The scheme outlook could not be produced. Nothing was decided." />;

  const d = s.data, sm = d.summary;
  const grid = toGrid(d.rows);
  const when = windowText(sm.free_goods_window_from, sm.free_goods_window_to);
  return (
    <section>
      <div className="page-head">
        <h1>Scheme outlook</h1>
        <p className="muted">Data to {dateText(d.as_of)} · for the next quarter-end circular. Decision owner: {d.decided_by}.</p>
      </div>

      <div className="kpis">
        <div className="kpi">
          <span className="kpi-num num">{sm.leave_out} of {sm.pairs}</span>
          <span>product and C&amp;F pairs to leave out</span>
        </div>
        <div className="kpi">
          <span className="kpi-num"><Money value={sm.expected_return_inr} /></span>
          <span>expected back across every pair with stock, including those to leave out for short shelf life;
            <Money value={sm.extra_from_scheme_inr} /> {EXTRA_TEXT}</span>
        </div>
        <div className="kpi">
          <span className="kpi-num num">{sm.free_goods_pct}%</span>
          <span>free goods as a share of primary, {when}, cap {sm.cap_pct}% (CO-POL-014 §4.4)</span>
          <CapMeter pct={sm.free_goods_pct} cap={sm.cap_pct} />
          <span className="muted small">{meterCaption(sm.cap_pct)} · By C&amp;F below</span>
        </div>
      </div>

      <div className="card">
        <h2>By product and C&amp;F</h2>
        <p className="muted small legend">
          <span>{TONE_ICON.ok} No objection on stock or shelf life</span>
          <span>{TONE_ICON.bad} Leave out</span>
          <span>% = shelf life left on the batch that ships first</span>
          <span>Select a cell for the reason and its evidence.</span>
        </p>
        <div className="matrix" role="table" aria-label="Scheme recommendation by product and C&F">
          <div className="mrow mhead" role="row">
            <span role="columnheader">Product</span>
            {CNFS.map((c) => <span key={c.code} role="columnheader">{c.city}<br /><span className="muted small">{c.code}</span></span>)}
          </div>
          {grid.map((p) => (
            <div className="mrow" role="row" key={p.sku}>
              <span role="rowheader" className="mprod"><b>{p.product}</b> <span className="muted small">{p.sku} · Tier {p.tier}</span></span>
              {CNFS.map((c) => {
                const r = p.cells[c.code];
                if (!r) return <span key={c.code} role="cell" className="mcell empty">–</span>;
                const tone = recTone(r.recommendation);
                const label = r.stock_packs === 0 ? 'No stock' : `${r.rsl_first_batch_pct ?? '–'}%`;
                return (
                  <span role="cell" key={c.code}>
                    <button className={`mcell ${tone} ${picked === r ? 'on' : ''}`} onClick={() => setPicked(r)}
                            aria-label={`${p.product} at ${c.city}: ${recWord(r.recommendation)}, ${label}`}>
                      <span className="mcity">{c.city}</span>
                      <span><span aria-hidden="true">{TONE_ICON[tone]}</span> {label}</span>
                    </button>
                  </span>
                );
              })}
            </div>
          ))}
        </div>
      </div>

      {picked && <CellDetail r={picked} onClose={() => setPicked(null)} />}

      <div className="card">
        <h2>Free goods by C&amp;F, {when}</h2>
        <table className="inbox-table">
          <caption className="sr-only">Free goods at PTS as a share of primary sales, by C&amp;F</caption>
          <thead>
            <tr><th scope="col">C&amp;F</th><th scope="col" className="r">Primary</th><th scope="col" className="r">Free goods</th>
                <th scope="col" className="r">%</th><th scope="col">Against the {sm.cap_pct}% cap</th><th scope="col">Evidence</th></tr>
          </thead>
          <tbody>
            {freeGoodsLines(sm).map((l) => (
              <tr key={l.key}>
                <td data-label="C&F"><div>{l.code ? <>{l.name} <span className="muted small">{l.code}</span></> : <b>{l.name}</b>}</div></td>
                <td data-label="Primary" className="r"><Money value={l.primary} /></td>
                <td data-label="Free goods" className="r"><Money value={l.free} /></td>
                <td data-label="%" className="r num">{l.pct.toFixed(2)}%</td>
                <td data-label={`Against the ${sm.cap_pct}% cap`}><div>
                  <CapMeter pct={l.pct} cap={sm.cap_pct} />
                  {l.marker && <span className="badge info">{l.marker}</span>}
                </div></td>
                <td data-label="Evidence"><div>
                  {l.evidence.length
                    ? l.evidence.map((e, i) => <EvidenceDrawer key={i} items={[e]} label={FREE_GOODS_EVIDENCE[i] ?? 'Rows'} />)
                    : <span className="muted small">All six C&amp;Fs together</span>}
                </div></td>
              </tr>
            ))}
          </tbody>
        </table>
        <p className="muted small">{meterCaption(sm.cap_pct)}. {capNote(sm.cap_pct)}</p>
      </div>

      <div className="card">
        <h2>Not checked by this tool</h2>
        <ul className="plain">
          {d.not_checked.map((n) => (
            <li key={n.clause}><b>{n.test}</b> <span className="clause">{n.clause}</span><br /><span className="muted">{n.why}</span></li>
          ))}
        </ul>
      </div>

      <div className="card">
        <h2>Return rates used</h2>
        <p className="muted small">From {d.rate_source}.</p>
        <p className="muted small">{d.rate_method}</p>
        <p className="muted small">{RATE_CAVEAT}</p>
        <table className="tight">
          <caption className="sr-only">Share of stock that came back, by shelf life left at invoice and scheme</caption>
          <thead>
            <tr><th scope="col">Months left at invoice</th><th scope="col">On scheme</th><th scope="col" className="r">Came back</th><th scope="col" className="r">Invoice lines</th></tr>
          </thead>
          <tbody>
            {d.rate_table.map((r, i) => (
              <tr key={i}><td>{r.months_left}</td><td>{r.on_scheme ? 'Yes' : 'No'}</td><td className="r num">{r.return_pct}%</td><td className="r num">{count(r.invoice_lines)}</td></tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}

// One scale for every free-goods bar on the page: 0 to 1.5 x cap, with the cap marked.
function CapMeter({ pct, cap }: { pct: number; cap: number }) {
  return (
    <span className="meter" role="img" aria-label={`${pct}% on a bar to ${cap * 1.5}%, cap marked at ${cap}%`}>
      <span style={{ width: `${barWidth(pct, cap)}%` }} /><i style={{ left: `${barWidth(cap, cap)}%` }} />
    </span>
  );
}

function CellDetail({ r, onClose }: { r: SchemeRow; onClose: () => void }) {
  const box = useRef<HTMLDivElement>(null);
  // Bring the detail into view on a new pick. A block body, so the effect returns nothing: current Chrome returns a
  // Promise from scrollIntoView, and React would keep that as the cleanup and call it on unmount (a blank page).
  useEffect(() => {
    box.current?.scrollIntoView({ block: 'nearest' });
  }, [r]);
  return (
    <div className="card detail" aria-live="polite" ref={box}>
      <div className="line-head">
        <h2>{r.product} at {cityOf(r.cnf_code)} <span className="muted small">{r.sku_code} · {r.cnf_code}</span></h2>
        <button className="link" onClick={onClose}>Close</button>
      </div>
      <p>
        <RecBadge rec={r.recommendation} />
        {recWord(r.recommendation).toLowerCase() !== r.recommendation.toLowerCase() && <span className="muted small"> {r.recommendation.toLowerCase()}</span>}
      </p>
      <p>{r.reason} <span className="clause">{r.clause}</span></p>
      <dl className="facts">
        <div><dt>Stock on hand</dt><dd className="num">{count(r.stock_packs)} packs</dd></div>
        <div><dt>Last scheme window</dt><dd className="num">{count(r.last_scheme_packs)} packs</dd></div>
        {r.first_batch && <div><dt>Ships first</dt><dd>{r.first_batch}, {r.months_left_first_batch} months left ({r.rsl_first_batch_pct}% of shelf life)</dd></div>}
        {r.expected_return_inr !== undefined && (
          <div><dt>Expected back</dt><dd><Money value={r.expected_return_inr} /> ({r.expected_return_pct}% of what ships)</dd></div>
        )}
      </dl>
      <EvidenceDrawer items={r.evidence} />
    </div>
  );
}
