"""FastAPI entrypoint: routes only, no logic. Vercel finds the FastAPI instance named `app` here.

Run locally:   uvicorn app:app --reload        then open http://127.0.0.1:8000
"""
import os
import re
from pathlib import Path

from fastapi import FastAPI, Header
from fastapi.responses import FileResponse, JSONResponse, RedirectResponse
from pydantic import BaseModel

from agent import data as D, inbox as I
from agent.graph import run

app = FastAPI(title="Project Sankalp pilot")
ROOT = Path(__file__).resolve().parent


class Request(BaseModel):
    view: str                     # email | claim | scheme | stock
    email_id: str | None = None   # an email from the claims mailbox extract
    email: dict | None = None     # or a pasted one: {received_date, from_name, stockist_code_by_mailbox_rule, subject, body}
    claim_no: str | None = None
    cnf_code: str | None = None


def demo_header(value: str | None) -> str | None:
    """The demo user and session headers go to trace metadata only. Keep short, plain values; anything else is dropped."""
    return value if value and re.fullmatch(r"[A-Za-z0-9_.:-]{1,64}", value) else None


@app.get("/api/health")
def health():
    return {"ok": True, "model_key_set": bool(os.getenv("OPENROUTER_API_KEY"))}


@app.get("/api/emails")
def emails():
    """The 30 messages of the claims mailbox extract, for the picker on the page."""
    return D.emails()


@app.post("/api/run")
def run_view(req: Request, x_demo_user: str | None = Header(None), x_session_id: str | None = Header(None)):
    who = {"user_id": demo_header(x_demo_user), "session_id": demo_header(x_session_id)}   # simulated sign-in: trace metadata only
    try:
        if req.view == "email":
            email = req.email or next((e for e in D.emails() if e["email_id"] == req.email_id), None)
            if email is None:
                return JSONResponse({"error": f"Email {req.email_id} is not in claim_emails.csv."}, status_code=404)
            return run(view="email", email=email, **who)
        if req.view in ("claim", "scheme", "stock"):
            return run(view=req.view, claim_no=req.claim_no or "", cnf_code=req.cnf_code or "", **who)
        return JSONResponse({"error": f"Unknown view '{req.view}'."}, status_code=400)
    except Exception as err:      # say what went wrong instead of a bare 500
        return JSONResponse({"error": f"{type(err).__name__}: {err}"}, status_code=500)


@app.get("/api/inbox")
def inbox(x_demo_user: str | None = Header(None), x_session_id: str | None = Header(None)):
    """Every mailbox email re-checked from its stored reading (data/email_readings.json): no model call, one trace when tracing is on."""
    try:
        return I.inbox(user_id=demo_header(x_demo_user), session_id=demo_header(x_session_id))
    except Exception as err:
        return JSONResponse({"error": f"{type(err).__name__}: {err}"}, status_code=500)


@app.get("/")
def index():
    """The React app is the front page. public/ holds no index.html, so on Vercel no static file answers / before this route."""
    return RedirectResponse("/app/")


@app.get("/classic")
def classic():
    """The earlier plain page, kept reachable while the React screens settle. A redirect, not a file read:
    on Vercel public/ is served by the CDN and is not in the function bundle."""
    return RedirectResponse("/classic.html", status_code=307)


if not os.getenv("VERCEL"):       # on Vercel the platform serves public/
    from fastapi.staticfiles import StaticFiles

    # html=True serves a folder's index.html, so /app/ opens the React build in public/app/.
    app.mount("/", StaticFiles(directory=ROOT / "public", html=True), name="public")
