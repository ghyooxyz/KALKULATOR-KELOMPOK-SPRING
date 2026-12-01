import ast
import operator
import tkinter as tk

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


def hitung_node(node):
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
    ekspresi = ekspresi.replace("×", "*").replace("÷", "/").replace("^", "**")
    pohon = ast.parse(ekspresi, mode="eval")
    return hitung_node(pohon)


class Kalkulator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Kalkulator Python")
        self.resizable(False, False)
        self.configure(bg="#1e1e2e")

        self.ekspresi = ""
        self.sudah_hasil = False

        self.buat_layar()
        self.buat_tombol()
        self.bind("<Key>", self.tombol_keyboard)

    def buat_layar(self):
        bingkai = tk.Frame(self, bg="#1e1e2e")
        bingkai.pack(fill="x", padx=10, pady=(10, 5))

        self.label_riwayat = tk.Label(
            bingkai, text="", anchor="e", bg="#1e1e2e", fg="#9399b2",
            font=("Segoe UI", 11),
        )
        self.label_riwayat.pack(fill="x")

        self.var_layar = tk.StringVar(value="0")
        self.layar = tk.Label(
            bingkai, textvariable=self.var_layar, anchor="e", bg="#1e1e2e",
            fg="#cdd6f4", font=("Segoe UI", 28, "bold"), width=14,
        )
        self.layar.pack(fill="x")

    def buat_tombol(self):
        susunan = [
            ["C", "⌫", "%", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["±", "0", ".", "="],
        ]
        bingkai = tk.Frame(self, bg="#1e1e2e")
        bingkai.pack(padx=10, pady=(5, 10))

        for baris, daftar in enumerate(susunan):
            for kolom, teks in enumerate(daftar):
                if teks == "=":
                    warna, fg = "#89b4fa", "#1e1e2e"
                elif teks in ("÷", "×", "-", "+"):
                    warna, fg = "#f9e2af", "#1e1e2e"
                elif teks in ("C", "⌫", "%", "±"):
                    warna, fg = "#45475a", "#cdd6f4"
                else:
                    warna, fg = "#313244", "#cdd6f4"

                tk.Button(
                    bingkai, text=teks, width=5, height=2, bd=0, relief="flat",
                    bg=warna, fg=fg, activebackground="#585b70",
                    activeforeground="#ffffff", font=("Segoe UI", 14),
                    command=lambda t=teks: self.tekan(t),
                ).grid(row=baris, column=kolom, padx=3, pady=3)

    def perbarui_layar(self):
        self.var_layar.set(self.ekspresi if self.ekspresi else "0")

    def tekan(self, tombol):
        operator_set = ("+", "-", "×", "÷", "%")

        if tombol == "C":
            self.ekspresi = ""
            self.label_riwayat.config(text="")
            self.sudah_hasil = False
        elif tombol == "⌫":
            self.ekspresi = self.ekspresi[:-1]
        elif tombol == "±":
            self.balik_tanda()
        elif tombol == "=":
            self.hitung()
            return
        else:
            if self.sudah_hasil:
                # Jika setelah hasil langsung ketik angka, mulai baru
                if tombol not in operator_set:
                    self.ekspresi = ""
                self.sudah_hasil = False
            # Hindari dua operator berturut-turut
            if tombol in operator_set and self.ekspresi and self.ekspresi[-1] in operator_set:
                self.ekspresi = self.ekspresi[:-1]
            if tombol in operator_set and not self.ekspresi and tombol != "-":
                return
            self.ekspresi += tombol

        self.perbarui_layar()

    def balik_tanda(self):
        i = len(self.ekspresi)
        while i > 0 and (self.ekspresi[i - 1].isdigit() or self.ekspresi[i - 1] == "."):
            i -= 1
        angka = self.ekspresi[i:]
        if not angka:
            return
        awal = self.ekspresi[:i]
        # Minus di depan angka bersifat unary jika di awal atau setelah operator
        unary = awal.endswith("-") and (len(awal) == 1 or awal[-2] in "+-×÷%")
        if unary:
            self.ekspresi = awal[:-1] + angka
        else:
            self.ekspresi = awal + "-" + angka

    def hitung(self):
        if not self.ekspresi:
            return
        try:
            hasil = evaluasi(self.ekspresi)
            if isinstance(hasil, float) and hasil.is_integer():
                hasil = int(hasil)
            elif isinstance(hasil, float):
                hasil = round(hasil, 10)
            self.label_riwayat.config(text=f"{self.ekspresi} =")
            self.ekspresi = str(hasil)
            self.sudah_hasil = True
        except ZeroDivisionError:
            self.label_riwayat.config(text=f"{self.ekspresi} =")
            self.ekspresi = ""
            self.var_layar.set("Tidak bisa dibagi 0")
            return
        except Exception:
            self.label_riwayat.config(text=f"{self.ekspresi} =")
            self.ekspresi = ""
            self.var_layar.set("Error")
            return
        self.perbarui_layar()

    def tombol_keyboard(self, event):
        k = event.char
        if k in "0123456789.+-%":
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