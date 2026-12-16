"""
Módulo de configuración y carga de variables de entorno.
Lee el archivo local .env y verifica que todas las variables necesarias
para conectarse a MySQL estén definidas y con valor
"""

import os
from dotenv import load_dotenv


def cargar_configuracion():

  """Carga y valida las variables de entorno desde el archivo .env.

  Returns:
    dict: Diccionario con las claves host, port, database, user y password.

  Raises:
    Exception: Si falta alguna de las variables requeridas en el entorno.
  """

  #load_dotenv()
  load_dotenv(override=True)



  # Leemos cada variable 
  servidor = os.getenv("SERVIDOR")
  puerto = os.getenv("PUERTO")
  base_datos = os.getenv("BASE_DATOS")
  usuario = os.getenv("USUARIO")
  password = os.getenv("PASSWORD")

  # Se valida cada variable
  if not servidor:
    raise Exception("Falta la variable SERVIDOR en el archivo .env")
  if not puerto:
    raise Exception("Falta la variable PUERTO en el archivo .env")
  if not base_datos:
    raise Exception("Falta la variable BASE_DATOS en el archivo .env")
  if not usuario:
    raise Exception("Falta la variable USUARIO en el archivo .env")
  if password is None:
    raise Exception("Falta la variable PASSWORD en el archivo .env")

  return {
    "host": servidor.strip(),
    "port": puerto.strip(),
    "database": base_datos.strip(),
    "user": usuario.strip(),
    "password": password,
  }

