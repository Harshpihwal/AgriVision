"""Recommendation services for crop suitability and field-care guidance."""

from __future__ import annotations

from dataclasses import dataclass

from .knowledge_base import CropRule, iter_crop_rules, nutrient_status
from .models import FarmProfile


@dataclass(frozen=True)
class CropMatch:
    """Scored recommendation returned to the interface layer."""

    crop: str
    score: int
    reasons: tuple[str, ...]
    care_note: str


def _range_score(value: float, bounds: tuple[float, float], label: str) -> tuple[int, str]:
    minimum, maximum = bounds
    if minimum <= value <= maximum:
        return 20, f"{label} is inside the preferred range"
    distance = min(abs(value - minimum), abs(value - maximum))
    if distance <= (maximum - minimum) * 0.25:
        return 10, f"{label} is close to the preferred range"
    return 0, f"{label} is outside the preferred range"


def score_crop(profile: FarmProfile, rule: CropRule) -> CropMatch:
    """Score one crop rule against the supplied farm profile."""

    score = 0
    reasons: list[str] = []

    if profile.soil_texture in rule.soil_textures:
        score += 20
        reasons.append(f"{profile.soil_texture.title()} soil is suitable")
    else:
        reasons.append(f"{profile.soil_texture.title()} soil is not ideal")

    if profile.season in rule.seasons:
        score += 20
        reasons.append(f"{profile.season.title()} matches the crop calendar")
    else:
        reasons.append(f"{profile.season.title()} is a weaker season fit")

    for value, bounds, label in (
        (profile.rainfall_mm, rule.rainfall_range, "Rainfall"),
        (profile.temperature_c, rule.temperature_range, "Temperature"),
        (profile.ph, rule.ph_range, "Soil pH"),
    ):
        points, reason = _range_score(value, bounds, label)
        score += points
        reasons.append(reason)

    return CropMatch(rule.name, score, tuple(reasons), rule.field_note)


def rank_crops(profile: FarmProfile, limit: int = 3) -> list[CropMatch]:
    """Return the strongest crop matches for the farm conditions."""

    matches = [score_crop(profile, rule) for rule in iter_crop_rules()]
    return sorted(matches, key=lambda match: match.score, reverse=True)[:limit]


def build_farm_report(profile: FarmProfile) -> dict[str, object]:
    """Create a complete advisory payload for display in CLI or web views."""

    nutrient_map = nutrient_status(profile)
    nutrient_actions = [
        f"{name.title()}: {state}" for name, state in nutrient_map.items()
    ]
    return {
        "recommendations": rank_crops(profile),
        "nutrients": nutrient_actions,
        "soil_message": _soil_health_message(profile),
    }


def _soil_health_message(profile: FarmProfile) -> str:
    if profile.ph < 5.5:
        return "Soil is acidic; consider liming based on a local soil test."
    if profile.ph > 8.0:
        return "Soil is alkaline; add organic matter and confirm amendments locally."
    return "Soil pH is within a generally workable range for many crops."
