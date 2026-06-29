## ¿Qué son las funciones?
#Las funciones son bloques de código reutilizables que realizan una tarea específica. Se crean utilizando la palabra reservada `def`. Las funciones pueden recibir parámetros y devolver resultados mediante la instrucción `return`.

## Explicación con mis palabras
#Las funciones permiten organizar mejor el código y evitar repetir instrucciones. Una función puede utilizarse muchas veces dentro del mismo programa.

## ¿Por qué es importante?
#Son importantes porque facilitan el mantenimiento del código, mejoran la organización del programa y permiten reutilizar instrucciones.

## Ejemplo
def saludar(nombre="Aprendiz"):
    return f"Hola, {nombre}"

mensaje = saludar("Isa")
print(mensaje)

print(saludar())