from funciones import *


opciones = {
    "1": registrar_estudiante,
    "2": registrar_profesor,
    "3": registrar_curso,
    "4": lambda: mostrar_lista(
        estudiantes,
        "ESTUDIANTES"
    ),
    "5": lambda: mostrar_lista(
        profesores,
        "PROFESORES"
    ),
    "6": lambda: mostrar_lista(
        cursos,
        "CURSOS"
    )
}


while True:

    print("\n===== SISTEMA UNIVERSITARIO =====")
    print("1. Registrar estudiante")
    print("2. Registrar profesor")
    print("3. Registrar curso")
    print("4. Mostrar estudiantes")
    print("5. Mostrar profesores")
    print("6. Mostrar cursos")
    print("7. Salir")

    
    print('Para volver al menu en cualquier momento, escriba "menu"')

    opcion = input("\nSeleccione una opción: ")

    if opcion in opciones:

        try:

            opciones[opcion]()

        except VolverMenu:

            print("\nRegresando al menú principal...")

    elif opcion == "7":

        print("\nSaliendo del sistema...")
        break

    else:

        print("\nOpción inválida")