import mysql.connector
from mysql.connector import Error

try:
    conexion = mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='tarea_1'
    )

    if conexion.is_connected():
        print("Conexión exitosa")

        cursor = conexion.cursor()
        cursor.execute("select * from usuarios")

        registros = cursor.fetchall()
        
        for datos in registros:
            print(datos)

except Error as e:
    print(f"Error: {e}")

finally:
    if conexion.is_connected():
        cursor.close()
        conexion.close()
        print("Conexión cerrada")