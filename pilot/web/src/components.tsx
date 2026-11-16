// Shared pieces: badge, money, evidence drawer, loading and error states, and the screen error boundary.
import { Component, type ReactNode } from 'react';
import { Link } from 'react-router-dom';
import { count, inr, inrExact } from './format';
import type { Evidence } from './types';
import { fieldLabel, recTone, recWord, statusTone, statusWord, TONE_ICON, type Tone } from './words';

export function Badge({ tone, word, title }: { tone: Tone; word: string; title?: string }) {
  return (
    <span className={`badge ${tone}`} title={title}>
      <span aria-hidden="true" className="icon">{TONE_ICON[tone]}</span> {word}
    </span>
  );
}

export const RecBadge = ({ rec }: { rec: string }) => <Badge tone={recTone(rec)} word={recWord(rec)} title={rec} />;
export const StatusBadge = ({ status }: { status: string }) => <Badge tone={statusTone(status)} word={statusWord(status)} />;

// Short form on screen, exact figure on hover and for screen readers.
export function Money({ value }: { value: number }) {
  return <span className="num" title={inrExact(value)} aria-label={inrExact(value)}>{inr(value)}</span>;
}

function rowsText(e: Evidence): string {
  const shown = e.rows.map(count).join(', ');
  const more = e.row_count > e.rows.length ? ` (first ${e.rows.length} of ${count(e.row_count)})` : '';
  return `${e.row_count === 1 ? 'row' : 'rows'} ${shown}${more}`;
}

// Evidence one click away: file and rows, and the values read from them.
export function EvidenceDrawer({ items, label = 'Evidence' }: { items: Evidence[]; label?: string }) {
  if (!items.length) return null;
  const rows = items.reduce((n, e) => n + e.row_count, 0);
  return (
    <details className="evidence">
      <summary>{label}: {count(rows)} {rows === 1 ? 'row' : 'rows'} in {items.length === 1 ? items[0].file : `${items.length} extracts`}</summary>
      <ul>
        {items.map((e, i) => (
          <li key={i}>
            <div><b>{e.file}</b> · {rowsText(e)}</div>
            {e.values && Object.keys(e.values).length > 0 && (
              <dl>
                {Object.entries(e.values).map(([k, v]) => (
                  <div key={k}><dt>{fieldLabel(k)}</dt><dd>{String(v)}</dd></div>
                ))}
              </dl>
            )}
          </li>
        ))}
      </ul>
    </details>
  );
}

export function Loading({ text }: { text: string }) {
  return (
    <div className="loading" role="status" aria-live="polite">
      <span className="spinner" aria-hidden="true" /> {text}
    </div>
  );
}

export function ErrorBox({ text, what }: { text: string; what: string }) {
  return (
    <div className="card error" role="alert">
      <p><b>{text}</b></p>
      <p className="muted">{what}</p>
    </div>
  );
}

// Model and time used, kept small and out of the headline.
export function CostLine({ cost, noteBy }: { cost: { model_calls: number; tokens: number; seconds: number }; noteBy?: string }) {
  return (
    <p className="cost">
      {noteBy ? `Closing note: ${noteBy}. ` : ''}
      {cost.model_calls} model {cost.model_calls === 1 ? 'call' : 'calls'} · {count(cost.tokens)} tokens · {cost.seconds} s
    </p>
  );
}

// Catches an error while a screen renders or runs an effect, so the page shows a card instead of going blank.
// The header stays outside it and keeps working. A new route (resetKey) clears the error. React has no hook for this,
// so it is a class component.
type BoundaryProps = { resetKey: string; home: string; children: ReactNode };
export class ScreenErrorBoundary extends Component<BoundaryProps, { error: Error | null }> {
  state = { error: null as Error | null };

  static getDerivedStateFromError(error: unknown) {
    return { error: error instanceof Error ? error : new Error(String(error)) };
  }

  componentDidUpdate(prev: BoundaryProps) {
    if (prev.resetKey !== this.props.resetKey && this.state.error) this.setState({ error: null });
  }

  render() {
    const { error } = this.state;
    if (!error) return this.props.children;
    return (
      <div className="card error" role="alert">
        <p><b>This screen hit an error.</b></p>
        <p className="muted small">{error.message || 'No message.'}</p>
        <p>
          <Link to={this.props.home}>Go to your start page</Link> or{' '}
          <button className="link" onClick={() => window.location.reload()}>Reload</button>
        </p>
      </div>
    );
  }
}
