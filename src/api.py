from fastapi import FastAPI
import joblib
import pandas as pd
import os

app = FastAPI()

# Generate absolute path to saved_models folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "saved_models", "demand_model.pkl")

# Debug print so we can see the real path
print("Loading model from:", MODEL_PATH)

model = joblib.load(MODEL_PATH)

@app.get("/")
def home():
    return {"message": "Ride Demand Forecasting API is running!"}

@app.post("/predict")
def predict(data: dict):
    df = pd.DataFrame([data])
    prediction = model.predict(df)[0]
    return {"predicted_demand": float(prediction)}
