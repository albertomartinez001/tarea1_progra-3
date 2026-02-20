import mysql.connector

# Conexión a la base de datos que el ingeniero proporciono en el grupo de estudio:
conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="tarea_1"
)
cursor = conexion.cursor()
cursor.execute("SELECT * FROM usuarios")

resultados = cursor.fetchall()

for datos in resultados:
    print(datos)

cursor.close()
conexion.close()