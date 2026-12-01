# =============================================================================
# FILE 2: logika.py
# Berisi fungsi perhitungan murni, tanpa kaitan dengan tampilan.
# =============================================================================
import ast

from konfigurasi import OPERATOR


def hitung_node(node):
    """Menghitung pohon ekspresi secara rekursif dan aman."""
    if isinstance(node, ast.Expression):
        return hitung_node(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in OPERATOR:
        return OPERATOR[type(node.op)](hitung_node(node.left), hitung_node(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in OPERATOR:
        return OPERATOR[type(node.op)](hitung_node(node.operand))
    raise ValueError("Ekspresi tidak valid")


def evaluasi(ekspresi):
    """Mengubah teks ekspresi menjadi hasil perhitungan."""
    ekspresi = ekspresi.replace("×", "*").replace("÷", "/").replace("^", "**")
    pohon = ast.parse(ekspresi, mode="eval")
    return hitung_node(pohon)


def format_hasil(hasil):
    """Merapikan angka: 5.0 menjadi 5, dan membulatkan desimal panjang."""
    if isinstance(hasil, float) and hasil.is_integer():
        return int(hasil)
    if isinstance(hasil, float):
        return round(hasil, 10)
    return hasil


def balik_tanda(ekspresi):
    """Membalik tanda (+/-) angka terakhir pada ekspresi."""
    i = len(ekspresi)
    while i > 0 and (ekspresi[i - 1].isdigit() or ekspresi[i - 1] == "."):
        i -= 1
    angka = ekspresi[i:]
    if not angka:
        return ekspresi
    awal = ekspresi[:i]
    # Minus di depan angka bersifat unary jika di awal atau setelah operator
    unary = awal.endswith("-") and (len(awal) == 1 or awal[-2] in "+-×÷%")
    if unary:
        return awal[:-1] + angka
    return awal + "-" + angka
