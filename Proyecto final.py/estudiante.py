from persona import Persona


class Estudiante(Persona):

    def __init__(self, nombre, edad, documento, carrera, semestre, cursos):

        super().__init__(nombre, edad, documento)

        self.carrera = carrera
        self.semestre = semestre
        self.cursos = cursos

    def mostrar_datos(self):

        super().mostrar_datos()

        print(f"Carrera: {self.carrera}")
        print(f"Semestre: {self.semestre}")

        print("Cursos:")

        for curso in self.cursos:

            print(f"- {curso}")

    def accion(self):

        print("Está estudiando los cursos registrados")