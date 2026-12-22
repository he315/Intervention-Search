"""Records added by hand must reach the appraisal queue (none may stay untiered)."""
import argparse

from src import appraise, run, store
from tests.test_store_dedupe import _pubmed_records


def test_add_records_queues_untiered_records(tmp_repo, monkeypatch):
    rec = next(r for r in _pubmed_records() if r["pmid"] == "40139890")
    monkeypatch.setattr(run.pubmed, "fetch", lambda pmids: [dict(rec)])
    run.cmd_add_records(argparse.Namespace(pmids=["40139890"]))
    idx = store.Index()
    idx.rebuild()
    assert not store.get_records(["40139890"], idx)["40139890"].get("tier")
    assert [x["id"] for x in appraise.load_backlog()] == ["40139890"]
