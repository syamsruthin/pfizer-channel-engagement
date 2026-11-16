import { currentSession, demoHeaders } from './session';
import type { ClaimResult, Email, Inbox, SchemeResult, StockResult } from './types';

// The server answered, but with an error (or with something that is not JSON).
// A failure with no answer at all is the TypeError that fetch itself throws.
export class ApiError extends Error {
  constructor(public status: number, message: string) {
    super(message);
  }
}

// FastAPI errors: our routes send {error}; FastAPI itself sends {detail} as a string or a list of {msg}.
function errorMessage(body: unknown, status: number): string {
  const b = body as { error?: unknown; detail?: unknown } | undefined;
  if (typeof b?.error === 'string') return b.error;
  if (typeof b?.detail === 'string') return b.detail;
  if (Array.isArray(b?.detail)) {
    const msgs = b.detail.map((d) => d?.msg).filter((m) => typeof m === 'string').join('; ');
    if (msgs) return msgs;
  }
  return `HTTP ${status}`;
}

// One typed fetch wrapper. Sends the demo user and session headers; returns parsed JSON or throws.
export async function api<T>(path: string, init: RequestInit = {}): Promise<T> {
  const headers = { ...(init.headers as Record<string, string> | undefined), ...demoHeaders(currentSession()) };
  const res = await fetch(path, { ...init, headers });
  const body: unknown = await res.json().catch(() => undefined);
  if (!res.ok) throw new ApiError(res.status, errorMessage(body, res.status));
  if (body === undefined) throw new ApiError(res.status, 'The server sent a reply that is not JSON.');
  return body as T;
}

const post = <T>(body: object) =>
  api<T>('/api/run', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });

// Kept for the life of the tab, so going back to a screen does not run the graph (or the model) again.
// A failed request is forgotten, so the next visit tries again.
const kept = new Map<string, Promise<unknown>>();
function once<T>(key: string, load: () => Promise<T>): Promise<T> {
  if (!kept.has(key)) kept.set(key, load().catch((err) => { kept.delete(key); throw err; }));
  return kept.get(key) as Promise<T>;
}

// Called on sign-out, so the next user's requests run (and are traced) under their own name.
export const forgetResults = () => kept.clear();

export type Health = { ok: boolean; model_key_set: boolean };
export const getHealth = () => api<Health>('/api/health');
export const getEmails = () => once('emails', () => api<Email[]>('/api/emails'));   // the review page's email text
export const getInbox = () => once('inbox', () => api<Inbox>('/api/inbox'));
export const runEmail = (emailId: string) => once('email:' + emailId, () => post<ClaimResult>({ view: 'email', email_id: emailId }));
export const runScheme = () => once('scheme', () => post<SchemeResult>({ view: 'scheme' }));
export const runStock = (cnf: string) => once('stock:' + cnf, () => post<StockResult>({ view: 'stock', cnf_code: cnf }));

export function errorText(err: unknown): string {
  return err instanceof ApiError ? `The server returned an error: ${err.message}` : 'Could not reach the server.';
}
