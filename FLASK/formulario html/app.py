## ¿Qué son los formularios HTML?
# Los formularios permiten a los usuarios enviar información al servidor mediante campos de entrada.
# El método POST se utiliza para enviar datos de manera segura al servidor.

## Explicación con mis palabras
#Los formularios permiten que el usuario interactúe con la aplicación ingresando datos como nombres, correos o contraseñas.

## ¿Por qué es importante?
#Es importante porque la mayoría de aplicaciones web necesitan recopilar información de los usuarios.

## Ejemplo funcional

from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/formulario", methods=["GET", "POST"])
def formulario():

    if request.method == "POST":
        nombre = request.form["nombre"]
        return f"Bienvenido {nombre}"

    return render_template("formulario.html")

if __name__ == "__main__":
    app.run(debug=True)

### Continuacion en formulario.html

