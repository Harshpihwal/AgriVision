"""Data models shared by the advisory engine and user interfaces."""

from dataclasses import dataclass
from typing import Literal

SoilTexture = Literal["clay", "loam", "sandy", "silty", "peaty", "chalky"]
Season = Literal["spring", "summer", "monsoon", "autumn", "winter"]


@dataclass(frozen=True)
class FarmProfile:
    """Input facts used to generate a crop and care recommendation."""

    soil_texture: SoilTexture
    season: Season
    rainfall_mm: float
    temperature_c: float
    humidity_percent: float
    nitrogen_ppm: float
    phosphorus_ppm: float
    potassium_ppm: float
    ph: float
