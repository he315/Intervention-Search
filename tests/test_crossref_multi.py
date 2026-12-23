"""The multi-journal Crossref query, on a response recorded on 23 December 2026."""
from datetime import date
from pathlib import Path

import pytest

from src import net
from src.sources import crossref

FX = Path(__file__).parent / "fixtures" / "crossref_multi_issn.json"
JOURNALS = [{"name": "Circulation", "tier": "target", "issn": ["0009-7322", "1524-4539"]},
            {"name": "JAMA", "tier": "general", "issn": ["0098-7484", "1538-3598"]}]


def test_one_query_covers_all_journals(monkeypatch):
    calls = []

    def fake(url, params=None, retries=3, **kw):
        calls.append((url, params["filter"], retries))
        return FX.read_text()
    monkeypatch.setattr(net, "request", fake)
    items = crossref.works_for_issns(["0009-7322", "0098-7484"], date(2026, 12, 18), date(2026, 12, 20))
    assert len(calls) == 1 and len(items) == 4
    url, filt, retries = calls[0]
    assert url.endswith("/works") and "issn:0009-7322,issn:0098-7484," in filt
    assert "from-created-date:2026-12-18" in filt and retries > 3
    assert {crossref.journal_of(i, JOURNALS)["name"] for i in items} == {"JAMA"}
    assert crossref.journal_of({"ISSN": ["0000-0000"]}, JOURNALS) is None


def test_rate_limit_propagates_so_the_watermark_is_held(monkeypatch):
    def refuse(*a, **k):
        raise net.HttpError("https://api.crossref.org/works", 429)
    monkeypatch.setattr(net, "request", refuse)
    with pytest.raises(net.HttpError):
        crossref.works_for_issns(["0009-7322"], date(2026, 12, 18), date(2026, 12, 20))
