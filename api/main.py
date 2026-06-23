from fastapi import FastAPI

from schemas import HeartData

from prediction import predict



app = FastAPI(
    title="Heart Disease Prediction API"
)



@app.get("/")
def home():

    return {

        "message":
        "Heart Disease API Running"

    }



@app.post("/predict")
def make_prediction(
    data: HeartData
):

    result = predict(
        data.dict()
    )

    return result