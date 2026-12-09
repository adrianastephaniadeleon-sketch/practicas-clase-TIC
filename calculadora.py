import tkinter as tk
from tkinter import messagebox
import math
def sumar():
    num1=float(caja_num1.get())
    num2=float(caja_num2.get())
    res=num1+num2
    messagebox.showinfo("SUMA", f"Resultado:{res}")
def restar():
    messagebox.showinfo("RESTA")
def raizPrimerNum():
    num1=float(caja_num1.get())
    res=math.sqrt(num1)
# Crear ventana
ventana = tk.Tk()
ventana.title("Calculadora")
etiqueta = tk.Label(ventana,text="Numero 1")
etiqueta.grid(row=0,column=0,padx=5,pady=2)
etiqueta = tk.Label(ventana, text="Numero 2")
etiqueta.grid(row=0,column=1,padx=5,pady=2)
#Crear entradas de texto
caja_num1 = tk.Entry(ventana, width=20)
caja_num1.grid(row=1,column=0,padx=10,pady=10)
caja_num2 = tk.Entry(ventana, width=20)
caja_num2.grid(row=1,column=0,padx=10,pady=10)



#Crear botones de operaciones
boton_sumar = tk.Button(ventana, text="Sumar",
                        width=10, command=sumar)
boton_sumar.grid(row=2, column=0, padx=5,pady=5)



#Iniciar la interfaz gráfica
ventana.mainloop()
caja_num2 = tk.Entry(ventana, width=20)
caja_num2.grid(row=1,column=0,padx=10,pady=10)

