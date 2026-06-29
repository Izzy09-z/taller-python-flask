## ¿Qué es la integración de SQLite con Flask?
#Flask permite conectarse a bases de datos SQLite para almacenar y consultar información desde aplicaciones web. La integración se realiza mediante el módulo `sqlite3`.

## Explicación con mis palabras
#La integración entre Flask y SQLite permite que una aplicación web pueda guardar y mostrar datos ingresados por los usuarios.

## ¿Por qué es importante?
#Es importante porque la mayoría de aplicaciones web necesitan almacenar información de manera persistente.

## Estructura
# 22_flask_sqlite/
# │
# ├── app.py
# └── agenda.db

### Ejemplo funcional
from flask import Flask
import sqlite3

app = Flask(__name__)

@app.route("/")
def inicio():

    conexion = sqlite3.connect("agenda.db")
    cursor = conexion.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS contactos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT
    )
    """)

    cursor.execute(
        "INSERT INTO contactos (nombre) VALUES (?)",
        ("Isa",)
    )

    conexion.commit()

    cursor.execute("SELECT * FROM contactos")
    datos = cursor.fetchall()

    conexion.close()

    return str(datos)

if __name__ == "__main__":
    app.run(debug=True)