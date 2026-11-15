"""Shared test setup. Tracing is off in every test, even if the local .env holds LangSmith keys or a tracing switch:
tests send nothing."""
import pytest
from langsmith import utils as ls_utils

TRACING_ENV = ("LANGSMITH_API_KEY", "LANGCHAIN_API_KEY",
               "LANGSMITH_TRACING", "LANGSMITH_TRACING_V2", "LANGCHAIN_TRACING_V2", "LANGCHAIN_TRACING", "LANGCHAIN_HANDLER",
               "LANGSMITH_PROJECT", "LANGCHAIN_PROJECT", "LANGSMITH_ENDPOINT", "LANGCHAIN_ENDPOINT")


@pytest.fixture(autouse=True)
def no_tracing_env(monkeypatch):
    for name in TRACING_ENV:
        monkeypatch.delenv(name, raising=False)
    ls_utils.get_env_var.cache_clear()          # LangSmith caches what it read from the environment
