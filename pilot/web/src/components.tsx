// Shared pieces: badge, money, evidence drawer, loading and error states.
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
