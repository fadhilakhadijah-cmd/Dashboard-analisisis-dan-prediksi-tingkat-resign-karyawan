import streamlit as st
import pandas as pd
import plotly.express as px
import joblib

st.title("⭐ Faktor yang Paling Berpengaruh")

st.info("""
Halaman ini menunjukkan faktor-faktor yang paling memengaruhi model dalam memprediksi
apakah seorang karyawan berpotensi keluar atau tetap bekerja di perusahaan.
""")

# Load model
model = joblib.load("models/model_rf.pkl")

# Nama fitur manual sesuai model prediksi
fitur = [
    "Usia",
    "Pendapatan Harian",
    "Jarak Rumah ke Tempat Kerja",
    "Pendapatan Bulanan",
    "Total Pengalaman Kerja",
    "Masa Kerja di Perusahaan"
]

# Data Feature Importance
importance = pd.DataFrame({
    "Variabel": fitur,
    "Tingkat Pengaruh": model.feature_importances_
})

# Urutkan dari terbesar
importance = importance.sort_values(
    by="Tingkat Pengaruh",
    ascending=False
)

# Faktor terpenting
top_feature = importance.iloc[0]["Variabel"]

st.success(
    f"🏆 Faktor yang paling berpengaruh dalam prediksi adalah: **{top_feature}**"
)

# Ringkasan
col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Jumlah Variabel",
        len(importance)
    )

with col2:
    st.metric(
        "Variabel Terpenting",
        top_feature
    )

# Grafik
st.subheader("📊 Tingkat Pengaruh Variabel")

fig = px.bar(
    importance,
    x="Tingkat Pengaruh",
    y="Variabel",
    orientation="h",
    text_auto=".3f",
    title="Tingkat Pengaruh Variabel terhadap Prediksi"
)

fig.update_layout(
    xaxis_title="Tingkat Pengaruh",
    yaxis_title="Variabel"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# Tabel
st.subheader("📋 Tabel Tingkat Pengaruh Variabel")

st.dataframe(
    importance,
    use_container_width=True
)

# Kesimpulan
st.subheader("📝 Kesimpulan")

st.write(
    f"""
Berdasarkan hasil analisis menggunakan model Random Forest,
variabel **{top_feature}** merupakan faktor yang paling berpengaruh
dalam menentukan kemungkinan seorang karyawan keluar dari perusahaan.

Semakin tinggi nilai tingkat pengaruh suatu variabel,
semakin besar kontribusinya terhadap hasil prediksi model.
"""
)