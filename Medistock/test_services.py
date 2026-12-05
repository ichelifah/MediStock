"""
File test_services.py
Unit test untuk logika data aplikasi Medistock (terpisah dari UI).
Jalankan dari folder Medistock dengan perintah: python test_services.py
"""

import os
import unittest

from datetime import date, timedelta
from medistock import storage
from medistock.services import ManajerObat

FILE_TEST = "data/obat_test.csv"


class TestManajerObat(unittest.TestCase):
    """Kumpulan test case untuk class ManajerObat"""
    def setUp(self):
        """Test fixture: membuat file data khusus test sebelum setiap test dijalankan."""
        data_awal = [
            {"id": "OB001", "nama": "Paracetamol 500mg", "kategori": "Analgesik",
                "harga": 5000, "stok": 120, "kadaluarsa": "2027-08-01"},
            {"id": "OB002", "nama": "Vitamin C 500mg", "kategori": "Vitamin",
                "harga": 3000, "stok": 200, "kadaluarsa": "2028-02-28"},
            {"id": "OB003", "nama": "Amoxicillin 500mg", "kategori": "Antibiotik",
                "harga": 12000, "stok": 60, "kadaluarsa": "2027-03-15"},
        ]
        storage.simpan_semua(data_awal, FILE_TEST)
        self.manajer = ManajerObat(FILE_TEST)


    def tearDown(self):
        """Test fixture: menghapus file test setelah setiap test selesai."""
        if os.path.exists (FILE_TEST):
            os.remove(FILE_TEST)

    # test fixture
    def test_tambah_obat_valid(self):
        """Menambah obat valid harus menambah jumlah data menjadi 4."""
        self.manajer.tambah("OB004", "Cetirizine 10mg", "Antihistamin", "7000", "40", "2027-06-10")
        self.assertEqual(len(self.manajer.daftar_obat), 4)

    def test_tambah_harga_negatif(self):
        """Menambah obat dengan harga negatif harus memunculkan ValueError."""
        with self.assertRaises(ValueError):
            self.manajer.tambah("OB005", "Obat Salah", "Analgesik", "-500", "10", "2027-01-01")

    def test_cari_ditemukan(self):
        """Linear search kata 'vitamin' harus menemukan 1 obat, yaitu OB002."""
        hasil = self.manajer.cari("vitamin")
        self.assertEqual(len(hasil), 1)
        self.assertEqual(hasil[0]["id"], "OB002")

    def test_cari_tidak_ditemukan(self):
        """Linear search kata yang tidak ada harus mengembalikan list kosong."""
        hasil = self.manajer.cari("insulin")
        self.assertEqual(hasil, [])

    def test_cari_by_id(self):
        """Binary search ID 'ob003' (huruf kecil) harus menemukan Amoxicillin."""
        obat = self.manajer.cari_by_id("ob003")
        self.assertEqual(obat["nama"], "Amoxicillin 500mg")

    def test_urutkan_harga(self):
        """Insertion sort berdasarkan harga harus menghasilkan urutan termurah ke termahal."""
        hasil = self.manajer.urutkan(kolom="harga")
        daftar_harga = list(map(lambda obat: obat["harga"], hasil))
        self.assertEqual(daftar_harga, [3000, 5000, 12000])

    def test_total_stok(self):
        """Total stok (pakai *args) harus 120 + 200 + 60 = 380."""
        self.assertEqual(self.manajer.total_stok(), 380)

    def test_status_obat(self):
        """Status obat harus sesuai sisa hari kadaluarsa dan jumlah stok."""
        hari_ini = date.today()
        lewat = {"stok": 100, "kadaluarsa": str(hari_ini - timedelta(days=1))}
        dekat ={"stok": 100, "kadaluarsa": str(hari_ini + timedelta(days=30))}
        menipis = {"stok": 10, "kadaluarsa": str(hari_ini + timedelta(days=365))}
        aman = {"stok": 100, "kadaluarsa": str(hari_ini + timedelta(days=365))}
        
        self.assertEqual(self.manajer.status_obat(lewat), "kadaluarsa")
        self.assertEqual(self.manajer.status_obat(dekat), "mendekati")
        self.assertEqual(self.manajer.status_obat(menipis),"menipis")
        self.assertEqual(self.manajer.status_obat(aman), "aman")
# uji test
if __name__ == "__main__":
    unittest.main()
