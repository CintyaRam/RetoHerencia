from Instrumento import Instrumento

class VientoBronce(Instrumento):


    def __init__(self, nombre, afinacion, marca, tamano, nro_serie, estado):
        super().__init__(nombre, afinacion, "bronce", marca, tamano)
        self.nro_serie = nro_serie
        self.estado = estado

    def lubricar(self):
        print(f"Los pistones de tu {self.nombre}, están lubricados, ahora puedes tocar sin que se traben!!")
        return self

    