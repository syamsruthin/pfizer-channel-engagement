"""Shared test setup. Tracing is off in every test, even if the local .env holds Langfuse keys: tests send nothing."""
import pytest


@pytest.fixture(autouse=True)
def no_langfuse_keys(monkeypatch):
    monkeypatch.delenv("LANGFUSE_PUBLIC_KEY", raising=False)
    monkeypatch.delenv("LANGFUSE_SECRET_KEY", raising=False)
