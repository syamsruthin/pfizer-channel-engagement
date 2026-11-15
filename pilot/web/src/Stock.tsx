import { useEffect, useState } from 'react';
import { errorText, runStock } from './api';
import { ErrorBox, EvidenceDrawer, Loading, Money, RecBadge } from './components';
import { count, dateText, daysBetween } from './format';
import type { FrozenLot, StockResult, ZeroStock } from './types';
import { cityOf, CNFS } from './words';

type Load = { state: 'loading' } | { state: 'ok'; data: StockResult[] } | { state: 'error'; message: string };
type Lot = FrozenLot & { cnf: string; asOf: string };

const FIRST = 20;   // cards shown in each list before "Show all"; display only

// Lots from every C&F shown, soonest block date first.
export function lotsByBlockDate(results: StockResult[]): Lot[] {
  return results
    .flatMap((r) => r.frozen_lots.map((l) => ({ ...l, cnf: r.cnf_code, asOf: r.as_of })))
    .sort((a, b) => a.blocked_from.localeCompare(b.blocked_from));
}

export default function Stock({ startCnf }: { startCnf?: string }) {
  const [cnf, setCnf] = useState(startCnf ?? 'all');
  const [s, setS] = useState<Load>({ state: 'loading' });

  useEffect(() => {
    let live = true;
    setS({ state: 'loading' });
    const codes = cnf === 'all' ? CNFS.map((c) => c.code) : [cnf];
    Promise.all(codes.map(runStock))
      .then((data) => live && setS({ state: 'ok', data }))
      .catch((err) => live && setS({ state: 'error', message: errorText(err) }));
    return () => { live = false; };
  }, [cnf]);

  return (
    <section>
      <div className="page-head">
        <h1>Stock at risk</h1>
        <p className="muted">Lots that are not being picked, products at zero, and where spare stock sits.</p>
      </div>
      <div className="chips" role="group" aria-label="C&F">
        {[{ code: 'all', city: 'All C&Fs' }, ...CNFS].map((c) => (
          <button key={c.code} className={`chip ${cnf === c.code ? 'on' : ''}`} aria-pressed={cnf === c.code} onClick={() => setCnf(c.code)}>
            {c.city}
          </button>
        ))}
      </div>
      {s.state === 'loading' && <Loading text={cnf === 'all' ? 'Checking stock at all six C&Fs…' : `Checking stock at ${cityOf(cnf)}…`} />}
      {s.state === 'error' && <ErrorBox text={s.message} what="Stock at risk could not be produced. Nothing was decided." />}
      {s.state === 'ok' && <Board key={cnf} results={s.data} />}
    </section>
  );
}

function Board({ results }: { results: StockResult[] }) {
  const [allLots, setAllLots] = useState(false);
  const [allZero, setAllZero] = useState(false);
  const missing = results.filter((r) => !r.found);
  const found = results.filter((r) => r.found);
  const lots = lotsByBlockDate(found);
  const zero = found.flatMap((r) => r.zero_stock.map((z) => ({ ...z, cnf: r.cnf_code })));
  return (
    <>
      {missing.map((m, i) => <p key={i} className="card warn-box">Not found: {m.message}</p>)}
      {found.length > 0 && (
        <p className="muted small">Data to {dateText(found[0].as_of)}. Decision owner: {found[0].decided_by}.</p>
      )}
      <div className="cnf-cards">
        {found.map((r) => (
          <div className="card cnf-card" key={r.cnf_code}>
            <h2>{r.city} <span className="muted small">{r.cnf_code}</span></h2>
            <dl className="facts">
              <div><dt>Stock at PTS</dt><dd><Money value={r.summary.stock_value_inr} /></dd></div>
              <div><dt>Months of cover</dt><dd className="num">{r.summary.months_of_cover ?? 'not available'}</dd></div>
              <div><dt>In lots not moving</dt><dd><Money value={r.summary.frozen_value_inr} /> · {r.summary.frozen_lots} lots</dd></div>
              <div><dt>Products at zero</dt><dd className="num">{r.summary.skus_at_zero} of {r.summary.skus_total}</dd></div>
            </dl>
          </div>
        ))}
      </div>

      <h2 className="section">Lots not moving, soonest block date first</h2>
      {lots.length === 0 && <p className="card">None found. Every lot changed quantity in the last two month-ends.</p>}
      <ul className="cards">{(allLots ? lots : lots.slice(0, FIRST)).map((l, i) => <LotCard key={i} l={l} />)}</ul>
      {!allLots && lots.length > FIRST && <button className="more" onClick={() => setAllLots(true)}>Show all {lots.length} lots</button>}

      <h2 className="section">Products at zero stock</h2>
      {zero.length === 0 && <p className="card">None.</p>}
      <ul className="cards">{(allZero ? zero : zero.slice(0, FIRST)).map((z, i) => <ZeroCard key={i} z={z} />)}</ul>
      {!allZero && zero.length > FIRST && <button className="more" onClick={() => setAllZero(true)}>Show all {zero.length} products at zero</button>}
    </>
  );
}

function LotCard({ l }: { l: Lot }) {
  const days = daysBetween(l.asOf, l.blocked_from);
  return (
    <li className="card item">
      <div className="line-head">
        <b>{l.product}</b>
        <RecBadge rec={l.recommendation} />
      </div>
      <p className="muted small">{cityOf(l.cnf)} · batch {l.batch_no} · {count(l.packs)} packs · <Money value={l.value_inr} /></p>
      <p className="days">
        Blocked from {dateText(l.blocked_from)}
        {days !== undefined && <span className="muted small"> · {count(days)} days after the data date</span>}
      </p>
      <p>{l.reason} <span className="clause">{l.clause}</span></p>
      <EvidenceDrawer items={l.evidence} />
    </li>
  );
}

function ZeroCard({ z }: { z: ZeroStock & { cnf: string } }) {
  return (
    <li className="card item">
      <div className="line-head">
        <b>{z.product}</b>
        <RecBadge rec={z.recommendation} />
      </div>
      <p className="muted small">
        Zero at {cityOf(z.cnf)} · average outward {count(z.monthly_outward_packs)} packs a month
        {z.source_cnf && <> · spare at {cityOf(z.source_cnf)}: {count(z.spare_packs ?? 0)} packs</>}
      </p>
      <p>{z.reason} <span className="clause">{z.clause}</span></p>
      <EvidenceDrawer items={z.evidence} />
    </li>
  );
}
