// Simulated sign-in. Demo users, no passwords. The choice lives in this browser only;
// the API never checks it. Screens are chosen by role here, in the browser: this is not security.

export type Area = 'claims' | 'schemes' | 'stock';

export type DemoUser = {
  id: string;            // sent as X-Demo-User
  name: string;          // a person from the pack, or the role when the pack names nobody
  role: string;
  areas: Area[];         // the menu, in order; the first is where the user lands
  cnf?: string;          // the C&F the stock screen opens on, when the role has one
};

// Names from notes/04_domain_onboarding/05_stakeholders.md. The claims executives are not named in the pack.
export const DEMO_USERS: DemoUser[] = [
  { id: 'rohan-mehta', name: 'Rohan Mehta', role: 'Chief Financial Officer', areas: ['schemes', 'claims', 'stock'] },
  { id: 'kavita-rao', name: 'Kavita Rao', role: 'Head of Supply Chain', areas: ['stock'] },
  { id: 'arjun-sethi', name: 'Arjun Sethi', role: 'National Sales Manager', areas: ['schemes'] },
  { id: 'neha-bansal', name: 'Neha Bansal', role: 'Controller, Commercial Finance', areas: ['claims'] },
  { id: 'claims-executive', name: 'Claims executive', role: 'Claims executive, Commercial Finance', areas: ['claims'] },
  { id: 'subhajit-banerjee', name: 'Subhajit Banerjee', role: 'Regional Distribution Manager, East', areas: ['stock'], cnf: 'CF-E01' },
];

export const AREA_LABEL: Record<Area, string> = { claims: 'Claims', schemes: 'Schemes', stock: 'Stock' };

export type Session = { userId: string; sessionId: string };

const KEY = 'sankalp.demo-session';
const PLAIN = /^[A-Za-z0-9_.:-]{1,64}$/;      // the same check the server applies to both headers

export const userById = (id: string | undefined) => DEMO_USERS.find((u) => u.id === id);

// The area a path belongs to ('/claims/EML-010' -> 'claims'); undefined for /about and the rest.
export function areaOf(path: string): Area | undefined {
  const first = path.split('/')[1];
  return (['claims', 'schemes', 'stock'] as string[]).includes(first) ? (first as Area) : undefined;
}

export const landingPath = (u: DemoUser) => '/' + u.areas[0];

// After sign-in: back to the page that sent the user to sign in, if it is in their menu; else their landing page.
export function pathAfterSignIn(u: DemoUser, from: string | undefined): string {
  const area = from ? areaOf(from) : undefined;
  if (from === '/about' || (area && u.areas.includes(area))) return from!;
  return landingPath(u);
}

// The page that sent a signed-out visitor to sign in, from the router state the redirect set; undefined if none or not a path.
export function fromState(state: unknown): string | undefined {
  const from = (state as { from?: unknown } | null)?.from;
  return typeof from === 'string' && from.startsWith('/') ? from : undefined;
}

export function newSessionId(random: () => number = Math.random): string {
  let s = 's-';
  for (let i = 0; i < 16; i++) s += Math.floor(random() * 36).toString(36);
  return s;
}

type Store = Pick<Storage, 'getItem' | 'setItem' | 'removeItem'>;

// Browser storage can be missing or throw (private mode, blocked site data). The app works without it:
// the session then lasts until the tab is reloaded.
function browserStore(): Store | undefined {
  try {
    return typeof localStorage === 'undefined' ? undefined : localStorage;
  } catch {
    return undefined;
  }
}

export function loadSession(store: Store | undefined = browserStore()): Session | null {
  try {
    const s = JSON.parse(store?.getItem(KEY) ?? 'null') as Partial<Session> | null;
    if (s && userById(s.userId) && typeof s.sessionId === 'string' && PLAIN.test(s.sessionId)) {
      return { userId: s.userId!, sessionId: s.sessionId };
    }
  } catch {
    /* unreadable: treat as signed out */
  }
  return null;
}

export function saveSession(s: Session | null, store: Store | undefined = browserStore()): void {
  try {
    if (s) store?.setItem(KEY, JSON.stringify(s));
    else store?.removeItem(KEY);
  } catch {
    /* not saved: the session still works in memory */
  }
}

// The one session the API module reads. App sets it on sign-in and sign-out.
let current: Session | null = loadSession();
export const currentSession = () => current;
export function setCurrentSession(s: Session | null) {
  current = s;
  saveSession(s);
}

export function demoHeaders(s: Session | null): Record<string, string> {
  return s ? { 'X-Demo-User': s.userId, 'X-Session-Id': s.sessionId } : {};
}
