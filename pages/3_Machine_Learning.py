import streamlit as st
import joblib
import pandas as pd

st.title("🤖 Pembuatan Model Prediksi")

# Load metrics
metrics = joblib.load("models/metrics.pkl")

# Random Forest
st.subheader("Random Forest")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Accuracy",
        round(metrics["Random Forest"]["Accuracy"], 4)
    )

with col2:
    st.metric(
        "Precision",
        round(metrics["Random Forest"]["Precision"], 4)
    )

with col3:
    st.metric(
        "Recall",
        round(metrics["Random Forest"]["Recall"], 4)
    )

with col4:
    st.metric(
        "F1 Score",
        round(metrics["Random Forest"]["F1 Score"], 4)
    )


# XGBoost
st.subheader("XGBoost")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Accuracy",
        round(metrics["XGBoost"]["Accuracy"], 4)
    )

with col2:
    st.metric(
        "Precision",
        round(metrics["XGBoost"]["Precision"], 4)
    )

with col3:
    st.metric(
        "Recall",
        round(metrics["XGBoost"]["Recall"], 4)
    )

with col4:
    st.metric(
        "F1 Score",
        round(metrics["XGBoost"]["F1 Score"], 4)
    )

#Logistic Regression
st.subheader("Logistic Regression")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Accuracy",
        round(metrics["Logistic Regression"]["Accuracy"], 4)
    )

with col2:
    st.metric(
        "Precision",
        round(metrics["Logistic Regression"]["Precision"], 4)
    )

with col3:
    st.metric(
        "Recall",
        round(metrics["Logistic Regression"]["Recall"], 4)
    )

with col4:
    st.metric(
        "F1 Score",
        round(metrics["Logistic Regression"]["F1 Score"], 4)
    )


st.subheader("Tabel Performa Model")

df_metrics = pd.DataFrame(metrics)

st.dataframe(
    df_metrics,
    use_container_width=True
)
