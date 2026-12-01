# =============================================================================
# FILE 3: tampilan.py
# Hanya mengurus tampilan: jendela, layar, dan tombol.
# =============================================================================
import tkinter as tk

from konfigurasi import (
    SUSUNAN_TOMBOL,
    WARNA_ANGKA,
    WARNA_BG,
    WARNA_FUNGSI,
    WARNA_HOVER,
    WARNA_OPERATOR,
    WARNA_RIWAYAT,
    WARNA_SAMA_DENGAN,
    WARNA_TEKS,
    WARNA_TEKS_GELAP,
)


class TampilanKalkulator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Kalkulator Python")
        self.resizable(False, False)
        self.configure(bg=WARNA_BG)

        self.buat_layar()
        self.buat_tombol()

    def buat_layar(self):
        bingkai = tk.Frame(self, bg=WARNA_BG)
        bingkai.pack(fill="x", padx=10, pady=(10, 5))

        self.label_riwayat = tk.Label(
            bingkai, text="", anchor="e", bg=WARNA_BG, fg=WARNA_RIWAYAT,
            font=("Segoe UI", 11),
        )
        self.label_riwayat.pack(fill="x")

        self.var_layar = tk.StringVar(value="0")
        self.layar = tk.Label(
            bingkai, textvariable=self.var_layar, anchor="e", bg=WARNA_BG,
            fg=WARNA_TEKS, font=("Segoe UI", 28, "bold"), width=14,
        )
        self.layar.pack(fill="x")

    def buat_tombol(self):
        bingkai = tk.Frame(self, bg=WARNA_BG)
        bingkai.pack(padx=10, pady=(5, 10))

        for baris, daftar in enumerate(SUSUNAN_TOMBOL):
            for kolom, teks in enumerate(daftar):
                warna, fg = self.warna_tombol(teks)
                tk.Button(
                    bingkai, text=teks, width=5, height=2, bd=0, relief="flat",
                    bg=warna, fg=fg, activebackground=WARNA_HOVER,
                    activeforeground="#ffffff", font=("Segoe UI", 14),
                    command=lambda t=teks: self.tekan(t),
                ).grid(row=baris, column=kolom, padx=3, pady=3)

    @staticmethod
    def warna_tombol(teks):
        if teks == "=":
            return WARNA_SAMA_DENGAN, WARNA_TEKS_GELAP
        if teks in ("÷", "×", "-", "+"):
            return WARNA_OPERATOR, WARNA_TEKS_GELAP
        if teks in ("C", "⌫", "%", "±"):
            return WARNA_FUNGSI, WARNA_TEKS
        return WARNA_ANGKA, WARNA_TEKS

    def tampilkan(self, teks):
        self.var_layar.set(teks if teks else "0")

    def tampilkan_riwayat(self, teks):
        self.label_riwayat.config(text=teks)

    def tekan(self, tombol):
        """Diisi oleh class Kalkulator di kalkulator.py."""
        raise NotImplementedError
