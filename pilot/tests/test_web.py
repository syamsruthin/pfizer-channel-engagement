"""Local serving of the React build at /app/ next to the old page at /. No key needed."""
import re

from fastapi.testclient import TestClient

from app import ROOT, app


def test_react_app_at_app_and_old_page_at_root():
    c = TestClient(app)
    new = c.get("/app/")
    assert new.status_code == 200 and new.headers["content-type"].startswith("text/html")
    assert '<div id="root">' in new.text and "/app/assets/" in new.text   # the Vite build, base /app/
    old = c.get("/")
    assert old.status_code == 200 and "app.js" in old.text and '<div id="root">' not in old.text


def test_every_asset_in_the_build_is_served_and_app_redirects():
    c = TestClient(app)
    html = (ROOT / "public" / "app" / "index.html").read_text()
    assets = re.findall(r'"(/app/assets/[^"]+)"', html)
    assert assets                                                      # the JS and the CSS
    for path in assets:
        assert c.get(path).status_code == 200, path
    r = c.get("/app", follow_redirects=False)
    assert r.status_code in (307, 308) and r.headers["location"].endswith("/app/")
