"""

Modul services.py
Berisi algoritma searching dan sorting, serta class ManajerObat
untuk mengelola data obat (tambah, edit, hapus, cari, urutkan, hitung total).
"""
from datetime import date, datetime

from medistock import storage
from medistock import validasi

BATAS_STOK = 30 # stok menipis
BATAS_HARI = 60 # masa kadaluarsa

# Searching dan Sorting

def linear_search(daftar, kata_kunci, kolom):
    """Mencari semua obat yang kolomnya mengandung kata kunci (tidak peduli huruf besar/kecil)."""
    hasil = []
    kata_kunci = kata_kunci.lower()
    for index in range(len(daftar)):
        if kata_kunci in str(daftar[index][kolom]).lower():
            hasil.append(daftar[index])
    return hasil


def binary_search(daftar_urut, target, kunci):
    """Mencari posisi target di list yang SUDAH TERURUT. Mengembalikan index, atau -1 kalau tidak ada."""
    indeks_awal = 0
    indeks_akhir = len(daftar_urut) - 1

    while indeks_awal <= indeks_akhir:
        indeks_tengah = (indeks_awal + indeks_akhir) // 2
        nilai_tengah = kunci(daftar_urut[indeks_tengah])
    
        if nilai_tengah == target:
            return indeks_tengah
        elif nilai_tengah < target:
            indeks_awal = indeks_tengah + 1
        else:
            indeks_akhir = indeks_tengah - 1
    return -1


def insertion_sort(daftar, kunci, menurun=False):
    """Mengurutkan list obat dengan Insertion Sort berdasarkan fungsi kunci.
     list asli tidak diubah, hasilnya berupa list baru."""
    data = daftar.copy()

    # lambda untuk menentukan kapan elemen perlu digeser ke kanan
    if menurun:
        perlu_geser = lambda kiri, kanan: kiri < kanan
    else:
        perlu_geser = lambda kiri, kanan: kiri > kanan

    for i in range(1, len(data)):
        item = data[i]
        j = i - 1

        while j >= 0 and perlu_geser(kunci(data[j]), kunci(item)):
            data[j + 1] = data[j]
            j -= 1

        data[j + 1] = item

    return data


def jumlahkan(*angka):
    """Menjumlahkan angka sebanyak apa pun menggunakan *args."""
    total = 0
    for a in angka:
        total += a

    return total

# Class untuk logika data
class ManajerObat:
    """Class untuk mengelola data obat: CRUD, searching, sorting, dan perhitungan total."""

    def __init__(self, nama_file=storage.NAMA_FILE):
        """Memuat data obat dari file saat objek dibuat."""
        self.nama_file = nama_file
        self.daftar_obat = storage.baca_semua(nama_file)


    def cari_index(self, id_obat):
        """Mencari index obat berdasarkan ID. Mengembalikan index, atau -1 kalau tidak ada."""
        for index in range(len(self.daftar_obat)):
            if self.daftar_obat[index]["id"] == id_obat.upper():
                return index
        return -1


    def tambah(self, id_obat, nama, kategori, harga, stok, kadaluarsa):
        """Menambah obat baru setelah divalidasi, lalu menyimpannya ke file."""
        obat = validasi.validasi_obat(id_obat, nama, kategori, harga, stok, kadaluarsa)
        if self.cari_index(obat["id"]) != -1:
            raise ValueError(f"ID {obat['id']} sudah dipakai!")

        self.daftar_obat.append(obat)
        storage.tambah_satu(obat, self.nama_file)
        return obat


    def edit(self, id_obat, **kwargs):
        """Mengubah data obat. Kolom yang diubah dikirim lewat **kwargs,contoh: edit("OB001", harga="6000", stok="100")."""
        index = self.cari_index(id_obat)
        assert index != -1, f"Obat dengan ID {id_obat} tidak ditemukan!"

        data = self.daftar_obat[index].copy()
        for kolom, nilai_baru in kwargs.items():
            if kolom not in data or kolom == "id":
                raise ValueError(f"Kolom {kolom} tidak bisa diubah!")
            data[kolom] = nilai_baru

        obat = validasi.validasi_obat(
            data["id"], str(data["nama"]), str(data["kategori"]),
            str(data["harga"]), str(data["stok"]), str(data["kadaluarsa"])
        )
        self.daftar_obat[index] = obat
        storage.simpan_semua(self.daftar_obat, self.nama_file)
        return obat


    def hapus(self, id_obat):
        """Menghapus obat berdasarkan ID, lalu menyimpan ulang ke file."""
        index = self.cari_index(id_obat)
        assert index != -1, f"Obat dengan ID {id_obat} tidak ditemukan!"

        obat = self.daftar_obat.pop(index)
        storage.simpan_semua(self.daftar_obat, self.nama_file)
        return obat


    def cari(self, kata_kunci, kolom ="nama"):
        """Mencari obat berdasarkan kata kunci pada kolom tertentu (Linear Search)."""
        return linear_search(self.daftar_obat, kata_kunci, kolom)


    def cari_by_id(self, id_obat):
        """Mencari satu obat berdasarkan ID persis (Binary Search). Mengembalikan None kalau tidak ada."""
        data_urut = insertion_sort(self.daftar_obat, kunci=lambda obat: obat["id"])
        index = binary_search(data_urut, id_obat.upper(), kunci=lambda obat: obat["id"])
        if index == -1:
            return None
        return data_urut[index]


    def urutkan(self, kolom="nama", menurun=False):
        """Mengurutkan obat berdasarkan kolom tertentu (Insertion Sort)."""
        return insertion_sort(self.daftar_obat, kunci=lambda obat: obat[kolom], menurun=menurun)


    def total_stok(self):
        """Menghitung total stok semua obat."""
        semua_stok = list(map(lambda obat: obat["stok"], self.daftar_obat))
        return jumlahkan(*semua_stok)


    def total_nilai_inventaris(self):
        """Menghitung total nilai inventaris (harga x stok semua obat) semua obat."""
        semua_nilai = list(map(lambda obat: obat["harga"] * obat["stok"], self.daftar_obat))
        return jumlahkan(*semua_nilai)

    def status_obat(self, obat):
        """Menentukan status stok dan kadaluarsa obat."""
        tanggal = datetime.strptime(obat["kadaluarsa"], validasi.FORMAT_TANGGAL).date()
        sisa_hari = (tanggal - date.today()).days
       
        if sisa_hari < 0:
            return "kadaluarsa"       
        if  sisa_hari <= BATAS_HARI:
            return "mendekati"
        if obat["stok"] <= BATAS_STOK:
            return "menipis"
        return "aman"


if __name__ == "__main__":
    # Uji coba lokal: jalankan dengan  python -m medistock.services
    manajer = ManajerObat()
    print("Jumlah obat:", len(manajer.daftar_obat))
    print("Total stok:", manajer.total_stok())
    print("Total nilai inventaris:", manajer.total_nilai_inventaris())

    print("\nCari 'vitamin':")
    for obat in manajer.cari("vitamin"):
        print("-", obat["id"], obat["nama"])

    print("\nCari ID OB007 (binary search):", manajer.cari_by_id("ob007"))

    print("\n3 obat termurah:")
    for obat in manajer.urutkan(kolom="harga")[:3]:
        print("-", obat["nama"], obat["harga"])
        