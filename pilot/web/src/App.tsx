import { useState } from 'react';
import { Link, Navigate, NavLink, Route, Routes, useLocation, useNavigate } from 'react-router-dom';
import About from './About';
import { forgetResults } from './api';
import ClaimReview from './ClaimReview';
import Claims from './Claims';
import { ScreenErrorBoundary } from './components';
import Schemes from './Schemes';
import SignIn from './SignIn';
import Stock from './Stock';
import {
  AREA_LABEL, areaOf, currentSession, fromState, landingPath, newSessionId, pathAfterSignIn, setCurrentSession, userById, type DemoUser,
} from './session';

export default function App() {
  const [user, setUser] = useState<DemoUser | undefined>(() => userById(currentSession()?.userId));
  const location = useLocation();
  const navigate = useNavigate();

  function signIn(u: DemoUser) {
    setCurrentSession({ userId: u.id, sessionId: newSessionId() });
    setUser(u);
    navigate(pathAfterSignIn(u, fromState(location.state)), { replace: true });
  }

  function switchUser() {
    setCurrentSession(null);
    forgetResults();
    setUser(undefined);
    navigate('/signin');
  }

  if (!user) {
    return (
      <>
        <header className="top">
          <span className="brand">Sankalp</span>
          <Link to="/about" className="sim">Simulation</Link>
        </header>
        <main>
          <ScreenErrorBoundary resetKey={location.pathname} home="/signin">
            <Routes>
              <Route path="/signin" element={<SignIn onPick={signIn} />} />
              <Route path="/about" element={<About />} />
              <Route path="*" element={<Navigate to="/signin" replace state={{ from: location.pathname }} />} />
            </Routes>
          </ScreenErrorBoundary>
        </main>
      </>
    );
  }

  const area = areaOf(location.pathname);
  const allowed = !area || user.areas.includes(area);
  return (
    <>
      <header className="top">
        <Link to={landingPath(user)} className="brand">Sankalp</Link>
        <nav className="menu" aria-label="Main">
          {user.areas.map((a) => <NavLink key={a} to={'/' + a}>{AREA_LABEL[a]}</NavLink>)}
        </nav>
        <Link to="/about" className="sim">Simulation</Link>
        <div className="me">
          <span><b>{user.name}</b> <span className="muted small">{user.role}</span></span>
          <button className="link small" onClick={switchUser}>Switch user</button>
        </div>
      </header>
      <main>
        <ScreenErrorBoundary resetKey={location.pathname} home={landingPath(user)}>
          {allowed ? (
            <Routes>
              {/* A signed-in user on /signin goes on to the page that sent them to sign in, as signIn does. */}
              <Route path="/signin" element={<Navigate to={pathAfterSignIn(user, fromState(location.state))} replace />} />
              <Route path="/claims" element={<Claims />} />
              <Route path="/claims/:id" element={<ClaimReview />} />
              <Route path="/schemes" element={<Schemes />} />
              <Route path="/stock" element={<Stock startCnf={user.cnf} />} />
              <Route path="/about" element={<About />} />
              <Route path="/" element={<Navigate to={landingPath(user)} replace />} />
              <Route path="*" element={<p className="card">Page not found. <Link to={landingPath(user)}>Go to your start page</Link>.</p>} />
            </Routes>
          ) : (
            <p className="card">
              {AREA_LABEL[area!]} is not in the menu for {user.role}. Switch user to see it. (This is a demo of who uses what,
              enforced in the browser only.)
            </p>
          )}
        </ScreenErrorBoundary>
      </main>
    </>
  );
}
