## ¿Qué son las excepciones?
# Las excepciones son errores que pueden ocurrir durante la ejecución de un programa. Python permite capturarlos utilizando `try`, `except` y `finally`.

# * `try`: contiene el código que puede generar un error.
# * `except`: captura y maneja el error.
# * `finally`: ejecuta instrucciones independientemente de si hubo error o no.

## Explicación con mis palabras
#El manejo de excepciones permite controlar errores inesperados para evitar que el programa se cierre abruptamente. 

## ¿Por qué es importante?
#Es importante porque evita que las aplicaciones se detengan por errores inesperados y permite mostrar mensajes más claros a los usuarios.

## Ejemplo funcional

try:
    numero = int(input("Ingrese un número: "))
    resultado = 10 / numero
    print("Resultado:", resultado)

except ValueError:
    print("Error: debe ingresar un número válido.")

except ZeroDivisionError:
    print("Error: no se puede dividir entre cero.")

finally:
    print("Proceso finalizado.")