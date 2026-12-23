"""Crossref items often carry no abstract, so the title alone has to place them. Titles recorded on 23 December 2026."""
from src.classify import text_domains


def test_titles_without_abstracts_reach_their_domain():
    assert "D1" in text_domains({"title": "A randomised non-inferiority trial comparing a sirolimus-eluting resorbable magnesium scaffold with an everolimus"})
    assert "D1" in text_domains({"title": "Bioresorbable scaffold"})
    assert "D1" in text_domains({"title": "Microvascular resistance reserve and myocardial mass"})
    assert "D3" in text_domains({"title": "Prolonged inflation instead of a double tap: pursuing the optimal deployment strategy for the SAPIEN 3 Ultra RESILIA."})
    assert text_domains({"title": "Current indications for pericardiocentesis: physiology, aetiology and purpose"}) == []
