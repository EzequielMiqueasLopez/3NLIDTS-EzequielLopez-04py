import tkinter as tk
from tkinter import messagebox
import re
import mysql.connector

def insertarRegistro(nombres, apellidos, edad, estatura, telefono, genero):
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password="1234",
            database="programacion"
        )

        cursor = conexion.cursor()

        query = "INSERT INTO registros (nombres, apellidos, edad, estatura, telefono, genero) VALUES (%s,%s,%s,%s,%s,%s)"
        valores = (nombres, apellidos, edad, estatura, telefono, genero)

        cursor.execute(query, valores)
        conexion.commit()

        cursor.close()
        conexion.close()

    except mysql.connector.Error as err:
        messagebox.showerror("Error MySQL", str(err))


def EnteroValido(valor):
    try:
        int(valor)
        return True
    except:
        return False

def DecimalValido(valor):
    try:
        float(valor)
        return True
    except:
        return False

def TelefonoValido(valor):
    return valor.isdigit() and len(valor) == 10

def TextoValido(valor):
    return bool(re.match("^[a-zA-Z\\s]+$", valor))



def borrar():
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    rbSeleccionGenero.set(0)



def guardar():
    nombres = tbNombre.get()
    apellidos = tbApellidos.get()
    edad = tbEdad.get()
    tel = tbTelefono.get()
    estatura = tbEstatura.get()
    genero = ""

    if rbSeleccionGenero.get() == 1:
        genero = "Masculino"
    elif rbSeleccionGenero.get() == 2:
        genero = "Femenino"
    elif rbSeleccionGenero.get() == 3:
        genero = "No Definido"

   
    if (EnteroValido(edad) and DecimalValido(estatura) and
        TelefonoValido(tel) and TextoValido(nombres) and TextoValido(apellidos)):

        datos = "Nombre : " + nombres + "\n" + \
                "Apellidos : " + apellidos + "\n" + \
                "Edad : " + edad + "\n" + \
                "Telefono : " + tel + "\n" + \
                "Estatura : " + estatura + "\n" + \
                "Genero : " + genero

        
        with open("Datos3N_13Feb26.txt", "a") as archivo:
            archivo.write(datos + "\n\n")

        #GUARDAR EN MYSQL
        insertarRegistro(nombres, apellidos, int(edad), float(estatura), tel, genero)

        messagebox.showinfo("Informacion", "Datos guardados correctamente\n\n" + datos)

    else:
        messagebox.showerror("Error", "Datos incorrectos")



ventana = tk.Tk()
ventana.configure(bg="pink")
ventana.geometry("350x550")
ventana.title("Actividad 04 - Formulario de Registro Vr. 001")

rbSeleccionGenero = tk.IntVar()

tk.Label(ventana, text="Nombre : ", font=("Segoe UI", 14, "bold")).pack(padx=10, pady=8)
tbNombre = tk.Entry(ventana, width=35, justify="center")
tbNombre.pack()

tk.Label(ventana, text="Apellidos : ", font=("Segoe UI", 14, "bold")).pack(padx=10, pady=8)
tbApellidos = tk.Entry(ventana, width=35, justify="center")
tbApellidos.pack()

tk.Label(ventana, text="Edad : ", font=("Segoe UI", 14, "bold")).pack(padx=10, pady=8)
tbEdad = tk.Entry(ventana, width=10, justify="center")
tbEdad.pack()

tk.Label(ventana, text="Estatura : ", font=("Segoe UI", 14, "bold")).pack(padx=10, pady=8)
tbEstatura = tk.Entry(ventana, width=15, justify="center")
tbEstatura.pack()

tk.Label(ventana, text="Telefono : ", font=("Segoe UI", 14, "bold")).pack(padx=10, pady=8)
tbTelefono = tk.Entry(ventana, width=35, justify="center")
tbTelefono.pack()

gb = tk.LabelFrame(ventana, text="Seleccione un Genero : ", padx=10, pady=8)
gb.pack(padx=10, pady=8)

tk.Radiobutton(gb, text="Masculino", value=1, variable=rbSeleccionGenero).grid(column=1, row=1)
tk.Radiobutton(gb, text="Femenino", value=2, variable=rbSeleccionGenero).grid(column=2, row=1)
tk.Radiobutton(gb, text="No Definido", value=3, variable=rbSeleccionGenero).grid(column=3, row=1)

gb2 = tk.LabelFrame(ventana, text="")
gb2.pack(padx=10, pady=8)

tk.Button(gb2, text="Guardar", width=10, padx=10, pady=8, command=guardar).grid(column=1, row=1)
tk.Button(gb2, text="Borrar", width=10, padx=10, pady=8, command=borrar).grid(column=2, row=1)

ventana.mainloop()