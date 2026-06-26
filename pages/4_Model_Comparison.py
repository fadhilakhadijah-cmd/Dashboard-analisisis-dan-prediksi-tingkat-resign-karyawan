import streamlit as st
import pandas as pd
import plotly.express as px
import joblib

st.title("⚖️ Perbandingan Hasil Model")

metrics = joblib.load(
    "models/metrics.pkl"
)

comparison_df = pd.DataFrame({

    "Model": [
        "Logistic Regression",
        "Random Forest",
        "XGBoost"
    ],

    "Accuracy": [
        metrics["Logistic Regression"]["Accuracy"],
        metrics["Random Forest"]["Accuracy"],
        metrics["XGBoost"]["Accuracy"]
    ],

    "Precision": [
        metrics["Logistic Regression"]["Precision"],
        metrics["Random Forest"]["Precision"],
        metrics["XGBoost"]["Precision"]
    ],

    "Recall": [
        metrics["Logistic Regression"]["Recall"],
        metrics["Random Forest"]["Recall"],
        metrics["XGBoost"]["Recall"]
    ],

    "F1 Score": [
        metrics["Logistic Regression"]["F1 Score"],
        metrics["Random Forest"]["F1 Score"],
        metrics["XGBoost"]["F1 Score"]
    ]
})

st.subheader("📋 Tabel Perbandingan")

st.dataframe(
    comparison_df,
    use_container_width=True
)

# Best Model

best_model = comparison_df.loc[
    comparison_df["F1 Score"].idxmax(),
    "Model"
]

st.success(
    f"🏆 Best Model : {best_model}"
)

# Accuracy

fig1 = px.bar(

    comparison_df,

    x="Model",

    y="Accuracy",

    text_auto=".3f",

    title="Perbandingan Akurasi Model"

)

st.plotly_chart(
    fig1,
    use_container_width=True
)

# Precision

fig2 = px.bar(

    comparison_df,

    x="Model",

    y="Precision",

    text_auto=".3f",

    title="Perbandingan Presisi Model"

)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# Recall

fig3 = px.bar(

    comparison_df,

    x="Model",

    y="Recall",

    text_auto=".3f",

    title="Perbandingan Recall Model"

)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# F1 Score

fig4 = px.bar(

    comparison_df,

    x="Model",

    y="F1 Score",

    text_auto=".3f",

    title="Perbandingan F1 Score Model"

)

st.plotly_chart(
    fig4,
    use_container_width=True
)

# Radar Chart

radar_df = comparison_df.melt(
    id_vars="Model",
    var_name="Metric",
    value_name="Score"
)

fig5 = px.line_polar(

    radar_df,

    r="Score",

    theta="Metric",

    color="Model",

    line_close=True,

    title="Perbandingan Kinerja Model"
)

st.plotly_chart(
    fig5,
    use_container_width=True
)