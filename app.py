import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

st.set_page_config(
    page_title="AI FloodGuard",
    page_icon="🌊",
    layout="wide"
)

st.title("🌊 AI FloodGuard")
st.subheader("Smart Flood Monitoring and Prediction System")

st.write("Monitor water levels and identify possible flood risks.")

try:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(BASE_DIR, "flood_risk_data.csv")

    df = pd.read_csv(csv_path)

    st.success("Water level data loaded successfully!")

    st.subheader("Water Level Data")
    st.dataframe(df, use_container_width=True)

    water_col = "Water_level_cm"

    if water_col in df.columns:
        current_level = df[water_col].iloc[-1]

        st.metric("Current Water Level", f"{current_level} cm")

        if current_level >= 80:
            st.error("HIGH FLOOD RISK")
        elif current_level >= 50:
            st.warning("MODERATE FLOOD RISK")
        else:
            st.success("LOW FLOOD RISK")

        st.subheader("Water Level Graph")
        st.line_chart(df[water_col])

    else:
        st.error("Water_level_cm column not found.")

except FileNotFoundError:
    st.error("CSV file not found. Check your project folder.")

except Exception as e:
    st.error(f"Error: {e}")
st.header("🌊 Live Water Level Monitoring")

water_level = st.number_input(
    "Enter Current Water Level (cm)",
    min_value=0.0,
    max_value=1000.0,
    value=20.0
)

if st.button("Check Flood Risk"):
    if water_level < 30:
        st.success("LOW RISK - Water level is safe.")
    elif water_level < 60:
        st.warning("MODERATE RISK - Stay alert!")
    else:
        st.error("HIGH RISK - Flood danger! Take precautions.")
        st.header("🚨 Emergency Flood Alert System")

if st.button("Generate Emergency Alert"):

    if water_level < 30:
        st.success("All Clear! No immediate flood danger.")

    elif water_level < 60:
        st.warning("WARNING! Water level is rising. Stay alert.")

    else:
        st.error("EMERGENCY! High flood risk. Move to a safer area.")

        st.header("📊 Flood Data Analytics")

st.subheader("Water Level Statistics")

st.metric("Current Water Level", f"{water_level} cm")

st.metric(
    "Flood Risk Status",
    "LOW" if water_level < 30 else
    "MODERATE" if water_level < 60 else "HIGH"
)

st.header("📈 Historical Water Level Graph")

df = pd.read_csv("water_data.csv")

st.line_chart(
    df.set_index("Time_minutes")["Water_level_cm"]
)