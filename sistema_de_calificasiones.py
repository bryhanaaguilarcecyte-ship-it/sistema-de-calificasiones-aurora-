#libreria de tkinter
import tkinter as tk
from tkinter import ttk, messagebox

class Calificacion:
    def __init__(self, nombre_alumno, materia, calificacion, Nivel_Escolar):
        self.nombre_alumno = nombre_alumno
        self.materia = materia
        self.calificacion = calificacion
        self.Nivel_Escolar = Nivel_Escolar

    def estado(self):
        if self.calificacion >= 10:
            return "APROBADO"
        else:
            return "REPROBADO"

    def mostrar_datos(self):
        return(
        f"Alumno: {self.nombre_alumno}\n"
        f"Materia: {self.materia}\n"
        f"Calificacion: {self.calificacion}\n"
        f"Nivel Escolar: {self.Nivel_Escolar}\n"
        f"{'-'*30}\n"
        f"Estado: {self.estado()}"
        )

#crear ventana principal

v = tk.Tk()
v.title("Sistema de Calificaciones")
v.config(background="white")
v.resizable(False, False)
v.geometry("400x500")

titulo = tk.Label( v, text="SISTEMA DE CALIFICACIONES", font=("Arial", 12, "bold"), bg="white", fg="#2F4F4F")
titulo.pack(pady=10)

frame = tk.Frame(v, bg="white")
frame.pack(pady=10)

#nombre del alumno
tk.Label(frame, text="Nombre del alumno:", bg="white").grid(row=0, column=0, pady=5, padx=5)

entrada_nombre = tk.Entry(frame, width=25)
entrada_nombre.grid(row=0, column=1, pady=5)

#municipio 
tk.Label(frame, text="Municipio:", bg="white").grid(row=1, column=0, pady=5, padx=5)

entrada_municipio = tk.Entry(frame, width=25)
entrada_municipio.grid(row=1, column=1, pady=5)

#calificacion
tk.Label(frame, text="Calificacion:", bg="white").grid(row=2, column=0, pady=5, padx=5)

entrada_calificacion = tk.Entry(frame, width=25)
entrada_calificacion.grid(row=2, column=1, pady=5)


#materia
tk.Label(frame, text="Materia:", bg="white").grid(row=3, column=0, pady=5, padx=5)

combo_materia = ttk.Combobox(frame,values=["Matematicas", "Programacion", "Español"],state="readonly",width=22)

combo_materia.current(0)
combo_materia.grid(row=3, column=1, pady=5)

#tipo de alumno
tk.Label(frame, text="Nivel Escolar:", bg="white").grid(row=4, column=0, pady=5, padx=5)

combo_tipo = ttk.Combobox(frame,values=["Primaria", "Secundaria", "Preparatoria"],state="readonly",width=22)

combo_tipo.current(0)
combo_tipo.grid(row=4, column=1, pady=5)

def registrar():

    nombre = entrada_nombre.get()
    materia = combo_materia.get()
    calificacion = entrada_calificacion.get()
    municipio = entrada_municipio.get()
    tipo = combo_tipo.get()

    if nombre == "" or calificacion == "" or municipio == "":
        messagebox.showerror("Error", "Completa los campos")
        return

    try:
        calificacion_num = float(calificacion)

        alumno = Calificacion(nombre, materia, calificacion_num, tipo)

        resultado.config(text=alumno.mostrar_datos())

        messagebox.showinfo("Exito", "Calificacion registrada")

    except ValueError:
        messagebox.showerror("Error", "La calificacion debe ser un numero")


def limpiar():
    """Restablece los campos del formulario y borra el resultado."""

    entrada_nombre.delete(0, tk.END)
    combo_materia.current(0)
    entrada_calificacion.delete(0, tk.END)
    combo_tipo.current(0)

    resultado.config(text="")

def cerrar():
    """Cierra la ventana principal."""
    v.quit()

#botones
frame_botones = tk.Frame(v, bg="white")
frame_botones.pack(pady=10)

btn_registrar = tk.Button(frame_botones,text="Registrar",command=registrar,bg="#4CAF50",fg="white")

btn_registrar.pack(side="left", padx=5)

btn_limpiar = tk.Button(frame_botones,text="Limpiar",command=limpiar,bg="red",fg="white",width=16)

btn_limpiar.pack(side="left", padx=5)

btn_cerrar = tk.Button(frame_botones,text="Cerrar",command=cerrar,bg="red",fg="white",width=16)

btn_cerrar.pack(side="left", padx=5)


#resultado
frame_resultado = tk.LabelFrame(v,text="Resultado",font=("Arial", 10, "bold"),bg="#DCDCDC",fg="black",padx=10,pady=10)

frame_resultado.pack(pady=10, padx=20, fill="both")

resultado = tk.Label(frame_resultado,text="",bg="#DCDCDC",font=("Arial", 10),justify="left",fg="black")

resultado.pack(pady=10)

v.mainloop()