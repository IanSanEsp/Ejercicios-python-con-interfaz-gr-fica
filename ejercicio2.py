import tkinter as tk
from tkinter import messagebox

visitantes = []
total_recaudado = 0

def calcular():
    global total_recaudado
    try:
        nombre = entry_nombre.get()
        edad = int(entry_edad.get())
        juegos = int(entry_juegos.get())

        total = juegos * 50

        if edad < 10:
            total *= 0.75
        elif edad <= 17:
            total *= 0.90

        visitantes.append((nombre, total))
        total_recaudado += total

        lbl.config(text=f"Total: {total:.2f}")

    except:
        messagebox.showerror("Error", "Datos inválidos")

def mostrar_total():
    lbl.config(text=f"Recaudado: {total_recaudado:.2f}")

def mostrar_visitantes():
    texto = "\n".join([f"{n} - {t}" for n,t in visitantes])
    messagebox.showinfo("Visitantes", texto)

def abrir():
    global entry_nombre, entry_edad, entry_juegos, lbl
    v = tk.Toplevel()

    entry_nombre = tk.Entry(v)
    entry_edad = tk.Entry(v)
    entry_juegos = tk.Entry(v)

    tk.Label(v, text="Nombre").pack()
    entry_nombre.pack(padx=12,pady=5)

    tk.Label(v, text="Edad").pack()
    entry_edad.pack(padx=12,pady=5)

    tk.Label(v, text="Juegos").pack()
    entry_juegos.pack(padx=12,pady=5)

    tk.Button(v, text="Calcular", command=calcular).pack()
    tk.Button(v, text="Total recaudado", command=mostrar_total).pack()
    tk.Button(v, text="Visitantes", command=mostrar_visitantes).pack()

    lbl = tk.Label(v)
    lbl.pack()