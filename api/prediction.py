import joblib
import pandas as pd


model = joblib.load(
    "../models/heart_model.pkl"
)


scaler = joblib.load(
    "../models/scaler.pkl"
)


encoder = joblib.load(
    "../models/encoder.pkl"
)



def predict(data):

    df = pd.DataFrame(
        [data]
    )


    categorical_columns = [

        "Sex",
        "ChestPainType",
        "RestingECG",
        "ExerciseAngina",
        "ST_Slope"

    ]


    for col in categorical_columns:

        df[col] = encoder.transform(
            df[col]
        )


    df = scaler.transform(
        df
    )


    result = model.predict(df)


    probability = model.predict_proba(df)



    return {

        "prediction":
        "Heart Disease"
        if result[0] == 1
        else
        "No Heart Disease",


        "confidence":
        round(
            max(probability[0]) * 100,
            2
        )

    }