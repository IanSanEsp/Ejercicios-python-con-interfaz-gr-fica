import tkinter as tk
from tkinter import messagebox

trabajadores = []


def calcular():
    try:
        nombre = entry_nombre.get()
        h_norm = float(entry_hn.get())
        pago = float(entry_pago.get())
        h_extra = float(entry_he.get())
        hijos = int(entry_hijos.get())

        pago_normal = h_norm * pago
        pago_extra = h_extra * pago * 1.5
        bono = hijos * 0.5
        total = pago_normal + pago_extra + bono

        trabajadores.append({
            'nombre': nombre,
            'horas_normales': h_norm,
            'pago_hora': pago,
            'horas_extras': h_extra,
            'hijos': hijos,
            'pago_normal': pago_normal,
            'pago_extra': pago_extra,
            'bono': bono,
            'total': total
        })

        lbl.config(text=(
            f"Pago horas normales: {pago_normal}\n"
            f"Pago horas extras: {pago_extra}\n"
            f"Bonificación por hijos: {bono}\n"
            f"Pago total: {total}"
        ))


        entry_nombre.delete(0, tk.END)
        entry_hn.delete(0, tk.END)
        entry_pago.delete(0, tk.END)
        entry_he.delete(0, tk.END)
        entry_hijos.delete(0, tk.END)

    except Exception:
        messagebox.showerror("Error", "Datos inválidos")

def reporte():
    if not trabajadores:
        messagebox.showinfo("Trabajadores", "No hay trabajadores registrados")
        return
    texto = "Reporte de pagos:\n"
    for t in trabajadores:
        texto += (
            f"\nNombre: {t['nombre']}\n"
            f"  Horas normales: {t['horas_normales']} x {t['pago_hora']} = {t['pago_normal']}\n"
            f"  Horas extras: {t['horas_extras']} x {t['pago_hora']*1.5} = {t['pago_extra']}\n"
            f"  Hijos: {t['hijos']} (bono: {t['bono']})\n"
            f"  Pago total: {t['total']}\n"
        )
    messagebox.showinfo("Reporte de pagos", texto)

def abrir():
    global entry_nombre, entry_hn, entry_pago, entry_he, entry_hijos, lbl

    v = tk.Toplevel()

    entry_nombre = tk.Entry(v)
    entry_hn = tk.Entry(v)
    entry_pago = tk.Entry(v)
    entry_he = tk.Entry(v)
    entry_hijos = tk.Entry(v)

    tk.Label(v, text="Nombre").pack()
    entry_nombre.pack(padx=12,pady=5)

    tk.Label(v, text="Horas normales").pack()
    entry_hn.pack(padx=12,pady=5)

    tk.Label(v, text="Pago por hora").pack()
    entry_pago.pack(padx=12,pady=5)

    tk.Label(v, text="Horas extras").pack()
    entry_he.pack(padx=12,pady=5)
    
    tk.Label(v, text="Cantidad de hijos").pack()
    entry_hijos.pack(padx=12,pady=5)

    tk.Button(v, text="Calcular", command=calcular).pack()
    tk.Button(v, text="Reporte", command=reporte).pack()

    lbl = tk.Label(v)
    lbl.pack()