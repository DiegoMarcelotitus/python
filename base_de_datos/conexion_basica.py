from os import error
from sys import exception
import psycopg2
#paso 1: establecer la conexion
# esto es como abrir la base de datos

try:
    conexion = psycopg2.connect(
        host="localhost",  # aca es donde esta la base de datos
        database="curso_python", # el nombre de la base de datos
        user="postgres",
        password=" la contraceña "  # credenciales de autenticacion porpias de cada uno
    )
    
    print("Conexion exitosa a postgresSQL")
    
    # paso 2 : cerrar la conexion siempre
    conexion.close()
    print("conexion cerrada")

except Exception as error:
    print(f"Error al conectarse:{error}")
  