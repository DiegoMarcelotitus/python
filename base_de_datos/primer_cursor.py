# el cursor es como un ejecutor de ordenes en la base de datos 
from os import error
from sys import version
import psycopg2

try:
    #conectar la base de datos 
    conexion = psycopg2.connect(
        host = "localhost",
        database = "curso_python",
        user = "postgres",
        password = "abcd"
    )

    # cramos cursor " nuestro ejecutor de comandos"
    cursor = conexion.cursor()
    # ejecutamos un comando simple de SQL
    cursor.execute("SELECT CURRENT_DATE;")
    # Obtenemos resutados 
    fecha = cursor.fetchone()
    print(f"version de postgresSQL:{fecha[0]}")

    # Cerrar cursor y conexion
    cursor.close()
    conexion.close()

except Exception as error:
    print(f"Error {error}")