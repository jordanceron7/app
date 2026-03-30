import tkinter as tk
from tkinter import messagebox

# Lista de tareas
tareas = []

# ---------------- FUNCIONES ---------------- #

def añadir_tarea(event=None):
    texto = entrada.get().strip()

    if texto == "":
        messagebox.showwarning("Advertencia", "Ingresa una tarea")
        return

    tareas.append({"texto": texto, "completada": False})
    actualizar_lista()
    entrada.delete(0, tk.END)


def marcar_completada():
    try:
        index = lista.curselection()[0]
        tareas[index]["completada"] = True
        actualizar_lista()
    except IndexError:
        messagebox.showwarning("Advertencia", "Selecciona una tarea")


def eliminar_tarea():
    try:
        index = lista.curselection()[0]
        tareas.pop(index)
        actualizar_lista()
    except IndexError:
        messagebox.showwarning("Advertencia", "Selecciona una tarea")


def actualizar_lista():
    lista.delete(0, tk.END)

    for tarea in tareas:
        if tarea["completada"]:
            lista.insert(tk.END, "✔ " + tarea["texto"])
            lista.itemconfig(tk.END, fg="gray")
        else:
            lista.insert(tk.END, "• " + tarea["texto"])


def doble_click(event):
    marcar_completada()


# ---------------- INTERFAZ ---------------- #

ventana = tk.Tk()
ventana.title("Lista de Tareas")
ventana.geometry("400x450")

# Título
titulo = tk.Label(ventana, text="Lista de Tareas", font=("Arial", 14, "bold"))
titulo.pack(pady=10)

# Frame entrada
frame_top = tk.Frame(ventana)
frame_top.pack(pady=10)

entrada = tk.Entry(frame_top, width=25)
entrada.pack(side=tk.LEFT, padx=5)

# Evento Enter
entrada.bind("<Return>", añadir_tarea)

btn_añadir = tk.Button(frame_top, text="Añadir", command=añadir_tarea)
btn_añadir.pack(side=tk.LEFT)

# Lista
lista = tk.Listbox(ventana, width=40, height=12)
lista.pack(pady=15)

# Doble clic (extra)
lista.bind("<Double-Button-1>", doble_click)

# Botones
frame_botones = tk.Frame(ventana)
frame_botones.pack()

btn_completar = tk.Button(frame_botones, text="Completar", width=15, command=marcar_completada)
btn_completar.grid(row=0, column=0, padx=5, pady=5)

btn_eliminar = tk.Button(frame_botones, text="Eliminar", width=15, command=eliminar_tarea)
btn_eliminar.grid(row=0, column=1, padx=5, pady=5)

# Ejecutar
ventana.mainloop()