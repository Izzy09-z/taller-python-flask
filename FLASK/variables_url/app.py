## ¿Qué son las variables de URL?
#Las variables de URL permiten capturar información directamente desde la dirección web. Los parámetros de consulta se obtienen utilizando `request.args`.

## Explicación con mis palabras
#Las variables de URL permiten enviar información sin necesidad de formularios, simplemente modificando la dirección del navegador.

## ¿Por qué es importante?
#Es importante porque las APIs y aplicaciones modernas utilizan URLs dinámicas para identificar recursos específicos.

## Ejemplo funcional
from flask import Flask, request

app = Flask(__name__)

@app.route("/usuario/<int:id_usuario>")
def usuario(id_usuario):
    return f"Usuario ID: {id_usuario}"

@app.route("/buscar")
def buscar():
    termino = request.args.get("q", "")
    return f"Buscando: {termino}"

if __name__ == "__main__":
    app.run(debug=True)