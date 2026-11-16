import { useEffect, useState } from 'react';
import { Link, useLocation, useParams } from 'react-router-dom';
import { errorText, getEmails, getInbox, runEmail } from './api';
import { CostLine, ErrorBox, EvidenceDrawer, Loading, RecBadge, StatusBadge } from './components';
import { dateText } from './format';
import { pagerOrder } from './inbox';
import type { Check, ClaimLine, ClaimResult, Email, InboxRow } from './types';
import { checkName, statusOrder } from './words';

type Load<T> = { state: 'loading' } | { state: 'ok'; data: T } | { state: 'error'; message: string };

// Checks that need attention, in the order to read them; the passed ones are folded away.
export function splitChecks(checks: Check[]): { open: Check[]; passed: Check[] } {
  const open = checks.filter((c) => c.status !== 'pass').sort((a, b) => statusOrder(a.status) - statusOrder(b.status));
  return { open, passed: checks.filter((c) => c.status === 'pass') };
}

export default function ClaimReview() {
  const { id = '' } = useParams();
  const [emails, setEmails] = useState<Load<Email[]>>({ state: 'loading' });
  const [result, setResult] = useState<Load<ClaimResult>>({ state: 'loading' });
  const [inbox, setInbox] = useState<InboxRow[]>([]);
  const fromInbox = (useLocation().state as { order?: unknown } | null)?.order;

  useEffect(() => {
    getEmails().then((data) => setEmails({ state: 'ok', data })).catch((err) => setEmails({ state: 'error', message: errorText(err) }));
  }, []);

  useEffect(() => {
    getInbox().then((data) => setInbox(data.rows)).catch(() => setInbox([]));   // only for ‹ ›: without it the pager is hidden
  }, []);

  useEffect(() => {
    let live = true;
    setResult({ state: 'loading' });
    runEmail(id)
      .then((data) => live && setResult({ state: 'ok', data }))
      .catch((err) => live && setResult({ state: 'error', message: errorText(err) }));
    return () => { live = false; };
  }, [id]);

  const email = emails.state === 'ok' ? emails.data.find((e) => e.email_id === id) : undefined;
  const list = pagerOrder(inbox, id, fromInbox);       // the inbox's order, so ‹ › walks the list the user came from
  const at = list.indexOf(id);
  const go = (to: string) => ({ to: `/claims/${to}`, state: { order: list } });

  return (
    <section>
      <nav className="crumbs" aria-label="Claim navigation">
        <Link to="/claims">← Inbox</Link>
        {at >= 0 && (
          <span className="pager">
            {at + 1} of {list.length}
            {at > 0 ? <Link {...go(list[at - 1])} aria-label="Previous email">‹</Link> : <span aria-hidden="true">‹</span>}
            {at < list.length - 1 ? <Link {...go(list[at + 1])} aria-label="Next email">›</Link> : <span aria-hidden="true">›</span>}
          </span>
        )}
      </nav>
      <div className="review">
        <article className="card mail" aria-label="Email">
          {emails.state === 'loading' && <Loading text="Loading the email…" />}
          {emails.state === 'error' && <p className="err">{emails.message}</p>}
          {emails.state === 'ok' && !email && <p>Email {id} is not in the claims mailbox extract.</p>}
          {email && (
            <>
              <p className="muted small">Email · {email.email_id} · received {dateText(email.received_date)}</p>
              <h1 className="mail-subject">{email.subject}</h1>
              <p className="small">
                From <b>{email.from_name}</b> · stockist code by mailbox rule: {email.stockist_code_by_mailbox_rule || 'none'}
              </p>
              <pre className="mail-body">{email.body}</pre>
            </>
          )}
        </article>
        <div className="result">
          {result.state === 'loading' && (
            <div className="card"><Loading text="Reading the email and checking the rules. This usually takes about 4 seconds." /></div>
          )}
          {result.state === 'error' && <ErrorBox text={result.message} what="Nothing was checked and nothing was decided." />}
          {result.state === 'ok' && <Result r={result.data} />}
        </div>
      </div>
    </section>
  );
}

function Result({ r }: { r: ClaimResult }) {
  const value = r.lines.flatMap((l) => l.checks).filter((c) => c.check === 'value');
  return (
    <>
      <div className="card headline">
        <p className="rec-big">Recommended: <RecBadge rec={r.recommendation} /></p>
        <p className="owner">Decision owner: <b>{r.decided_by}</b></p>
        <p className="muted small">The tool recommends; the owner decides. Recording a decision is not part of this screen yet.</p>
        {value.map((c, i) => <p key={i} className="value">{c.message} <span className="clause">{c.clause}</span></p>)}
        <p className="closing">{r.note}</p>
        {r.notes && r.notes.length > 0 && (
          <ul className="notes">{r.notes.map((n, i) => <li key={i}>{n}</li>)}</ul>
        )}
        <p className="muted small">
          {r.source?.email_id ? `Source: ${r.source.file}, email ${r.source.email_id}` : r.source ? `Source: ${r.source.file}` : ''}
          {r.claim_date ? ` · claim dated ${dateText(r.claim_date)}` : ''}
        </p>
      </div>
      {r.lines.map((l, i) => <Line key={i} n={i + 1} line={l} />)}
      <CostLine cost={r.cost} noteBy={r.note_by} />
    </>
  );
}

function Line({ n, line }: { n: number; line: ClaimLine }) {
  const { open, passed } = splitChecks(line.checks);
  const l = line.line;
  return (
    <div className="card line">
      <div className="line-head">
        <h2>
          Line {n} · {l.product_text || l.sku_code || 'product not identified'}
          <span className="muted small"> batch {l.batch_no || 'none'} · quantity {l.qty ?? 'none'} · invoice {l.invoice_ref || 'none'}</span>
        </h2>
        <RecBadge rec={line.recommendation} />
      </div>
      <ul className="checks">{open.map((c, i) => <CheckRow key={i} c={c} />)}</ul>
      {passed.length > 0 && (
        <details className="passed">
          <summary>{passed.length} {passed.length === 1 ? 'check' : 'checks'} met</summary>
          <ul className="checks">{passed.map((c, i) => <CheckRow key={i} c={c} />)}</ul>
        </details>
      )}
    </div>
  );
}

function CheckRow({ c }: { c: Check }) {
  return (
    <li className={`check ${c.status}`}>
      <div className="check-head">
        <b>{checkName(c.check)}</b>
        <StatusBadge status={c.status} />
      </div>
      <p>{c.message} {c.clause && <span className="clause">{c.clause}</span>}</p>
      <EvidenceDrawer items={c.evidence} />
    </li>
  );
}
