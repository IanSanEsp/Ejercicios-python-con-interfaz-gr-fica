import tkinter as tk
from tkinter import messagebox

intentos = 0

def validar():
    global intentos
    try:
        n = int(entry.get())
        intentos += 1

        if n < 10:
            lbl.config(text=f"Correcto: {n} | Intentos: {intentos}")
        else:
            lbl.config(text="Debe ser menor a 10")
    except:
        messagebox.showerror("Error", "Datos inválidos")

def abrir():
    global entry, lbl
    v = tk.Toplevel()

    entry = tk.Entry(v)
    entry.pack(padx=12,pady=5)

    tk.Button(v, text="Validar", command=validar).pack()

    lbl = tk.Label(v)
    lbl.pack()