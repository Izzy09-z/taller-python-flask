## ¿Qué es la Programación Orientada a Objetos?
# La Programación Orientada a Objetos (POO) es un paradigma de programación que organiza el código mediante clases y objetos. Una clase representa una plantilla o modelo, mientras que un objeto es una instancia de esa clase.
# El método `__init__()` se utiliza para inicializar los atributos de los objetos.

## Explicación con mis palabras
#La POO permite representar entidades del mundo real dentro de un programa. Gracias a las clases y objetos, el código es más organizado, reutilizable y fácil de mantener.

## ¿Por qué es importante?
#Es importante porque muchas librerías y frameworks de Python, incluyendo Flask, utilizan Programación Orientada a Objetos. Además, facilita el desarrollo de aplicaciones grandes y complejas.

## Ejemplo funcional
class Estudiante:

    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

    def estado(self):
        if self.nota >= 60:
            return "Aprobado"
        else:
            return "Reprobado"


estudiante1 = Estudiante("Isa", 85)

print("Nombre:", estudiante1.nombre)
print("Estado:", estudiante1.estado())