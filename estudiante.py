# Clase Estudiante

class Estudiante:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)
        print("Carrera:", self.carrera)

    def estudiar(self):
        print(self.nombre, "está estudiando", self.carrera)


# Creación de objetos
estudiante1 = Estudiante("Yineth Cando", 18, "Medicina")
estudiante2 = Estudiante("Arley Cando", 19, "Ingeniería en Petróleo")

# Uso de métodos
estudiante1.mostrar_datos()
estudiante1.estudiar()

print("-------------------")

estudiante2.mostrar_datos()
estudiante2.estudiar()