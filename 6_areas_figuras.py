# 6. Funciones
def area_cuadrado(lado):
    return lado * lado

def area_rectangulo(base, altura):
    return base * altura

def area_circulo(radio):
    import math
    return math.pi * radio**2

print("--- Calculadora de Áreas ---")
print("1. Cuadrado")
print("2. Rectángulo")
print("3. Círculo")

opcion = input("Elige una figura: ")

if opcion == "1":
    lado = float(input("Lado: "))
    print("Área del cuadrado:", area_cuadrado(lado))
elif opcion == "2":
    base = float(input("Base: "))
    altura = float(input("Altura: "))
    print("Área del rectángulo:", area_rectangulo(base, altura))
elif opcion == "3":
    radio = float(input("Radio: "))
    print("Área del círculo:", round(area_circulo(radio), 2))
else:
    print("Opción no válida.")
