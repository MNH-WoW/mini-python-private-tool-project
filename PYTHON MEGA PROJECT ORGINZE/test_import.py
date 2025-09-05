import tkinter as tk
from tkinter import font

# --- Konfigurasi Warna dan Font ---
WARNA_BG = "#2E2E2E"
WARNA_BG_FRAME = "#3E3E3E"
WARNA_TOMBOL = "#5E5E5E"
WARNA_TEKS = "#FFFFFF"
FONT_JUDUL = ("Arial", 18, "bold")
FONT_BIASA = ("Arial", 12)
FONT_TOMBOL = ("Arial", 10, "bold")


class AplikasiMultiHalaman(tk.Tk):
    """
    Kelas utama untuk aplikasi yang mengelola semua halaman (frame).
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.title("Aplikasi Mini Project")
        self.geometry("400x500")
        self.configure(bg=WARNA_BG)
        self.resizable(False, False)

        # Kontainer utama untuk menampung semua frame halaman
        container = tk.Frame(self, bg=WARNA_BG)
        container.pack(side="top", fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        # Menyiapkan semua halaman yang akan digunakan
        for F in (HalamanUtama, HalamanProyek, HalamanKalkulator):
            nama_halaman = F.__name__
            frame = F(parent=container, controller=self)
            self.frames[nama_halaman] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        # Menampilkan halaman pertama saat aplikasi dibuka
        self.tampilkan_halaman("HalamanUtama")

    def tampilkan_halaman(self, nama_halaman):
        """Menampilkan frame yang diminta ke depan."""
        frame = self.frames[nama_halaman]
        frame.tkraise()


class HalamanUtama(tk.Frame):
    """
    Halaman pertama yang ditampilkan (Menu Utama).
    Sesuai dengan Frame 1 di desain Anda.
    """
    def __init__(self, parent, controller):
        super().__init__(parent, bg=WARNA_BG_FRAME)
        self.controller = controller

        label_judul = tk.Label(self, text="PRIVATE TOOLS", font=FONT_JUDUL, bg=WARNA_BG_FRAME, fg=WARNA_TEKS)
        label_judul.pack(pady=40, padx=10)

        # Tombol-tombol menu
        tombol_proyek = tk.Button(self, text="PROJECT", font=FONT_TOMBOL, bg=WARNA_TOMBOL, fg=WARNA_TEKS,
                                  width=20, height=2, command=lambda: controller.tampilkan_halaman("HalamanProyek"))
        tombol_proyek.pack(pady=10)

        tombol_rekap = tk.Button(self, text="REKAP UDEMY", font=FONT_TOMBOL, bg=WARNA_TOMBOL, fg=WARNA_TEKS,
                                 width=20, height=2, command=self.fungsi_placeholder)
        tombol_rekap.pack(pady=10)

        tombol_tools = tk.Button(self, text="TOOLS", font=FONT_TOMBOL, bg=WARNA_TOMBOL, fg=WARNA_TEKS,
                                 width=20, height=2, command=self.fungsi_placeholder)
        tombol_tools.pack(pady=10)
    
    def fungsi_placeholder(self):
        print("Tombol ini belum memiliki fungsi.")


class HalamanProyek(tk.Frame):
    """
    Halaman kedua yang berisi pilihan proyek.
    Sesuai dengan Frame 2 di desain Anda.
    """
    def __init__(self, parent, controller):
        super().__init__(parent, bg=WARNA_BG_FRAME)
        self.controller = controller

        # Tombol kembali
        tombol_kembali = tk.Button(self, text="< BACK", command=lambda: controller.tampilkan_halaman("HalamanUtama"),
                                   bg=WARNA_BG_FRAME, fg=WARNA_TEKS, relief="flat", font=("Arial", 10, "bold"))
        tombol_kembali.pack(anchor="nw", pady=10, padx=10)

        label_judul = tk.Label(self, text="PROJECT", font=FONT_JUDUL, bg=WARNA_BG_FRAME, fg=WARNA_TEKS)
        label_judul.pack(pady=20, padx=10)

        # Tombol-tombol pilihan proyek
        tombol_kalkulator = tk.Button(self, text="KALKULATOR", font=FONT_TOMBOL, bg=WARNA_TOMBOL, fg=WARNA_TEKS,
                                      width=20, height=2, command=lambda: controller.tampilkan_halaman("HalamanKalkulator"))
        tombol_kalkulator.pack(pady=10)

        tombol_pengolah_teks = tk.Button(self, text="PENGOLAH TEKS", font=FONT_TOMBOL, bg=WARNA_TOMBOL, fg=WARNA_TEKS,
                                         width=20, height=2, command=self.fungsi_placeholder)
        tombol_pengolah_teks.pack(pady=10)

    def fungsi_placeholder(self):
        print("Tombol ini belum memiliki fungsi.")

class HalamanKalkulator(tk.Frame):
    """
    Halaman kalkulator fungsional.
    Sesuai dengan Frame 3 di desain Anda.
    """
    def __init__(self, parent, controller):
        super().__init__(parent, bg=WARNA_BG_FRAME)
        self.controller = controller
        
        # Variabel untuk menampung ekspresi di layar kalkulator
        self.ekspresi = ""
        self.teks_layar = tk.StringVar()

        # Tombol kembali
        tombol_kembali = tk.Button(self, text="< BACK", command=lambda: controller.tampilkan_halaman("HalamanProyek"),
                                   bg=WARNA_BG_FRAME, fg=WARNA_TEKS, relief="flat", font=("Arial", 10, "bold"))
        tombol_kembali.pack(anchor="nw", pady=5, padx=10)
        
        label_judul = tk.Label(self, text="KALKULATOR", font=FONT_JUDUL, bg=WARNA_BG_FRAME, fg=WARNA_TEKS)
        label_judul.pack(pady=5)

        # Layar kalkulator
        layar = tk.Entry(self, textvariable=self.teks_layar, font=("Arial", 24, "bold"),
                         bg="#BBBBBB", bd=0, justify="right")
        layar.pack(pady=10, padx=10, ipady=10, fill="x")

        # Frame untuk tombol-tombol
        frame_tombol = tk.Frame(self, bg=WARNA_BG_FRAME)
        frame_tombol.pack()

        # Daftar tombol kalkulator
        tombol_list = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            'C', '0', '=', '+'
        ]

        # Membuat dan menempatkan tombol dalam grid
        baris = 0
        kolom = 0
        for tombol in tombol_list:
            if tombol == '=':
                cmd = self.hitung
            elif tombol == 'C':
                cmd = self.bersihkan
            else:
                cmd = lambda t=tombol: self.tekan(t)

            tk.Button(frame_tombol, text=tombol, width=5, height=2,
                      font=("Arial", 14, "bold"), bg=WARNA_TOMBOL, fg=WARNA_TEKS,
                      command=cmd).grid(row=baris, column=kolom, padx=5, pady=5)
            kolom += 1
            if kolom > 3:
                kolom = 0
                baris += 1

    def tekan(self, angka):
        self.ekspresi += str(angka)
        self.teks_layar.set(self.ekspresi)

    def bersihkan(self):
        self.ekspresi = ""
        self.teks_layar.set("")

    def hitung(self):
        try:
            # Menggunakan eval() untuk menghitung ekspresi. Hati-hati dengan penggunaan
            # eval() pada input dari user di aplikasi nyata karena alasan keamanan.
            hasil = str(eval(self.ekspresi))
            self.teks_layar.set(hasil)
            self.ekspresi = hasil
        except:
            self.teks_layar.set("Error")
            self.ekspresi = ""

if __name__ == "__main__":
    app = AplikasiMultiHalaman()
    app.mainloop()
