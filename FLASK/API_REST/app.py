## ¿Qué es una API REST?
#Una API REST es un servicio que permite intercambiar información entre aplicaciones utilizando el protocolo HTTP. Flask puede responder datos en formato JSON mediante la función `jsonify()`.

## Explicación con mis palabras
#Las APIs permiten que diferentes aplicaciones se comuniquen entre sí y compartan información.

## ¿Por qué es importante?
#Es importante porque las aplicaciones modernas, aplicaciones móviles y sitios web utilizan APIs para intercambiar datos.

## Ejemplo funcional
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/api/productos")
def productos():
    datos = [
        {"id": 1, "nombre": "Laptop", "precio": 2500000},
        {"id": 2, "nombre": "Mouse", "precio": 45000}
    ]

    return jsonify(datos)

@app.route("/api/salud")
def salud():
    return jsonify({"estado": "OK", "version": "1.0"})

if __name__ == "__main__":
    app.run(debug=True)
