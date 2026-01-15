import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, roc_auc_score

from xgboost import XGBClassifier

# Load data
DATA_PATH = "../data/creditcard.csv"

df = pd.read_csv(DATA_PATH)

x = df.drop("Class", axis=1)
y= df["Class"]

#Train/Test split
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, stratify=y, random_state=42
)

print("\n📊 DATASET SUMMARY")
print(f"Total samples: {len(df)}")

print("\n🧪 TRAIN SET")
print(x_train.shape)
print("Fraud cases:", y_train.sum())
print("Non-fraud cases:", len(y_train) - y_train.sum())

print("\n🧪 TEST SET")
print(x_test.shape)
print("Fraud cases:", y_test.sum())
print("Non-fraud cases:", len(y_test) - y_test.sum())


# Scale features
scaler = StandardScaler()
x_train_scaled = scaler.fit_transform(x_train)
x_test_scaled = scaler.transform(x_test)

# Logistic Regression
log_reg = LogisticRegression(
    max_iter=1000,
    class_weight="balanced",
    n_jobs=-1
)
log_reg.fit(x_train_scaled, y_train)

y_pred_lr = log_reg.predict(x_test_scaled)
y_prob_lr = log_reg.predict_proba(x_test_scaled)[:, 1]

print("\nLogistic Regression Results")
print(classification_report(y_test, y_pred_lr))
print("ROC AUC:", roc_auc_score(y_test, y_prob_lr))

#XGBoost (main model)
xgb = XGBClassifier(
    n_estimators=100,
    max_depth=4,
    learning_rate=0.1,
    scale_pos_weight=(y == 0).sum() / (y == 1).sum(),
    eval_metric="logloss",
    random_state=42
)


y_pred = model.predict(x_test)
y_prob = model.predict_proba(x_test)[:, 1]

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("ROC-AUC Score:", roc_auc_score(y_test, y_prob))

xgb.fit(x_train, y_train)

y_pred_xgb = xgb.predict(x_test)
y_prob_xgb = xgb.predict_proba(x_test)[:, 1]

print("\nXGBoost Results")
print(classification_report(y_test, y_pred_xgb))
print("ROC AUC:", roc_auc_score(y_test, y_prob_xgb))

# Save model + Scaler
joblib.dump(xgb, "model/fraud_model.pkl")
joblib.dump(scaler, "model/scaler.pkl")

print("\nModel and scaler saved successfully.")