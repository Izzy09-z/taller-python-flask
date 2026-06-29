## ¿Qué son las rutas y decoradores?
#Las rutas permiten definir las direcciones URL que responderá la aplicación.
#El decorador `@app.route()` indica qué función debe ejecutarse cuando el usuario accede a una URL específica.

# ## Explicación con mis palabras
# Las rutas funcionan como caminos dentro de una aplicación web. Cada página o sección del sitio tiene una ruta diferente.

# ## ¿Por qué es importante?
# Es importante porque permite crear páginas web, APIs y organizar la navegación de la aplicación.

## Ejemplo funcional
from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return "Esta es mi página principal"

@app.route("/sobre")
def sobre():
    return "Acerca de la aplicación"

@app.route("/saludo/<nombre>")
def saludo(nombre):
    return f"Hola, {nombre}"

if __name__ == "__main__":
    app.run(debug=True)
