import pymysql

# Conexión a la misma base de datos que ingeniero propociono en el grupo de estudio
conexion = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="tarea_1",
    charset="utf8mb4"
)
cursor = conexion.cursor()

cursor.execute("SELECT * FROM usuarios")
resultados = cursor.fetchall()

for datos in resultados:
    print(datos)

conexion.close()