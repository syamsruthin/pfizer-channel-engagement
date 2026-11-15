"""Langfuse tracing: on only when both Langfuse keys are set. It records a run; it never changes one.

Langfuse is imported inside the functions, so with no keys it is never loaded and nothing is sent.
"""
import hashlib
import os
import threading
from pathlib import Path

import config as C
from agent import llm

ROOT = Path(__file__).resolve().parent.parent
RULE_FILES = ("config.py", "agent/rules.py", "agent/views.py", "agent/prompts.py", "agent/graph.py", "agent/llm.py")
TRACE_NAMES = {"email": "claim-email", "claim": "claim-register", "scheme": "scheme", "stock": "stock"}
FLUSH_WAIT_SECONDS = 3                       # the longest a request waits for Langfuse before returning anyway


def rules_hash(paths) -> str:
    """A short fingerprint of the bytes of the code that decides: config.py, agent/rules.py, agent/views.py,
    agent/prompts.py, agent/graph.py and agent/llm.py (RULE_FILES). The data in data/ is not included;
    the data date is sent with each trace separately."""
    h = hashlib.sha256()
    for p in paths:
        h.update(Path(p).read_bytes())
    return h.hexdigest()[:12]


RULES_VERSION = rules_hash(ROOT / f for f in RULE_FILES)   # once per process


def enabled() -> bool:
    return bool(os.getenv("LANGFUSE_PUBLIC_KEY") and os.getenv("LANGFUSE_SECRET_KEY"))


def make_handler():
    from langfuse.langchain import CallbackHandler   # reads LANGFUSE_PUBLIC_KEY, LANGFUSE_SECRET_KEY, LANGFUSE_BASE_URL
    return CallbackHandler()


def config_for(request: dict, handler, user_id: str | None, session_id: str | None) -> dict:
    """The LangGraph config for one traced run: the handler, plus what the trace is about."""
    view = request.get("view") or ""
    meta = {"view": view, "data_as_of": str(C.DATA_AS_OF), "model": llm.DEFAULT_MODEL, "rules_version": RULES_VERSION}
    about = {"email_id": (request.get("email") or {}).get("email_id"), "claim_no": request.get("claim_no"), "cnf_code": request.get("cnf_code")}
    meta.update({k: str(v) for k, v in about.items() if v})
    meta["langfuse_trace_name"] = TRACE_NAMES.get(view, "other")
    meta["langfuse_tags"] = [view or "no-view"]
    if user_id:
        meta["langfuse_user_id"] = user_id
    if session_id:
        meta["langfuse_session_id"] = session_id
    return {"callbacks": [handler], "metadata": meta}


def get_client():
    from langfuse import get_client as langfuse_client
    return langfuse_client()


def flush() -> bool:
    """Send what is queued before the request returns (a serverless function is frozen afterwards).
    The SDK's flush takes no timeout, so it runs in a thread and we wait at most FLUSH_WAIT_SECONDS.
    True: the SDK finished flushing in time, so the trace was handed to its exporter. That is not proof Langfuse
    stored it: a refused connection or a wrong key is logged by the SDK, not raised.
    False: the flush did not finish in time, or it raised."""
    client, done = get_client(), []

    def send():
        try:
            client.flush()
            done.append(True)
        except Exception:
            pass

    t = threading.Thread(target=send, daemon=True)
    t.start()
    t.join(FLUSH_WAIT_SECONDS)
    return bool(done)
