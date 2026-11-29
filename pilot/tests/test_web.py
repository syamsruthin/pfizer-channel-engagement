"""Local serving of the React build at /app/, the redirect from /, the old page at /classic, and the demo headers. No key needed."""
import re

import pytest
from fastapi.testclient import TestClient

import app as A
from app import ROOT, app


def test_react_app_at_app_root_redirects_and_old_page_at_classic():
    c = TestClient(app)
    new = c.get("/app/")
    assert new.status_code == 200 and new.headers["content-type"].startswith("text/html")
    assert '<div id="root">' in new.text and "/app/assets/" in new.text   # the Vite build, base /app/
    r = c.get("/", follow_redirects=False)
    assert r.status_code == 307 and r.headers["location"] == "/app/"
    moved = c.get("/classic", follow_redirects=False)
    assert moved.status_code == 307 and moved.headers["location"] == "/classic.html"   # Vercel: CDN serves public/
    old = c.get("/classic.html")
    assert old.status_code == 200 and "app.js" in old.text and '<div id="root">' not in old.text
    assert not (ROOT / "public" / "index.html").exists()                  # so no static file can answer / on Vercel


def test_every_asset_in_the_build_is_served_and_app_redirects():
    c = TestClient(app)
    html = (ROOT / "public" / "app" / "index.html").read_text()
    assets = re.findall(r'"(/app/assets/[^"]+)"', html)
    assert assets                                                      # the JS and the CSS
    for path in assets:
        assert c.get(path).status_code == 200, path
    r = c.get("/app", follow_redirects=False)
    assert r.status_code in (307, 308) and r.headers["location"].endswith("/app/")


@pytest.fixture
def seen(monkeypatch):
    """Replace run() in app.py with one that records its keyword arguments; no graph, no model."""
    calls = []
    monkeypatch.setattr(A, "run", lambda **kw: calls.append(kw) or {"ok": True})
    return calls


def test_demo_headers_reach_run_as_user_and_session(seen):
    c = TestClient(app)
    h = {"X-Demo-User": "claims-exec", "X-Session-Id": "s-1a2b3c"}
    assert c.post("/api/run", json={"view": "scheme"}, headers=h).status_code == 200
    assert c.post("/api/run", json={"view": "email", "email_id": "EML-022"}, headers=h).status_code == 200
    assert [(k["user_id"], k["session_id"]) for k in seen] == [("claims-exec", "s-1a2b3c")] * 2


def test_missing_or_odd_demo_headers_become_none(seen):
    c = TestClient(app)
    c.post("/api/run", json={"view": "stock", "cnf_code": "CF-E01"})                                  # no headers
    c.post("/api/run", json={"view": "stock", "cnf_code": "CF-E01"}, headers={"X-Demo-User": "a b", "X-Session-Id": "<x>"})
    c.post("/api/run", json={"view": "stock", "cnf_code": "CF-E01"}, headers={"X-Demo-User": "u" * 65, "X-Session-Id": "s" * 64})
    assert [(k["user_id"], k["session_id"]) for k in seen] == [(None, None), (None, None), (None, "s" * 64)]


def test_no_shipped_screen_says_the_scheme_causes_returns():
    """The scheme part of expected back is an association, not a cause (D483-D502): the React build and the old page
    must not say 'because of the scheme', and the React build carries the new wording, so a stale build fails here."""
    built = "".join(p.read_text() for p in (ROOT / "public" / "app" / "assets").glob("*.js"))
    old_page = (ROOT / "public" / "app.js").read_text()
    for text in (built, old_page):
        assert "because of the scheme" not in text
    assert "above the off-scheme rate (an association" in built and "above the off-scheme rate (an association" in old_page
    # The rates feed only the expected-back figures; no leave-out rests on them (D506).
    assert "no leave-out depends on them" in built and "no leave-out depends on them" in old_page
    assert "only to rank pairs" not in built
    # Both pages show how the return rates are worked out. The words come from the API (views.RATE_METHOD, pinned in
    # test_graph), so here the pages must read the field: the minified build keeps property names.
    assert ".rate_method" in built and "esc(d.rate_method)" in old_page
