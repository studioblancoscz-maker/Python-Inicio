'''
Indentación
    Concepto: Define bloques de código mediante espacios.
    Sintaxis: 4 espacios por nivel.
'''

# Ejemplo simple:
if True:
    print("Esto está dentro del bloque if")
print("Esto está fuera del bloque if")
'''Imprime:
        Esto está dentro del bloque if
    Esto está fuera del bloque if
'''

# Ejemplo complejo:

def procesar_datos(datos):
    for item in datos:
        if isinstance(item, int):
            print(f"Número procesado: {item}")
        else:
            print(f"Tipo no válido: {item}")
procesar_datos([10, "texto", 25, None, 42])
'''Imprime:
    Número procesado: 10
    Tipo no válido: texto
    Número procesado: 25
    Tipo no válido: None
    Número procesado: 42
'''
