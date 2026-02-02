import tkinter as tk
from tkinter import ttk, messagebox
from estudiante import Estudiante
from nota import Nota


# DATOS

estudiantes = []
notas = []


# FUNCIONES GENERALES

def limpiar():
    for w in frame_contenido.winfo_children():
        w.destroy()

def promedio_estudiante(cedula):
    valores = [n.valor for n in notas if n.cedula == cedula]
    return sum(valores) / len(valores) if valores else 0

def estado_promedio(prom):
    return "Aprobado" if prom >= 7 else "Reprobado"


# 1. ESTUDIANTES

def menu_estudiantes():
    limpiar()

    tk.Label(frame_contenido, text="ESTUDIANTES", font=("Arial", 14, "bold")).pack(pady=10)

    form = tk.Frame(frame_contenido)
    form.pack(pady=5)

    entry_cedula = tk.Entry(form)
    entry_nombre = tk.Entry(form)

    tk.Label(form, text="Cédula").grid(row=0, column=0)
    tk.Label(form, text="Nombre").grid(row=1, column=0)

    entry_cedula.grid(row=0, column=1, padx=5)
    entry_nombre.grid(row=1, column=1, padx=5)

    tabla = ttk.Treeview(
        frame_contenido,
        columns=("Cedula", "Nombre", "Promedio", "Estado"),
        show="headings",
        height=8
    )

    for col in ("Cedula", "Nombre", "Promedio", "Estado"):
        tabla.heading(col, text=col)

    tabla.pack(pady=10, fill=tk.X)
    tabla.tag_configure("Aprobado", foreground="green")
    tabla.tag_configure("Reprobado", foreground="red")

    def actualizar_tabla():
        tabla.delete(*tabla.get_children())
        for e in estudiantes:
            prom = promedio_estudiante(e.cedula)
            estado = estado_promedio(prom)
            tabla.insert(
                "",
                tk.END,
                values=(e.cedula, e.nombre, f"{prom:.2f}", estado),
                tags=(estado,)
            )

    def agregar():
        c = entry_cedula.get().strip()
        n = entry_nombre.get().strip()
        if not c or not n:
            messagebox.showerror("Error", "Campos vacíos")
            return
        estudiantes.append(Estudiante(c, n))
        entry_cedula.delete(0, tk.END)
        entry_nombre.delete(0, tk.END)
        actualizar_tabla()

    tk.Button(form, text="Agregar", command=agregar).grid(row=2, columnspan=2, pady=5)
    actualizar_tabla()


# 2. CALIFICACIONES

def menu_calificaciones():
    limpiar()

    tk.Label(frame_contenido, text="CALIFICACIONES", font=("Arial", 14, "bold")).pack(pady=10)

    if not estudiantes:
        tk.Label(frame_contenido, text="No hay estudiantes").pack()
        return

    form = tk.Frame(frame_contenido)
    form.pack()

    combo_est = ttk.Combobox(
        form,
        state="readonly",
        values=[f"{e.cedula} - {e.nombre}" for e in estudiantes]
    )
    combo_tipo = ttk.Combobox(
        form,
        state="readonly",
        values=["Tarea", "Examen", "Proyecto", "Participación"]
    )
    entry_nota = tk.Entry(form)

    combo_est.current(0)
    combo_tipo.current(0)

    tk.Label(form, text="Estudiante").grid(row=0, column=0)
    tk.Label(form, text="Tipo").grid(row=1, column=0)
    tk.Label(form, text="Nota (0-10)").grid(row=2, column=0)

    combo_est.grid(row=0, column=1)
    combo_tipo.grid(row=1, column=1)
    entry_nota.grid(row=2, column=1)

    def agregar():
        try:
            valor = float(entry_nota.get())
            if valor < 0 or valor > 10:
                raise ValueError
        except:
            messagebox.showerror("Error", "Nota inválida")
            return

        cedula = combo_est.get().split(" - ")[0]
        notas.append(Nota(cedula, combo_tipo.get(), valor))
        messagebox.showinfo("OK", "Nota agregada")
        entry_nota.delete(0, tk.END)

    tk.Button(form, text="Agregar Nota", command=agregar).grid(row=3, columnspan=2, pady=5)


# 3. NOTAS POR ESTUDIANTE

def menu_notas_estudiante():
    limpiar()

    tk.Label(frame_contenido, text="NOTAS POR ESTUDIANTE", font=("Arial", 14, "bold")).pack(pady=10)

    combo = ttk.Combobox(
        frame_contenido,
        state="readonly",
        values=[f"{e.cedula} - {e.nombre}" for e in estudiantes]
    )
    combo.pack()
    if estudiantes:
        combo.current(0)

    tabla = ttk.Treeview(frame_contenido, columns=("Tipo", "Nota"), show="headings")
    tabla.heading("Tipo", text="Tipo")
    tabla.heading("Nota", text="Nota")
    tabla.pack(pady=10)

    def mostrar():
        tabla.delete(*tabla.get_children())
        cedula = combo.get().split(" - ")[0]

        for n in notas:
            if n.cedula == cedula:
                tabla.insert("", tk.END, values=(n.tipo, n.valor))

        prom = promedio_estudiante(cedula)
        estado = estado_promedio(prom)

        tk.Label(
            frame_contenido,
            text=f"Promedio: {prom:.2f} - {estado}",
            fg="green" if estado == "Aprobado" else "red",
            font=("Arial", 11, "bold")
        ).pack()

    tk.Button(frame_contenido, text="Ver", command=mostrar).pack()


# 4. NOTAS POR APORTE

def menu_notas_aporte():
    limpiar()

    tk.Label(frame_contenido, text="NOTAS POR APORTE", font=("Arial", 14, "bold")).pack(pady=10)

    combo = ttk.Combobox(
        frame_contenido,
        state="readonly",
        values=["Tarea", "Examen", "Proyecto", "Participación"]
    )
    combo.pack()
    combo.current(0)

    tabla = ttk.Treeview(
        frame_contenido,
        columns=("Estudiante", "Nota", "Estado"),
        show="headings"
    )

    for col in ("Estudiante", "Nota", "Estado"):
        tabla.heading(col, text=col)

    tabla.pack(pady=10)

    def mostrar():
        tabla.delete(*tabla.get_children())
        tipo = combo.get()

        for n in notas:
            if n.tipo == tipo:
                est = next(e for e in estudiantes if e.cedula == n.cedula)
                tabla.insert("", tk.END, values=(est.nombre, n.valor, n.estado()))

    tk.Button(frame_contenido, text="Ver", command=mostrar).pack()


# VENTANA PRINCIPAL

root = tk.Tk()
root.title("Sistema de Gestión Académica")
root.geometry("820x500")

frame_menu = tk.Frame(root, bg="#2c3e50", width=200)
frame_menu.pack(side=tk.LEFT, fill=tk.Y)

frame_contenido = tk.Frame(root)
frame_contenido.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

tk.Button(frame_menu, text="1 Estudiantes", command=menu_estudiantes).pack(fill=tk.X)
tk.Button(frame_menu, text="2 Calificaciones", command=menu_calificaciones).pack(fill=tk.X)
tk.Button(frame_menu, text="3 Notas por Estudiante", command=menu_notas_estudiante).pack(fill=tk.X)
tk.Button(frame_menu, text="4 Notas por Aporte", command=menu_notas_aporte).pack(fill=tk.X)
tk.Button(frame_menu, text="5 Salir", command=root.destroy).pack(fill=tk.X)

root.mainloop()

