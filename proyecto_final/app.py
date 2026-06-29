from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def conectar():
    conexion = sqlite3.connect("recetas.db")
    conexion.row_factory = sqlite3.Row
    return conexion

# Crear tabla
conexion = conectar()
conexion.execute("""
CREATE TABLE IF NOT EXISTS recetas(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    ingredientes TEXT NOT NULL,
    preparacion TEXT NOT NULL
)
""")
conexion.commit()
conexion.close()


@app.route("/")
def inicio():

    conexion = conectar()
    recetas = conexion.execute(
        "SELECT * FROM recetas"
    ).fetchall()

    conexion.close()

    return render_template("index.html", recetas=recetas)


@app.route("/agregar", methods=["GET", "POST"])
def agregar():

    if request.method == "POST":

        nombre = request.form["nombre"]
        ingredientes = request.form["ingredientes"]
        preparacion = request.form["preparacion"]

        conexion = conectar()

        conexion.execute("""
        INSERT INTO recetas(nombre, ingredientes, preparacion)
        VALUES (?, ?, ?)
        """, (nombre, ingredientes, preparacion))

        conexion.commit()
        conexion.close()

        return redirect(url_for("inicio"))

    return render_template("agregar.html")


@app.route("/buscar", methods=["GET"])
def buscar():

    termino = request.args.get("q", "")

    conexion = conectar()

    recetas = conexion.execute("""
    SELECT * FROM recetas
    WHERE nombre LIKE ?
    """, ('%' + termino + '%',)).fetchall()

    conexion.close()

    return render_template(
        "buscar.html",
        recetas=recetas,
        termino=termino
    )


@app.route("/eliminar/<int:id>")
def eliminar(id):

    conexion = conectar()

    conexion.execute(
        "DELETE FROM recetas WHERE id=?",
        (id,)
    )

    conexion.commit()
    conexion.close()

    return redirect(url_for("inicio"))


if __name__ == "__main__":
    app.run(debug=True)