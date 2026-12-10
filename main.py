import sys
import mysql.connector
from src.config import cargar_configuracion
from src import controller

def main():
  try:
    cargar_configuracion()
  except Exception as err:
    print(f"[ERROR DE CONFIGURACIÓN] {err}")
    sys.exit(1)

  try:
    controller.ejecutar()
  except KeyboardInterrupt:
    print("\n\nPrograma interrumpido por el usuario. ¡Hasta pronto!")
  except mysql.connector.Error as err:
    print(f"\n[ERROR DE CONEXIÓN A MYSQL] {err}")

if __name__ == "__main__":
  main()
