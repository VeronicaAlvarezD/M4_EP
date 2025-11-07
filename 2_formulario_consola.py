# 2. Tipos de datos
# Formulario en consola
nombre = input("Ingresa tu nombre: ")
edad = int(input("Ingresa tu edad: "))
estudiante = input("¿Eres estudiante? (sí/no): ").lower() == "sí"

print("\n--- Datos ingresados ---")
print(f"Nombre: {nombre} (tipo: {type(nombre)})")
print(f"Edad: {edad} (tipo: {type(edad)})")
print(f"Estudiante: {estudiante} (tipo: {type(estudiante)})")
