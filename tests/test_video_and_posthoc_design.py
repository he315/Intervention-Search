"""An attached video does not make a study an editorial, and post hoc trial papers are labelled as such.
Titles, publication types and abstract sentences are those of the PMIDs and DOIs named."""
from src.classify import classify_design, prescreen_tier


def _screen(title, pub_types, abstract):
    r = {"title": title, "pub_types": pub_types, "abstract": abstract}
    r["design"] = classify_design(r)
    return r["design"], prescreen_tier(r)


def test_study_with_video_is_read():
    # PMID 43257219
    assert _screen("Domestic Occluders for Concomitant Atrial Septal Defect and Patent Foramen Ovale Under Echocardiographic and "
                   "Fluoroscopic Guidance.", ["Journal Article", "Video-Audio Media"],
                   "This single-center retrospective study included 81 adults treated between October 2019 and January 2022. "
                   "Anatomy-guided, nonrandom selection allocated 39 patients to a Cardi-O-Fix PFO occluder.") == ("registry_or_cohort", None)


def test_video_without_abstract_or_case_report_stays_at_tier_d():
    # PMIDs 41488790 and 43116797
    assert _screen("Coronary Artery Disease: Webcast October 22 2025.", ["Video-Audio Media", "Journal Article"], "")[1] == "D"
    assert _screen("Third-intercostal transseptal superior minimally invasive mitral valve repair with wire-assisted exposure",
                   ["Journal Article", "Video-Audio Media", "Case Reports"], "")[1] == "D"


def test_post_hoc_trial_analysis():
    # PMID 43258658
    assert classify_design({"title": "Efficacy and safety of clopidogrel versus aspirin monotherapy according to the P2Y12 inhibitor used "
                                     "during dual antiplatelet therapy.", "pub_types": ["Journal Article"],
                            "abstract": "We evaluate whether prior P2Y12 inhibitor modified the efficacy and safety of clopidogrel vs aspirin "
                                        "monotherapy in the SMART-CHOICE 3 trial. This post hoc secondary analysis included high-risk patients "
                                        "who completed standard DAPT after PCI."}) == "rct_secondary"


def test_remark_on_trial_evidence_and_titled_narrative_review():
    # doi:10.1002/ccd.71118 and PMID 43256159
    assert classify_design({"title": "Clinical Outcomes of Patients With Chronic Total Occlusions Left on Conservative Therapy After "
                                     "Guideline-Directed Patient Management", "pub_types": ["journal-article"],
                            "abstract": "PCI for chronic total occlusions is primarily performed to alleviate ischemic symptoms, supported by "
                                        "limited evidence from randomized trials. Patient selection criteria are not standardized, contributing "
                                        "to variability in clinical practice and study cohorts."}) == "registry_or_cohort"
    assert classify_design({"title": "Diabetes Mellitus and Coronary Artery Bypass Grafting: A Comprehensive Narrative Review of Perioperative "
                                     "Management, Outcomes, and Emerging Strategies.", "pub_types": ["Journal Article", "Review"],
                            "abstract": "We synthesized primary articles, randomized trials, systematic reviews, and meta-analyses published "
                                        "between 2002 and 2026."}) == "narrative_review"
