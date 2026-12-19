# Proyeksi Pertumbuhan Portofolio Saham

Membandingkan perpangkatan iteratif (Θ(n)) dan rekursif/fast exponentiation (Θ(log n)) untuk menghitung V(n) = V₀ × (1 + r)ⁿ.

## Biodata Kelompok

| Nama | NIM | Kelas |
| --- | --- | --- |
| Iman Abdi Ilahi | 103012530045 | IF-49-06 |
| Fauzan Nur Abdillah | 103012500349 | IF-49-06 |
| Muhammad Andhika Bagaskoro | 103012500044 | IF-49-06 |

## Panduan Instalasi

Butuh Python terpasang (`python --version`).

```
git clone https://github.com/imanabdi999/proyeksipertumbuhanportosaham.git
cd proyeksipertumbuhanportosaham
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Browser akan terbuka di `http://localhost:8501`.

Data harga saham ada di folder `stocks/` (satu file per saham, dari [Kaggle Stock Market Dataset](https://www.kaggle.com/datasets/jacksoncrow/stock-market-dataset)), dan daftar ticker ada di `symbols_valid_meta.csv`. Pastikan keduanya ada sebelum menjalankan aplikasi.
