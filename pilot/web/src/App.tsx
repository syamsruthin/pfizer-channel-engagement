import { useEffect, useState } from 'react';
import { Link, Route, Routes } from 'react-router-dom';
import { ApiError, getHealth, type Health } from './api';

export default function App() {
  return (
    <>
      <header className="top">
        <Link to="/" className="brand">Sankalp</Link>
        <Link to="/about" className="sim">Simulation</Link>
      </header>
      <main>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/about" element={<About />} />
          <Route path="*" element={<p>Page not found. <Link to="/">Go home</Link>.</p>} />
        </Routes>
      </main>
    </>
  );
}

type Status = { state: 'loading' } | { state: 'ok'; health: Health } | { state: 'error'; message: string };

function Home() {
  const [status, setStatus] = useState<Status>({ state: 'loading' });

  useEffect(() => {
    getHealth()
      .then((health) => setStatus({ state: 'ok', health }))
      .catch((err: Error) =>
        setStatus({
          state: 'error',
          message: err instanceof ApiError ? `The server returned an error: ${err.message}` : 'Could not reach the server.',
        }),
      );
  }, []);

  return (
    <section className="card" aria-live="polite">
      <h1>System status</h1>
      {status.state === 'loading' && <p>Checking the server…</p>}
      {status.state === 'ok' && (
        <p className="ok">
          Server is up. Model key {status.health.model_key_set ? 'is set' : 'is not set: live reads will fail'}.
        </p>
      )}
      {status.state === 'error' && <p className="err">{status.message}</p>}
    </section>
  );
}

// From production_plan/07_production_simulation_plan.md, section 2.
const REAL_AND_SIMULATED = [
  ['Every rule and recommendation (rules.py, views.py)', 'Sign-in: demo users, no passwords, no accounts'],
  ['File-and-row evidence', 'Mail arrival: the 30-message extract stands in for a mailbox feed'],
  ['The LangGraph graph, run live on request', 'Decision storage: the browser, mirrored to LangSmith; no database'],
  ['The model reading an email, verified in code', 'Credit note handoff: a logged line, nothing is sent'],
  ['Tracing and token counts in LangSmith (cost once a price entry is set)', '"Today": the date of the latest email in the extract'],
  ['The check set and tests', 'Access control: screens are chosen by role in the browser only'],
];

function About() {
  return (
    <section className="card">
      <h1>What is real and what is simulated</h1>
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
    </section>
  );
}
