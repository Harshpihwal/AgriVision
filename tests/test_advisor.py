from agriguide.advisor import build_farm_report, rank_crops
from agriguide.models import FarmProfile


def sample_profile() -> FarmProfile:
    return FarmProfile(
        soil_texture="loam",
        season="monsoon",
        rainfall_mm=950,
        temperature_c=27,
        humidity_percent=70,
        nitrogen_ppm=50,
        phosphorus_ppm=35,
        potassium_ppm=120,
        ph=6.7,
    )


def test_rank_crops_returns_highest_matches_first():
    matches = rank_crops(sample_profile(), limit=3)

    assert len(matches) == 3
    assert matches[0].score >= matches[1].score >= matches[2].score


def test_report_contains_recommendations_and_soil_message():
    report = build_farm_report(sample_profile())

    assert report["recommendations"]
    assert "Soil pH" in report["soil_message"]
    assert "Nitrogen" in report["nutrients"][0]
