from fastapi import FastAPI
import joblib
import numpy as np

app = FastAPI()

model = joblib.load("models/churn_model.pkl")


@app.get("/")
def home():
    return {"message": "Customer Churn API Running"}


@app.post("/predict")
def predict(data: dict):
    features = np.array(list(data.values())).reshape(1, -1)

    prob = model.predict_proba(features)[0][1]

    return {
        "churn_probability": float(prob),
        "risk": "HIGH" if prob > 0.6 else "MEDIUM" if prob > 0.3 else "LOW"
    }