class Persona:

    def __init__(self, nombre, edad, documento):

        self.nombre = nombre
        self.edad = edad

        # Encapsulamiento
        self.__documento = documento

    def mostrar_datos(self):

        print(f"\nNombre: {self.nombre}")
        print(f"Edad: {self.edad}")
        print(f"Documento: {self.__documento}")

    def accion(self):

        pass
