import re
import mysql.connector
from src import model, view

def validar_nombre(nombre):
  return len(nombre.strip()) > 0

def validar_correo(correo):
  patron = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
  return re.match(patron, correo) is not None

def validar_password(password):
  return len(password) >= 12

def ejecutar():
  while True:
    opcion = view.mostrar_menu()

    if opcion == "1":
      procesar_crear_usuario()
    elif opcion == "2":
      procesar_listar_usuarios()
    elif opcion == "3":
      procesar_consultar_usuario()
    elif opcion == "4":
      procesar_actualizar_usuario()
    elif opcion == "5":
      procesar_eliminar_usuario()
    elif opcion == "6":
      view.mostrar_mensaje("Saliendo del programa")
      break
    else:
      view.mostrar_error("Opción no válida. Por favor ingresa un número del 1 al 6.")

def procesar_crear_usuario():
  while True:
    nombre, correo, password = view.pedir_datos_nuevo_usuario()
    errores = []

    if not validar_nombre(nombre):
      errores.append("- Nombre: debe contener al menos un carácter distinto de un espacio.")

    if not validar_correo(correo):
      errores.append("- Correo: el formato del correo electrónico no es válido.")
    else:
      try:
        if model.correo_existe(correo):
          errores.append("- Correo: este correo ya está registrado (o pertenece a un usuario eliminado).")
      except mysql.connector.Error as err:
        view.mostrar_error(f"Error de base de datos al verificar correo: {err}")
        return

    if not validar_password(password):
      errores.append("- Contraseña: debe tener al menos 12 caracteres.")

    if errores:
      view.mostrar_error("Corrige los siguientes datos antes de continuar:\n" + "\n".join(errores))
      continue

    try:
      nuevo_id = model.crear_usuario(nombre.strip(), correo, password)
      view.mostrar_mensaje(f"Usuario creado correctamente con ID: {nuevo_id}")
      break
    except mysql.connector.IntegrityError:
      view.mostrar_error("El correo electrónico ya existe en la base de datos. Intenta con otro.")
    except mysql.connector.Error as err:
      view.mostrar_error(f"No se pudo guardar el usuario en MySQL: {err}")
      break

def procesar_listar_usuarios():
  pagina_actual = 1
  while True:
    try:
      usuarios, pagina_actual, total_paginas = model.listar_usuarios(pagina=pagina_actual, por_pagina=10)
    except mysql.connector.Error as err:
      view.mostrar_error(f"Error al consultar el listado de usuarios: {err}")
      return

    accion = view.mostrar_listado_paginado(usuarios, pagina_actual, total_paginas)

    if accion is None or accion == "v":
      break
    elif accion == "s" and pagina_actual < total_paginas:
      pagina_actual += 1
    elif accion == "a" and pagina_actual > 1:
      pagina_actual -= 1
    else:
      view.mostrar_error("Opción de navegación no válida.")

def procesar_consultar_usuario():
  id_texto = view.pedir_id("consultar")
  if not id_texto.isdigit() or int(id_texto) <= 0:
    view.mostrar_error("El ID debe ser un número entero positivo.")
    return

  try:
    usuario = model.obtener_usuario_por_id(int(id_texto))
    if usuario:
      view.mostrar_usuario(usuario)
    else:
      view.mostrar_mensaje("No se encontró ningún usuario activo con ese ID.")
  except mysql.connector.Error as err:
    view.mostrar_error(f"Error al consultar el usuario en MySQL: {err}")

def procesar_actualizar_usuario():
  id_texto = view.pedir_id("actualizar")
  if not id_texto.isdigit() or int(id_texto) <= 0:
    view.mostrar_error("El ID debe ser un número entero positivo.")
    return

  usuario_id = int(id_texto)
  try:
    usuario_actual = model.obtener_usuario_por_id(usuario_id)
    if not usuario_actual:
      view.mostrar_mensaje("No se encontró ningún usuario activo con ese ID.")
      return
  except mysql.connector.Error as err:
    view.mostrar_error(f"Error al buscar el usuario: {err}")
    return

  while True:
    nuevo_nombre, nuevo_correo, nueva_password = view.pedir_datos_actualizacion(usuario_actual)
    errores = []

    nombre_final = None
    correo_final = None
    password_final = None

    if nuevo_nombre != "":
      if not validar_nombre(nuevo_nombre):
        errores.append("- Nombre: si deseas cambiarlo, debe tener al menos un carácter distinto de un espacio.")
      else:
        nombre_final = nuevo_nombre.strip()

    if nuevo_correo != "":
      if not validar_correo(nuevo_correo):
        errores.append("- Correo: el formato del correo electrónico no es válido.")
      else:
        try:
          if model.correo_existe(nuevo_correo, excluir_id=usuario_id):
            errores.append("- Correo: ese correo ya está ocupado por otro registro.")
          else:
            correo_final = nuevo_correo
        except mysql.connector.Error as err:
          view.mostrar_error(f"Error de base de datos al verificar correo: {err}")
          return

    if nueva_password != "":
      if not validar_password(nueva_password):
        errores.append("- Contraseña: debe tener al menos 12 caracteres.")
      else:
        password_final = nueva_password

    if errores:
      view.mostrar_error("Corrige los siguientes datos:\n" + "\n".join(errores))
      continue

    if nombre_final is None and correo_final is None and password_final is None:
      view.mostrar_mensaje("No se realizaron cambios en el usuario.")
      break

    try:
      actualizado = model.actualizar_usuario(
        usuario_id,
        nombre=nombre_final,
        correo=correo_final,
        password=password_final,
      )
      if actualizado:
        view.mostrar_mensaje("Usuario actualizado correctamente.")
      else:
        view.mostrar_mensaje("No fue posible actualizar el usuario (puede haber sido eliminado).")
      break
    except mysql.connector.IntegrityError:
      view.mostrar_error("Ese correo ya está registrado. Intenta con otro.")
    except mysql.connector.Error as err:
      view.mostrar_error(f"Error al actualizar en MySQL: {err}")
      break

def procesar_eliminar_usuario():
  id_texto = view.pedir_id("eliminar")
  if not id_texto.isdigit() or int(id_texto) <= 0:
    view.mostrar_error("El ID debe ser un número entero positivo.")
    return

  try:
    eliminado = model.eliminar_usuario(int(id_texto))
    if eliminado:
      view.mostrar_mensaje("Usuario eliminado lógicamente con éxito.")
    else:
      view.mostrar_mensaje("No se encontró un usuario activo con ese ID (o ya fue eliminado).")
  except mysql.connector.Error as err:
    view.mostrar_error(f"Error al eliminar el usuario : {err}")
