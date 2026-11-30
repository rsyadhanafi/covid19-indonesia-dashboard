# Dashboard Analisis COVID-19 Indonesia

Aplikasi web berbasis Streamlit untuk melihat sebaran kasus terkonfirmasi, angka kesembuhan, dan kematian akibat COVID-19 di setiap provinsi di Indonesia.

## Isi & Fitur

- **Filter Provinsi:** Menampilkan data gabungan nasional atau filter spesifik per provinsi lewat *sidebar*.
- **Metrik Utama:** Ringkasan total kasus terkonfirmasi, sembuh, dan meninggal.
- **Statistik Dasar:** Tabel `describe()` untuk mengecek sebaran nilai rata-rata, minimum, maksimum, dan kuartil.
- **Grafik Visualisasi:**
  - *Bar chart* horizontal kasus terkonfirmasi yang diurutkan dari provinsi tertinggi.
  - *Pie chart* rasio total pasien sembuh vs meninggal.
  - *Stacked bar chart* perbandingan sembuh dan meninggal di tiap provinsi.
- **Top 5 Provinsi:** Tabel 5 provinsi dengan akumulasi kasus tertinggi.

## Struktur Folder

```text
├── assets/
│   └── logo_covid.png
├── data/
│   └── dataset_covid.csv
├── notebooks/
│   └── analiscovid.ipynb
├── app.py
├── requirements.txt
└── README.md
```

## Cara Menjalankan
1. Clone Repository:
``git clone [https://github.com/rsyadhanafi/covid19-indonesia-dashboard.git](https://github.com/rsyadhanafi/covid19-indonesia-dashboard.git)
cd covid19-indonesia-dashboard``

2. Install library yang dibutuhkan (pandas, matplotlib, seaborn, streamlit):
``pip install -r requirements.txt``

3. Jalankan Streamlit
``streamlit run app.py``



