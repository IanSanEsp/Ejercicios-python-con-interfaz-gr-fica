import tkinter as tk
from tkinter import messagebox

historial = []

def validar():
    try:
        n = int(entry.get())
        historial.append(n)

        if 0 < n < 20:
            lbl.config(text=f"Correcto: {n}")
        else:
            lbl.config(text="Incorrecto")
    except:
        messagebox.showerror("Error", "Datos inválidos")

def mostrar():
    texto = f"Intentos: {len(historial)}\n{historial}"
    lbl.config(text=texto)

def abrir():
    global entry, lbl
    v = tk.Toplevel()

    entry = tk.Entry(v)
    entry.pack(padx=12,pady=5)

    tk.Button(v, text="Validar", command=validar).pack()
    tk.Button(v, text="Historial", command=mostrar).pack()

    lbl = tk.Label(v)
    lbl.pack()