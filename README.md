# 📐 GeoCalc Pro

Kalkulator luas dan keliling bangun datar berbasis web, dibuat dengan Python dan Streamlit.

## Tujuan
Membantu pengguna menghitung luas dan keliling sekaligus memahami langkah perhitungannya.

## Fitur
- Kalkulator persegi, lingkaran, segitiga, dan trapesium
- Rumus dan langkah perhitungan
- Sketsa bangun datar (SVG, tidak berskala)
- Validasi input
- Riwayat perhitungan per sesi dan unduh CSV

## Teknologi
Python, Streamlit, Git, GitHub, Streamlit Community Cloud

## Rumus

| Bangun | Luas | Keliling |
|---|---|---|
| Persegi | s × s | 4 × s |
| Lingkaran | π × r² | 2 × π × r |
| Segitiga | √(s(s−a)(s−b)(s−c)), s = (a+b+c)/2 | a + b + c |
| Trapesium | ½ × (a + b) × t | a + b + c + d |

## Instalasi (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Jika aktivasi ditolak karena execution policy, jalankan perintah berikut lalu aktifkan lagi:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## Menjalankan Aplikasi

```powershell
python -m streamlit run app.py
```

Buka http://localhost:8501 di browser.

## Struktur Folder

```text
GeoCalc-Pro/
├── app.py              # logika perhitungan dan tampilan
├── requirements.txt    # daftar library
└── README.md           # dokumentasi
```

## Link Demo
_Isi setelah deployment._

## Screenshot
_Tambahkan screenshot aplikasi di sini._
