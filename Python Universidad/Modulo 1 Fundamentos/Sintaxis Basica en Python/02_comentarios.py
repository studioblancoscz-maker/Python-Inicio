'''
Comentarios:
    Concepto: Documentan el código, no se ejecutan.
    Sintaxis:
        # Comentario de una línea
        
        """
            Comentario multilínea o docstring
            Usado para documentar funciones, clases o módulos.
        """
'''

# Ejemplo 1 con comentario de una sola línea.
# Este programa saluda al usuario
print("Hola, bienvenido al curso de Python")
# Salida: Hola, bienvenido al curso de Python

# Ejemplo 2 con comentario multilínea.
def calcular_promedio(notas):
    """
    Calcula:
    el promedio de una 
    lista de notas.
    """
    total = sum(notas)
    cantidad = len(notas)
    return total / cantidad
print(calcular_promedio([85, 90, 78, 92]))
# Salida: 86.25