import tkinter as tk
from tkinter import messagebox

# -------- PARSER --------
class Parser:
    def __init__(self, input_string):
        self.input = input_string.replace(" ", "")
        self.pos = 0

    def current_char(self):
        if self.pos < len(self.input):
            return self.input[self.pos]
        return None

    def consume(self):
        self.pos += 1

    def match(self, expected):
        if self.current_char() == expected:
            self.consume()
        else:
            raise Exception(f"Se esperaba '{expected}'")

    def E(self):
        result = self.T()
        return self.E_prime(result)

    def E_prime(self, inherited):
        while self.current_char() in ('+', '-'):
            op = self.current_char()
            self.consume()
            right = self.T()
            inherited = inherited + " " + right + " " + op
        return inherited

    def T(self):
        result = self.F()
        return self.T_prime(result)

    def T_prime(self, inherited):
        while self.current_char() in ('*', '/'):
            op = self.current_char()
            self.consume()
            right = self.F()
            inherited = inherited + " " + right + " " + op
        return inherited

    def F(self):
        char = self.current_char()

        if char is None:
            raise Exception("Fin inesperado")

        if char.isdigit():
            return self.number()

        elif char == '(':
            self.consume()
            result = self.E()
            self.match(')')
            return result

        else:
            raise Exception(f"Carácter inesperado '{char}'")

    def number(self):
        result = ""
        while self.current_char() and self.current_char().isdigit():
            result += self.current_char()
            self.consume()
        return result


# -------- INTERFAZ --------
class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Analizador Sintáctico PRO")
        self.root.geometry("420x600")
        self.root.configure(bg="#1e1e1e")

        self.historial = []

        self.build_ui()

    def build_ui(self):
        # Entrada
        self.entry = tk.Entry(
            self.root, font=("Consolas", 20),
            bg="#2d2d2d", fg="white",
            insertbackground="white",
            bd=0, justify="right"
        )
        self.entry.pack(fill="both", padx=10, pady=15, ipady=15)

        # Resultado
        self.resultado = tk.Label(
            self.root, text="Postfija:",
            font=("Consolas", 14),
            bg="#1e1e1e", fg="#00ffcc",
            anchor="e"
        )
        self.resultado.pack(fill="both", padx=10)

        # Botones
        frame_botones = tk.Frame(self.root, bg="#1e1e1e")
        frame_botones.pack()

        botones = [
            ['7', '8', '9', '/'],
            ['4', '5', '6', '*'],
            ['1', '2', '3', '-'],
            ['0', '(', ')', '+'],
        ]

        for fila in botones:
            f = tk.Frame(frame_botones, bg="#1e1e1e")
            f.pack()
            for btn in fila:
                self.crear_boton(f, btn)

        # Botones especiales
        f2 = tk.Frame(self.root, bg="#1e1e1e")
        f2.pack(pady=10)

        self.crear_boton(f2, "C", color="#ff4d4d", comando=self.limpiar)
        self.crear_boton(f2, "=", color="#00cc66", comando=self.analizar)

        # Historial
        tk.Label(self.root, text="Historial",
                 bg="#1e1e1e", fg="white").pack()

        self.historial_box = tk.Text(
            self.root, height=8,
            bg="#2d2d2d", fg="white",
            font=("Consolas", 10)
        )
        self.historial_box.pack(fill="both", padx=10, pady=10)

    def crear_boton(self, frame, texto, color="#3a3a3a", comando=None):
        btn = tk.Button(
            frame, text=texto,
            width=5, height=2,
            font=("Arial", 14),
            bg=color, fg="white",
            bd=0,
            command=comando if comando else lambda: self.insertar(texto)
        )
        btn.pack(side="left", padx=5, pady=5)

    def insertar(self, valor):
        self.entry.insert(tk.END, valor)

    def limpiar(self):
        self.entry.delete(0, tk.END)
        self.resultado.config(text="Postfija:")

    def analizar(self):
        expr = self.entry.get()

        try:
            parser = Parser(expr)
            resultado = parser.E()

            if parser.current_char() is not None:
                raise Exception("Expresión inválida")

            self.resultado.config(text=f"Postfija: {resultado}")

            # Guardar historial
            self.historial.append(f"{expr} -> {resultado}")
            self.actualizar_historial()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def actualizar_historial(self):
        self.historial_box.delete("1.0", tk.END)
        for item in self.historial[-5:]:
            self.historial_box.insert(tk.END, item + "\n")


# -------- MAIN --------
if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()