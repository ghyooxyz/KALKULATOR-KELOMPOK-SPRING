# =============================================================================
# FILE 1: konfigurasi.py
# Berisi konstanta: warna tema, tata letak tombol, dan daftar operator.
# =============================================================================
import ast
import operator

# Warna tema
WARNA_BG = "#1e1e2e"
WARNA_ANGKA = "#313244"
WARNA_FUNGSI = "#45475a"
WARNA_OPERATOR = "#f9e2af"
WARNA_SAMA_DENGAN = "#89b4fa"
WARNA_TEKS = "#cdd6f4"
WARNA_TEKS_GELAP = "#1e1e2e"
WARNA_RIWAYAT = "#9399b2"
WARNA_HOVER = "#585b70"

# Tata letak tombol
SUSUNAN_TOMBOL = [
    ["C", "⌫", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["±", "0", ".", "="],
]

DAFTAR_OPERATOR = ("+", "-", "×", "÷", "%")

# Operator yang diizinkan (evaluasi aman tanpa eval)
OPERATOR = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}
