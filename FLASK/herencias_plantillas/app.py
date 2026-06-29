# ¿Qué es la herencia de plantillas?
# La herencia de plantillas permite reutilizar partes comunes del HTML, como encabezados, menús y pies de página, utilizando las instrucciones extends y block.

# Explicación con mis palabras
# La herencia de plantillas ayuda a evitar repetir el mismo código HTML en diferentes páginas.

# ¿Por qué es importante?
# Es importante porque hace que el proyecto sea más organizado y fácil de mantener.

# Estructura:
# herencia/
# │
# ├── app.py
# └── templates/
#     ├── base.html
#     └── pagina.html

from flask import Flask, render_template
app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("pagina.html")

if __name__ == "__main__":
    app.run(debug=True)