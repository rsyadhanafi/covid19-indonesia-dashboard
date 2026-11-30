import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def create_load_and_clean_data(df):
    df = pd.read_csv('C:/Users/62878/Downloads/dataset_covid.csv')
    df_clean = df[['Province_name', 'Confirmed_cases', 'Recovered_cases', 'Death_cases']]
    return df_clean

def create_descriptive_statistics(df):
    print("--- Statistik Deskriptif ---")
    print(df.describe())

def create_plot_confirmed_cases(df):
    df_sorted = df.sort_values(by='Confirmed_cases', ascending=False)
    plt.style.use('seaborn-darkgrid')
    plt.figure(figsize=(14, 8))
    sns.barplot(x='Confirmed_cases', y='Province_name', data=df_sorted, palette='coolwarm')
    plt.title('Jumlah Kasus Terkonfirmasi COVID-19 per Provinsi', fontsize=16)
    plt.xlabel('Jumlah Kasus')
    plt.ylabel('Provinsi')
    plt.tight_layout()
    plt.show()

def create_plot_recovery_vs_death(df):
    df_sum = df[['Recovered_cases', 'Death_cases']].sum()
    labels = ['Sembuh', 'Meninggal']
    plt.figure(figsize=(6, 6))
    plt.pie(df_sum, labels=labels, autopct='%1.1f%%', colors=['#66bb6a', '#ef5350'])
    plt.title('Perbandingan Total Kasus Sembuh vs Meninggal')
    plt.tight_layout()
    plt.show()


