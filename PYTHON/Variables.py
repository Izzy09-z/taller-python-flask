## ¿Qué son las variables y los tipos de datos?

# Las variables son espacios de memoria que permiten almacenar información para ser utilizada durante la ejecución de un programa. En Python no es necesario declarar el tipo de dato antes de asignar un valor, ya que utiliza tipado dinámico.
# Los tipos de datos más comunes en Python son:
# * **int**: números enteros.
# * **float**: números decimales.
# * **str**: cadenas de texto.
# * **bool**: valores lógicos (True o False).

## Explicación con mis palabras
#Las variables sirven para guardar información que el programa necesita utilizar. Gracias al tipado dinámico de Python, el programador puede asignar valores fácilmente sin especificar previamente el tipo de dato. Esto hace que el desarrollo sea más rápido y flexible.

## ¿Por qué es importante?
#Las variables y los tipos de datos son fundamentales porque permiten almacenar, procesar y manipular información dentro de un programa. Sin ellos no sería posible desarrollar aplicaciones, realizar cálculos o interactuar con los usuarios.

## Ejemplo funcional
nombre = "Isa"
edad = 17
promedio = 4.5
aprendiz_activo = True

print("Nombre:", nombre)
print("Edad:", edad)
print("Promedio:", promedio)
print("Activo:", aprendiz_activo)

print(type(nombre))
print(type(edad))
print(type(promedio))
print(type(aprendiz_activo))