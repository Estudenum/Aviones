from cliente import Cliente
from asiento_implementado import AsientoImplementado

class Pasaje:
    def __init__(self, cliente, asiento_implementado):
        self.cliente = cliente
        self.asiento_implementado = asiento_implementado