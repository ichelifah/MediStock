"""
Modul ui.py
Berisi class AplikasiMedistock untuk tampilan (UI) aplikasi Medistock memakai tkinter.
UI tidak mengolah data sendiri, semua logika dipanggil dari class ManajerObat.
"""

import tkinter as tk
from tkinter import ttk, messagebox

from medistock.services import ManajerObat

KOLOM = ("id", "nama", "kategori", "harga", "stok", "kadaluarsa")
JUDUL_KOLOM = {
   
    "id": "ID",
    "nama": "Nama",
    "kategori": "Kategori",
    "harga": "Harga",
    "stok": "Stok",
    "kadaluarsa": "Kadaluarsa (YYYY-MM-DD)",
}

KOLOM_TABEL = KOLOM + ("status",)
    
TEKS_STATUS ={
    "kadaluarsa": "Kadaluarsa",
    "mendekati" : "Mendekati kadaluarsa",
    "menipis" : "Stok menipis",
    "aman" : "Aman",
}
 
WARNA_UTAMA = "#2563A8"
WARNA_UTAMA_GELAP = "#1D4F8C"
WARNA_LATAR = "#F3F4F6"
WARNA_KARTU = "#FFFFFF"
WARNA_GARIS = "#B9C9DD"
WARNA_TEKS = "#1F2A3A"
WARNA_TEKS_REDUP = "#4A5F7A"
WARNA_MERAH = "#A32D2D"
WARNA_BARIS_BELANG = "#E6EEF8"
WARNA_STOK_MENIPIS = "#FFD680"
WARNA_KADALUARSA = "#F7C1C1"
WARNA_MENDEKATI ="#FFF1A6"

FONT = "Segoe UI"

def format_rupiah(angka):
    """Mengubah angka menjadi teks rupiah, contoh 15000 menjadi Rp15.000."""
    return "Rp" + f"{angka:,}".replace(",", ".")


class AplikasiMedistock:
    """Class untuk tampilan aplikasi Medistock: menu, form input, pencarian, tabel, dan total."""

    def __init__(self, root):
        """Menyiapkan jendela utama, objek ManajerObat, dan semua komponen UI."""
        self.root = root
        self.root.title("Medistock - Manajemen stok Obat Apotek")
        self.root.geometry("1000x700")
        self.root.configure(bg=WARNA_LATAR)

        self.manajer = ManajerObat()
        self.input = {} # menyimpan kotak input, kuncinya nama kolom

        self.atur_style()
        
        self.buat_menu()
        self.buat_form()
        self.buat_pencarian()
        self.buat_tabel()
        self.buat_label_total()
        self.tampilkan_data(self.manajer.daftar_obat)

    # Bagian 1: Menu

    def atur_style(self):
        """Mengatur style untuk widget ttk."""
        style = ttk.Style()
        style.theme_use("clam")
        
        style.configure(".", font=(FONT, 10), background=WARNA_LATAR, foreground=WARNA_TEKS)
        style.configure("TEntry", fieldbackground=WARNA_KARTU, bordercolor=WARNA_GARIS,
                        lightcolor=WARNA_GARIS, padding=4)
        style.configure("TCombobox", fieldbackground=WARNA_KARTU, background=WARNA_KARTU,
                        bordercolor=WARNA_GARIS, lightcolor=WARNA_GARIS, arrowcolor=WARNA_TEKS_REDUP, 
                        padding=4)
        style.map("TCombobox", fieldbackground=[("readonly", WARNA_KARTU)])
        
        #TABEL
        style.configure("Treeview", background=WARNA_KARTU, fieldbackground=WARNA_KARTU, 
                        foreground=WARNA_TEKS, rowheight=28, bordercolor=WARNA_GARIS, borderwidth=0)
        style.map("Treeview", background=[("selected", WARNA_UTAMA)],
                  foreground=[("selected", "white")])
        style.configure("Treeview.Heading", background=WARNA_UTAMA, foreground="white", 
                        font=(FONT, 10, "bold"), relief="flat", padding=6)
        style.map("Treeview.Heading", background=[("active", WARNA_UTAMA_GELAP)])

    def buat_menu(self):
        """Membuat menu bar berisi menu File dan bantuan."""
        menubar = tk.Menu(self.root)

        menu_file = tk.Menu(menubar, tearoff=0)
        menu_file.add_command(label="Muat ulang Data", command=self.muat_ulang)
        menu_file.add_separator()
        menu_file.add_command(label="Keluar", command=self.root.quit)
        menubar.add_cascade(label="File", menu=menu_file)

        menu_bantuan = tk.Menu(menubar, tearoff=0)
        menu_bantuan.add_command(label="Tentang", command=self.tampilkan_tentang)
        menubar.add_cascade(label="Bantuan", menu=menu_bantuan)

        self.root.config(menu=menubar)


    def muat_ulang(self):
        """Membaca ulang data dari file lalu menampilkannya di tabel."""
        self.manajer = ManajerObat()
        self.tampilkan_data(self.manajer.daftar_obat)


    def tampilkan_tentang(self):
        """Menampilkan informasi singkat tentang aplikasi."""
        messagebox.showinfo("Tentang", "Medistock\nAplikasi manajemen stok obat apotek.")


    #Bagian 2: Tabel data dan total
    def buat_tabel(self):
        """Membuat tabel (Treeview) untuk menampilkan data obat."""
        frame = ttk.Frame(self.root)
        frame.pack(fill="both", expand=True, padx=10,pady=5)

        self.tabel = ttk.Treeview(frame, columns=KOLOM_TABEL, show="headings")
        lebar = {"id": 60, "nama": 200, "kategori": 120, "harga": 90, "stok": 60, 
                 "kadaluarsa": 100, "status":160}
        posisi = {"id": "w", "nama": "w", "kategori": "w",
                  "harga": "e", "stok": "center", "kadaluarsa": "center", "status": "w"}
        for kolom in KOLOM_TABEL:
            if kolom == "status":
                judul = "Status"
            else:
                judul = JUDUL_KOLOM[kolom].replace(" (YYYY-MM-DD)", "")
            self.tabel.heading(kolom, text=judul, anchor=posisi[kolom])
            self.tabel.column(kolom, width=lebar[kolom], anchor=posisi[kolom])

        self.tabel.tag_configure("belang", background=WARNA_BARIS_BELANG)
        self.tabel.tag_configure("menipis", background=WARNA_STOK_MENIPIS)
        self.tabel.tag_configure("kadaluarsa", background=WARNA_KADALUARSA)
        self.tabel.tag_configure("mendekati", background=WARNA_MENDEKATI)
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=self.tabel.yview)
        self.tabel.configure(yscrollcommand=scrollbar.set)
        self.tabel.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")


        # kalo satu baris diklik, datany disalin ke form
        self.tabel.bind("<<TreeviewSelect>>", self.pilih_baris)


    def tampilkan_data(self, daftar_obat):
        """Mengosongkan tabel lalu mengisinya dengan daftar obat yang diberikan."""
        for baris in self.tabel.get_children():
            self.tabel.delete(baris)

        for nomor in range(len(daftar_obat)):
            obat = daftar_obat[nomor]
            status = self.manajer.status_obat(obat)
            self.tabel.insert("", "end", tags=(self.tag_baris(status, nomor),), values=(
                obat["id"], obat["nama"], obat["kategori"],
                format_rupiah(obat["harga"]), obat["stok"], obat["kadaluarsa"],
                TEKS_STATUS[status]
            ))

        self.perbarui_total()
        self.input["kategori"].config(values=self.daftar_kategori())

    def tag_baris(self, status, nomor):
        """Memilih warna baris : merah kalau kadaluarsa dekat, kuning kalau stok menipis, sisanya belang."""
        if status != "aman":
            return status
        if nomor % 2 == 1:
            return "belang"
        return "biasa"


    def pilih_baris(self, event):
        """Menyalin data dari baris tabel yang diklik ke kotak input."""
        terpilih = self.tabel.selection()
        if not terpilih:
            return

        id_obat = self.tabel.item(terpilih[0], "values")[0]
        obat = self.manajer.daftar_obat[self.manajer.cari_index(id_obat)]
        self.bersihkan_form()
        for kolom in KOLOM:
            self.input[kolom].insert(0, obat[kolom])


    def buat_label_total(self):
        """Membuat label untuk menampilkan total stok dan nilai inventaris."""
        frame = ttk.Frame(self.root)
        frame.pack(fill="x", padx=10, pady=(0, 10))
       
        self.label_total = ttk.Label(frame, font=("Arial", 11, "bold"))
        self.label_total.pack(side="left")
    
        keterangan =[
            (WARNA_KARTU, "Aman"),
            (WARNA_STOK_MENIPIS, "Stok menipis"),
            (WARNA_MENDEKATI, " Mendekati kadaluarsa"),
            (WARNA_KADALUARSA, "Kadaluarsa"),
        ]
        for warna, teks in keterangan:
            ttk.Label(frame, text=teks + "    ").pack(side="right")
            tk.Label(frame, bg=warna, width=2, relief="solid", borderwidth=1).pack(side="right", padx=(0, 4))

    def perbarui_total(self):
        """Menghitung ulang total stok dan nilai inventaris, lalu menampilkannya."""
        total_stok = self.manajer.total_stok()
        total_nilai = self.manajer.total_nilai_inventaris()
        self.label_total.config(
            text=f"Total stok: {total_stok}    |    Nilai inventaris: {format_rupiah(total_nilai)}"
        )

    # Bagian 3: Form input dan tombol

    def buat_form(self):
        """Membuat 6 kotak input data obat dan tombol Tambah, Edit, Hapus, Bersihkan."""
        frame = ttk.LabelFrame(self.root, text="Data Obat", padding=10)
        frame.pack(fill="x", padx=10, pady=5)

        # 6 kolom input disusun 2 baris x 3 kolom
        for i in range(len(KOLOM)):
            kolom = KOLOM[i]
            baris = i // 3
            posisi = ( i % 3) * 2
            ttk.Label(frame, text=JUDUL_KOLOM[kolom]).grid(row=baris, column=posisi, sticky="w", padx=5, pady=3)
            if kolom == "kategori":
                # dropdown: bisa pilih kategori yang sudah ada, atau ketik kategori baru
                kotak = ttk.Combobox(frame, values=self.daftar_kategori(), width=20)
            else:
                kotak = ttk.Entry(frame, width=22)
            kotak.grid(row=baris, column=posisi + 1, padx=5, pady=3)
            self.input[kolom] = kotak

        frame_tombol = ttk.Frame(frame)
        frame_tombol.grid(row=2, column=0, columnspan=6, pady=(8, 0))
        ttk.Button(frame_tombol, text="Tambah", command=self.tambah_obat).pack(side="left", padx=5)
        ttk.Button(frame_tombol, text="Edit", command=self.edit_obat).pack(side="left", padx=5)
        ttk.Button(frame_tombol, text="Hapus", command=self.hapus_obat).pack(side="left", padx=5)
        ttk.Button(frame_tombol, text="Bersihkan", command=self.bersihkan_form).pack(side="left", padx=5)


    def daftar_kategori(self):
        """Mengumpulkan semua kategori yang sudah ada di data, tanpa duplikat dan urut abjad."""
        kategori = []
        for obat in self.manajer.daftar_obat:
            if obat["kategori"] not in kategori:
                kategori.append(obat["kategori"])
        kategori.sort()
        return kategori


    def ambil_input(self):
        """Mengambil isi semua kotak input dalam bentuk dictionary."""
        data = {}
        for kolom in KOLOM:
            data[kolom] = self.input[kolom].get()
        return data


    def bersihkan_form(self):
        """Mengosongkan semua kotak input."""
        for kolom in KOLOM:
            self.input[kolom].delete(0, tk.END)


    def tambah_obat(self):
        """Menambah obat dari isi form. Kalau input salah, tampilkan pesan error."""
        data = self.ambil_input()
        try:
            obat = self.manajer.tambah(data["id"], data["nama"], data["kategori"],
                                        data["harga"], data["stok"], data["kadaluarsa"])
        except ValueError as error:
            messagebox.showerror("Gagal Menambah", str(error))
            return

        messagebox.showinfo("Berhasil", f"Obat {obat['nama']} berhasil ditambahkan.")
        self.bersihkan_form()
        self.tampilkan_data(self.manajer.daftar_obat)


    def edit_obat(self):
        """Mengubah obat berdasarkan ID di form. Kolom lain dikirim lewat **kwargs."""
        data = self.ambil_input()
        id_obat = data.pop("id")
        try:
            self.manajer.edit(id_obat, **data)
        except(ValueError, AssertionError) as error:
            messagebox.showerror("Gagal Mengedit", str(error))
            return

        messagebox.showinfo("Berhasil", f"obat {id_obat.upper()} berhasil diubah.")
        self.bersihkan_form()
        self.tampilkan_data(self.manajer.daftar_obat)


    def hapus_obat(self):
        """Menghapus obat berdasarkan ID di form setelah dikonfirmasi."""
        id_obat = self.input["id"].get().strip()
        if id_obat == "":
            messagebox.showwarning("Peringatan", "Pilih obat di tabel atau isi ID Obat terlebih dahulu.")
            return

        if not messagebox.askyesno("Konfirmasi", f"Yakin hapus obat {id_obat.upper()}?"):
            return

        try:
            self.manajer.hapus(id_obat)
        except AssertionError as error:
            messagebox.showerror("Gagal Menghapus", str(error))
            return

        self.bersihkan_form()
        self.tampilkan_data(self.manajer.daftar_obat)

    # Bagian 4: Pencarian dan pengurutan
    def buat_pencarian(self):
        """Membuat kotak pencarian dan pilihan pengurutan."""
        frame = ttk.LabelFrame(self.root, text="Cari dan Urutkan", padding=10)
        frame.pack(fill="x", padx=10, pady=5)

        # baris pertama: pencarian
        baris_cari = ttk.Frame(frame)
        baris_cari.pack(fill="x", pady=2)
        ttk.Label(baris_cari, text="Cari", width=8).pack(side="left")
        self.kotak_cari = ttk.Entry(baris_cari, width=25)
        self.kotak_cari.pack(side="left", padx=5)
        ttk.Label(baris_cari, text="di kolom").pack(side="left")
        self.pilihan_cari = ttk.Combobox(baris_cari, values=["nama", "id", "kategori"], state="readonly", width=12)
        self.pilihan_cari.current(0)
        self.pilihan_cari.pack(side="left", padx=5)
        ttk.Button(baris_cari, text="Cari", command=self.cari_obat).pack(side="left", padx=5)
        ttk.Button(baris_cari, text="Reset", command=self.reset_tampilan).pack(side="left", padx=5)

        
        # baris kedua: pengurutan
        baris_urut = ttk.Frame(frame)
        baris_urut.pack(fill="x", pady=2)
        ttk.Label(baris_urut, text="Urutkan", width=8).pack(side="left")
        self.pilihan_urut = ttk.Combobox(baris_urut, values=list(KOLOM), state="readonly", width=12)
        self.pilihan_urut.current(3)  # default: harga
        self.pilihan_urut.pack(side="left", padx=5)
        self.pilihan_arah = ttk.Combobox(baris_urut, values=["Naik", "Turun"], state="readonly", width=8)
        self.pilihan_arah.current(0)
        self.pilihan_arah.pack(side="left", padx=5)
        ttk.Button(baris_urut, text="Urutkan", command=self.urutkan_obat).pack(side="left", padx=5)


    def cari_obat(self):
        """Mencari obat. Kolom id pakai binary search, kolom lain pakai linear search."""
        kata_kunci = self.kotak_cari.get().strip()
        kolom = self.pilihan_cari.get()

        if kata_kunci == "":
            self.tampilkan_data(self.manajer.daftar_obat)
            return

        if kolom == "id":
            obat = self.manajer.cari_by_id(kata_kunci)
            hasil = []
            if obat is not None:
                hasil.append(obat)
        else:
            hasil = self.manajer.cari(kata_kunci, kolom=kolom)

        self.tampilkan_data(hasil)
        if len(hasil) == 0:
            messagebox.showinfo("Hasil Pencarian", f"Obat dengan {kolom} '{kata_kunci}' tidak ditemukan.")


    def urutkan_obat(self):
        """Mengurutkan data di tabel berdasarkan kolom dan arah yang dipilih."""
        kolom = self.pilihan_urut.get()
        menurun = self.pilihan_arah.get() == "Turun"
        hasil = self.manajer.urutkan(kolom=kolom, menurun=menurun)
        self.tampilkan_data(hasil)


    def reset_tampilan(self):
        """Mengosongkan kotak pencarian dan menampilkan semua data lagi."""
        self.kotak_cari.delete(0, tk.END)
        self.tampilkan_data(self.manajer.daftar_obat)
