import streamlit as st
import pandas as pd
import pickle

# -------------------------------
# Page Configuration
# -------------------------------

st.set_page_config(
    page_title="Food Delivery Time Predictor",
    page_icon="🍔",
    layout="wide"
)

# -------------------------------
# Load Model and Encoders
# -------------------------------

model = pickle.load(open("optimized_random_forest_model.pkl", "rb"))
label_encoders = pickle.load(open("label_encoders_all.pkl", "rb"))

# -------------------------------
# Custom CSS for Futuristic UI
# -------------------------------

st.markdown("""
<style>

.big-title{
    font-size:40px;
    font-weight:bold;
    text-align:center;
    color:#ff4b4b;
}

.subtitle{
    text-align:center;
    font-size:18px;
    color:grey;
}

.predict-button{
    background-color:#ff4b4b;
    color:white;
}

</style>
""", unsafe_allow_html=True)

# -------------------------------
# Header
# -------------------------------

st.markdown('<p class="big-title">🍔 Food Delivery Time Predictor</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Predict how long your food delivery will take using Machine Learning</p>', unsafe_allow_html=True)

st.divider()

# -------------------------------
# Layout Columns
# -------------------------------

col1, col2 = st.columns(2)

with col1:

    st.subheader("📍 Delivery Details")

    distance = st.slider(
        "Distance (KM)",
        min_value=0.5,
        max_value=25.0,
        step=0.1
    )

    weather = st.selectbox(
        "Weather Condition",
        label_encoders['Weather'].classes_
    )

    traffic = st.selectbox(
        "Traffic Level",
        label_encoders['Traffic_Level'].classes_
    )

    time_of_day = st.selectbox(
        "Time of Day",
        label_encoders['Time_of_Day'].classes_
    )

with col2:

    st.subheader("🚴 Delivery Partner Details")

    vehicle = st.selectbox(
        "Vehicle Type",
        label_encoders['Vehicle_Type'].classes_
    )

    preparation_time = st.slider(
        "Food Preparation Time (minutes)",
        min_value=5,
        max_value=60
    )

    experience = st.slider(
        "Courier Experience (years)",
        min_value=0,
        max_value=10
    )

st.divider()

# -------------------------------
# Prediction
# -------------------------------

if st.button("🚀 Predict Delivery Time"):

    # Encode categorical variables
    weather_enc = label_encoders['Weather'].transform([weather])[0]
    traffic_enc = label_encoders['Traffic_Level'].transform([traffic])[0]
    time_enc = label_encoders['Time_of_Day'].transform([time_of_day])[0]
    vehicle_enc = label_encoders['Vehicle_Type'].transform([vehicle])[0]

    # Create dataframe
    input_data = pd.DataFrame({
        'Distance_km':[distance],
        'Weather':[weather_enc],
        'Traffic_Level':[traffic_enc],
        'Time_of_Day':[time_enc],
        'Vehicle_Type':[vehicle_enc],
        'Preparation_Time_min':[preparation_time],
        'Courier_Experience_yrs':[experience]
    })

    prediction = model.predict(input_data)[0]

    st.success(f"⏱ Estimated Delivery Time: **{round(prediction)} minutes**")

    if prediction < 30:
        st.info("⚡ Super Fast Delivery!")
    elif prediction < 60:
        st.warning("🚴 Moderate Delivery Time")
    else:
        st.error("🚦 Heavy Traffic / Long Distance Delivery")