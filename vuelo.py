from ciudad import Ciudad
from avion import Avion

class Vuelo:
    def __init__(self, origen, destino, avion):
        self.origen = origen
        self.destino = destino
        self.avion = avion