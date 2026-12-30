from pathlib import Path

from src import store, dedupe, classify
from src.pipeline import Ingestor
from src.sources import pubmed, crossref
import json

FX = Path(__file__).parent / "fixtures"


def _pubmed_records():
    return pubmed.parse_xml((FX / "pubmed_efetch.xml").read_text())


def test_normalise_doi():
    assert dedupe.normalise_doi("https://doi.org/10.1016/J.JACC.2025.01.029.") == "10.1016/j.jacc.2025.01.029"
    assert dedupe.normalise_doi("doi: 10.1093/eurheartj/ehab509") == "10.1093/eurheartj/ehab509"
    assert dedupe.normalise_doi("not a doi") is None


def test_record_id_order():
    assert dedupe.record_id(pmid="123", doi="10.1/x") == "123"
    assert dedupe.record_id(doi="10.1/X") == "doi:10.1/x"
    assert dedupe.record_id(preprint_id="PPR1") == "ppr:PPR1"


def test_preprint_title_match():
    a = {"title": "Ticagrelor monotherapy after PCI in high-risk patients", "authors": ["Smith J"]}
    b = {"title": "Ticagrelor Monotherapy After PCI in High-Risk Patients.", "authors": ["Smith JA"]}
    c = {"title": "Ticagrelor monotherapy after PCI in high-risk patients", "authors": ["Jones K"]}
    assert dedupe.is_preprint_match(a, b)
    assert not dedupe.is_preprint_match(a, c)


def test_merge_is_idempotent_and_preserves_appraisal(tmp_repo):
    idx = store.Index()
    idx.rebuild()
    recs = _pubmed_records()
    n_new, n_upd = store.merge_records([dict(r) for r in recs], idx)
    assert n_new == 3 and n_upd == 0
    store.update_records({"40139890": {"tier": "B", "appraisal": {"one_line": "x"}}}, idx)
    n_new, n_upd = store.merge_records([dict(r) for r in recs], idx)
    assert n_new == 0
    got = store.get_records(["40139890"], idx)["40139890"]
    assert got["tier"] == "B" and got["appraisal"]["one_line"] == "x"
    files = store.all_partition_files()
    assert all(f.name.endswith(".jsonl") for f in files)
    total = sum(len(store.read_partition(f)) for f in files)
    assert total == 3


def test_gzip_partition_round_trip(tmp_repo):
    idx = store.Index()
    idx.rebuild()
    store.merge_records([dict(r) for r in _pubmed_records()], idx)
    changed = store.gzip_old_partitions(months=12)
    assert changed  # the 2021 and 2025 partitions are more than 12 months old
    idx2 = store.Index()
    assert idx2.rebuild() == 3
    assert store.get_records(["34514494"], idx2)["34514494"]["pmid"] == "34514494"


def test_crossref_record_links_to_pubmed_record(tmp_repo):
    idx = store.Index()
    idx.rebuild()
    log = []
    ing = Ingestor(idx, log)
    cr = {"id": "doi:10.1016/j.jacc.2025.01.029", "pmid": None, "doi": "10.1016/j.jacc.2025.01.029",
          "sources": ["crossref"], "title": "Invasive vs Conservative Management of Patients With Chronic Total Occlusion",
          "abstract": "", "authors": [], "journal": "JACC", "pub_types": ["journal-article"], "dates": {"entrez": "2025-03-20"},
          "is_preprint": False, "flags": {}, "domains": ["D1"]}
    ing.ingest([cr])
    ing.ingest([dict(r) for r in _pubmed_records() if r["pmid"] == "40139890"], domain="D1")
    both = store.get_records(["doi:10.1016/j.jacc.2025.01.029", "40139890"], idx)
    assert both["doi:10.1016/j.jacc.2025.01.029"]["flags"]["duplicate_of"] == "40139890"
    assert "D1" in both["40139890"]["domains"]


def test_appraised_crossref_record_passes_its_tier_to_the_pubmed_record(tmp_repo):
    idx = store.Index()
    idx.rebuild()
    ing = Ingestor(idx, [])
    block = {"one_line": "x"}
    cr = {"id": "doi:10.1016/j.jacc.2025.01.029", "pmid": None, "doi": "10.1016/j.jacc.2025.01.029",
          "sources": ["crossref"], "title": "Invasive vs Conservative Management of Patients With Chronic Total Occlusion",
          "abstract": "", "authors": [], "journal": "JACC", "pub_types": ["journal-article"], "dates": {"entrez": "2025-03-20"},
          "is_preprint": False, "flags": {}, "domains": ["D1"]}
    ing.ingest([cr])
    store.update_records({cr["id"]: {"tier": "B", "tier_method": "model", "appraisal": block,
                                     "appraised_on": "2025-03-20", "question_ids": ["Q-001"]}}, idx)
    pm = [r for r in _pubmed_records() if r["pmid"] == "40139890"]
    ing.ingest([dict(r) for r in pm], domain="D1")
    got = store.get_records(["40139890"], idx)["40139890"]
    assert (got["tier"], got["tier_method"], got["appraisal"]) == ("B", "model", block)
    assert got["question_ids"] == ["Q-001"]


def test_classify_design_and_prescreen():
    recs = {r["pmid"]: r for r in _pubmed_records()}
    r = classify.classify(dict(recs["40139890"], domains=["D1"]))
    assert r["design"] == "rct_secondary"  # "Results From the ISCHEMIA Trial"
    note = {"title": "Erratum: something", "abstract": "", "pub_types": ["Published Erratum"]}
    assert classify.classify_design(note) == "editorial_letter_comment"
    assert classify.prescreen_tier(dict(note, design="editorial_letter_comment")) == "D"
    ma = {"title": "Drug-coated balloons: a network meta-analysis", "abstract": "We pooled 20 trials.", "pub_types": []}
    assert classify.classify_design(ma) == "nma"


def test_narrative_review_mentioning_trials_is_not_a_trial():
    review = {"title": "Device Selection for Patent Foramen Ovale Closure.", "pub_types": ["Journal Article", "Review"],
              "abstract": "After the neutral results of the first randomized trials, closure was established. "
                          "This narrative review appraises current closure systems. "
                          "The first randomized trial demonstrated noninferior closure."}
    assert classify.classify_design(review) == "narrative_review"
    # An original trial or a pooled analysis mis-tagged as Review keeps its design.
    trial = dict(review, abstract="Patients were randomly assigned to closure. This review of records was blinded.")
    assert classify.classify_design(trial) == "rct"
    pooled = dict(review, title="PFO closure: a systematic review and meta-analysis")
    assert classify.classify_design(pooled) == "ma"
    typed = dict(review, pub_types=["Review", "Randomized Controlled Trial"])
    assert classify.classify_design(typed) == "rct"


def test_general_remark_about_trials_is_not_a_trial():
    cohort = {"title": "Thrombectomy in STEMI: a case study.", "pub_types": ["Journal Article"],
              "abstract": "Randomized controlled trials are the gold standard. We retrospectively analyzed registry "
                          "admissions. Further well-designed randomized controlled trials are needed."}
    assert classify.classify_design(cohort) == "registry_or_cohort"
    trial = dict(cohort, abstract=cohort["abstract"] + " Patients were randomly assigned to thrombectomy.")
    assert classify.classify_design(trial) == "rct"
    named = dict(cohort, abstract="The multicenter, open-label, randomized START-PCSK9 trial enrolled 124 patients. "
                                  "Further large-scale randomized trials are warranted.")
    assert classify.classify_design(named) == "rct"
    protocol = dict(cohort, abstract="This is a prospective, single-centre, open label, parallel-group randomised "
                                     "controlled trial that will be conducted in one department.")
    assert classify.classify_design(protocol) == "rct"


def test_text_domains():
    rec = {"title": "Microaxial flow pump in infarct-related cardiogenic shock", "abstract": ""}
    assert "D2" in classify.text_domains(rec)
    rec = {"title": "Retinal detachment surgery outcomes", "abstract": ""}
    assert classify.text_domains(rec) == []
