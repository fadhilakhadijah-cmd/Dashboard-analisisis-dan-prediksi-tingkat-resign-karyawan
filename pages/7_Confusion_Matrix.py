import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import joblib

from sklearn.metrics import confusion_matrix

st.title("📈 Evaluasi Hasil Prediksi")

st.info("""
Halaman ini digunakan untuk mengevaluasi kinerja model Random Forest dalam memprediksi
apakah seorang karyawan akan tetap bekerja atau berpotensi keluar dari perusahaan.

Matriks Konfusi (Confusion Matrix) menunjukkan jumlah prediksi yang benar dan salah yang dihasilkan oleh model.
""")

# ==================================================
# LOAD MODEL
# ==================================================

model = joblib.load("models/model_rf.pkl")

# ==================================================
# LOAD DATA
# ==================================================

df = pd.read_csv(
    "WA_Fn-UseC_-HR-Employee-Attrition-selected-columns.csv"
)

# ==================================================
# MENGUBAH TARGET MENJADI 0 DAN 1
# ==================================================

df["Attrition"] = df["Attrition"].map({
    "No": 0,
    "Yes": 1
})

# ==================================================
# FITUR YANG DIGUNAKAN MODEL
# ==================================================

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

# ==================================================
# PREDIKSI
# ==================================================

y_pred = model.predict(X)

# ==================================================
# CONFUSION MATRIX
# ==================================================

cm = confusion_matrix(y, y_pred)

tn, fp, fn, tp = cm.ravel()

# ==================================================
# AKURASI
# ==================================================

accuracy = (tp + tn) / (tp + tn + fp + fn)

# ==================================================
# RINGKASAN HASIL
# ==================================================

st.subheader("📋 Ringkasan Hasil Evaluasi")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Aktif Diprediksi Benar",
        tn
    )

with col2:
    st.metric(
        "Aktif Diprediksi Keluar",
        fp
    )

with col3:
    st.metric(
        "Keluar Diprediksi Aktif",
        fn
    )

with col4:
    st.metric(
        "Keluar Diprediksi Benar",
        tp
    )

# ==================================================
# AKURASI MODEL
# ==================================================

st.success(
    f"🎯 Tingkat Akurasi Model: {accuracy:.2%}"
)

# ==================================================
# VISUALISASI CONFUSION MATRIX
# ==================================================

st.subheader("📊 Matriks Konfusi")

fig, ax = plt.subplots(figsize=(7, 5))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=[
        "Karyawan Aktif",
        "Karyawan Keluar"
    ],
    yticklabels=[
        "Karyawan Aktif",
        "Karyawan Keluar"
    ],
    ax=ax
)

ax.set_xlabel("Hasil Prediksi")
ax.set_ylabel("Data Sebenarnya")
ax.set_title("Matriks Konfusi Model Random Forest")

st.pyplot(fig)

# ==================================================
# TABEL CONFUSION MATRIX
# ==================================================

st.subheader("📄 Detail Hasil Prediksi")

cm_df = pd.DataFrame(
    cm,
    index=[
        "Aktif (Sebenarnya)",
        "Keluar (Sebenarnya)"
    ],
    columns=[
        "Aktif (Prediksi)",
        "Keluar (Prediksi)"
    ]
)

st.dataframe(
    cm_df,
    use_container_width=True
)

# ==================================================
# INTERPRETASI
# ==================================================

st.subheader("📝 Interpretasi Hasil")

st.write(f"""
Berdasarkan hasil evaluasi model Random Forest:

✅ Sebanyak **{tn} karyawan aktif** berhasil diprediksi dengan benar.

✅ Sebanyak **{tp} karyawan yang keluar** berhasil diprediksi dengan benar.

⚠️ Sebanyak **{fp} karyawan aktif** diprediksi akan keluar oleh model.

⚠️ Sebanyak **{fn} karyawan yang keluar** diprediksi tetap aktif oleh model.

Semakin besar nilai pada diagonal utama (kiri atas dan kanan bawah),
semakin baik kemampuan model dalam melakukan prediksi.
""")

# ==================================================
# KESIMPULAN
# ==================================================

st.subheader("🏆 Kesimpulan")

if accuracy >= 0.85:
    st.success(
        "Model memiliki performa yang sangat baik dalam memprediksi kemungkinan karyawan keluar dari perusahaan."
    )

elif accuracy >= 0.75:
    st.warning(
        "Model memiliki performa yang cukup baik dan masih dapat digunakan untuk membantu proses pengambilan keputusan."
    )

else:
    st.error(
        "Performa model masih kurang baik sehingga perlu dilakukan pengembangan lebih lanjut."
    )