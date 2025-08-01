class Instrumento:
    lista_instrumentos= []

    def __init__(self, nombre, afinacion, material, marca, tamano):
        self.nombre = nombre
        self.afinacion = afinacion
        self.material = material
        self.marca = marca
        self.tamano = tamano
        Instrumento.lista_instrumentos.append(self)

    def afinar(self):
        print(f"Afinando a tu {self.nombre}, ahora está afinado en {self.afinacion}")
        return self
    
    def tocar(self, cancion):
        print(f"Tocando la canción {cancion} con tu {self.nombre}")
        return self
    
    def limpiar(self):
        print(f"Limpiando tu {self.nombre}, ahora quedó como nuevo!!")
        return self
    
    @classmethod
    def mostrar_instrumentos(cls):
        for instrumento in cls.lista_instrumentos:
            print(f"Intrumento: {instrumento.nombre}, Afinación: {instrumento.afinacion}, Material: {instrumento.material}.")

        