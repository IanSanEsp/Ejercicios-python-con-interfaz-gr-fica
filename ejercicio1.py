import tkinter as tk
from tkinter import messagebox

trabajadores = []

def calcular_aumento(sueldo):
    if sueldo < 4000:
        return sueldo * 0.15
    elif sueldo <= 7000:
        return sueldo * 0.10
    else:
        return sueldo * 0.08

def registrar():
    try:
        nombre = entry_nombre.get()
        sueldo = float(entry_sueldo.get())

        aumento = calcular_aumento(sueldo)
        nuevo_sueldo = sueldo + aumento

        trabajadores.append((nombre, nuevo_sueldo))
        lbl_resultado.config(text=f"Nuevo sueldo: {nuevo_sueldo}")

    except:
        messagebox.showerror("Error", "Datos inválidos")

def mostrar_historial():
    texto = "\n".join([f"{n} - {s}" for n,s in trabajadores])
    messagebox.showinfo("Historial", texto)

def abrir():
    global entry_nombre, entry_sueldo, lbl_resultado
    v = tk.Toplevel()

    tk.Label(v, text="Nombre").pack()
    entry_nombre = tk.Entry(v)
    entry_nombre.pack(padx=12,pady=5)

    tk.Label(v, text="Sueldo").pack()
    entry_sueldo = tk.Entry(v)
    entry_sueldo.pack(padx=12,pady=5)

    tk.Button(v, text="Calcular", command=registrar).pack()
    tk.Button(v, text="Historial", command=mostrar_historial).pack()

    lbl_resultado = tk.Label(v)
    lbl_resultado.pack()