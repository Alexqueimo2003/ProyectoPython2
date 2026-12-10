import tkinter as tk
from tkinter import ttk, messagebox
from src.config import cargar_configuracion
from src import model, controller

cargar_configuracion()
pagina_actual = 1
total_paginas = 1

def limpiar():
  txt_id.delete(0, tk.END)
  txt_nombre.delete(0, tk.END)
  txt_correo.delete(0, tk.END)
  txt_pass.delete(0, tk.END)

def cargar_tabla():
  global pagina_actual, total_paginas
  for fila in tabla.get_children():
    tabla.delete(fila)

  usuarios, pagina_actual, total_paginas = model.listar_usuarios(pagina_actual, 10)
  for u in usuarios:
    tabla.insert("", tk.END, values=(u["id"], u["nombre"], u["correo"]))

  lbl_pagina.config(text=f"Página {pagina_actual} de {max(1, total_paginas)}")

def anterior():
  global pagina_actual
  if pagina_actual > 1:
    pagina_actual -= 1
    cargar_tabla()

def siguiente():
  global pagina_actual
  if pagina_actual < total_paginas:
    pagina_actual += 1
    cargar_tabla()

def crear():
  nombre = txt_nombre.get()
  correo = txt_correo.get().strip()
  clave = txt_pass.get()

  if not controller.validar_nombre(nombre):
    return messagebox.showwarning("Error", "El nombre no puede estar vacío.")
  if not controller.validar_correo(correo) or model.correo_existe(correo):
    return messagebox.showwarning("Error", "Correo inválido o ya registrado.")
  if not controller.validar_password(clave):
    return messagebox.showwarning("Error", "La contraseña debe tener mínimo 12 caracteres.")

  uid = model.crear_usuario(nombre.strip(), correo, clave)
  messagebox.showinfo("OK", f"Usuario creado con ID: {uid}")
  limpiar()
  cargar_tabla()

def buscar():
  uid = txt_id.get().strip()
  if not uid.isdigit():
    return messagebox.showwarning("Error", "Ingresa un ID numérico.")
  u = model.obtener_usuario_por_id(int(uid))
  if not u:
    return messagebox.showinfo("Aviso", "Usuario activo no encontrado.")
  limpiar()
  txt_id.insert(0, u["id"])
  txt_nombre.insert(0, u["nombre"])
  txt_correo.insert(0, u["correo"])

def actualizar():
  uid = txt_id.get().strip()
  if not uid.isdigit():
    return messagebox.showwarning("Error", "Ingresa un ID válido.")
  nombre = txt_nombre.get().strip() or None
  correo = txt_correo.get().strip() or None
  clave = txt_pass.get() or None

  if correo and (not controller.validar_correo(correo) or model.correo_existe(correo, int(uid))):
    return messagebox.showwarning("Error", "Correo inválido o en uso.")
  if clave and not controller.validar_password(clave):
    return messagebox.showwarning("Error", "La contraseña debe tener mínimo 12 caracteres.")

  if model.actualizar_usuario(int(uid), nombre, correo, clave):
    messagebox.showinfo("OK", "Usuario actualizado.")
    txt_pass.delete(0, tk.END)
    cargar_tabla()
  else:
    messagebox.showinfo("Aviso", "No se pudo actualizar el usuario.")

def eliminar():
  uid = txt_id.get().strip()
  if not uid.isdigit():
    return messagebox.showwarning("Error", "Ingresa un ID válido.")
  if model.eliminar_usuario(int(uid)):
    messagebox.showinfo("OK", "Usuario eliminado lógicamente.")
    limpiar()
    cargar_tabla()
  else:
    messagebox.showinfo("Aviso", "Usuario no encontrado.")

# --- Construcción de la ventana ---
ventana = tk.Tk()
ventana.title("Gestor de Usuarios")

tk.Label(ventana, text="ID (para buscar/editar/eliminar):").pack()
txt_id = tk.Entry(ventana)
txt_id.pack()

tk.Label(ventana, text="Nombre:").pack()
txt_nombre = tk.Entry(ventana)
txt_nombre.pack()

tk.Label(ventana, text="Correo:").pack()
txt_correo = tk.Entry(ventana)
txt_correo.pack()

tk.Label(ventana, text="Contraseña (mínimo 12):").pack()
txt_pass = tk.Entry(ventana, show="*")
txt_pass.pack()

tk.Button(ventana, text="Crear Usuario", command=crear).pack()
tk.Button(ventana, text="Buscar por ID", command=buscar).pack()
tk.Button(ventana, text="Actualizar Usuario", command=actualizar).pack()
tk.Button(ventana, text="Eliminar Usuario", command=eliminar).pack()
tk.Button(ventana, text="Limpiar Campos", command=limpiar).pack()

tabla = ttk.Treeview(ventana, columns=("id", "nombre", "correo"), show="headings")
tabla.heading("id", text="ID")
tabla.heading("nombre", text="Nombre")
tabla.heading("correo", text="Correo")
tabla.pack()

lbl_pagina = tk.Label(ventana, text="Página 1 de 1")
lbl_pagina.pack()
tk.Button(ventana, text="< Anterior", command=anterior).pack()
tk.Button(ventana, text="Siguiente >", command=siguiente).pack()

cargar_tabla()
ventana.mainloop()
