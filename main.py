from Instrumento import Instrumento
from VientoBronce import VientoBronce

charango = Instrumento("Charango", "E", "Quirquincho", "Wayra", "estandar")

charango.tocar("Alturas").afinar()
print()
trompeta = VientoBronce("Trompeta", "Bb", "Yamaha", "pocket", "3DFA512S", "oxidado")
trombon = VientoBronce("Trombón", "Bb", "Bach", "estandar", "5KS9JDAS12", "nuevo")
trompeta.lubricar().limpiar().tocar("La Vie in Rose")
print()
trombon.tocar("La cucaracha").limpiar()
print()
Instrumento.mostrar_instrumentos()