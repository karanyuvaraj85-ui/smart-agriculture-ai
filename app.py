import streamlit as st
import pandas as pd
import requests
import joblib

st.set_page_config(
    page_title="Smart Agriculture AI",
    page_icon="🌱",
    layout="wide"
)

st.title("🌱 AI Smart Agriculture System")
st.subheader("Micro-Climate Forecasting & Adaptive Alerts")

model = joblib.load("weather_model.pkl")

st.sidebar.header("Farmer Settings")
st.sidebar.write("Location: Nagapattinam")

crop = st.sidebar.selectbox(
    "Select Crop",
    ["Paddy", "Sugarcane", "Maize"]
)

features = [
    "temperature_2m_max",
    "temperature_2m_min",
    "precipitation_sum",
    "wind_speed_10m_max"
]

if st.button("Predict Weather"):

    try:
        url = "https://api.open-meteo.com/v1/forecast"

        params = {
            "latitude": 10.77,
            "longitude": 79.84,
            "daily": ",".join(features),
            "past_days": 1,
            "forecast_days": 1,
            "timezone": "Asia/Kolkata"
        }

        response = requests.get(
            url, params=params, timeout=30
        )
        response.raise_for_status()

        df = pd.DataFrame(response.json()["daily"])

        prediction = model.predict(
            df.iloc[[0]][features]
        )[0]

        temp = round(prediction[0], 2)
        rain = round(max(0, prediction[1]), 2)

        st.header("AI Weather Prediction")
        st.write("Prediction Date:", df["time"].iloc[1])
        st.write("Selected Crop:", crop)

        col1, col2 = st.columns(2)

        col1.metric("Temperature", f"{temp} °C")
        col2.metric("Rainfall", f"{rain} mm")

        st.header("Smart Agriculture Alerts")

        if temp >= 35:
            st.warning("High Temperature Risk")
            st.info("Check crop water requirements.")

        if rain >= 20:
            st.error("Heavy Rainfall Risk")
            st.info("Check field drainage.")

        elif rain >= 5:
            st.warning("Rain Expected")
            st.info("Review irrigation schedule.")

        if temp < 35 and rain < 5:
            st.success("No major weather risk detected.")

        st.header("Weather Data")
        st.dataframe(df)

        st.line_chart(
            df.set_index("time")[
                ["temperature_2m_max",
                 "temperature_2m_min"]
            ]
        )

    except Exception as e:
        st.error(f"Unable to get prediction: {e}")

st.caption(
    "AI-Driven Micro-Climate Forecasting "
    "& Adaptive Smart Agriculture Alert System"
)

st.caption("Developed by Karan Y")
st.caption("Register No: 2403820824321045")
st.caption("E.G.S. Pillay Engineering College")
st.caption(
    "Academic prototype. Alerts are not "
    "validated crop-specific advice."
)
