import timeit
from pathlib import Path

import pandas as pd
import streamlit as st

from algoritma import pangkat_iteratif, pangkat_rekursif

FOLDER = Path(__file__).parent
ALGORITMA = {"Iteratif": pangkat_iteratif, "Rekursif": pangkat_rekursif}
MAKS_N = 100_000
PENGULANGAN = 100  # tiap pengukuran diulang lalu dirata-rata


# Rata-rata return harian (geometrik) dari kolom Adj Close
def hitung_return(file_csv):
    data = pd.read_csv(file_csv).sort_values("Date")
    harga = data["Adj Close"].dropna()
    return float((harga.iloc[-1] / harga.iloc[0]) ** (1 / (len(harga) - 1)) - 1)


# Waktu rata-rata satu kali pemanggilan, dalam mikrodetik
def ukur_waktu(fungsi, x, n):
    total = timeit.timeit(lambda: fungsi(x, n), number=PENGULANGAN)
    return total / PENGULANGAN * 1_000_000


# ---------- 1. Antarmuka utama dan data saham ----------
st.title("Proyeksi Pertumbuhan Portofolio")

meta = pd.read_csv(FOLDER / "symbols_valid_meta.csv", keep_default_na=False)
nama_saham = dict(zip(meta["Symbol"], meta["Security Name"]))
daftar_ticker = sorted(f.stem for f in (FOLDER / "stocks").glob("*.csv"))
if not daftar_ticker:
    st.error("Belum ada data. Taruh file seperti AAPL.csv di folder stocks.")
    st.stop()

ticker = st.selectbox("Saham", daftar_ticker,
                      format_func=lambda t: f"{t}: {nama_saham.get(t, '')}")
r = hitung_return(FOLDER / "stocks" / f"{ticker}.csv")
st.write(f"Rata-rata return harian: **{r:.4%}**")
modal = st.number_input("Modal awal (USD)", min_value=0.0, value=10_000.0)

# ---------- 2. Pilihan algoritma dan ukuran input ----------
dipilih = st.multiselect("Algoritma", list(ALGORITMA), default=list(ALGORITMA))
teks_n = st.text_input("Ukuran input n (jumlah hari), pisahkan dengan koma",
                       "1, 10, 20, 100, 1000, 1023, 1024, 8191, 8192, 10000")

if st.button("Jalankan"):
    try:
        daftar_n = sorted({int(teks) for teks in teks_n.split(",")})
    except ValueError:
        daftar_n = []
    if not dipilih or not daftar_n or daftar_n[0] < 0 or daftar_n[-1] > MAKS_N:
        st.error(f"Pilih algoritma dan isi n dengan angka 0 sampai {MAKS_N}.")
        st.stop()

    # ---------- 3. Tabel running time ----------
    baris = []
    for n in daftar_n:
        data = {"n": n}
        for nama in dipilih:
            data[nama] = ukur_waktu(ALGORITMA[nama], 1 + r, n)
        # Proyeksi: modal x (1 + r) pangkat n
        data["Nilai proyeksi (USD)"] = modal * ALGORITMA[dipilih[0]](1 + r, n)
        baris.append(data)
    tabel = pd.DataFrame(baris).set_index("n")

    st.subheader("Running time (mikrodetik)")
    st.dataframe(tabel)

    # ---------- 4. Grafik running time ----------
    st.subheader("Grafik running time")
    st.line_chart(tabel[dipilih], x_label="n", y_label="mikrodetik")