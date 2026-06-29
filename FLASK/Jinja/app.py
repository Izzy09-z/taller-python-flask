## ¿Qué es Jinja2?
#Jinja2 es el motor de plantillas utilizado por Flask para combinar código Python con archivos HTML.
# Permite mostrar variables, utilizar condiciones y recorrer listas dentro del HTML.

## Explicación con mis palabras
#Jinja2 permite crear páginas web dinámicas mostrando información enviada desde Python sin mezclar toda la lógica dentro del HTML.

## ¿Por qué es importante?
#Es importante porque separa la lógica del programa del diseño visual, haciendo que el código sea más organizado y profesional.

## Ejemplo funcional

from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    productos = ["Shampoo", "Acondicionador", "Mascarilla"]
    return render_template("inicio.html", lista=productos)

if __name__ == "__main__":
    app.run(debug=True)

### Continuacion en templates/inicio.html

