import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# Fungsi untuk memuat dan membersihkan data
def create_load_and_clean_data():
    df = pd.read_csv('C:/Users/62878/Downloads/dataset_covid.csv')
    df_clean = df[['Province_name', 'Confirmed_cases', 'Recovered_cases', 'Death_cases']]
    return df_clean

# Fungsi untuk menampilkan statistik deskriptif
def create_descriptive_statistics(df):
    st.subheader("Statistik Deskriptif")
    st.write(df.describe())

# Fungsi untuk membuat visualisasi bar chart kasus terkonfirmasi
def create_plot_confirmed_cases(df):
    df_sorted = df.sort_values(by='Confirmed_cases', ascending=False)
    sns.set_style("darkgrid")
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(x='Confirmed_cases', y='Province_name', data=df_sorted, palette='coolwarm', ax=ax)
    ax.set_title('Jumlah Kasus Terkonfirmasi COVID-19 per Provinsi', fontsize=16)
    ax.set_xlabel('Jumlah Kasus')
    ax.set_ylabel('Provinsi')
    st.pyplot(fig)

# Fungsi untuk membuat visualisasi pie chart perbandingan sembuh vs meninggal
def create_plot_recovery_vs_death(df):
    df_sum = df[['Recovered_cases', 'Death_cases']].sum()
    labels = ['Sembuh', 'Meninggal']
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(df_sum, labels=labels, autopct='%1.1f%%', colors=['#66bb6a', '#ef5350'])
    ax.set_title('Perbandingan Total Kasus Sembuh vs Meninggal')
    st.pyplot(fig)

# Fungsi untuk menampilkan bar chart kasus sembuh dan meninggal per provinsi
def create_plot_recovery_death_by_province(df):
    df_sorted = df.sort_values(by='Recovered_cases', ascending=False)
    fig, ax = plt.subplots(figsize=(14, 8))
    df_sorted_plot = df_sorted[['Province_name', 'Recovered_cases', 'Death_cases']].set_index('Province_name')
    df_sorted_plot.plot(kind='bar', stacked=True, colormap='Set2', ax=ax)
    ax.set_title('Jumlah Kasus Sembuh dan Meninggal per Provinsi', fontsize=16)
    ax.set_ylabel('Jumlah Kasus')
    ax.set_xlabel('Provinsi')
    st.pyplot(fig)

# Fungsi untuk menampilkan top 5 provinsi dengan kasus tertinggi
def create_top5_province_summary(df):
    st.subheader("Top 5 Provinsi dengan Kasus Tertinggi")
    top5 = df.sort_values(by='Confirmed_cases', ascending=False).head(5)
    st.write(top5.reset_index(drop=True))



# Fungsi untuk menampilkan ringkasan total nasional
def create_national_summary(df):
    st.subheader("Ringkasan Nasional")
    total_konfirmasi = df['Confirmed_cases'].sum()
    total_sembuh = df['Recovered_cases'].sum()
    total_meninggal = df['Death_cases'].sum()
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Kasus Terkonfirmasi", f"{total_konfirmasi:,}")
    col2.metric("Total Sembuh", f"{total_sembuh:,}")
    col3.metric("Total Meninggal", f"{total_meninggal:,}")

# Fungsi untuk menampilkan logo di sidebar
def show_sidebar_logo():
    with st.sidebar:
        st.image('C:/Users/62878/OneDrive/Documents/Pictures/logo covid.png')

# Fungsi untuk filter berdasarkan provinsi
def create_province_filter(df):
    with st.sidebar:
        st.subheader("Filter Data")
        provinsi_list = df['Province_name'].unique().tolist()
        selected_prov = st.selectbox("Pilih Provinsi", ["Semua"] + provinsi_list)
        if selected_prov != "Semua":
            df = df[df['Province_name'] == selected_prov]
    return df

# Aplikasi Streamlit
st.title("Dashboard Analisis COVID-19 Indonesia")

# Tampilkan logo
show_sidebar_logo()

# Load dan filter data
df_raw = create_load_and_clean_data()
df_covid = create_province_filter(df_raw)

# Menampilkan ringkasan nasional
create_national_summary(df_covid)

# Menampilkan statistik deskriptif
create_descriptive_statistics(df_covid)

# Menampilkan visualisasi bar chart
st.subheader("Visualisasi Kasus Terkonfirmasi")
create_plot_confirmed_cases(df_covid)

# Menampilkan visualisasi pie chart
st.subheader("Perbandingan Kasus Sembuh vs Meninggal")
create_plot_recovery_vs_death(df_covid)

# Menampilkan visualisasi bar stacked sembuh vs meninggal per provinsi
st.subheader("Kasus Sembuh & Meninggal per Provinsi")
create_plot_recovery_death_by_province(df_covid)

# Menampilkan top 5 provinsi dengan kasus tertinggi
create_top5_province_summary(df_raw)

st.caption("Copyright (C) XYZ © 2025")
