import tkinter as tk

import ejercicio1
import ejercicio2
import ejercicio3
import ejercicio4
import ejercicio5
import ejercicio6
import ejercicio7
import ejercicio8
import ejercicio9
import ejercicio10

def abrir():
    ventana = tk.Tk()
    
    tk.Label(ventana,text="Menu principal").grid(row=0,column=2, padx=20,pady=10)
    
    tk.Button(ventana,text="Sistema de aumento de sueldos",command=ejercicio1.abrir).grid(row=1,column=0,padx=10,pady=5)
    tk.Button(ventana,text="Sistema de pago en parque de diversiones",command=ejercicio2.abrir).grid(row=1,column=1,padx=10,pady=5)
    tk.Button(ventana,text="Sistema de descuentos por mes en tienda",command=ejercicio3.abrir).grid(row=1,column=2,padx=10,pady=5)
    tk.Button(ventana,text="Validación de número menor que 10",command=ejercicio4.abrir).grid(row=1,column=3,padx=10,pady=5)
    tk.Button(ventana,text="Validación de número dentro de un rango",command=ejercicio5.abrir).grid(row=1,column=4,padx=10,pady=5)
    
    tk.Button(ventana,text="Registro de intentos de validación",command=ejercicio6.abrir).grid(row=2,column=0,padx=10,pady=5)
    tk.Button(ventana,text="Cálculo de suma de números enteros",command=ejercicio7.abrir).grid(row=2,column=1,padx=10,pady=5)
    tk.Button(ventana,text="Sistema de suma acumulativa",command=ejercicio8.abrir).grid(row=2,column=2,padx=10,pady=5)
    tk.Button(ventana,text="Suma de números hasta superar un límite",command=ejercicio9.abrir).grid(row=2,column=3,padx=10,pady=5)
    tk.Button(ventana,text="Sistema de pago de trabajadores",command=ejercicio10.abrir).grid(row=2,column=4,padx=10,pady=5)
    
    tk.Button(ventana,text="Salir",command=ventana.destroy).grid(row=3,column=2, pady=10)
    
    ventana.mainloop()