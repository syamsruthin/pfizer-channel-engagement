import { useEffect, useState } from 'react';
import { getHealth, type Health } from './api';
import { AREA_LABEL, DEMO_USERS } from './session';

// From production_plan/07_production_simulation_plan.md, section 2.
const REAL_AND_SIMULATED = [
  ['Every rule and recommendation, in plain Python', 'Sign-in: demo users, no passwords, no accounts'],
  ['File-and-row evidence behind every figure', 'Mail arrival: the 30-message extract stands in for a mailbox feed'],
  ['The LangGraph graph, run live on request', 'Decision storage: not built yet; nothing on these screens records a decision'],
  ['The model reading an email, checked in code against the email text', 'Credit note handoff: nothing is sent'],
  ['Tracing and token counts in LangSmith', 'Access control: screens are chosen by role in the browser only'],
];

export default function About() {
  const [health, setHealth] = useState<Health | null | 'down'>(null);
  useEffect(() => { getHealth().then(setHealth).catch(() => setHealth('down')); }, []);

  return (
    <section>
      <div className="page-head">
        <h1>What is real and what is simulated</h1>
        <p className="muted">A pilot on fictional teaching-case data, as extracted to 30 Sep 2026. It recommends; a named owner decides.</p>
      </div>
      <div className="card">
        <table>
          <thead>
            <tr><th scope="col">Real</th><th scope="col">Simulated, and labelled as such</th></tr>
          </thead>
          <tbody>
            {REAL_AND_SIMULATED.map(([real, sim]) => (
              <tr key={real}><td>{real}</td><td>{sim}</td></tr>
            ))}
          </tbody>
        </table>
      </div>
      <div className="card">
        <h2>Sign-in and roles</h2>
        <p>
          Signing in picks a demo user and makes a random session id. Both are kept in this browser and sent with every
          request as <code>X-Demo-User</code> and <code>X-Session-Id</code>. The server passes them to the trace only; they
          never change a result.
        </p>
        <p>
          <b>Role gating is in the browser only.</b> The menu and the screens each person sees are chosen here; the server
          does not check who is asking, and anyone can open any screen by switching user. It is a demonstration of who
          would use what, not security.
        </p>
        <ul className="plain">
          {DEMO_USERS.map((u) => (
            <li key={u.id}><b>{u.name}</b>, {u.role}: {u.areas.map((a) => AREA_LABEL[a]).join(', ')}</li>
          ))}
        </ul>
      </div>
      <p className="muted small" aria-live="polite">
        {health === null && 'Checking the server…'}
        {health === 'down' && 'Could not reach the server.'}
        {health && health !== 'down' && `Server is up. Model key ${health.model_key_set ? 'is set' : 'is not set: email reading will fail'}.`}
      </p>
    </section>
  );
}
