import { afterEach, describe, expect, it, vi } from 'vitest';
import { api, ApiError } from './api';
import { setCurrentSession } from './session';

const reply = (body: string, status = 200) => vi.stubGlobal('fetch', vi.fn(async () => new Response(body, { status })));

afterEach(() => vi.unstubAllGlobals());

describe('api', () => {
  it('returns parsed JSON on success', async () => {
    reply('{"ok":true,"model_key_set":false}');
    await expect(api('/api/health')).resolves.toEqual({ ok: true, model_key_set: false });
  });
  it('throws on a 2xx reply that is not JSON', async () => {
    reply('<html>oops</html>');
    await expect(api('/x')).rejects.toThrow('The server sent a reply that is not JSON.');
  });
  it('reads our error field first', async () => {
    reply('{"error":"Email EML-999 is not in claim_emails.csv.","detail":"other"}', 404);
    await expect(api('/x')).rejects.toThrow('Email EML-999 is not in claim_emails.csv.');
  });
  it("reads FastAPI's detail as a string", async () => {
    reply('{"detail":"Not Found"}', 404);
    await expect(api('/x')).rejects.toThrow('Not Found');
  });
  it("joins FastAPI's detail list of msg", async () => {
    reply('{"detail":[{"msg":"Field required"},{"msg":"Input should be a valid string"}]}', 422);
    await expect(api('/x')).rejects.toThrow('Field required; Input should be a valid string');
  });
  it('falls back to the status, and carries it', async () => {
    reply('not json', 502);
    const err = (await api('/x').catch((e) => e)) as ApiError;
    expect(err).toBeInstanceOf(ApiError);
    expect(err.message).toBe('HTTP 502');
    expect(err.status).toBe(502);
  });
  it('lets a network failure through as a plain error, not ApiError', async () => {
    vi.stubGlobal('fetch', vi.fn(async () => { throw new TypeError('Failed to fetch'); }));
    const err = await api('/x').catch((e) => e);
    expect(err).not.toBeInstanceOf(ApiError);
  });
});

describe('api headers', () => {
  it('sends the demo user and session with every request, and keeps the caller\'s headers', async () => {
    const seen = vi.fn(async (_path: string, _init?: RequestInit) => new Response('{}'));
    vi.stubGlobal('fetch', seen);
    setCurrentSession({ userId: 'neha-bansal', sessionId: 's-123' });
    await api('/api/run', { method: 'POST', headers: { 'Content-Type': 'application/json' } });
    expect(seen.mock.calls[0][1]?.headers).toEqual({ 'Content-Type': 'application/json', 'X-Demo-User': 'neha-bansal', 'X-Session-Id': 's-123' });
    setCurrentSession(null);
    await api('/api/emails');
    expect(seen.mock.calls[1][1]?.headers).toEqual({});
  });
});
