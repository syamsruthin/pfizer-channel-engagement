import { useEffect, useState, type ReactNode } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { errorText, getInbox } from './api';
import { Badge, ErrorBox, Loading, Money, RecBadge } from './components';
import { dateText } from './format';
import {
  chipCounts, kindCountsText, readingsText, recCountsText, recKey, recKeyWord, shownRows, type Order, type Tab,
} from './inbox';
import type { Inbox, InboxRow } from './types';

type State = { state: 'loading' } | { state: 'ok'; inbox: Inbox } | { state: 'error'; message: string };

const TABS: { tab: Tab; label: string }[] = [
  { tab: 'claims', label: 'Claims' },
  { tab: 'other', label: 'Status queries and other' },
];

export default function Claims() {
  const [s, setS] = useState<State>({ state: 'loading' });
  const [tab, setTab] = useState<Tab>('claims');
  const [chip, setChip] = useState('');
  const [filter, setFilter] = useState('');
  const [order, setOrder] = useState<Order>('due');
  const navigate = useNavigate();

  useEffect(() => {
    getInbox()
      .then((inbox) => setS({ state: 'ok', inbox }))
      .catch((err) => setS({ state: 'error', message: errorText(err) }));
  }, []);

  if (s.state === 'loading') return <Loading text="Checking the claims mailbox from the stored readings…" />;
  if (s.state === 'error') return <ErrorBox text={s.message} what="The inbox could not be loaded. Nothing was checked." />;

  const { rows, summary, cost } = s.inbox;
  const shown = shownRows(rows, tab, chip, filter, order);
  const inTab = tab === 'claims' ? summary.claims.rows : summary.other.rows;
  const ids = shown.map((r) => r.email_id);       // the review page's ‹ › follows this order
  const open = (id: string) => navigate(`/claims/${id}`, { state: { order: ids } });
  const stored = readingsText(rows);

  return (
    <section>
      <div className="page-head">
        <h1>Claims inbox</h1>
        <p className="muted small">
          {stored ? `${stored}; the checks re-run live on every load. ` : 'No stored readings. '}
          {cost.model_calls === 0 ? 'No model call.' : `${cost.model_calls} model calls.`} The mail feed is simulated.
        </p>
      </div>

      <div className="tabs" role="tablist" aria-label="Inbox">
        {TABS.map((t) => (
          <button key={t.tab} role="tab" aria-selected={tab === t.tab} className={tab === t.tab ? 'tab on' : 'tab'}
                  onClick={() => { setTab(t.tab); setChip(''); }}>
            {t.label} <span className="muted">{t.tab === 'claims' ? summary.claims.rows : summary.other.rows}</span>
          </button>
        ))}
      </div>

      <p className="summary">
        {tab === 'claims' ? (
          <>
            {summary.claims.rows} claims · <span title={summary.claims.value_how}><Money value={summary.claims.value_inr} /></span> claimed
            {summary.claims.without_value > 0 && ` (${summary.claims.without_value} without a value)`}
            {' · '}{recCountsText(summary.claims.by_recommendation)}
          </>
        ) : (
          <>{summary.other.rows} emails · {kindCountsText(summary.other.by_kind)}</>
        )}
      </p>

      <div className="chips" aria-label="Filter by recommendation">
        <button className={chip === '' ? 'chip on' : 'chip'} aria-pressed={chip === ''} onClick={() => setChip('')}>All</button>
        {chipCounts(rows, tab).map(([key, n]) => (
          <button key={key} className={chip === key ? 'chip on' : 'chip'} aria-pressed={chip === key} onClick={() => setChip(key)}>
            {recKeyWord(key)} {n}
          </button>
        ))}
      </div>

      <div className="toolbar">
        <label className="grow">
          <span className="sr-only">Filter</span>
          <input type="search" placeholder="Filter by stockist, code, email id, reason…" value={filter}
                 onChange={(e) => setFilter(e.target.value)} />
        </label>
        <label>
          <span className="sr-only">Order</span>
          <select value={order} onChange={(e) => setOrder(e.target.value as Order)}>
            <option value="due">Credit note due, earliest first</option>
            <option value="received-old">Received, oldest first</option>
            <option value="received-new">Received, newest first</option>
            <option value="value">Value, highest first</option>
          </select>
        </label>
      </div>
      <p className="muted small" aria-live="polite">{shown.length === inTab ? `${shown.length} emails` : `${shown.length} of ${inTab} emails shown`}</p>

      {shown.length > 0 ? (
        <table className="inbox-table">
          <thead>
            <tr>
              <th scope="col">Stockist</th><th scope="col">Received</th><th scope="col" className="r">Value</th>
              <th scope="col">Recommended</th><th scope="col">Why</th><th scope="col">Credit note due</th>
            </tr>
          </thead>
          <tbody>
            {shown.map((r) => <Row key={r.email_id} r={r} order={ids} onOpen={() => open(r.email_id)} />)}
          </tbody>
        </table>
      ) : (
        <p className="card">No email in this tab matches{filter ? ` “${filter}”` : ''}{chip ? ` with ${recKeyWord(chip)}` : ''}.</p>
      )}
    </section>
  );
}

// One cell: the label is shown before the content on a phone (CSS), the content sits in one box.
function Cell({ label, className, title, children }: { label: string; className?: string; title?: string; children: ReactNode }) {
  return <td data-label={label} className={className} title={title}><div>{children}</div></td>;
}

function Row({ r, order, onOpen }: { r: InboxRow; order: string[]; onOpen: () => void }) {
  const a = r.status_answer;
  const clause = a ? a.clause : r.deciding_clause;
  const source = r.value_source ? `Source: ${r.value_source.file} rows ${r.value_source.rows.join(', ')} (${r.value_source.how})` : undefined;
  return (
    <tr className="inbox-tr" onClick={onOpen}>
      <Cell label="Stockist">
        <Link to={`/claims/${r.email_id}`} state={{ order }} onClick={(e) => e.stopPropagation()}>
          <b>{r.stockist_name ?? r.from_name}</b>
        </Link>
        <span className="muted small block">{r.stockist_code ?? 'no stockist code'} · {r.email_id}</span>
      </Cell>
      <Cell label="Received" className="num">{dateText(r.received_date)}</Cell>
      <Cell label="Value" className="r" title={source}>
        {r.value_inr === null ? '—' : <Money value={r.value_inr} />}
        {r.value_note && <span className="muted small block note">{r.value_note}</span>}
      </Cell>
      <Cell label="Recommended">
        {a ? (
          <>
            <Badge tone="info" word="Status" title={a.register_status} />
            <span className="small block">{a.said.replace(/^Status query: /, '')}</span>
          </>
        ) : r.recommendation ? <RecBadge rec={r.recommendation} /> : (
          <>
            <Badge tone="warn" word={recKeyWord(recKey(r))} />
            {r.note && <span className="muted small block">{r.note}</span>}
          </>
        )}
      </Cell>
      <Cell label="Why">
        {a ? `Claim ${a.claim_no} in the register` : r.deciding_check ?? '—'}
        {clause && <> <span className="clause">{clause}</span></>}
      </Cell>
      <Cell label="Credit note due" className="num" title={r.credit_note_clause ?? undefined}>
        {r.credit_note_due ? dateText(r.credit_note_due) : '—'}
      </Cell>
    </tr>
  );
}
