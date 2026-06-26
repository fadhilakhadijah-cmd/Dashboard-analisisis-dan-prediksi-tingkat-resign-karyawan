import streamlit as st

# ==================================================
# KONFIGURASI HALAMAN
# ==================================================

st.set_page_config(
    page_title="Dashboard Prediksi Resign Karyawan",
    page_icon="📊",
    layout="wide"
)

# ==================================================
# HEADER
# ==================================================

st.title(
    "📊 Analisis Performa Model Regresi Logistik, Random Forest, dan XGBoost pada Prediksi Tingkat Resign Karyawan"
)

st.markdown("---")

st.markdown("""
Dashboard ini dibuat untuk menganalisis faktor-faktor yang memengaruhi tingkat resign karyawan
serta membandingkan performa beberapa model machine learning dalam melakukan prediksi.
""")

# ==================================================
# RINGKASAN
# ==================================================

st.subheader("📌 Ringkasan Dashboard")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Jumlah Data",
        value="1.470"
    )

with col2:
    st.metric(
        label="Jumlah Variabel",
        value="35"
    )

with col3:
    st.metric(
        label="Model Terbaik",
        value="Random Forest"
    )

with col4:
    st.metric(
        label="Target Analisis",
        value="Attrition"
    )

st.markdown("---")

# ==================================================
# TUJUAN
# ==================================================

st.subheader("🎯 Tujuan Dashboard")

st.write("""
Dashboard ini bertujuan untuk membantu memahami pola resign karyawan,
mengidentifikasi faktor-faktor yang berpengaruh terhadap keputusan karyawan untuk keluar,
serta membangun model prediksi yang dapat digunakan sebagai alat pendukung pengambilan keputusan.
""")

# ==================================================
# FITUR DASHBOARD
# ==================================================

st.subheader("🧩 Fitur Dashboard")

col1, col2 = st.columns(2)

with col1:
    st.info("""
📊 **Gambaran Data Karyawan**

Menampilkan visualisasi dan ringkasan data karyawan.
""")

    st.info("""
🧹 **Persiapan Data**

Menampilkan proses pembersihan dan pengolahan data.
""")

    st.info("""
🤖 **Pembuatan Model Prediksi**

Menampilkan performa masing-masing model machine learning.
""")

    st.info("""
⚖️ **Perbandingan Hasil Model**

Membandingkan kinerja seluruh model yang digunakan.
""")

with col2:
    st.info("""
🔮 **Prediksi Karyawan Keluar**

Memprediksi kemungkinan seorang karyawan keluar dari perusahaan.
""")

    st.info("""
⭐ **Faktor yang Paling Berpengaruh**

Menampilkan variabel yang paling memengaruhi hasil prediksi.
""")

    st.info("""
📈 **Evaluasi Hasil Prediksi**

Menampilkan tingkat ketepatan model menggunakan matriks konfusi.
""")

    st.info("""
ℹ️ **Tentang Dashboard**

Informasi mengenai dataset, metode, dan pengembang dashboard.
""")

st.markdown("---")

# ==================================================
# MODEL YANG DIGUNAKAN
# ==================================================

st.subheader("🤖 Model Machine Learning yang Digunakan")

model1, model2, model3 = st.columns(3)

with model1:
    st.success("""
### Regresi Logistik

Digunakan sebagai model dasar untuk klasifikasi data.
""")

with model2:
    st.success("""
### Random Forest

Menggunakan kumpulan pohon keputusan untuk meningkatkan akurasi prediksi.
""")

with model3:
    st.success("""
### XGBoost

Algoritma boosting yang terkenal karena performanya yang tinggi.
""")

st.markdown("---")

# ==================================================
# DATASET
# ==================================================

st.subheader("📂 Dataset")

st.write("""
Dataset yang digunakan adalah **IBM HR Employee Attrition Dataset**
yang berisi informasi mengenai karakteristik karyawan seperti usia,
pendapatan, departemen, pengalaman kerja, dan status attrition.
""")

# ==================================================
# FOOTER
# ==================================================

st.markdown("---")

st.caption(
    "Dashboard Prediksi Tingkat Resign Karyawan | Pembelajaran Mesin | ITS"
)