## ¿Qué son las listas, tuplas y diccionarios?
# Python posee diferentes estructuras de datos para almacenar información.

# Lista:** colección ordenada y mutable.
# Tupla:** colección ordenada e inmutable.
# Diccionario:** colección de pares clave-valor.

# Estas estructuras permiten almacenar y organizar datos de diferentes maneras.

## Explicación con mis palabras
# Las listas, tuplas y diccionarios permiten guardar varios datos dentro de una sola variable. Cada estructura tiene características específicas según la necesidad del programa.

## ¿Por qué es importante?
# Son importantes porque permiten organizar y manipular información de manera eficiente en las aplicaciones, especialmente en el desarrollo web y bases de datos.

## Ejemplo funcional

lista = [1, 2, 3, 4]
tupla = ("Rojo", "Azul", "Verde")
diccionario = {
    "nombre": "Isa",
    "edad": 17
}

print(lista[0])
print(tupla[1])
print(diccionario["nombre"])

lista.append(5) #agrega un elemento al final de la lista

print(lista)
