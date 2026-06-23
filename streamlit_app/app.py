import streamlit as st
import requests


# Page title

st.title("❤️ Heart Disease Prediction System")


st.write(
    "Enter patient details to predict heart disease risk"
)



# User inputs


age = st.number_input(
    "Age",
    min_value=1,
    max_value=100
)


sex = st.selectbox(
    "Sex",
    ["M", "F"]
)


chest = st.selectbox(
    "Chest Pain Type",
    [
        "ATA",
        "NAP",
        "TA",
        "ASY"
    ]
)


bp = st.number_input(
    "Resting Blood Pressure"
)


cholesterol = st.number_input(
    "Cholesterol"
)


fasting = st.selectbox(
    "Fasting Blood Sugar",
    [0,1]
)


ecg = st.selectbox(
    "Resting ECG",
    [
        "Normal",
        "ST",
        "LVH"
    ]
)


max_hr = st.number_input(
    "Maximum Heart Rate"
)


exercise = st.selectbox(
    "Exercise Angina",
    [
        "N",
        "Y"
    ]
)


oldpeak = st.number_input(
    "Oldpeak"
)


slope = st.selectbox(
    "ST Slope",
    [
        "Up",
        "Flat",
        "Down"
    ]
)



# Prediction button


if st.button("Predict"):


    data = {


        "Age": age,

        "Sex": sex,

        "ChestPainType": chest,

        "RestingBP": bp,

        "Cholesterol": cholesterol,

        "FastingBS": fasting,

        "RestingECG": ecg,

        "MaxHR": max_hr,

        "ExerciseAngina": exercise,

        "Oldpeak": oldpeak,

        "ST_Slope": slope

    }



    response = requests.post(

        "http://127.0.0.1:8000/predict",

        json=data

    )


    result = response.json()



    st.subheader("Prediction Result")


    if result["prediction"] == "Heart Disease":

        st.error(
            result["prediction"]
        )

    else:

        st.success(
            result["prediction"]
        )



    st.write(

        "Confidence:",
        result["confidence"],
        "%"

    )