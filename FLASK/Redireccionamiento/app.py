## ¿Qué es el redireccionamiento?
#El redireccionamiento permite enviar automáticamente al usuario a otra ruta de la aplicación. La función `url_for()` genera direcciones URL dinámicamente.

## Explicación con mis palabras
#Estas funciones permiten navegar entre páginas sin escribir manualmente las URLs.

## ¿Por qué es importante?
#Es importante porque facilita la navegación y evita errores cuando se modifican las rutas.

## Ejemplo funcional

from flask import Flask, redirect, url_for

app = Flask(__name__)

@app.route("/")
def inicio():
    return "Página principal"

@app.route("/guardar")
def guardar():
    return redirect(url_for("inicio"))

if __name__ == "__main__":
    app.run(debug=True)