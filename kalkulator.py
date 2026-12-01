# =============================================================================
# FILE 4: kalkulator.py  (FILE UTAMA - jalankan file ini)
# Menghubungkan tampilan dengan logika, serta menangani input.
#
# Cara menjalankan:  python kalkulator.py
# Pastikan keempat file berada dalam satu folder:
#   konfigurasi.py, logika.py, tampilan.py, kalkulator.py
# =============================================================================
from konfigurasi import DAFTAR_OPERATOR
from logika import balik_tanda, evaluasi, format_hasil
from tampilan import TampilanKalkulator


class Kalkulator(TampilanKalkulator):
    def __init__(self):
        super().__init__()
        self.ekspresi = ""
        self.sudah_hasil = False
        self.bind("<Key>", self.tombol_keyboard)

    def tekan(self, tombol):
        if tombol == "C":
            self.ekspresi = ""
            self.sudah_hasil = False
            self.tampilkan_riwayat("")
        elif tombol == "⌫":
            self.ekspresi = self.ekspresi[:-1]
        elif tombol == "±":
            self.ekspresi = balik_tanda(self.ekspresi)
        elif tombol == "=":
            self.hitung()
            return
        else:
            self.tambah_karakter(tombol)

        self.tampilkan(self.ekspresi)

    def tambah_karakter(self, tombol):
        if self.sudah_hasil:
            # Mengetik angka setelah hasil memulai perhitungan baru
            if tombol not in DAFTAR_OPERATOR:
                self.ekspresi = ""
            self.sudah_hasil = False

        # Hindari dua operator berturut-turut
        if tombol in DAFTAR_OPERATOR and self.ekspresi and self.ekspresi[-1] in DAFTAR_OPERATOR:
            self.ekspresi = self.ekspresi[:-1]
        # Ekspresi kosong hanya boleh diawali minus
        if tombol in DAFTAR_OPERATOR and not self.ekspresi and tombol != "-":
            return
        self.ekspresi += tombol

    def hitung(self):
        if not self.ekspresi:
            return
        self.tampilkan_riwayat(f"{self.ekspresi} =")
        try:
            hasil = format_hasil(evaluasi(self.ekspresi))
        except ZeroDivisionError:
            self.ekspresi = ""
            self.tampilkan("Tidak bisa dibagi 0")
            return
        except Exception:
            self.ekspresi = ""
            self.tampilkan("Error")
            return
        self.ekspresi = str(hasil)
        self.sudah_hasil = True
        self.tampilkan(self.ekspresi)

    def tombol_keyboard(self, event):
        k = event.char
        if k and k in "0123456789.+-%":
            self.tekan(k)
        elif k == "*":
            self.tekan("×")
        elif k == "/":
            self.tekan("÷")
        elif event.keysym in ("Return", "KP_Enter") or k == "=":
            self.tekan("=")
        elif event.keysym == "BackSpace":
            self.tekan("⌫")
        elif event.keysym == "Escape":
            self.tekan("C")


if __name__ == "__main__":
    Kalkulator().mainloop()
