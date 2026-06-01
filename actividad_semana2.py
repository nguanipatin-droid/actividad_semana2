# Programa basico POO

class Estudiante:
    nombre = ""
    edad = 0
    carrera = ""

    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)
        print("Carrera:", self.carrera)

    def estudiar(self):
        print(self.nombre, "está estudiando")


# Objeto 1
estudiante1 = Estudiante()
estudiante1.nombre = "Nahomy"
estudiante1.edad = 19
estudiante1.carrera = "Ingeniería"

# Objeto 2
estudiante2 = Estudiante()
estudiante2.nombre = "María"
estudiante2.edad = 22
estudiante2.carrera = "Administración"


# Mostrar resultados
estudiante1.mostrar_datos()
estudiante1.estudiar()

print("---------------")

estudiante2.mostrar_datos()
estudiante2.estudiar()