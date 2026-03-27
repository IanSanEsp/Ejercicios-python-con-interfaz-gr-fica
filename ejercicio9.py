import tkinter as tk
from tkinter import messagebox

nums = []
suma = 0
finalizado = False

def agregar():
    global suma, finalizado
    if finalizado:
        return
    try:
        n = int(entry.get())
        entry.delete(0, tk.END)
        nums.append(n)
        suma += n

        if suma > 100:
            cantidad = len(nums)
            lbl.config(text=f"Fin\nCantidad: {cantidad}\nLista: {nums}\nSuma final: {suma}")
            finalizado = True
        else:
            lbl.config(text=f"Suma parcial: {suma}")

    except Exception:
        messagebox.showerror("Error", "Datos inválidos")

def abrir():
    global entry, lbl, nums, suma, finalizado
    nums = []
    suma = 0
    finalizado = False
    v = tk.Toplevel()

    entry = tk.Entry(v)
    entry.pack(padx=12,pady=5)

    tk.Button(v, text="Agregar", command=agregar).pack()

    lbl = tk.Label(v)
    lbl.pack()