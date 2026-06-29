"""Streamlit dashboard for the AgriGuide advisory engine."""

from agriguide.advisor import build_farm_report
from agriguide.models import FarmProfile

import streamlit as st

st.set_page_config(page_title="AgriGuide AI", page_icon="🌱", layout="centered")
st.title("🌱 AgriGuide AI")
st.write("Generate transparent crop suggestions from soil, climate, and nutrient inputs.")

with st.form("farm_profile"):
    soil = st.selectbox("Soil texture", ["loam", "clay", "sandy", "silty", "peaty", "chalky"])
    season = st.selectbox("Growing season", ["spring", "summer", "monsoon", "autumn", "winter"])
    rainfall = st.number_input("Expected rainfall (mm)", min_value=0.0, value=750.0)
    temperature = st.number_input("Average temperature (°C)", value=26.0)
    humidity = st.number_input("Relative humidity (%)", min_value=0.0, max_value=100.0, value=65.0)
    nitrogen = st.number_input("Nitrogen (ppm)", min_value=0.0, value=55.0)
    phosphorus = st.number_input("Phosphorus (ppm)", min_value=0.0, value=35.0)
    potassium = st.number_input("Potassium (ppm)", min_value=0.0, value=120.0)
    ph = st.number_input("Soil pH", min_value=0.0, max_value=14.0, value=6.8)
    submitted = st.form_submit_button("Build recommendation")

if submitted:
    profile = FarmProfile(soil, season, rainfall, temperature, humidity, nitrogen, phosphorus, potassium, ph)
    report = build_farm_report(profile)
    st.subheader("Soil health note")
    st.info(report["soil_message"])

    st.subheader("Nutrient status")
    for item in report["nutrients"]:
        st.write(f"- {item}")

    st.subheader("Crop recommendations")
    for match in report["recommendations"]:
        st.metric(match.crop, f"{match.score}/100")
        st.write(match.care_note)
        with st.expander("Why this score?"):
            for reason in match.reasons:
                st.write(f"- {reason}")
