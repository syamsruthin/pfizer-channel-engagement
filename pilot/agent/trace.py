"""LangSmith tracing: on only when LANGSMITH_API_KEY is set. It records a run; it never changes one.

We attach the tracer ourselves to each run. A run without our tracer runs inside off(), so a tracing switch in the
environment (LANGSMITH_TRACING and its other names) traces nothing. With no key no tracer is built and nothing is sent.
"""
import hashlib
import os
import threading
from pathlib import Path

import config as C
from agent import llm

ROOT = Path(__file__).resolve().parent.parent
RULE_FILES = ("config.py", "agent/rules.py", "agent/views.py", "agent/prompts.py", "agent/graph.py", "agent/llm.py")
TRACE_NAMES = {"email": "claim-email", "claim": "claim-register", "scheme": "scheme", "stock": "stock", "inbox": "claims-inbox"}
FLUSH_WAIT_SECONDS = 3                       # the longest a request waits for LangSmith before returning anyway
DEFAULT_PROJECT = "sankalp-pilot"            # used when LANGSMITH_PROJECT is not set or empty
RETIRED_SWITCHES = ("LANGCHAIN_TRACING", "LANGCHAIN_HANDLER")   # LangChain raises on these: see drop_retired_switches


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
    return bool(os.getenv("LANGSMITH_API_KEY", "").strip())


def drop_retired_switches() -> None:
    """Remove LangChain's retired tracing switches from this process's environment, for good.
    LangChain raises "LangChainTracerV1 is no longer supported" on every run where one is set and its own v2 tracing
    check is false, which is so whenever tracing is off in code and also with our key set unless a v2 switch is "true"."""
    for name in RETIRED_SWITCHES:
        os.environ.pop(name, None)


def off():
    """A context in which LangChain traces nothing, whatever tracing switch the environment sets.
    LangChain adds its own tracer when LANGSMITH_TRACING, LANGSMITH_TRACING_V2, LANGCHAIN_TRACING_V2 or LANGCHAIN_TRACING
    is "true"; tracing_context(enabled=False) stops it."""
    from langsmith import tracing_context
    return tracing_context(enabled=False)


def make_tracer():
    """One tracer per run. Its client reads LANGSMITH_API_KEY and LANGSMITH_ENDPOINT."""
    from langchain_core.tracers.langchain import LangChainTracer
    return LangChainTracer(project_name=os.getenv("LANGSMITH_PROJECT") or DEFAULT_PROJECT)


def config_for(request: dict, tracer, run_id, user_id: str | None, session_id: str | None) -> dict:
    """The LangGraph config for one traced run: the tracer, the root run's id and name, plus what the trace is about."""
    view = request.get("view") or ""
    meta = {"view": view, "data_as_of": str(C.DATA_AS_OF), "model": llm.DEFAULT_MODEL, "rules_version": RULES_VERSION}
    about = {"email_id": (request.get("email") or {}).get("email_id"), "claim_no": request.get("claim_no"), "cnf_code": request.get("cnf_code")}
    meta.update({k: str(v) for k, v in about.items() if v})
    if user_id:
        meta["user_id"] = user_id
    if session_id:
        meta["thread_id"] = session_id                 # LangSmith groups runs into a thread on this metadata key
    return {"callbacks": [tracer], "run_id": run_id, "run_name": TRACE_NAMES.get(view, "other"),
            "tags": [view or "no-view"], "metadata": meta}


def flush(client) -> bool:
    """Send what is queued before the request returns (a serverless function is frozen afterwards).
    The client's flush runs in a thread and we wait at most FLUSH_WAIT_SECONDS.
    True: the client emptied its queue in time. That is not proof LangSmith stored the trace: a wrong key (401) is
    logged by the SDK, not raised, and also gives True. A refused connection measured False: the SDK's retries outlast
    the wait.
    False: the flush did not finish in time, or it raised."""
    done = []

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
