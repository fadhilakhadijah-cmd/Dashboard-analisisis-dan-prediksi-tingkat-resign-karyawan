from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from xgboost import XGBClassifier

import pandas as pd
import joblib

# =====================
# Load Dataset
# =====================

df = pd.read_csv(
    "WA_Fn-UseC_-HR-Employee-Attrition-selected-columns.csv"
)

# =====================
# Encode Target
# =====================

le = LabelEncoder()

df["Attrition"] = le.fit_transform(
    df["Attrition"]
)

# =====================
# Fitur yang digunakan
# =====================

fitur = [
    "Age",
    "DailyRate",
    "DistanceFromHome",
    "MonthlyIncome",
    "TotalWorkingYears",
    "YearsAtCompany"
]

X = df[fitur]
y = df["Attrition"]

# =====================
# Split Data
# =====================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    stratify=y,
    random_state=42
)

# =====================
# Logistic Regression
# =====================

lr_model = LogisticRegression(
    max_iter=3000,
    class_weight="balanced",
    solver="liblinear",
    random_state=42
)

lr_model.fit(X_train, y_train)

lr_pred = lr_model.predict(X_test)

print("\n===== Logistic Regression =====")
print(confusion_matrix(y_test, lr_pred))
print(classification_report(y_test, lr_pred))

# =====================
# Random Forest
# =====================

rf_model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

rf_model.fit(X_train, y_train)

rf_pred = rf_model.predict(X_test)

print("\n===== Random Forest =====")
print(confusion_matrix(y_test, rf_pred))
print(classification_report(y_test, rf_pred))

# =====================
# XGBoost
# =====================

xgb_model = XGBClassifier(
    random_state=42,
    eval_metric="logloss"
)

xgb_model.fit(X_train, y_train)

xgb_pred = xgb_model.predict(X_test)

print("\n===== XGBoost =====")
print(confusion_matrix(y_test, xgb_pred))
print(classification_report(y_test, xgb_pred))

# =====================
# Metrics
# =====================

metrics = {

    "Logistic Regression": {
        "Accuracy": accuracy_score(y_test, lr_pred),
        "Precision": precision_score(y_test, lr_pred, zero_division=0),
        "Recall": recall_score(y_test, lr_pred, zero_division=0),
        "F1 Score": f1_score(y_test, lr_pred, zero_division=0)
    },

    "Random Forest": {
        "Accuracy": accuracy_score(y_test, rf_pred),
        "Precision": precision_score(y_test, rf_pred, zero_division=0),
        "Recall": recall_score(y_test, rf_pred, zero_division=0),
        "F1 Score": f1_score(y_test, rf_pred, zero_division=0)
    },

    "XGBoost": {
        "Accuracy": accuracy_score(y_test, xgb_pred, ),
        "Precision": precision_score(y_test, xgb_pred, zero_division=0),
        "Recall": recall_score(y_test, xgb_pred, zero_division=0),
        "F1 Score": f1_score(y_test, xgb_pred, zero_division=0)
    }

}

print("\n===== Metrics =====")
print(metrics)

# =====================
# Save Model
# =====================

joblib.dump(
    lr_model,
    "models/model_lr.pkl"
)

joblib.dump(
    rf_model,
    "models/model_rf.pkl"
)

joblib.dump(
    xgb_model,
    "models/model_xgb.pkl"
)

joblib.dump(
    metrics,
    "models/metrics.pkl"
)

print("\nModel berhasil disimpan")