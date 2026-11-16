import { describe, expect, it } from 'vitest';
import {
  areaOf, DEMO_USERS, demoHeaders, fromState, landingPath, loadSession, newSessionId, pathAfterSignIn, saveSession, userById,
} from './session';

// A Storage stand-in: a Map, or one that throws on every call (blocked site data).
const memory = () => {
  const m = new Map<string, string>();
  return { getItem: (k: string) => m.get(k) ?? null, setItem: (k: string, v: string) => void m.set(k, v), removeItem: (k: string) => void m.delete(k) };
};
const broken = { getItem: () => { throw new Error('blocked'); }, setItem: () => { throw new Error('blocked'); }, removeItem: () => { throw new Error('blocked'); } };

describe('demo users', () => {
  it('land where the plan says', () => {
    const land = Object.fromEntries(DEMO_USERS.map((u) => [u.id, landingPath(u)]));
    expect(land).toEqual({
      'rohan-mehta': '/schemes', 'kavita-rao': '/stock', 'arjun-sethi': '/schemes',
      'neha-bansal': '/claims', 'claims-executive': '/claims', 'subhajit-banerjee': '/stock',
    });
  });
  it('have ids that pass the server header check', () => {
    for (const u of DEMO_USERS) expect(u.id).toMatch(/^[A-Za-z0-9_.:-]{1,64}$/);
  });
  it('label the unnamed claims executive by role', () => {
    expect(userById('claims-executive')?.role).toBe('Claims executive, Commercial Finance');
  });
});

describe('paths', () => {
  it('finds the area of a path', () => {
    expect(areaOf('/claims/EML-010')).toBe('claims');
    expect(areaOf('/stock')).toBe('stock');
    expect(areaOf('/about')).toBeUndefined();
    expect(areaOf('/')).toBeUndefined();
  });
  it('returns to the page that asked for sign-in only if it is in the menu', () => {
    const neha = userById('neha-bansal')!;
    expect(pathAfterSignIn(neha, '/claims/EML-010')).toBe('/claims/EML-010');
    expect(pathAfterSignIn(neha, '/about')).toBe('/about');
    expect(pathAfterSignIn(neha, '/stock')).toBe('/claims');
    expect(pathAfterSignIn(neha, '/')).toBe('/claims');
    expect(pathAfterSignIn(neha, undefined)).toBe('/claims');
  });
  it('reads the page to return to from the redirect\'s router state, and nothing else', () => {
    expect(fromState({ from: '/claims/EML-010' })).toBe('/claims/EML-010');
    expect(fromState(null)).toBeUndefined();
    expect(fromState(undefined)).toBeUndefined();
    expect(fromState({ order: ['EML-001'] })).toBeUndefined();
    expect(fromState({ from: 42 })).toBeUndefined();
    expect(fromState({ from: 'https://example.com/' })).toBeUndefined();
  });
});

describe('session storage', () => {
  it('saves, loads and clears', () => {
    const s = memory();
    saveSession({ userId: 'kavita-rao', sessionId: 's-abc123' }, s);
    expect(loadSession(s)).toEqual({ userId: 'kavita-rao', sessionId: 's-abc123' });
    saveSession(null, s);
    expect(loadSession(s)).toBeNull();
  });
  it('treats unknown users, odd session ids and bad JSON as signed out', () => {
    const s = memory();
    s.setItem('sankalp.demo-session', JSON.stringify({ userId: 'someone-else', sessionId: 's-1' }));
    expect(loadSession(s)).toBeNull();
    s.setItem('sankalp.demo-session', JSON.stringify({ userId: 'kavita-rao', sessionId: 'has space' }));
    expect(loadSession(s)).toBeNull();
    s.setItem('sankalp.demo-session', '{not json');
    expect(loadSession(s)).toBeNull();
  });
  it('works with no storage or storage that throws', () => {
    expect(loadSession(undefined)).toBeNull();
    expect(loadSession(broken)).toBeNull();
    expect(() => saveSession({ userId: 'kavita-rao', sessionId: 's-1' }, broken)).not.toThrow();
  });
});

describe('session id and headers', () => {
  it('makes an 18-character id of plain characters', () => {
    expect(newSessionId()).toMatch(/^s-[0-9a-z]{16}$/);
    expect(newSessionId(() => 0)).toBe('s-0000000000000000');
    expect(newSessionId(() => 0.9999)).toBe('s-zzzzzzzzzzzzzzzz');
  });
  it('sends both headers when signed in, none when not', () => {
    expect(demoHeaders({ userId: 'arjun-sethi', sessionId: 's-1' })).toEqual({ 'X-Demo-User': 'arjun-sethi', 'X-Session-Id': 's-1' });
    expect(demoHeaders(null)).toEqual({});
  });
});
