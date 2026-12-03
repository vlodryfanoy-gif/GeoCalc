"""GeoCalc Pro - Kalkulator luas dan keliling bangun datar."""

import base64
import csv
import io
import math

import streamlit as st

MAKS = 1_000_000  # batas input agar hasil tetap masuk akal


# ============================================================
# 1. LOGIKA MATEMATIKA (tidak berhubungan dengan tampilan)
# ============================================================
def cek_positif(*nilai):
    """Semua nilai harus lebih besar dari nol."""
    if any(not math.isfinite(n) or n <= 0 for n in nilai):
        raise ValueError("Semua nilai harus lebih besar dari nol.")


def hitung_persegi(sisi):
    cek_positif(sisi)
    return sisi * sisi, 4 * sisi


def hitung_lingkaran(r):
    cek_positif(r)
    return math.pi * r**2, 2 * math.pi * r


def hitung_segitiga(a, b, c):
    cek_positif(a, b, c)
    if a + b <= c or a + c <= b or b + c <= a:
        raise ValueError(
            "Bukan segitiga: jumlah dua sisi harus lebih besar dari sisi ketiga."
        )
    s = (a + b + c) / 2
    luas = math.sqrt(s * (s - a) * (s - b) * (s - c))
    return luas, a + b + c


def hitung_trapesium(a, b, c, d, t):
    cek_positif(a, b, c, d, t)
    if c < t or d < t:
        raise ValueError("Sisi miring tidak boleh lebih pendek dari tinggi.")
    # Proyeksi mendatar sisi miring harus cocok dengan selisih sisi sejajar
    x = math.sqrt(c**2 - t**2)
    y = math.sqrt(d**2 - t**2)
    toleransi = 0.01 * max(a, b, c, d)  # memaklumi pembulatan input
    selisih = abs(b - a)
    if min(abs(x + y - selisih), abs(abs(x - y) - selisih)) > toleransi:
        raise ValueError(
            "Ukuran a, b, c, d, dan t tidak bisa membentuk trapesium. "
            "Contoh yang benar: a=6, b=12, c=5, d=5, t=4."
        )
    return 0.5 * (a + b) * t, a + b + c + d


# ============================================================
# 2. VISUALISASI (SVG sketsa, tidak berskala)
# ============================================================
def teks(x, y, isi):
    return (
        f'<text x="{x}" y="{y}" text-anchor="middle" font-family="sans-serif" '
        f'font-size="15" fill="#0b1f4d">{isi}</text>'
    )


def garis_putus(x1, y1, x2, y2):
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#7c3aed" '
        'stroke-width="2" stroke-dasharray="6 4"/>'
    )


def gambar(bangun):
    gaya = 'fill="#dbe4ff" stroke="#4f46e5" stroke-width="3"'
    if bangun == "Persegi":
        isi = (
            f'<rect x="90" y="30" width="140" height="140" {gaya}/>'
            + teks(160, 192, "sisi")
            + teks(62, 105, "sisi")
        )
    elif bangun == "Lingkaran":
        isi = (
            f'<circle cx="160" cy="105" r="80" {gaya}/>'
            + garis_putus(160, 105, 240, 105)
            + '<circle cx="160" cy="105" r="4" fill="#0b1f4d"/>'
            + teks(200, 96, "r")
        )
    elif bangun == "Segitiga":
        isi = (
            f'<polygon points="50,170 270,170 190,35" {gaya}/>'
            + teks(160, 192, "A")
            + teks(248, 100, "B")
            + teks(104, 95, "C")
        )
    else:  # Trapesium
        isi = (
            f'<polygon points="100,40 220,40 280,170 40,170" {gaya}/>'
            + garis_putus(100, 40, 100, 170)
            + teks(160, 28, "a (atas)")
            + teks(160, 192, "b (bawah)")
            + teks(48, 105, "c")
            + teks(272, 105, "d")
            + teks(116, 110, "t")
        )
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 210">'
        f"{isi}</svg>"
    )
    data = base64.b64encode(svg.encode()).decode()
    st.markdown(
        f'<div class="kartu"><img alt="Sketsa {bangun}" '
        f'src="data:image/svg+xml;base64,{data}" '
        'style="width:100%;max-width:360px"></div>',
        unsafe_allow_html=True,
    )


# ============================================================
# 3. TAMPILAN
# ============================================================
def pasang_gaya():
    st.markdown(
        """
        <style>
        [data-testid="stSidebar"] { background: #0b1f4d; }
        [data-testid="stSidebar"] * { color: #ffffff; }
        .hero {
            background: linear-gradient(120deg, #0b1f4d, #4f46e5);
            color: #ffffff; padding: 1.5rem; border-radius: 16px;
            margin-bottom: 1rem;
        }
        .hero h1 { color: #ffffff; margin: 0; padding: 0; }
        .kartu {
            background: #ffffff; color: #0b1f4d; padding: 1rem;
            border: 1px solid #dbe4ff; border-radius: 14px;
            text-align: center; margin-bottom: 1rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def judul(teks_judul, deskripsi):
    st.markdown(
        f'<div class="hero"><h1>{teks_judul}</h1><div>{deskripsi}</div></div>',
        unsafe_allow_html=True,
    )


def angka(n):
    """Format angka: maksimal 4 desimal, tanpa nol berlebih."""
    if 0 < abs(n) < 0.0001:
        return f"{n:.4g}"
    return f"{n:.4f}".rstrip("0").rstrip(".")


def halaman_dashboard():
    judul("GeoCalc Pro", "Kalkulator luas dan keliling bangun datar.")
    st.write("Pilih bangun datar melalui menu di sidebar.")
    info = [
        ("Persegi", "Empat sisi sama panjang."),
        ("Lingkaran", "Dihitung dari jari-jari."),
        ("Segitiga", "Luas dengan rumus Heron."),
        ("Trapesium", "Memiliki sepasang sisi sejajar."),
    ]
    kolom = st.columns(2)
    for i, (nama, ket) in enumerate(info):
        kolom[i % 2].markdown(
            f'<div class="kartu"><h3 style="color:#0b1f4d">{nama}</h3>{ket}</div>',
            unsafe_allow_html=True,
        )


# Daftar input tiap bangun: (label, nilai awal)
INPUT = {
    "Persegi": [("Panjang sisi", 5)],
    "Lingkaran": [("Jari-jari (r)", 7)],
    "Segitiga": [("Sisi A", 3), ("Sisi B", 4), ("Sisi C", 5)],
    "Trapesium": [
        ("Sisi atas (a)", 6),
        ("Sisi bawah (b)", 12),
        ("Sisi miring kiri (c)", 5),
        ("Sisi miring kanan (d)", 5),
        ("Tinggi (t)", 4),
    ],
}

FUNGSI = {
    "Persegi": hitung_persegi,
    "Lingkaran": hitung_lingkaran,
    "Segitiga": hitung_segitiga,
    "Trapesium": hitung_trapesium,
}


def tampilkan_langkah(bangun, nilai, luas, keliling):
    v = [angka(n) for n in nilai]
    st.subheader("Rumus dan langkah perhitungan")
    if bangun == "Persegi":
        st.write(f"**Luas** = sisi × sisi = {v[0]} × {v[0]} = {angka(luas)}")
        st.write(f"**Keliling** = 4 × sisi = 4 × {v[0]} = {angka(keliling)}")
    elif bangun == "Lingkaran":
        st.write(f"**π** (math.pi) = {math.pi}")
        st.write(f"**Luas** = π × r² = π × {v[0]}² = {angka(luas)}")
        st.write(f"**Keliling** = 2 × π × r = 2 × π × {v[0]} = {angka(keliling)}")
    elif bangun == "Segitiga":
        a, b, c = v
        s = sum(nilai) / 2
        sa, sb, sc = (angka(s - n) for n in nilai)
        st.write(f"**s** = (a + b + c) / 2 = ({a} + {b} + {c}) / 2 = {angka(s)}")
        st.write("**Luas (Heron)** = √(s × (s−a) × (s−b) × (s−c))")
        st.write(f"= √({angka(s)} × {sa} × {sb} × {sc}) = {angka(luas)}")
        st.write(f"**Keliling** = a + b + c = {a} + {b} + {c} = {angka(keliling)}")
    else:
        a, b, c, d, t = v
        st.write(f"**Luas** = ½ × (a + b) × t = ½ × ({a} + {b}) × {t} = {angka(luas)}")
        st.write(
            f"**Keliling** = a + b + c + d = {a} + {b} + {c} + {d} = {angka(keliling)}"
        )


def halaman_kalkulator(bangun):
    judul(f"Kalkulator {bangun}", "Masukkan ukuran, lalu tekan Hitung.")
    gambar(bangun)

    with st.form(f"form_{bangun}"):
        nilai = [
            st.number_input(
                label,
                min_value=0,
                max_value=MAKS,
                value=awal,
                step=1,
                format="%d",
            )
            for label, awal in INPUT[bangun]
        ]
        ditekan = st.form_submit_button("Hitung", type="primary")

    if not ditekan:
        return

    try:
        luas, keliling = FUNGSI[bangun](*nilai)
    except ValueError as error:
        st.error(str(error))
        return

    kiri, kanan = st.columns(2)
    kiri.metric("Luas (satuan²)", angka(luas), border=True)
    kanan.metric("Keliling (satuan)", angka(keliling), border=True)
    tampilkan_langkah(bangun, nilai, luas, keliling)

    st.session_state.riwayat.append(
        {
            "Bangun": bangun,
            "Input": ", ".join(
                f"{label}={angka(n)}" for (label, _), n in zip(INPUT[bangun], nilai)
            ),
            "Luas": angka(luas),
            "Keliling": angka(keliling),
        }
    )


def hapus_riwayat():
    st.session_state.riwayat = []


def buat_csv(riwayat):
    berkas = io.StringIO()
    penulis = csv.DictWriter(berkas, fieldnames=["Bangun", "Input", "Luas", "Keliling"])
    penulis.writeheader()
    penulis.writerows(riwayat)
    return berkas.getvalue().encode("utf-8-sig")  # agar rapi dibuka di Excel


def halaman_riwayat():
    judul("Riwayat Perhitungan", "Tersimpan selama sesi browser masih aktif.")
    riwayat = st.session_state.riwayat
    if not riwayat:
        st.info("Belum ada riwayat perhitungan.")
        return
    st.dataframe(riwayat, hide_index=True)
    st.download_button(
        "Unduh CSV", buat_csv(riwayat), "riwayat_geocalc.csv", "text/csv"
    )
    st.button("Hapus riwayat", on_click=hapus_riwayat)


def main():
    st.set_page_config(page_title="GeoCalc Pro", page_icon="📐", layout="centered")
    pasang_gaya()
    st.session_state.setdefault("riwayat", [])

    st.sidebar.title("📐 GeoCalc Pro")
    menu = st.sidebar.radio("Menu", ["Dashboard", *INPUT, "Riwayat"])

    if menu == "Dashboard":
        halaman_dashboard()
    elif menu == "Riwayat":
        halaman_riwayat()
    else:
        halaman_kalkulator(menu)


if __name__ == "__main__":
    main()
