"""Langfuse tracing, with fake handlers. No keys, no network: nothing here imports or calls Langfuse."""
import sys
import time

import pytest
from langchain_core.callbacks import BaseCallbackHandler
from langchain_core.language_models.fake_chat_models import FakeListChatModel

import config as C
from agent import graph as g, llm, trace as T, views as V
from tests.test_graph import EMAIL, LINE, fake_reader, use


class Recorder(BaseCallbackHandler):
    """Stands in for the Langfuse handler: records what LangGraph tells it."""
    def __init__(self):
        self.nodes, self.model_calls, self.last_trace_id = [], 0, "0123456789abcdef0123456789abcdef"

    def on_chain_start(self, serialized, inputs, **kw):
        self.nodes.append(kw.get("name"))

    def on_chat_model_start(self, serialized, messages, **kw):
        self.model_calls += 1


class Breaks(BaseCallbackHandler):
    """A handler that fails on every event."""
    def on_chain_start(self, *a, **kw):
        raise RuntimeError("langfuse is down")

    def on_chain_end(self, *a, **kw):
        raise RuntimeError("langfuse is down")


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
    monkeypatch.setattr(T, "make_handler", lambda: handler)
    monkeypatch.setattr(T, "flush", lambda: flushed.append(1) or True)   # a flush that finished in time
    return flushed


def raises(err):
    def boom(*a, **kw):
        raise err
    return boom


class FakeClient:
    """Stands in for the Langfuse client inside trace.flush()."""
    def __init__(self, wait=0.0, error=None):
        self.wait, self.error = wait, error

    def flush(self):
        time.sleep(self.wait)
        if self.error:
            raise self.error


def same(a, b):
    drop = ("cost", "trace")
    return {k: v for k, v in a.items() if k not in drop} == {k: v for k, v in b.items() if k not in drop}


def test_tracing_off_never_loads_langfuse():
    if "langfuse" in sys.modules:
        pytest.skip("another test already imported langfuse in this process")
    g.run(view="stock", cnf_code="CF-E01")
    assert "langfuse" not in sys.modules


def test_tracing_is_off_without_keys_and_the_result_is_unchanged():
    assert not T.enabled()
    out = g.run(view="stock", cnf_code="CF-E01")
    assert out["trace"] is None
    expected = V.stock_risk("CF-E01")
    assert {k: out[k] for k in expected} == expected


def test_user_and_session_are_keyword_only():
    with pytest.raises(TypeError):
        g.run("x")


def test_one_key_alone_does_not_switch_tracing_on(monkeypatch):
    monkeypatch.setenv("LANGFUSE_PUBLIC_KEY", "pk-test")
    assert not T.enabled()
    monkeypatch.setenv("LANGFUSE_SECRET_KEY", "sk-test")
    assert T.enabled()


def test_user_and_session_never_reach_the_state_or_the_result(monkeypatch):
    spy = Spy(g.graph)
    monkeypatch.setattr(g, "graph", spy)
    tracing_on(monkeypatch, Recorder())
    out = g.run(view="stock", cnf_code="CF-E01", user_id="demo-user-7", session_id="sess-42")
    state, config = spy.calls[0]
    assert "user_id" not in state and "session_id" not in state
    assert "demo-user-7" not in str(out) and "sess-42" not in str(out)
    assert config["metadata"]["langfuse_user_id"] == "demo-user-7" and config["metadata"]["langfuse_session_id"] == "sess-42"


def test_traced_config_carries_handler_and_metadata(monkeypatch):
    use(monkeypatch, fake_reader([LINE]))
    spy, rec = Spy(g.graph), Recorder()
    monkeypatch.setattr(g, "graph", spy)
    flushed = tracing_on(monkeypatch, rec)
    out = g.run(view="email", email=EMAIL, user_id="u1", session_id="s1")
    config = spy.calls[0][1]
    assert config["callbacks"] == [rec]
    m = config["metadata"]
    assert m["view"] == "email" and m["email_id"] == "T-1" and m["data_as_of"] == str(C.DATA_AS_OF)
    assert m["model"] == llm.DEFAULT_MODEL and m["rules_version"] == T.RULES_VERSION
    assert m["langfuse_trace_name"] == "claim-email" and "email" in m["langfuse_tags"]
    assert flushed == [1] and out["trace"] == {"id": rec.last_trace_id}
    assert {"read_email", "verify_form", "check_lines", "explain"} <= set(rec.nodes)   # every node the run passed is seen


def test_trace_names_and_ids_for_each_view():
    for view, extra, name, key in (("claim", {"claim_no": "CLM-2607-02943"}, "claim-register", "claim_no"),
                                   ("scheme", {"cnf_code": "CF-E01"}, "scheme", "cnf_code"),
                                   ("stock", {"cnf_code": "CF-E01"}, "stock", "cnf_code")):
        m = T.config_for({"view": view, **extra}, None, None, None)["metadata"]
        assert m["langfuse_trace_name"] == name and m[key] == extra[key] and m["langfuse_tags"] == [view]
        assert "langfuse_user_id" not in m and "langfuse_session_id" not in m   # absent, not empty, when not given
    assert "claim_no" not in T.config_for({"view": "claim", "claim_no": ""}, None, None, None)["metadata"]


def test_model_calls_reach_the_handler(monkeypatch):
    """The model call inside a node is reported to the handler, so Langfuse would record it as a generation."""
    monkeypatch.setattr(llm, "get_llm", lambda temperature=0: FakeListChatModel(responses=["REJECT. See the checks."]))
    rec = Recorder()
    tracing_on(monkeypatch, rec)
    out = g.run(view="claim", claim_no="CLM-2607-02943")
    assert out["cost"]["model_calls"] == 1 and rec.model_calls == 1


def test_a_failing_handler_does_not_change_the_result(monkeypatch):
    plain = g.run(view="stock", cnf_code="CF-E01")
    tracing_on(monkeypatch, Breaks())
    out = g.run(view="stock", cnf_code="CF-E01")
    assert same(out, plain) and out["trace"] is None


def test_a_failing_factory_or_flush_does_not_change_the_result(monkeypatch):
    plain = g.run(view="scheme", cnf_code="CF-E01")
    monkeypatch.setattr(T, "enabled", lambda: True)
    monkeypatch.setattr(T, "make_handler", lambda: (_ for _ in ()).throw(ImportError("no langfuse")))
    out = g.run(view="scheme", cnf_code="CF-E01")
    assert same(out, plain) and out["trace"] is None
    monkeypatch.setattr(T, "make_handler", lambda: Recorder())
    monkeypatch.setattr(T, "flush", lambda: (_ for _ in ()).throw(TimeoutError("slow")))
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
    monkeypatch.setattr(T, "flush", lambda: False)
    out = g.run(view="stock", cnf_code="CF-E01")
    assert same(out, plain) and out["trace"] is None


class InstantGraph:
    """A graph that returns at once (the real stock view takes about 0.5 s), so seconds can only come from tracing."""
    def invoke(self, state, config=None):
        return {"result": {"view": "stock"}, "note": "", "note_by": "template"}


def test_seconds_counts_the_graph_not_the_flush(monkeypatch):
    monkeypatch.setattr(g, "graph", InstantGraph())
    tracing_on(monkeypatch, Recorder())
    monkeypatch.setattr(T, "flush", lambda: time.sleep(0.3) or True)
    out = g.run(view="stock", cnf_code="CF-E01")
    assert out["cost"]["seconds"] < 0.1


def test_flush_waits_at_most_the_bound(monkeypatch):
    monkeypatch.setattr(T, "FLUSH_WAIT_SECONDS", 0.05)
    monkeypatch.setattr(T, "get_client", lambda: FakeClient(wait=1.0))       # slower than the wait
    t = time.time()
    assert T.flush() is False and time.time() - t < 0.5
    monkeypatch.setattr(T, "get_client", lambda: FakeClient())               # fast
    assert T.flush() is True
    monkeypatch.setattr(T, "get_client", lambda: FakeClient(error=ConnectionError("down")))
    assert T.flush() is False                                                # an error inside the flush is not raised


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
