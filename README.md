🚀 AI-Powered Financial Fraud Detection System

A full-stack AI-driven fintech application that detects fraudulent transactions in real time using machine learning models and a modern 3D dashboard interface.

📌 Key Features
🧠 Machine Learning fraud prediction (Logistic Regression & XGBoost)
⚡ Real-time inference using FastAPI
📊 Interactive 3D dashboard with circular risk visualization
🔍 Risk score, fraud probability, confidence & decision logic
🧾 Transaction history tracking
🎨 Premium dark fintech UI (React)

🧠 Machine Learning Models
Model	                            Purpose
Logistic Regression	        Baseline fraud classification
XGBoost	                    High-performance fraud detection
StandardScaler	            Feature normalization

Evaluation Metrics:
ROC-AUC
Precision / Recall
Confusion Matrix

🏗 Tech Stack

Backend

Python
FastAPI
Scikit-learn
XGBoost
Pandas / NumPy

Frontend

React
Chart.js
Axios
Custom 3D CSS UI

⚙️ How It Works

User enters transaction amount
Backend preprocesses input
ML model predicts fraud probability
Risk score & decision returned
Frontend visualizes result + history

📊 Sample API Response
{
  "fraud_probability": 0.0184,
  "risk_score": 1.84,
  "risk_band": "LOW",
  "confidence": "LOW",
  "is_fraud": false
}

🖥️ Running Locally
Backend

cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app:app --reload

Frontend
cd frontend
npm install
npm start

📸 Screenshots

📚 Dataset

Dataset used: European Credit Card Transactions
Source: Kaggle (highly imbalanced fraud dataset)

