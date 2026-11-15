"""FastAPI entrypoint: routes only, no logic. Vercel finds the FastAPI instance named `app` here.

Run locally:   uvicorn app:app --reload        then open http://127.0.0.1:8000
"""
import os
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel

from agent import data as D
from agent.graph import run

app = FastAPI(title="Project Sankalp pilot")
ROOT = Path(__file__).resolve().parent


class Request(BaseModel):
    view: str                     # email | claim | scheme | stock
    email_id: str | None = None   # an email from the claims mailbox extract
    email: dict | None = None     # or a pasted one: {received_date, from_name, stockist_code_by_mailbox_rule, subject, body}
    claim_no: str | None = None
    cnf_code: str | None = None


@app.get("/api/health")
def health():
    return {"ok": True, "model_key_set": bool(os.getenv("OPENROUTER_API_KEY"))}


@app.get("/api/emails")
def emails():
    """The 30 messages of the claims mailbox extract, for the picker on the page."""
    return D.emails()


@app.post("/api/run")
def run_view(req: Request):
    try:
        if req.view == "email":
            email = req.email or next((e for e in D.emails() if e["email_id"] == req.email_id), None)
            if email is None:
                return JSONResponse({"error": f"Email {req.email_id} is not in claim_emails.csv."}, status_code=404)
            return run(view="email", email=email)
        if req.view in ("claim", "scheme", "stock"):
            return run(view=req.view, claim_no=req.claim_no or "", cnf_code=req.cnf_code or "")
        return JSONResponse({"error": f"Unknown view '{req.view}'."}, status_code=400)
    except Exception as err:      # say what went wrong instead of a bare 500
        return JSONResponse({"error": f"{type(err).__name__}: {err}"}, status_code=500)


@app.get("/")
def index():
    return FileResponse(ROOT / "public" / "index.html")


if not os.getenv("VERCEL"):       # on Vercel the platform serves public/
    from fastapi.staticfiles import StaticFiles

    # html=True serves a folder's index.html, so /app/ opens the React build in public/app/.
    app.mount("/", StaticFiles(directory=ROOT / "public", html=True), name="public")
