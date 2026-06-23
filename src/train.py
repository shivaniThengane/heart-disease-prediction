import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import StandardScaler

from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import accuracy_score


# Load dataset

df = pd.read_csv(
    "data/heart.csv"
)


print(df.head())


# -------------------------
# Data Cleaning
# -------------------------


# Replace zero cholesterol

df["Cholesterol"] = df["Cholesterol"].replace(
    0,
    df["Cholesterol"].mean()
)


# Replace zero blood pressure

df["RestingBP"] = df["RestingBP"].replace(
    0,
    df["RestingBP"].mean()
)



# -------------------------
# Convert text into numbers
# -------------------------


encoder = LabelEncoder()


columns = [

    "Sex",
    "ChestPainType",
    "RestingECG",
    "ExerciseAngina",
    "ST_Slope"

]


for col in columns:

    df[col] = encoder.fit_transform(
        df[col]
    )



# Features and target

X = df.drop(
    "HeartDisease",
    axis=1
)


y = df["HeartDisease"]



# -------------------------
# Split data
# -------------------------


X_train, X_test, y_train, y_test = train_test_split(

    X,
    y,

    test_size=0.2,

    random_state=42

)



# -------------------------
# Scaling
# -------------------------


scaler = StandardScaler()


X_train = scaler.fit_transform(
    X_train
)


X_test = scaler.transform(
    X_test
)



# -------------------------
# Model
# -------------------------


model = RandomForestClassifier(

    n_estimators=100,

    random_state=42

)



model.fit(

    X_train,

    y_train

)



# Testing

prediction = model.predict(
    X_test
)



accuracy = accuracy_score(

    y_test,

    prediction

)


print(
    "Accuracy:",
    accuracy
)



# Save model

joblib.dump(

    model,

    "models/heart_model.pkl"

)


joblib.dump(

    scaler,

    "models/scaler.pkl"

)


joblib.dump(

    encoder,

    "models/encoder.pkl"

)



print(
    "Model saved"
)