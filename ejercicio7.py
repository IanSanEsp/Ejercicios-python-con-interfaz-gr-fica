import tkinter as tk
from tkinter import messagebox

def calcular():
    try:
        n = int(entry.get())

        if n <= 0:
            lbl.config(text="Debe ser positivo")
            return

        numeros = list(range(1, n+1))
        secuencia = " + ".join(str(num) for num in numeros)
        suma = sum(numeros)
        lbl.config(text=f"Secuencia: {secuencia}\nSuma: {suma}")

    except:
        messagebox.showerror("Error", "Datos inválidos")

def abrir():
    global entry, lbl
    v = tk.Toplevel()

    entry = tk.Entry(v)
    entry.pack(padx=12,pady=5)

    tk.Button(v, text="Calcular", command=calcular).pack()

    lbl = tk.Label(v)
    lbl.pack()