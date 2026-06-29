## ¿Qué es el manejo de archivos?
# Python permite crear, leer, modificar y agregar información a archivos mediante la función `open()`. Los modos más utilizados son:

# * `"r"`: leer un archivo.
# * `"w"`: escribir en un archivo (sobrescribe el contenido existente).
# * `"a"`: agregar información al final del archivo.

# También se recomienda usar `with` porque cierra automáticamente el archivo al finalizar las operaciones.

## Explicación con mis palabras
# El manejo de archivos permite guardar información en el disco duro para que pueda ser utilizada posteriormente. Esto es útil para almacenar datos, configuraciones o registros de un programa.

## ¿Por qué es importante?
#Es importante porque muchas aplicaciones necesitan guardar datos, configuraciones, registros o reportes sin utilizar todavía una base de datos.

## Ejemplo funcional
# Escribir información en un archivo
with open("datos.txt", "w") as archivo:
    archivo.write("SENA Palmira\n")
    archivo.write("Curso Python y Flask\n")

# Leer el archivo
with open("datos.txt", "r") as archivo:
    for linea in archivo:
        print(linea.strip())
