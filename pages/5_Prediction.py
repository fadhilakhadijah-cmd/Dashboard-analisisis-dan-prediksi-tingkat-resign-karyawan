import streamlit as st
import pandas as pd
import joblib

st.title("🔮 Prediksi Risiko Karyawan Keluar")

st.info("""
Masukkan data karyawan pada formulir berikut.
Sistem akan memprediksi apakah karyawan berpotensi keluar atau tetap bekerja berdasarkan model Machine Learning terbaik.
""")

# Load model
model = joblib.load("models/model_rf.pkl")

# Input

usia = st.number_input(
    "Usia Karyawan",
    min_value=18,
    max_value=60,
    value=30
)

gaji_harian = st.number_input(
    "Pendapatan Harian",
    min_value=100,
    max_value=1500,
    value=800
)

jarak_rumah = st.number_input(
    "Jarak Rumah ke Tempat Kerja (km)",
    min_value=1,
    max_value=30,
    value=10
)

gaji_bulanan = st.number_input(
    "Pendapatan Bulanan",
    min_value=1000,
    max_value=20000,
    value=5000
)

total_pengalaman = st.number_input(
    "Total Pengalaman Kerja (tahun)",
    min_value=0,
    max_value=40,
    value=10
)

masa_kerja = st.number_input(
    "Masa Kerja di Perusahaan (tahun)",
    min_value=0,
    max_value=40,
    value=5
)

if st.button("🔍 Prediksi Status Karyawan"):

    data = pd.DataFrame({
        "Age": [usia],
        "DailyRate": [gaji_harian],
        "DistanceFromHome": [jarak_rumah],
        "MonthlyIncome": [gaji_bulanan],
        "TotalWorkingYears": [total_pengalaman],
        "YearsAtCompany": [masa_kerja]
    })

    prediction = model.predict(data)

    if prediction[0] == 1:

        st.error("""
        ⚠️ Hasil Prediksi

        Karyawan diperkirakan memiliki risiko tinggi untuk keluar dari perusahaan.
        """)

    else:

        st.success("""
        ✅ Hasil Prediksi

        Karyawan diperkirakan akan tetap bekerja di perusahaan.
        """)