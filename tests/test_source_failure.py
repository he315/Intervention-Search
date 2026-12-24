"""A source that answers with an unusable body, or fails after its health check."""
import pytest

from src import net, run
from src.sources import medrxiv

def _serve(monkeypatch, bodies):
    calls = []

    def fake(url, **kw):
        calls.append(url)
        return bodies[min(len(calls), len(bodies)) - 1]

    monkeypatch.setattr(net, "request", fake)
    monkeypatch.setattr(medrxiv.time, "sleep", lambda s: None)
    return calls


def test_medrxiv_retries_an_empty_body(monkeypatch):
    calls = _serve(monkeypatch, ["", "<html>", '{"collection": [], "messages": [{"total": 0}]}'])
    assert medrxiv._page("u") == {"collection": [], "messages": [{"total": 0}]}
    assert len(calls) == 3


def test_medrxiv_persistent_bad_body_raises_so_the_watermark_is_held(monkeypatch):
    calls = _serve(monkeypatch, [""])
    with pytest.raises(ValueError, match="non-JSON body"):
        medrxiv._page("u")
    assert len(calls) == 4


def test_fetch_failure_overrides_a_passed_health_check():
    health = {"medrxiv": "ok", "crossref": "error: HTTP 429"}
    run.mark_failed(health, "medrxiv", ValueError("empty"))
    run.mark_failed(health, "crossref", ValueError("later"))
    assert health == {"medrxiv": "fetch failed: empty", "crossref": "error: HTTP 429"}
