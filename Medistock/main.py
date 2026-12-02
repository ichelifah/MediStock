"""
File main.py
Titik masuk aplikasi medistock. Jalankan dari folder Medistock dengan: python main.py
"""

import tkinter as tk


from medistock import storage
from medistock.ui import AplikasiMedistock


def main():
    """Menyiapkan file data (kalau belum ada), lalu membuka jendela aplikasi."""
    storage.buat_file_baru()
    root = tk.Tk()
    AplikasiMedistock(root)
    root.mainloop()


if __name__ == "__main__":
    main()
