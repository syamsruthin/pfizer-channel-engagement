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

// One typed fetch wrapper. Returns parsed JSON or throws.
export async function api<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(path, init);
  const body: unknown = await res.json().catch(() => undefined);
  if (!res.ok) throw new ApiError(res.status, errorMessage(body, res.status));
  if (body === undefined) throw new ApiError(res.status, 'The server sent a reply that is not JSON.');
  return body as T;
}

export type Health = { ok: boolean; model_key_set: boolean };

export const getHealth = () => api<Health>('/api/health');
