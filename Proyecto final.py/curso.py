class Curso:

    def __init__(self, nombre_curso, creditos):

        self.nombre_curso = nombre_curso
        self.creditos = creditos

    def mostrar_datos(self):

        print(f"\nCurso: {self.nombre_curso}")
        print(f"Créditos: {self.creditos}")