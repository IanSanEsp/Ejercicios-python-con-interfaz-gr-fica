import tkinter as tk
from tkinter import messagebox

nums = []
finalizado = False

def agregar():
    global finalizado
    if finalizado:
        return
    try:
        n = int(entry.get())
        entry.delete(0, tk.END)

        if n == 0:
            total = sum(nums)
            cantidad = len(nums)
            lbl.config(text=f"Lista: {nums}\nCantidad: {cantidad}\nSuma total: {total}")
            finalizado = True
            return

        nums.append(n)
        lbl.config(text=f"Suma parcial: {sum(nums)}")

    except Exception:
        messagebox.showerror("Error", "Datos inválidos")

def abrir():
    global entry, lbl, nums, finalizado
    nums = []
    finalizado = False
    v = tk.Toplevel()

    entry = tk.Entry(v)
    entry.pack(padx=12,pady=5)

    tk.Button(v, text="Agregar", command=agregar).pack()

    lbl = tk.Label(v)
    lbl.pack()