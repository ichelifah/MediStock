"""

Modul storage.py
Berisi fungsi untuk membaca dan menyimpan data obat ke file data/obat.csv.
Setiap baris file berisi: id,nama,kategori,harga,stok,kadaluarsa
Semua operasi file menggunakan with open() supaya file otomatis tertutup.
"""

NAMA_FILE = "data/obat.csv"
HEADER = "id,nama,kategori,harga,stok,kadaluarsa\n"

def baris_ke_obat(baris):
    """Mengubah baris string dari file menjadi dictionary obat."""
    kolom = baris.strip().split(",")
    return {
        "id": kolom[0],
        "nama": kolom[1],
        "kategori": kolom[2],
        "harga": int(kolom[3]),
        "stok": int(kolom[4]),
        "kadaluarsa": kolom[5],
    }


def obat_ke_baris(obat):
    """Mengubah dictionary obat menjadi satu baris teks untuk ditulis ke file."""
    return (f"{obat['id']},{obat['nama']},{obat['kategori']},"
            f"{obat['harga']},{obat['stok']},{obat['kadaluarsa']}\n")


def buat_file_baru(nama_file=NAMA_FILE):
    """Membuat file data baru berisi header (mode 'x'). kalau file sudah ada, tidak ditimpa."""
    try:
        with open(nama_file, "x") as file:
            file.write(HEADER)
        print("File data baru berhasil dibuat.")
    except FileExistsError:
        print("File data sudah ada, tidak perlu dibuat ulang.")


def baca_semua(nama_file=NAMA_FILE):
    """Membaca semua data obat dari file (mode 'r'). Mengembalikan list berisi dictionary."""
    daftar_obat = []
    try:
        with open(nama_file, "r") as file:
            semua_baris = file.readlines()

        for baris in semua_baris[1:]:
            if baris.strip() == "":
                continue
            try:
                daftar_obat.append(baris_ke_obat(baris))
            except (ValueError, IndexError):
                print("Baris rusak dilewati:", baris.strip())

    except FileNotFoundError:
        print("File data tidak ditemukan, data dimulai dari kosong.")

    return daftar_obat


def simpan_semua(daftar_obat, nama_file=NAMA_FILE):
    """Menimpa seluruh isi file dengan data terbaru (mode 'w'). Dipakai setelah edit/hapus."""
    with open(nama_file, "w") as file:
        file.write(HEADER)
        for obat in daftar_obat:
            file.write(obat_ke_baris(obat))


def tambah_satu(obat, nama_file=NAMA_FILE):
    """Menambahkan satu data obat di baris paling akhir file (mode 'a')."""
    with open(nama_file, "a") as file:
        file.write(obat_ke_baris(obat))



if __name__ == "__main__":
    # Uji coba lokal: jalankan dari folder Medistock
    data = baca_semua()
    print("Jumlah data:", len(data))
    print("Data pertama:", data[0])
    