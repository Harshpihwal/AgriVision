"""AgriGuide: practical decision support utilities for small farm planning."""

from .advisor import build_farm_report
from .models import FarmProfile

__all__ = ["FarmProfile", "build_farm_report"]
