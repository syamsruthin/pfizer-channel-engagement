"""LangSmith tracing, with fake tracers and clients. Nothing here sends to LangSmith; some tests send to a local
capture server on 127.0.0.1."""
import re
import threading
import time
import uuid
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest
from langchain_core.callbacks import BaseCallbackHandler
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.tracers.langchain import wait_for_all_tracers
from langsmith import run_trees, utils as ls_utils

import config as C
from agent import graph as g, llm, trace as T, views as V
from tests.test_graph import EMAIL, LINE, fake_reader, use


class FakeClient:
    """Stands in for the LangSmith client inside trace.flush()."""
    def __init__(self, wait=0.0, error=None):
        self.wait, self.error = wait, error

    def flush(self):
        time.sleep(self.wait)
        if self.error:
            raise self.error


class Recorder(BaseCallbackHandler):
    """Stands in for the LangSmith tracer: records what LangGraph tells it."""
    def __init__(self):
        self.nodes, self.model_calls, self.roots, self.client = [], 0, [], FakeClient()

    def on_chain_start(self, serialized, inputs, *, run_id, parent_run_id=None, **kw):
        self.nodes.append(kw.get("name"))
        if parent_run_id is None:
            self.roots.append((run_id, kw.get("name"), kw.get("tags"), kw.get("metadata")))

    def on_chat_model_start(self, serialized, messages, **kw):
        self.model_calls += 1


class Breaks(BaseCallbackHandler):
    """A tracer that fails on every event."""
    client = FakeClient()

    def on_chain_start(self, *a, **kw):
        raise RuntimeError("tracing is down")

    def on_chain_end(self, *a, **kw):
        raise RuntimeError("tracing is down")


class Spy:
    """Wraps the compiled graph to see exactly what run() passes to invoke."""
    def __init__(self, real):
        self.real, self.calls = real, []

    def invoke(self, state, config=None):
        self.calls.append((state, config))
        return self.real.invoke(state, config=config)


def tracing_on(monkeypatch, handler):
    flushed = []
    monkeypatch.setattr(T, "enabled", lambda: True)
    monkeypatch.setattr(T, "make_tracer", lambda: handler)
    monkeypatch.setattr(T, "flush", lambda client: flushed.append(client) or True)   # a flush that finished in time
    return flushed


def raises(err):
    def boom(*a, **kw):
        raise err
    return boom


def same(a, b):
    drop = ("cost", "trace")
    return {k: v for k, v in a.items() if k not in drop} == {k: v for k, v in b.items() if k not in drop}


@pytest.fixture
def capture(monkeypatch):
    """A local HTTP server standing in for LangSmith: every request the SDK sends, from any thread, lands in the list.
    The shared LangSmith client is replaced for the test, so it reads this endpoint and the old one is restored after."""
    got = []

    class Handler(BaseHTTPRequestHandler):
        def reply(self):
            n = int(self.headers.get("content-length") or 0)
            got.append((self.command, self.path, self.rfile.read(n) if n else b""))
            self.send_response(200)
            self.send_header("content-type", "application/json")
            self.end_headers()
            self.wfile.write(b"{}")
        do_GET = do_POST = do_PATCH = reply

        def log_message(self, *a):
            pass

    server = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    monkeypatch.setenv("LANGSMITH_ENDPOINT", f"http://127.0.0.1:{server.server_port}")
    monkeypatch.setattr(run_trees, "_CLIENT", None)
    ls_utils.get_env_var.cache_clear()
    yield got
    server.shutdown()


SWITCHES = ("LANGSMITH_TRACING", "LANGSMITH_TRACING_V2", "LANGCHAIN_TRACING_V2", "LANGCHAIN_TRACING")


@pytest.mark.parametrize("switch", SWITCHES)
def test_a_tracing_switch_without_our_key_sends_nothing(monkeypatch, capture, switch):
    """LangChain traces on its own when a switch says "true". run() must stop that: nothing reaches the server."""
    monkeypatch.setenv(switch, "true")
    ls_utils.get_env_var.cache_clear()
    g.graph.invoke({"view": "stock", "cnf_code": "CF-E01", "model_calls": 0, "tokens": 0})   # control: unguarded, it sends
    wait_for_all_tracers()
    assert any(m == "POST" for m, _, _ in capture)
    capture.clear()
    monkeypatch.setenv(switch, "true")                                  # run() may have removed a retired switch
    out = g.run(view="stock", cnf_code="CF-E01", user_id="u1", session_id="s1")
    wait_for_all_tracers()
    time.sleep(0.2)
    assert out["trace"] is None and capture == []


def test_no_key_and_no_switch_sends_nothing(monkeypatch, capture):
    monkeypatch.setattr(T, "make_tracer", raises(AssertionError("a tracer was built with tracing off")))
    out = g.run(view="stock", cnf_code="CF-E01")
    wait_for_all_tracers()
    time.sleep(0.2)
    assert out["trace"] is None and capture == []


def one_trace_in_our_project(capture, out):
    blob = b"".join(body for _, _, body in capture)
    assert out["trace"]["id"].encode() in blob
    assert blob.count(b'"parent_run_id":null') == 1                       # one root run: ours, no LangChain one
    assert set(re.findall(rb'"session_name":"([^"]*)"', blob)) == {b"sankalp-pilot"}
    return blob


ON_WITH_KEY = [{name: "true"} for name in SWITCHES] + [                  # every switch, then the retired-switch cases
    {"LANGCHAIN_HANDLER": "langchain"}, {"LANGCHAIN_TRACING": "1"}, {"LANGCHAIN_TRACING": "True"},
    {"LANGCHAIN_TRACING": "true", "LANGSMITH_TRACING": "false"}]


@pytest.mark.parametrize("env", ON_WITH_KEY, ids=lambda e: ",".join(f"{k}={v}" for k, v in e.items()))
def test_with_our_key_and_a_switch_one_trace_goes_to_our_project(monkeypatch, capture, env):
    """Gate on and a switch on: no error (LangChain raises on its retired switches unless they are removed), and
    LangChain sees our tracer and adds none of its own, so there is one root run, ours."""
    monkeypatch.setenv("LANGSMITH_API_KEY", "lsv2-test")
    for name, value in env.items():
        monkeypatch.setenv(name, value)
    ls_utils.get_env_var.cache_clear()
    out = g.run(view="stock", cnf_code="CF-E01", user_id="u1", session_id="s1")
    blob = one_trace_in_our_project(capture, out)
    assert b'"thread_id":"s1"' in blob and b'"user_id":"u1"' in blob


def test_a_failing_tracer_build_with_a_switch_on_sends_nothing(monkeypatch, capture):
    monkeypatch.setenv("LANGSMITH_API_KEY", "lsv2-test")
    monkeypatch.setenv("LANGSMITH_TRACING", "true")
    ls_utils.get_env_var.cache_clear()
    monkeypatch.setattr(T, "make_tracer", raises(ImportError("no langsmith")))
    out = g.run(view="stock", cnf_code="CF-E01")
    wait_for_all_tracers()
    time.sleep(0.2)
    assert out["trace"] is None and capture == []


def test_a_langchain_key_and_switch_without_our_key_send_nothing(monkeypatch, capture):
    monkeypatch.setenv("LANGCHAIN_API_KEY", "lsv2-other")
    monkeypatch.setenv("LANGCHAIN_TRACING_V2", "true")
    ls_utils.get_env_var.cache_clear()
    out = g.run(view="stock", cnf_code="CF-E01")
    wait_for_all_tracers()
    time.sleep(0.2)
    assert out["trace"] is None and capture == []


def test_tracing_is_off_without_a_key_and_the_result_is_unchanged():
    assert not T.enabled()
    out = g.run(view="stock", cnf_code="CF-E01")
    assert out["trace"] is None
    expected = V.stock_risk("CF-E01")
    assert {k: out[k] for k in expected} == expected


def test_user_and_session_are_keyword_only():
    with pytest.raises(TypeError):
        g.run("x")


def test_only_the_api_key_switches_tracing_on(monkeypatch):
    monkeypatch.setenv("LANGSMITH_TRACING", "true")          # the global switch alone does nothing here
    monkeypatch.setenv("LANGSMITH_PROJECT", "sankalp-pilot")
    assert not T.enabled()
    monkeypatch.setenv("LANGSMITH_API_KEY", "   ")            # blank is not a key
    assert not T.enabled()
    monkeypatch.setenv("LANGSMITH_API_KEY", "lsv2-test")
    assert T.enabled()


def test_the_tracer_uses_the_project_from_the_environment_or_the_default(monkeypatch, capture):
    monkeypatch.setenv("LANGSMITH_API_KEY", "lsv2-test")
    assert T.make_tracer().project_name == "sankalp-pilot"
    monkeypatch.setenv("LANGSMITH_PROJECT", "")
    assert T.make_tracer().project_name == "sankalp-pilot"     # set but empty: the default
    monkeypatch.setenv("LANGSMITH_PROJECT", "other-project")
    assert T.make_tracer().project_name == "other-project"
    wait_for_all_tracers()
    assert capture == []                                      # building a tracer sends nothing


def test_user_and_session_never_reach_the_state_or_the_result(monkeypatch):
    spy = Spy(g.graph)
    monkeypatch.setattr(g, "graph", spy)
    tracing_on(monkeypatch, Recorder())
    out = g.run(view="stock", cnf_code="CF-E01", user_id="demo-user-7", session_id="sess-42")
    state, config = spy.calls[0]
    assert "user_id" not in state and "session_id" not in state
    assert "demo-user-7" not in str(out) and "sess-42" not in str(out)
    assert config["metadata"]["user_id"] == "demo-user-7" and config["metadata"]["thread_id"] == "sess-42"


def test_traced_config_carries_tracer_run_id_name_tags_and_metadata(monkeypatch):
    use(monkeypatch, fake_reader([LINE]))
    spy, rec = Spy(g.graph), Recorder()
    monkeypatch.setattr(g, "graph", spy)
    flushed = tracing_on(monkeypatch, rec)
    out = g.run(view="email", email=EMAIL, user_id="u1", session_id="s1")
    config = spy.calls[0][1]
    assert config["callbacks"] == [rec] and isinstance(config["run_id"], uuid.UUID)
    assert config["run_name"] == "claim-email" and config["tags"] == ["email"]
    m = config["metadata"]
    assert m["view"] == "email" and m["email_id"] == "T-1" and m["data_as_of"] == str(C.DATA_AS_OF)
    assert m["model"] == llm.DEFAULT_MODEL and m["rules_version"] == T.RULES_VERSION
    assert flushed == [rec.client] and out["trace"] == {"id": str(config["run_id"])}
    assert {"read_email", "verify_form", "check_lines", "explain"} <= set(rec.nodes)   # every node the run passed is seen


def test_the_graph_uses_our_run_id_name_and_tag_for_its_root_run(monkeypatch):
    """LangGraph honours run_id and run_name from the config: one root run, under the id we return."""
    rec = Recorder()
    tracing_on(monkeypatch, rec)
    out = g.run(view="stock", cnf_code="CF-E01", session_id="s1")
    assert len(rec.roots) == 1
    run_id, name, tags, meta = rec.roots[0]
    assert str(run_id) == out["trace"]["id"] and name == "stock" and tags == ["stock"]
    assert meta["thread_id"] == "s1" and meta["cnf_code"] == "CF-E01"


def test_trace_names_and_ids_for_each_view():
    rid = uuid.uuid4()
    for view, extra, name, key in (("claim", {"claim_no": "CLM-2607-02943"}, "claim-register", "claim_no"),
                                   ("scheme", {"cnf_code": "CF-E01"}, "scheme", "cnf_code"),
                                   ("stock", {"cnf_code": "CF-E01"}, "stock", "cnf_code")):
        c = T.config_for({"view": view, **extra}, None, rid, None, None)
        m = c["metadata"]
        assert c["run_name"] == name and m[key] == extra[key] and c["tags"] == [view] and c["run_id"] == rid
        assert "user_id" not in m and "thread_id" not in m   # absent, not empty, when not given
    assert "claim_no" not in T.config_for({"view": "claim", "claim_no": ""}, None, rid, None, None)["metadata"]
    m = T.config_for({"view": "stock"}, None, rid, "", "")["metadata"]
    assert "user_id" not in m and "thread_id" not in m                     # empty strings are not sent
    c = T.config_for({}, None, rid, None, None)
    assert c["run_name"] == "other" and c["tags"] == ["no-view"]


def test_model_calls_reach_the_tracer(monkeypatch):
    """The model call inside a node is reported to the tracer, so LangSmith would record it as an LLM run."""
    monkeypatch.setattr(llm, "get_llm", lambda temperature=0: FakeListChatModel(responses=["REJECT. See the checks."]))
    rec = Recorder()
    tracing_on(monkeypatch, rec)
    out = g.run(view="claim", claim_no="CLM-2607-02943")
    assert out["cost"]["model_calls"] == 1 and rec.model_calls == 1


def test_a_failing_tracer_does_not_change_the_result(monkeypatch):
    plain = g.run(view="stock", cnf_code="CF-E01")
    tracing_on(monkeypatch, Breaks())
    out = g.run(view="stock", cnf_code="CF-E01")
    assert same(out, plain)
    assert isinstance(out["trace"]["id"], str)    # the id is still returned (decision D162): it is not proof of arrival


def test_a_failing_factory_or_flush_does_not_change_the_result(monkeypatch):
    plain = g.run(view="scheme", cnf_code="CF-E01")
    monkeypatch.setattr(T, "enabled", lambda: True)
    monkeypatch.setattr(T, "make_tracer", raises(ImportError("no langsmith")))
    out = g.run(view="scheme", cnf_code="CF-E01")
    assert same(out, plain) and out["trace"] is None
    monkeypatch.setattr(T, "make_tracer", lambda: Recorder())
    monkeypatch.setattr(T, "flush", raises(TimeoutError("slow")))
    out = g.run(view="scheme", cnf_code="CF-E01")
    assert same(out, plain) and out["trace"] is None


def test_a_failing_config_does_not_change_the_result(monkeypatch):
    plain = g.run(view="stock", cnf_code="CF-E01")
    tracing_on(monkeypatch, Recorder())
    monkeypatch.setattr(T, "config_for", raises(ValueError("bad metadata")))
    out = g.run(view="stock", cnf_code="CF-E01")
    assert same(out, plain) and out["trace"] is None


def test_a_flush_that_did_not_finish_gives_no_trace_id(monkeypatch):
    plain = g.run(view="stock", cnf_code="CF-E01")
    tracing_on(monkeypatch, Recorder())
    monkeypatch.setattr(T, "flush", lambda client: False)
    out = g.run(view="stock", cnf_code="CF-E01")
    assert same(out, plain) and out["trace"] is None


class InstantGraph:
    """A graph that returns at once (the real stock view takes about 0.5 s), so seconds can only come from tracing."""
    def invoke(self, state, config=None):
        return {"result": {"view": "stock"}, "note": "", "note_by": "template"}


def test_seconds_counts_the_graph_not_the_flush(monkeypatch):
    monkeypatch.setattr(g, "graph", InstantGraph())
    tracing_on(monkeypatch, Recorder())
    monkeypatch.setattr(T, "flush", lambda client: time.sleep(0.3) or True)
    out = g.run(view="stock", cnf_code="CF-E01")
    assert out["cost"]["seconds"] < 0.1 and out["trace"] is not None


def test_flush_waits_at_most_the_bound(monkeypatch):
    assert T.FLUSH_WAIT_SECONDS == 3
    monkeypatch.setattr(T, "FLUSH_WAIT_SECONDS", 0.05)
    t = time.time()
    assert T.flush(FakeClient(wait=1.0)) is False and time.time() - t < 0.5   # slower than the wait
    assert T.flush(FakeClient()) is True                                      # fast
    assert T.flush(FakeClient(error=ConnectionError("down"))) is False        # an error inside the flush is not raised


def test_traced_and_untraced_claim_results_are_equal(monkeypatch):
    monkeypatch.setattr(llm, "explain", lambda facts: ("APPROVE. Every rule checked was met.", 50))
    plain = g.run(view="claim", claim_no="CLM-2607-02627")
    tracing_on(monkeypatch, Recorder())
    out = g.run(view="claim", claim_no="CLM-2607-02627")
    assert same(out, plain) and out["trace"] is not None and plain["trace"] is None


def test_rules_hash_is_stable_and_changes_with_any_file(tmp_path):
    a, b = tmp_path / "a.py", tmp_path / "b.py"
    a.write_text("X = 1\n")
    b.write_text("def rule(): pass\n")
    first = T.rules_hash([a, b])
    assert first == T.rules_hash([a, b]) and len(first) == 12
    b.write_text("def rule(): return 1\n")
    assert T.rules_hash([a, b]) != first
    assert T.RULE_FILES == ("config.py", "agent/rules.py", "agent/views.py", "agent/prompts.py", "agent/graph.py", "agent/llm.py")
    assert T.RULES_VERSION == T.rules_hash(T.ROOT / f for f in T.RULE_FILES)   # the live hash covers all six files
