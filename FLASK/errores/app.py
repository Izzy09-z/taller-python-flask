## ¿Qué es el manejo de errores?
#Flask permite crear páginas personalizadas para mostrar errores cuando ocurre algún problema. Los errores más comunes son:

# * Error 404: página no encontrada.
# * Error 500: error interno del servidor.

## Explicación con mis palabras
#Las páginas de error personalizadas mejoran la experiencia del usuario y evitan mostrar mensajes técnicos.

## ¿Por qué es importante?
#Es importante porque hace que la aplicación sea más profesional.

#Ejemplo funcional
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    return "Página principal"

@app.errorhandler(404)
def pagina_no_encontrada(error):
    return render_template("404.html"), 404

if __name__ == "__main__":
    app.run(debug=True)

## Continuacion en templates/404.html

