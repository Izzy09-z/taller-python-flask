## ¿Qué son las sesiones en flask?
#Las sesiones permiten almacenar información del usuario entre diferentes solicitudes HTTP. Para utilizar sesiones es necesario definir una `SECRET_KEY`.

## Explicación con mis palabras
#Las sesiones permiten recordar información del usuario, como el nombre después de iniciar sesión.

## ¿Por qué es importante?
#Es importante porque permite implementar autenticación, carritos de compras y personalización.

## Ejemplo funcional
from flask import Flask, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "clave_secreta"

@app.route("/login")
def login():
    session["usuario"] = "Isa"
    return redirect(url_for("inicio"))

@app.route("/")
def inicio():
    usuario = session.get("usuario", "Invitado")
    return f"Hola, {usuario}"

if __name__ == "__main__":
    app.run(debug=True)