// Guard for the blank-page crash of 16 Nov 2026: `useEffect(() => box.current?.scrollIntoView(...), [r])` returned
// what scrollIntoView returns (a Promise in current Chrome); React kept it as the cleanup and called it on unmount.
// Every effect must use a block body, so it returns nothing unless it writes `return` for a cleanup.
import { describe, expect, it } from 'vitest';

const sources = import.meta.glob('./*.tsx', { query: '?raw', import: 'default', eager: true }) as Record<string, string>;
const CONCISE = /use(Layout)?Effect\(\s*(async\s*)?\(\s*\)\s*=>(?!\s*\{)/g;

const conciseEffects = (text: string) => [...text.matchAll(CONCISE)].length;

describe('effects', () => {
  it('finds the screens to scan', () => {
    expect(Object.keys(sources)).toContain('./Schemes.tsx');
  });
  it('catches the concise form and allows the block form', () => {
    expect(conciseEffects("useEffect(() => box.current?.scrollIntoView({ block: 'nearest' }), [r]);")).toBe(1);
    expect(conciseEffects('useLayoutEffect( () =>  go(), []);')).toBe(1);
    expect(conciseEffects('useEffect(() => {\n  go();\n}, []);')).toBe(0);
  });
  it('no screen has an effect with a concise arrow body', () => {
    const bad = Object.entries(sources).filter(([, text]) => conciseEffects(text) > 0).map(([file]) => file);
    expect(bad).toEqual([]);
  });
});
