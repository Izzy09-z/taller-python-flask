## ¿Qué son los ciclos?
# Los ciclos ayudan a automatizar tareas repetitivas sin necesidad de escribir el mismo código muchas veces. Esto hace que los programas sean más cortos y eficientes.

# for: se utiliza para recorrer elementos de una colección como listas o cadenas.
# while: repite instrucciones mientras una condición sea verdadera.
## Además, Python dispone de:
# break: finaliza el ciclo.
# continue: salta a la siguiente iteración.

## Explicación con mis palabras
# Los ciclos permiten repetir un bloque de instrucciones varias veces sin necesidad de escribir el mismo codigo una y otra vez

## ¿Por qué es importante?
# Son importantes porque permiten procesar grandes cantidades de datos, recorrer listas y ejecutar tareas repetitivas automáticamente.

## Ejemplo

frutas = ["Mango", "Pera", "Uva"]

for fruta in frutas:
    print("Fruta:", fruta)

contador = 1

while contador <= 3:
    print("Contador:", contador)
    contador += 1

