##¿Qué son las estructuras de control?

# Las estructuras de control permiten que un programa tome decisiones dependiendo de si una condición es verdadera o falsa. En Python se utilizan las palabras reservadas if, elif y else.

# if: ejecuta un bloque de código si la condición es verdadera.
# elif: evalúa una condición adicional.
# else: ejecuta un bloque cuando ninguna condición anterior se cumple.

# Python utiliza la indentación para definir los bloques de código.

## Explicación con mis palabras
# Las estructuras condicionales permiten que el programa actúe de diferentes maneras según la situación (verdadero o falso). 

## ¿Por qué es importante?
# Son importantes porque la mayoría de los programas necesitan tomar decisiones, validar información y responder a diferentes situaciones que ocurren durante su ejecución.

## Ejemplo

nota = 4.2

if nota >= 4.0:
    print("Excelente")
elif nota >= 3.0:
    print("Aprobado")
else:
    print("Reprobado")