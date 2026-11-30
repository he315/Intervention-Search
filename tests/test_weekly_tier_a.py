from src.outputs import weekly_tier_a


def test_weekly_tier_a_skips_duplicates():
    recs = [
        {"id": "43074159", "tier": "A", "flags": {}},
        {"id": "doi:10.1161/circulationaha.126.080397", "tier": "A", "flags": {"duplicate_of": "43074159"}},
        {"id": "43107825", "tier": "C"},
    ]
    assert [r["id"] for r in weekly_tier_a(recs)] == ["43074159"]
