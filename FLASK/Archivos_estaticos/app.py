# ¿Qué son los archivos estáticos?
# Los archivos estáticos son aquellos que no cambian constantemente y son utilizados para mejorar la apariencia y funcionalidad de una aplicación web. Entre ellos se encuentran las hojas de estilo CSS, archivos JavaScript e imágenes.
# En Flask, estos archivos se almacenan dentro de la carpeta static.

# Explicación con mis palabras
# Los archivos estáticos permiten diseñar y personalizar las páginas web. Gracias a ellos se pueden agregar colores, fuentes, imágenes y efectos visuales.

# ¿Por qué es importante?
# Son importantes porque mejoran la apariencia de las aplicaciones web y hacen que la interfaz sea más atractiva para los usuarios.

# Estructura
# static/
# │
# ├── app.py
# ├── static/
# │   └── style.css
# └── templates/
#     └── inicio.html

from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("inicio.html")

if __name__ == "__main__":
    app.run(debug=True)