import streamlit as st

# ==================================================
# JUDUL
# ==================================================

st.title("ℹ️ Tentang Dashboard")

st.markdown("---")

# ==================================================
# INFORMASI PENYUSUN
# ==================================================

st.subheader("👩‍🎓 Tim Penyusun")

col1, col2 = st.columns(2)

with col1:
    st.info("""
    **Nama:** Arista Diah Cahyarani

    **NRP:** 2043231025

    **Program Studi:** Statistika Bisnis

    **Universitas:** Institut Teknologi Sepuluh Nopember (ITS)
    """)

with col2:
    st.info("""
    **Nama:** Khadijah Fadhila

    **NRP:** 2043231049

    **Program Studi:** Statistika Bisnis

    **Universitas:** Institut Teknologi Sepuluh Nopember (ITS)
    """)

st.markdown("---")

# ==================================================
# INFORMASI PROYEK
# ==================================================

st.subheader("📚 Informasi Proyek")

st.write("""
Dashboard ini dibuat sebagai bagian dari proyek mata kuliah
**Pembelajaran Mesin** untuk menganalisis dan memprediksi tingkat
resign (attrition) karyawan menggunakan metode Machine Learning.
""")

st.markdown("---")

# ==================================================
# JUDUL PENELITIAN
# ==================================================

st.subheader("📝 Judul Penelitian")

st.success("""
Analisis Performa Model Regresi Logistik, Random Forest,
dan XGBoost pada Prediksi Tingkat Resign Karyawan
""")

st.markdown("---")

# ==================================================
# TEKNOLOGI
# ==================================================

st.subheader("🛠️ Teknologi yang Digunakan")

col1, col2, col3 = st.columns(3)

with col1:
    st.success("🐍 Python")

with col2:
    st.success("🎈 Streamlit")

with col3:
    st.success("📊 Plotly")

col4, col5, col6 = st.columns(3)

with col4:
    st.success("🐼 Pandas")

with col5:
    st.success("🤖 Scikit-Learn")

with col6:
    st.success("⚡ XGBoost")

st.markdown("---")

# ==================================================
# DATASET
# ==================================================

st.subheader("📂 Dataset")

st.write("""
Dataset yang digunakan adalah **IBM HR Employee Attrition Dataset**
yang berisi informasi karakteristik karyawan seperti usia,
pendapatan, pengalaman kerja, departemen, dan status attrition.
""")

st.markdown("---")

# ==================================================
# TUJUAN PENELITIAN
# ==================================================

st.subheader("🎯 Tujuan Penelitian")

st.write("""
Penelitian ini bertujuan untuk membandingkan performa beberapa
algoritma machine learning dalam memprediksi kemungkinan seorang
karyawan keluar dari perusahaan.

Hasil prediksi diharapkan dapat membantu perusahaan dalam memahami
faktor-faktor yang memengaruhi tingkat resign karyawan sehingga
dapat digunakan sebagai bahan pertimbangan dalam pengambilan keputusan.
""")

st.markdown("---")

# ==================================================
# FOOTER
# ==================================================

st.success(
    "Terima kasih telah menggunakan Dashboard Prediksi Tingkat Resign Karyawan."
)

st.caption(
    "Proyek Pembelajaran Mesin | Statistika Bisnis ITS | 2026"
)