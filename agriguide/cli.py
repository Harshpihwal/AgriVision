"""Command-line interface for generating a farm advisory report."""

from __future__ import annotations

import argparse

from .advisor import build_farm_report
from .models import FarmProfile


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate a local crop advisory report.")
    parser.add_argument("--soil", required=True, choices=["clay", "loam", "sandy", "silty", "peaty", "chalky"])
    parser.add_argument("--season", required=True, choices=["spring", "summer", "monsoon", "autumn", "winter"])
    parser.add_argument("--rainfall", required=True, type=float, help="Expected rainfall in millimeters")
    parser.add_argument("--temperature", required=True, type=float, help="Average temperature in Celsius")
    parser.add_argument("--humidity", required=True, type=float, help="Relative humidity percentage")
    parser.add_argument("--nitrogen", required=True, type=float, help="Soil nitrogen in ppm")
    parser.add_argument("--phosphorus", required=True, type=float, help="Soil phosphorus in ppm")
    parser.add_argument("--potassium", required=True, type=float, help="Soil potassium in ppm")
    parser.add_argument("--ph", required=True, type=float, help="Soil pH")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    profile = FarmProfile(
        soil_texture=args.soil,
        season=args.season,
        rainfall_mm=args.rainfall,
        temperature_c=args.temperature,
        humidity_percent=args.humidity,
        nitrogen_ppm=args.nitrogen,
        phosphorus_ppm=args.phosphorus,
        potassium_ppm=args.potassium,
        ph=args.ph,
    )
    report = build_farm_report(profile)
    print("AgriGuide Advisory Report")
    print("=========================")
    print(report["soil_message"])
    print("\nNutrients:")
    for item in report["nutrients"]:
        print(f"- {item}")
    print("\nRecommended crops:")
    for match in report["recommendations"]:
        print(f"- {match.crop}: {match.score}/100")
        print(f"  Care: {match.care_note}")
        print(f"  Why: {'; '.join(match.reasons)}")


if __name__ == "__main__":
    main()
