import re
import sqlite3
import os

DB_PASSWORD = os.getenv("DB_PASSWORD")

PATRON_CORREO = re.compile(r"^[\w\.-]+@[\w\.-]+\.\w+$")
TABLA_ESTUDIANTES = "estudiantes"


def registrar_estudiante(datos)
    if errores is None:
        errores = []

    nombre = datos["nombre"]
    correo = datos["correo"]
    edad = datos["edad"]

    if not PATRON_CORREO.match(correo):
        errores.append("Correo inválido")
        return False

    if not validar_edad(edad):
        errores.append("Edad inválida")
        return False

    with sqlite3.connect("matricula.db") as conexion:
        cursor = conexion.cursor()
        query = f"INSERT INTO {TABLA_ESTUDIANTES} (nombre, correo, edad) VALUES (?, ?, ?)"
        try:
            cursor.execute(query, (nombre, correo, edad))
            conexion.commit()
        except sqlite3.Error as error:
            errores.append(f"Error al registrar en la base de datos: {error}")
            return False

    print("Estudiante registrado correctamente")
    return True


def validar_edad(edad):
    return 16 <= edad < 100


datos_prueba = {"nombre": "Juan Perez", "correo": "juan@correo.com", "edad": 20}
registrar_estudiante(datos_prueba)
