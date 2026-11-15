import { AREA_LABEL, DEMO_USERS, type DemoUser } from './session';

// Demo sign-in: one tap per person, no password. Simulated, and says so.
export default function SignIn({ onPick }: { onPick: (u: DemoUser) => void }) {
  return (
    <section className="signin">
      <h1>Choose who you are</h1>
      <p className="muted">
        Simulated sign-in: no password and no account. Pick a person to see the tool as they would. Your choice is kept in
        this browser and sent with each request so the run can be traced to a demo user and session.
      </p>
      <ul className="users">
        {DEMO_USERS.map((u) => (
          <li key={u.id}>
            <button className="user-card" onClick={() => onPick(u)}>
              <span className="avatar" aria-hidden="true">{initials(u.name)}</span>
              <span>
                <span className="user-name">{u.name}</span>
                <span className="user-role">{u.role}</span>
                <span className="user-areas">Sees: {u.areas.map((a) => AREA_LABEL[a]).join(', ')}</span>
              </span>
            </button>
          </li>
        ))}
      </ul>
    </section>
  );
}

const initials = (name: string) => name.split(' ').map((w) => w[0]).join('').slice(0, 2).toUpperCase();
