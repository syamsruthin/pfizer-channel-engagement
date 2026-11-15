import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { errorText, getEmails } from './api';
import { ErrorBox, Loading } from './components';
import { dateKey, dateText } from './format';
import type { Email } from './types';

type State = { state: 'loading' } | { state: 'ok'; emails: Email[] } | { state: 'error'; message: string };

// Inbox order: oldest first (the queue) or newest first. Ties keep the extract's order.
export function sortEmails(list: Email[], newestFirst: boolean): Email[] {
  return [...list].sort((a, b) => (dateKey(a.received_date) - dateKey(b.received_date)) * (newestFirst ? -1 : 1));
}

// Every word typed must appear somewhere in the email (sender, code, subject, body or id), in any case.
export function matchesFilter(e: Email, filter: string): boolean {
  const hay = [e.email_id, e.from_name, e.stockist_code_by_mailbox_rule, e.subject, e.body].join(' ').toLowerCase();
  return filter.toLowerCase().split(/\s+/).filter(Boolean).every((w) => hay.includes(w));
}

export const preview = (body: string, n = 120) => {
  const flat = body.replace(/\s+/g, ' ').trim();
  return flat.length > n ? flat.slice(0, n - 1).trimEnd() + '…' : flat;
};

export default function Claims() {
  const [s, setS] = useState<State>({ state: 'loading' });
  const [filter, setFilter] = useState('');
  const [newestFirst, setNewestFirst] = useState(false);

  useEffect(() => {
    getEmails()
      .then((emails) => setS({ state: 'ok', emails }))
      .catch((err) => setS({ state: 'error', message: errorText(err) }));
  }, []);

  if (s.state === 'loading') return <Loading text="Loading the claims mailbox…" />;
  if (s.state === 'error') return <ErrorBox text={s.message} what="The inbox could not be loaded. Nothing was checked." />;

  const shown = sortEmails(s.emails, newestFirst).filter((e) => matchesFilter(e, filter));
  return (
    <section>
      <div className="page-head">
        <h1>Claims inbox</h1>
        <p className="muted">
          {s.emails.length} emails in the claims mailbox extract. The mail feed is simulated: these stand in for mail as it
          arrives. Open one to read it and run the checks.
        </p>
      </div>
      <div className="toolbar">
        <label className="grow">
          <span className="sr-only">Filter</span>
          <input type="search" placeholder="Filter by stockist, subject, batch, invoice…" value={filter}
                 onChange={(e) => setFilter(e.target.value)} />
        </label>
        <label>
          <span className="sr-only">Order</span>
          <select value={newestFirst ? 'new' : 'old'} onChange={(e) => setNewestFirst(e.target.value === 'new')}>
            <option value="old">Oldest first</option>
            <option value="new">Newest first</option>
          </select>
        </label>
      </div>
      <p className="muted small" aria-live="polite">{shown.length === s.emails.length ? `${shown.length} emails` : `${shown.length} of ${s.emails.length} emails match`}</p>
      <ul className="inbox">
        {shown.map((e) => (
          <li key={e.email_id}>
            <Link to={`/claims/${e.email_id}`} className="inbox-row">
              <span className="when num">{dateText(e.received_date)}</span>
              <span className="who">
                <b>{e.from_name}</b>
                <span className="muted small">{e.stockist_code_by_mailbox_rule || 'no stockist code'} · {e.email_id}</span>
              </span>
              <span className="what">
                <span className="subject">{e.subject}</span>
                <span className="muted small">{preview(e.body)}</span>
              </span>
              <span className="go">Open to check →</span>
            </Link>
          </li>
        ))}
      </ul>
      {shown.length === 0 && <p className="card">No email matches “{filter}”.</p>}
    </section>
  );
}
