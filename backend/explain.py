import os
import joblib
import shap
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "data", "creditcard.csv")

# Load model and scaler
model = joblib.load(os.path.join(BASE_DIR, "model", "fraud_model.pkl"))
scaler = joblib.load(os.path.join(BASE_DIR, "model", "scaler.pkl"))

df = pd.read_csv(DATA_PATH)

X = df.drop("Class", axis=1)

sample = X.sample(200, random_state=42)

explainer = shap.TreeExplainer(model)
shap_values = explainer.shap_values(sample)

importance = pd.DataFrame({
    "feature": X.columns,
    "importance": abs(shap_values).mean(axis=0)
}).sort_values(by="importance", ascending=False)

print("Top Fraud Risk Features:")
print(importance.head(10))
