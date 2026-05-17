from persona import Persona


class Profesor(Persona):

    def __init__(self, nombre, edad, documento, especialidad, salario, cursos):

        super().__init__(nombre, edad, documento)

        self.especialidad = especialidad
        self.salario = salario
        self.cursos = cursos

    def mostrar_datos(self):

        super().mostrar_datos()

        print(f"Especialidad: {self.especialidad}")
        print(f"Salario: {self.salario}")

        print("Cursos que enseña:")

        for curso in self.cursos:

            print(f"- {curso}")

    def accion(self):

        print("Está enseñando los cursos registrados")