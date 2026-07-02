import streamlit as st
import pickle
import numpy as np

# Load the trained model
model = pickle.load(open("model_pickle", "rb"))

st.title("🚲 Bike Sharing Prediction")

st.write("Enter the details below to predict the bike rental count.")

season = st.number_input("Season (1-4)", min_value=1, max_value=4, value=1)
yr = st.number_input("Year (0=2011, 1=2012)", min_value=0, max_value=1, value=0)
mnth = st.number_input("Month (1-12)", min_value=1, max_value=12, value=1)
hr = st.number_input("Hour (0-23)", min_value=0, max_value=23, value=12)
holiday = st.number_input("Holiday (0=No, 1=Yes)", min_value=0, max_value=1, value=0)
weekday = st.number_input("Weekday (0-6)", min_value=0, max_value=6, value=1)
workingday = st.number_input("Working Day (0=No, 1=Yes)", min_value=0, max_value=1, value=1)
weathersit = st.number_input("Weather (1-4)", min_value=1, max_value=4, value=1)
temp = st.number_input("Temperature", value=0.50)
atemp = st.number_input("Feeling Temperature", value=0.50)
hum = st.number_input("Humidity", value=0.60)
windspeed = st.number_input("Wind Speed", value=0.20)

if st.button("Predict"):

    data = np.array([[season, yr, mnth, hr,
                      holiday, weekday, workingday,
                      weathersit, temp, atemp,
                      hum, windspeed]])

    prediction = model.predict(data)

    st.success(f"Predicted Bike Rental Count: {int(prediction[0])}")
