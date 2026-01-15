from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import joblib
import numpy as np
import os

# App init
app = FastAPI(
    title="AI Fraud Detection API",
    description="Real-time fraud risk scoring using ML",
    version="1.0"
)

# Enable CORS (important for frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load model & scaler
model = joblib.load(os.path.join(BASE_DIR, "model", "fraud_model.pkl"))
scaler = joblib.load(os.path.join(BASE_DIR, "model", "scaler.pkl"))

FEATURE_COUNT = scaler.n_features_in_  # <-- expected number of features (30)

@app.get("/")
def health():
    return {"status": "Fraud Detection API is running"}

@app.get("/model-info")
def model_info():
    return {
        "model_type": type(model).__name__,
        "features_used": scaler.n_features_in_,
        "risk_threshold": 50,
        "dataset": "European Credit Card Transactions"
    }


@app.post("/predict")
def predict(transaction: dict):
    try:
        amount = float(transaction.get("Amount", 0))

        # Create full feature vector (fill missing features with 0)
        features = np.zeros((1, FEATURE_COUNT))
        features[0, -1] = amount  # Amount is last column

        features_scaled = scaler.transform(features)

        probability = float(model.predict_proba(features_scaled)[0][1])
        risk_score = round(probability * 100, 2)

        # Risk bands
        if risk_score >= 80:
            risk_band = "CRITICAL"
            confidence = "VERY HIGH"
        elif risk_score >= 50:
            risk_band = "HIGH"
            confidence = "HIGH"
        elif risk_score >= 20:
            risk_band = "MEDIUM"
            confidence = "MEDIUM"
        else:
            risk_band = "LOW"
            confidence = "LOW"

        return {
            "fraud_probability": round(probability, 4),
            "risk_score": risk_score,
            "risk_band": risk_band,
            "confidence": confidence,
            "is_fraud": risk_score >= 50
        }

    except Exception as e:
        return {
            "error": "Prediction failed",
            "details": str(e)
        }
