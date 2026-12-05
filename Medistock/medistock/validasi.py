""""
Modul validassi.py
Berisi fungsi-fungsi untuk mengecek input data obat.
Kalau input tidak valid, fungsi akan memunculkan error dengan raise ValueError.
"""
from datetime import datetime

NILAI_MINIMAL = 0
FORMAT_TANGGAL = "%Y-%m-%d"

#fungsi pengecek
def validasi_teks(teks, nama_kolom):
    """Mengecek teks tidak boleh kosong dan tidak boleh mengandung koma."""
    teks = teks.strip()
    if teks == "":
        raise ValueError(f"{nama_kolom} tidak boleh kosong!")
    if "," in teks:
        # koma dilarang karena dipakai sebagai pemisah kolom di file
        raise ValueError(f"{nama_kolom} tidak boleh mengandung koma!")
    return teks


def validasi_angka(nilai, nama_kolom):
    """Mengubah input menjadi int dan mengecek tidak boleh negatif."""
    try:
        angka = int(nilai)
    except ValueError:
        raise ValueError(f"{nama_kolom} harus berupa angka bulat!")

    if angka < NILAI_MINIMAL:
        raise ValueError(f"{nama_kolom} tidak boleh negatif!")
    return angka


def validasi_tanggal(tanggal):
    """Mengecek tanggal kadaluarsa harus berformat YYYY-MM-DD."""
    tanggal = tanggal.strip()
    try:
        datetime.strptime(tanggal, FORMAT_TANGGAL)
    except ValueError:
        raise ValueError("Kadaluarsa harus berformat YYYY-MM-DD (contoh: 2026-08-12)")
    return tanggal


#fungsi gabungan
def validasi_obat(id_obat, nama, kategori, harga, stok, kadaluarsa):
    """Mengecek semua input obat sekaligus, lalu mengembalikan data dalam bentuk dictionary."""
    return {
        "id": validasi_teks(id_obat, "ID").upper(),
        "nama": validasi_teks(nama, "Nama"),
        "kategori": validasi_teks(kategori, "Kategori"),
        "harga": validasi_angka(harga, "Harga"),
        "stok": validasi_angka(stok, "Stok"),
        "kadaluarsa": validasi_tanggal(kadaluarsa),
    }

if __name__ == "__main__":
    # Uji coba lokal, hanya jalan kalau file ini dijalankan langsung
    print(validasi_obat("ob016", "Metformin 500mg", "Antidiabetes", "4000", "80", "2026-08-12"))

    try:
        validasi_obat("OB017", "Obat Salah", "Analgesik", "-500", "10", "2027-01-01")
    except ValueError as error:
        print("Error:", error)