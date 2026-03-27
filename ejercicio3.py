import tkinter as tk
from tkinter import messagebox

ventas = []

def calcular():
    try:

        nombre = entry_nombre.get()
        mes = entry_mes.get().lower()
        monto = float(entry_monto.get())

        meses_validos = [
            "enero", "febrero", "marzo", "abril", "mayo", "junio",
            "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"
        ]
        if mes not in meses_validos:
            messagebox.showerror("Error", "Datos inválidos")
            return

        descuentos = {"octubre":0.15,"diciembre":0.20,"julio":0.10}

        desc = descuentos.get(mes,0)
        total = monto * (1 - desc)

        ventas.append((nombre, total))
        lbl.config(text=f"Total: {total:.2f}")

    except:
        messagebox.showerror("Error", "Datos inválidos")

def mostrar_ventas():
    texto = "\n".join([f"{n} - {v}" for n,v in ventas])
    messagebox.showinfo("Ventas", texto)

def total_dia():
    total_vendido = sum(v for n, v in ventas)
    lbl.config(text=f"Total vendido: {total_vendido:.2f}")

def abrir():
    global entry_nombre, entry_mes, entry_monto, lbl
    v = tk.Toplevel()

    entry_nombre = tk.Entry(v)
    entry_mes = tk.Entry(v)
    entry_monto = tk.Entry(v)

    tk.Label(v, text="Nombre").pack()
    entry_nombre.pack(padx=12,pady=5)

    tk.Label(v, text="Mes").pack()
    entry_mes.pack(padx=12,pady=5)
    
    tk.Label(v, text="Monto").pack()
    entry_monto.pack(padx=12,pady=5)

    tk.Button(v, text="Calcular", command=calcular).pack()
    tk.Button(v, text="Total día", command=total_dia).pack()
    tk.Button(v, text="Ventas", command=mostrar_ventas).pack()

    lbl = tk.Label(v)
    lbl.pack()