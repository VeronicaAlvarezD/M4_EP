# 5. Estructuras de Datos
agenda = {}

while True:
    print("\n--- Agenda de Contactos ---")
    print("1. Agregar contacto")
    print("2. Ver contactos")
    print("3. Salir")
    
    opcion = input("Elige una opción: ")
    
    if opcion == "1":
        nombre = input("Nombre: ")
        telefono = input("Teléfono: ")
        agenda[nombre] = telefono
        print("Contacto agregado.")
    elif opcion == "2":
        for nombre, telefono in agenda.items():
            print(f"{nombre}: {telefono}")
    elif opcion == "3":
        break
    else:
        print("Opción no válida.")
