"""Módulo del Modelo (arquitectura MVC).

Gestiona la conexión a MySQL, el cifrado seguro de contraseñas con bcrypt
y las operaciones de Insertar, Eliminar Consultar y actualizar.
"""


import math
import bcrypt
import psycopg2
from psycopg2.extras import RealDictCursor
from src.config import cargar_configuracion

def conectar():
  db_config = cargar_configuracion()
  return psycopg2.connect(
    host=db_config["host"],
    port=int(db_config["port"]),
    dbname=db_config["database"],
    user=db_config["user"],
    password=db_config["password"],
    sslmode="require",
    connect_timeout=5,
  )

def encriptar_password(password):
  sal = bcrypt.gensalt()
  password_hash = bcrypt.hashpw(password.encode("utf-8"), sal)
  return password_hash.decode("utf-8")

def correo_existe(correo, excluir_id=None):
  conexion = conectar()
  cursor = conexion.cursor()
  try:
    if excluir_id is not None:
      sql = "SELECT id FROM usuarios WHERE correo = %s AND id != %s"
      cursor.execute(sql, (correo, excluir_id))
    else:
      sql = "SELECT id FROM usuarios WHERE correo = %s"
      cursor.execute(sql, (correo,))
    return cursor.fetchone() is not None
  finally:
    cursor.close()
    conexion.close()

def crear_usuario(nombre, correo, password):
  password_hash = encriptar_password(password)
  conexion = conectar()
  cursor = conexion.cursor()
  try:
    sql = "INSERT INTO usuarios (nombre, correo, password_hash) VALUES (%s, %s, %s) RETURNING id"
    cursor.execute(sql, (nombre, correo, password_hash))
    nuevo_id = cursor.fetchone()[0]
    conexion.commit()
    return nuevo_id
  finally:
    cursor.close()
    conexion.close()

def listar_usuarios(pagina=1, por_pagina=10):
  conexion = conectar()
  cursor = conexion.cursor(cursor_factory=RealDictCursor)
  try:
    cursor.execute("SELECT COUNT(*) AS total FROM usuarios WHERE deleted_at IS NULL")
    total_registros = cursor.fetchone()["total"]

    if total_registros == 0:
      return [], 1, 0

    total_paginas = math.ceil(total_registros / por_pagina)
    if pagina < 1:
      pagina = 1
    if pagina > total_paginas:
      pagina = total_paginas

    offset = (pagina - 1) * por_pagina

    sql = """
      SELECT id, nombre, correo
      FROM usuarios
      WHERE deleted_at IS NULL
      ORDER BY id ASC
      LIMIT %s OFFSET %s
    """
    cursor.execute(sql, (por_pagina, offset))
    usuarios = cursor.fetchall()
    return usuarios, pagina, total_paginas
  finally:
    cursor.close()
    conexion.close()

def obtener_usuario_por_id(usuario_id):
  conexion = conectar()
  cursor = conexion.cursor(cursor_factory=RealDictCursor)
  try:
    sql = "SELECT id, nombre, correo FROM usuarios WHERE id = %s AND deleted_at IS NULL"
    cursor.execute(sql, (usuario_id,))
    return cursor.fetchone()
  finally:
    cursor.close()
    conexion.close()

def actualizar_usuario(usuario_id, nombre=None, correo=None, password=None):
  campos = []
  valores = []

  if nombre is not None:
    campos.append("nombre = %s")
    valores.append(nombre)
  if correo is not None:
    campos.append("correo = %s")
    valores.append(correo)
  if password is not None:
    campos.append("password_hash = %s")
    valores.append(encriptar_password(password))

  if len(campos) == 0:
    return False

  campos.append("updated_at = NOW()")
  valores.append(usuario_id)

  sql = f"UPDATE usuarios SET {', '.join(campos)} WHERE id = %s AND deleted_at IS NULL"

  conexion = conectar()
  cursor = conexion.cursor()
  try:
    cursor.execute(sql, tuple(valores))
    conexion.commit()
    return cursor.rowcount > 0
  finally:
    cursor.close()
    conexion.close()

def eliminar_usuario(usuario_id):
  conexion = conectar()
  cursor = conexion.cursor()
  try:
    sql = """
      UPDATE usuarios
      SET deleted_at = NOW(), updated_at = NOW()
      WHERE id = %s AND deleted_at IS NULL
    """
    cursor.execute(sql, (usuario_id,))
    conexion.commit()
    return cursor.rowcount > 0
  finally:
    cursor.close()
    conexion.close()
