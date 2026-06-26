import streamlit as st
import pandas as pd

# ==================================================
# LOAD DATA
# ==================================================

df = pd.read_csv(
    "WA_Fn-UseC_-HR-Employee-Attrition-selected-columns.csv"
)

# ==================================================
# JUDUL
# ==================================================

st.title("⚙️ Persiapan Data")

st.info("""
Tahap persiapan data dilakukan untuk memastikan data yang digunakan
memiliki kualitas yang baik dan siap digunakan dalam proses analisis
serta pembuatan model prediksi.
""")

# ==================================================
# RINGKASAN DATASET
# ==================================================

st.subheader("📋 Ringkasan Dataset")

jumlah_baris = df.shape[0]
jumlah_kolom = df.shape[1]
jumlah_missing = df.isnull().sum().sum()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Jumlah Data",
        jumlah_baris
    )

with col2:
    st.metric(
        "Jumlah Variabel",
        jumlah_kolom
    )

with col3:
    st.metric(
        "Data Kosong",
        jumlah_missing
    )

# ==================================================
# DATA AWAL
# ==================================================

st.subheader("📄 Data Awal")

st.write(
    "Berikut adalah beberapa baris pertama dari dataset yang digunakan."
)

st.dataframe(
    df.head(),
    use_container_width=True
)

# ==================================================
# INFORMASI VARIABEL
# ==================================================

st.subheader("📝 Informasi Variabel")

info_df = pd.DataFrame(
    {
        "Nama Variabel": df.columns,
        "Tipe Data": df.dtypes.values.astype(str)
    }
)

st.dataframe(
    info_df,
    use_container_width=True,
    hide_index=True
)

# ==================================================
# DATA KOSONG
# ==================================================

st.subheader("🔍 Pemeriksaan Data Kosong")

missing = pd.DataFrame({
    "Variabel": df.columns,
    "Jumlah Data Kosong": df.isnull().sum().values
})

st.dataframe(
    missing,
    use_container_width=True
)

# ==================================================
# HASIL PEMERIKSAAN
# ==================================================

if jumlah_missing == 0:

    st.success("""
    ✅ Tidak ditemukan data kosong pada dataset.

    Dataset dapat langsung digunakan untuk proses analisis dan pemodelan.
    """)

else:

    st.warning(
        f"Terdapat {jumlah_missing} data kosong yang perlu ditangani sebelum proses pemodelan."
    )

# ==================================================
# STATISTIK DESKRIPTIF
# ==================================================

st.subheader("📊 Statistik Deskriptif")

st.write(
    "Tabel berikut menampilkan ringkasan statistik dari variabel numerik."
)

st.dataframe(
    df.describe(),
    use_container_width=True
)

# ==================================================
# KESIMPULAN
# ==================================================

st.subheader("🏆 Kesimpulan")

st.write("""
Berdasarkan hasil pemeriksaan data, dataset telah dianalisis dari sisi jumlah data,
jumlah variabel, tipe data, serta keberadaan data kosong.

Tahap ini penting untuk memastikan kualitas data sebelum digunakan
dalam proses pembuatan model prediksi tingkat resign karyawan.
""")