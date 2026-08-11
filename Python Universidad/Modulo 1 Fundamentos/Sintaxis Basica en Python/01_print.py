# 01_print.py

'''
Sintaxis básica en Python
– print()
    Concepto: Muestra datos en consola.
    Sintaxis: print(valor1, valor2, sep=' ', end='\n')  
    Ejemplo simple:
'''
print("Hola mundo")

print("\n")

nombre = "Wilson"
edad = 55
lenguajes = ["Python", "C#", "TypeScript"]
print(f"👋 Hola {nombre}, tienes {edad} años y estudias:", *lenguajes, sep=" | ", end=" ✅\n")