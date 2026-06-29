"""Curated agronomy rules used by the local recommendation engine."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from .models import FarmProfile, Season, SoilTexture


@dataclass(frozen=True)
class CropRule:
    """A transparent crop suitability rule with ideal growing ranges."""

    name: str
    soil_textures: tuple[SoilTexture, ...]
    seasons: tuple[Season, ...]
    rainfall_range: tuple[float, float]
    temperature_range: tuple[float, float]
    ph_range: tuple[float, float]
    nutrient_focus: tuple[str, ...]
    field_note: str


CROP_RULES: tuple[CropRule, ...] = (
    CropRule(
        name="Rice",
        soil_textures=("clay", "loam", "silty"),
        seasons=("monsoon", "summer"),
        rainfall_range=(900, 2200),
        temperature_range=(22, 36),
        ph_range=(5.5, 7.5),
        nutrient_focus=("nitrogen", "potassium"),
        field_note="Maintain consistent moisture and plan drainage before heavy storms.",
    ),
    CropRule(
        name="Wheat",
        soil_textures=("loam", "clay"),
        seasons=("winter", "autumn"),
        rainfall_range=(300, 900),
        temperature_range=(10, 25),
        ph_range=(6.0, 7.8),
        nutrient_focus=("nitrogen", "phosphorus"),
        field_note="Use timely irrigation during crown-root initiation and grain filling.",
    ),
    CropRule(
        name="Maize",
        soil_textures=("loam", "sandy", "silty"),
        seasons=("spring", "summer", "monsoon"),
        rainfall_range=(500, 1200),
        temperature_range=(18, 32),
        ph_range=(5.8, 7.5),
        nutrient_focus=("nitrogen", "phosphorus"),
        field_note="Avoid waterlogging and keep early weed pressure under control.",
    ),
    CropRule(
        name="Chickpea",
        soil_textures=("loam", "sandy", "chalky"),
        seasons=("winter", "autumn"),
        rainfall_range=(250, 650),
        temperature_range=(15, 30),
        ph_range=(6.0, 8.0),
        nutrient_focus=("phosphorus",),
        field_note="Grow in well-drained beds and avoid excess irrigation near flowering.",
    ),
    CropRule(
        name="Tomato",
        soil_textures=("loam", "sandy", "silty"),
        seasons=("spring", "winter"),
        rainfall_range=(400, 1000),
        temperature_range=(18, 30),
        ph_range=(6.0, 7.2),
        nutrient_focus=("potassium", "phosphorus"),
        field_note="Stake plants, mulch beds, and monitor leaves for early blight symptoms.",
    ),
)


def iter_crop_rules() -> Iterable[CropRule]:
    """Return crop rules through a small accessor to keep callers decoupled."""

    return CROP_RULES


def nutrient_status(profile: FarmProfile) -> dict[str, str]:
    """Classify soil nutrients into simple action-oriented buckets."""

    thresholds = {
        "nitrogen": (profile.nitrogen_ppm, 40, 90),
        "phosphorus": (profile.phosphorus_ppm, 20, 55),
        "potassium": (profile.potassium_ppm, 80, 180),
    }
    status: dict[str, str] = {}
    for nutrient, (value, low, high) in thresholds.items():
        if value < low:
            status[nutrient] = "low"
        elif value > high:
            status[nutrient] = "high"
        else:
            status[nutrient] = "balanced"
    return status
