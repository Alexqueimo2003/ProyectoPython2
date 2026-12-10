"""Módulo de la Vista (arquitectura MVC).

Gestiona la interacción por terminal con el usuario: muestra el menú,
solicita datos ocultando contraseñas y presenta resultados paginados.
"""

import msvcrt

def leer_password_oculta(mensaje):
  print(mensaje, end="", flush=True)
  password = ""

  while True:
    tecla = msvcrt.getwch()

    if tecla == "\r" or tecla == "\n":
      print("")
      break
    elif tecla == "\b":
      if len(password) > 0:
        password = password[:-1]
        print("\b \b", end="", flush=True)
    else:
      password = password + tecla
      print("*", end="", flush=True)

  return password

def mostrar_menu():
  print("\n****************************")
  print(" GESTOR DE USUARIOS")
  print("******************************")
  print("1. Crear usuario")
  print("2. Listar usuarios")
  print("3. Consultar usuario por ID")
  print("4. Actualizar usuario")
  print("5. Eliminar usuario")
  print("6. Salir")
  print("==============================")
  opcion = input("Elige una opción (1-6): ")
  return opcion.strip()

def pedir_datos_nuevo_usuario():
  print("\n--- CREAR USUARIO ---")
  nombre = input("Nombre: ")
  correo = input("Correo: ").strip()
  password = leer_password_oculta("Contraseña (mínimo 12 caracteres): ")
  return nombre, correo, password

def pedir_id(accion):
  id_usuario = input(f"\nEscribe el ID del usuario para {accion}: ")
  return id_usuario.strip()

def pedir_datos_actualizacion(usuario_actual):
  print("\n--- ACTUALIZAR USUARIO ---")
  print("Si no quieres cambiar un dato, solo presiona Enter.")

  nuevo_nombre = input(f"Nuevo nombre ({usuario_actual['nombre']}): ")
  nuevo_correo = input(f"Nuevo correo ({usuario_actual['correo']}): ").strip()
  nueva_password = leer_password_oculta("Nueva contraseña (dejar vacío para no cambiar): ")

  return nuevo_nombre, nuevo_correo, nueva_password

def mostrar_usuario(usuario):
  print("\n--- DATOS DEL USUARIO ---")
  print("ID:", usuario["id"])
  print("Nombre:", usuario["nombre"])
  print("Correo:", usuario["correo"])

def mostrar_listado_paginado(usuarios, pagina_actual, total_paginas):
  print("\n--- LISTA DE USUARIOS  ---")

  if len(usuarios) == 0:
    print("No hay usuarios.")
    return None

  for usuario in usuarios:
    print(f"ID: {usuario['id']} | Nombre: {usuario['nombre']} | Correo: {usuario['correo']}")

  print(f"\nPágina {pagina_actual} de {total_paginas}")

  if pagina_actual > 1:
    print("[A] Página anterior")
  if pagina_actual < total_paginas:
    print("[S] Página siguiente")
  print("[V] Volver al menú")

  opcion = input("¿Qué deseas hacer?: ")
  return opcion.strip().lower()

def mostrar_mensaje(mensaje):
  print("\n[OK]", mensaje)

def mostrar_error(mensaje):
  print("\n[ERROR]", mensaje)
