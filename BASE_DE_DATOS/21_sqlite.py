## ¿Qué es SQLite?
# SQLite es un sistema de gestión de bases de datos relacional ligero y de código abierto. A diferencia de otros motores de bases de datos, SQLite almacena toda la información en un único archivo.
# Python incluye el módulo `sqlite3`, lo que permite trabajar con bases de datos sin instalar software adicional.

## Explicación con mis palabras
#SQLite permite guardar información de forma organizada y permanente. Es ideal para proyectos pequeños y medianos porque es fácil de usar y no necesita un servidor independiente.

## ¿Por qué es importante?
#Es importante porque muchas aplicaciones necesitan almacenar datos de usuarios, productos, contactos o registros de manera permanente.

## Ejemplo funcional
import sqlite3

conexion = sqlite3.connect("estudiantes.db")

cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS estudiantes(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT,
    nota REAL
)
""")

cursor.execute(
    "INSERT INTO estudiantes (nombre, nota) VALUES (?, ?)",
    ("Isa", 4.8)
)

conexion.commit()

print("Registro guardado correctamente.")

conexion.close()
