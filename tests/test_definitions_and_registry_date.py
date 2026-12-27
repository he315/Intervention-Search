"""Definition documents without an abstract are read, and the registry watermark follows its data date."""
from datetime import date

from src import net
from src.classify import classify_design, prescreen_tier
from src.sources import ctgov


def _screen(title, pub_types=("Journal Article",)):
    r = {"title": title, "pub_types": list(pub_types), "abstract": ""}
    r["design"] = classify_design(r)
    return r["design"], prescreen_tier(r)


def test_universal_definition_is_read_without_an_abstract():
    # Titles and types of PMIDs 42661425, 42663357 and 28291663
    assert _screen("Fifth Universal Definition of Myocardial Infarction (2026).") == ("consensus_or_statement", None)
    assert _screen("Fifth Universal Definition of Myocardial Infarction (2026).", ("Journal Article", "Review")) == ("consensus_or_statement", None)
    assert _screen("ACC/AATS/AHA/ASE/ASNC/SCAI/SCCT/STS 2017 Appropriate Use Criteria for Coronary Revascularization in "
                   "Patients With Stable Ischemic Heart Disease") == ("consensus_or_statement", None)


def test_commentary_on_the_definition_stays_at_tier_d():
    # PMIDs 43036046, 42905436 and 30551141
    assert _screen("The Fifth Universal Definition of Myocardial Infarction: from numerical types to clinical mechanisms.")[1] == "D"
    assert _screen("Correction: Fifth Universal Definition of Myocardial Infarction (2026)")[1] == "D"
    assert _screen("Appropriate use criteria adoption for PCI at an academic medical center.")[1] == "D"


def test_registry_data_date(monkeypatch):
    # Body returned by the version endpoint on 27 December 2026
    monkeypatch.setattr(net, "request", lambda url, **kw: '{"apiVersion": "2.0.5", "dataTimestamp": "2026-12-22T10:00:05"}')
    assert ctgov.data_date() == date(2026, 12, 22)
    monkeypatch.setattr(net, "request", lambda url, **kw: '{"apiVersion": "2.0.5"}')
    assert ctgov.data_date() is None
