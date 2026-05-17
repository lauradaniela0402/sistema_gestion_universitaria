from estudiante import Estudiante
from profesor import Profesor
from curso import Curso


# LISTAS
estudiantes = []
profesores = []
cursos = []


# EXCEPCIÓN
class VolverMenu(Exception):
    pass


# INPUT TEXTO
def pedir_texto(mensaje):

    dato = input(mensaje)

    if dato.lower() == "menu":

        raise VolverMenu

    return dato


# INPUT NÚMEROS
def pedir_numero(mensaje, max_digitos=None):

    while True:

        dato = input(mensaje)

        # MENU
        if dato.lower() == "menu":

            raise VolverMenu

        # VALIDAR NÚMEROS
        if dato.isdigit():

            # VALIDAR DÍGITOS
            if (max_digitos and len(dato) > max_digitos):

                print(
                    f"Solo se permiten "
                    f"{max_digitos} dígitos"
                )

            else:

                return int(dato)

        else:

            print("Escriba el dato en números")


# DATOS BÁSICOS
def pedir_datos_basicos():

    nombre = pedir_texto("Nombre: ")

    edad = pedir_numero("Edad: ", 2)

    documento = pedir_numero("Documento: ", 10)

    return nombre, edad, documento


# VARIOS CURSOS
def pedir_cursos():

    lista_cursos = []

    while True:

        curso = pedir_texto("Ingrese un curso (0 para terminar): ")

        # TERMINAR CURSOS
        if curso == "0":

            break

        lista_cursos.append(curso)

    return lista_cursos


# REGISTRAR ESTUDIANTE
def registrar_estudiante():

    datos = pedir_datos_basicos()

    carrera = pedir_texto("Carrera: ")

    semestre = pedir_numero("Semestre: ", 2)

    cursos_estudiante = pedir_cursos()

    estudiante = Estudiante(*datos, carrera, semestre, cursos_estudiante)

    estudiantes.append(estudiante)

    print("\nEstudiante registrado correctamente")


# REGISTRAR PROFESOR
def registrar_profesor():

    datos = pedir_datos_basicos()

    especialidad = pedir_texto("Especialidad: ")

    salario = pedir_numero("Salario: ", 8)

    cursos_profesor = pedir_cursos()

    profesor = Profesor(*datos, especialidad, salario, cursos_profesor)

    profesores.append(profesor)

    print("\nProfesor registrado correctamente")


# REGISTRAR CURSO
def registrar_curso():

    nombre_curso = pedir_texto("Nombre del curso: ")

    creditos = pedir_numero("Créditos: ", 2)

    curso = Curso(nombre_curso, creditos)

    cursos.append(curso)

    print("\nCurso registrado correctamente")


# MOSTRAR LISTAS
def mostrar_lista(lista, titulo):

    print(f"\n===== {titulo} =====")

    if len(lista) == 0:

        print("No hay registros")
        return

    for objeto in lista:

        objeto.mostrar_datos()

        if hasattr(
            objeto,
            "accion"
        ):

            objeto.accion()

        print("----------------------")