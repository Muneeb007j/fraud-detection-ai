# Backend – Fraud Detection API

This folder contains the backend API for the AI-powered fraud detection system.

## Tech Stack
- FastAPI
- Scikit-learn
- XGBoost
- Pandas / NumPy

## Features
- REST API for fraud prediction
- ML model inference
- Risk score & fraud decision logic

## Run Backend

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app:app --reload
