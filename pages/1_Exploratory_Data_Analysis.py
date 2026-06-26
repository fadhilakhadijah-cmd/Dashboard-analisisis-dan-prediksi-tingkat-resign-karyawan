import streamlit as st
import pandas as pd
import plotly.express as px

# Membaca dataset
df = pd.read_csv(
    "WA_Fn-UseC_-HR-Employee-Attrition-selected-columns.csv"
)


st.title("📊 Eksplorasi Data")

#Perbandingan Karyawan Aktif dan Keluar
st.subheader("Perbandingan Karyawan Aktif dan Keluar")

fig1 = px.pie(
    df.assign(
        Attrition=df["Attrition"].replace({
            "Yes": "Karyawan Keluar",
            "No": "Karyawan Aktif"
        })
    ),
    names="Attrition",
    title="Perbandingan Karyawan Aktif dan Keluar"
)

st.plotly_chart(fig1, use_container_width=True)

st.caption(
    "Diagram menunjukkan proporsi karyawan yang masih aktif bekerja dan karyawan yang telah keluar dari perusahaan."
)

#Attrition Berdasarkan Departemen
st.subheader("Status Karyawan Berdasarkan Departemen")

fig2 = px.histogram(
    df.assign(
        Attrition=df["Attrition"].replace({
            "Yes": "Karyawan Keluar",
            "No": "Karyawan Aktif"
        })
    ),
    x="Department",
    color="Attrition",
    barmode="group",
    title="Status Karyawan Berdasarkan Departemen"
)

fig2.update_layout(
    xaxis_title="Departemen",
    yaxis_title="Jumlah Karyawan",
    legend_title="Status Karyawan"
)

st.plotly_chart(fig2, use_container_width=True)

st.caption(
    "Grafik menunjukkan jumlah karyawan aktif dan keluar pada masing-masing departemen."
)

#Hubungan Lembur dengan Status Karyawan
st.subheader("Hubungan Lembur dengan Status Karyawan")

fig3 = px.histogram(
    df.assign(
        Attrition=df["Attrition"].replace({
            "Yes": "Karyawan Keluar",
            "No": "Karyawan Aktif"
        })
    ),
    x="OverTime",
    color="Attrition",
    barmode="group",
    title="Hubungan Lembur dengan Status Karyawan"
)

fig3.update_layout(
    xaxis_title="Status Lembur",
    yaxis_title="Jumlah Karyawan",
    legend_title="Status Karyawan"
)

st.plotly_chart(fig3, use_container_width=True)

st.caption(
    "Grafik menunjukkan perbandingan jumlah karyawan aktif dan keluar berdasarkan status lembur."
)

#Distribusi Usia Karyawan
st.subheader("Distribusi Usia Karyawan")

fig4 = px.histogram(
    df,
    x="Age",
    nbins=20,
    title="Distribusi Usia Karyawan"
)

fig4.update_layout(
    xaxis_title="Usia",
    yaxis_title="Jumlah Karyawan"
)

st.plotly_chart(fig4, use_container_width=True)

st.caption(
    "Histogram menunjukkan sebaran usia karyawan dalam perusahaan."
)

#Attrition Berdasarkan Kelompok Usia
df["Kelompok Usia"] = pd.cut(
    df["Age"],
    bins=[18,25,35,45,55,65],
    labels=["18-25 Tahun","26-35 Tahun","36-45 Tahun","46-55 Tahun","56 Tahun ke Atas"]
)

st.subheader("Status Karyawan Berdasarkan Kelompok Usia")

fig5 = px.histogram(
    df.assign(
        Attrition=df["Attrition"].replace({
            "Yes": "Karyawan Keluar",
            "No": "Karyawan Aktif"
        })
    ),
    x="Kelompok Usia",
    color="Attrition",
    barmode="group",
    title="Status Karyawan Berdasarkan Kelompok Usia"
)

fig5.update_layout(
    xaxis_title="Kelompok Usia",
    yaxis_title="Jumlah Karyawan",
    legend_title="Status Karyawan"
)

st.plotly_chart(fig5, use_container_width=True)

st.caption(
    "Grafik menunjukkan jumlah karyawan aktif dan keluar pada setiap kelompok usia."
)

#Status Karyawan Berdasarkan Status Pernikahan
st.subheader("Status Karyawan Berdasarkan Status Pernikahan")

fig6 = px.histogram(
    df.assign(
        Attrition=df["Attrition"].replace({
            "Yes": "Karyawan Keluar",
            "No": "Karyawan Aktif"
        })
    ),
    x="MaritalStatus",
    color="Attrition",
    barmode="group",
    title="Status Karyawan Berdasarkan Status Pernikahan"
)

fig6.update_layout(
    xaxis_title="Status Pernikahan",
    yaxis_title="Jumlah Karyawan",
    legend_title="Status Karyawan"
)

st.plotly_chart(fig6, use_container_width=True)

st.caption(
    "Grafik menunjukkan jumlah karyawan aktif dan keluar berdasarkan status pernikahan."
)

#Pendapatan Bulanan Berdasarkan Status Karyawan
st.subheader("Pendapatan Bulanan Berdasarkan Status Karyawan")

fig7 = px.box(
    df.assign(
        Attrition=df["Attrition"].replace({
            "Yes": "Karyawan Keluar",
            "No": "Karyawan Aktif"
        })
    ),
    x="Attrition",
    y="MonthlyIncome",
    title="Pendapatan Bulanan Berdasarkan Status Karyawan"
)

fig7.update_layout(
    xaxis_title="Status Karyawan",
    yaxis_title="Pendapatan Bulanan"
)

st.plotly_chart(fig7, use_container_width=True)

st.caption(
    "Boxplot digunakan untuk membandingkan distribusi pendapatan bulanan antara karyawan aktif dan karyawan yang telah keluar."
)

#Status Karyawan Berdasarkan Jabatan
st.subheader("Status Karyawan Berdasarkan Jabatan")

fig8 = px.histogram(
    df.assign(
        Attrition=df["Attrition"].replace({
            "Yes": "Karyawan Keluar",
            "No": "Karyawan Aktif"
        })
    ),
    x="JobRole",
    color="Attrition",
    barmode="group",
    title="Status Karyawan Berdasarkan Jabatan"
)

fig8.update_layout(
    xaxis_title="Jabatan",
    yaxis_title="Jumlah Karyawan",
    legend_title="Status Karyawan"
)

fig8.update_xaxes(tickangle=-45)

st.plotly_chart(fig8, use_container_width=True)

st.caption(
    "Grafik menunjukkan jumlah karyawan aktif dan keluar pada setiap jabatan dalam perusahaan."
)
