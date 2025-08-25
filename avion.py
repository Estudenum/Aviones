from asiento import Asiento

class Avion:
    def __init__(self, nombre, empresa):
        self.nombre = nombre
        self.empresa = empresa
        self.asientos = []

    def agregar_asiento(self, asiento):
        self.asientos.append(asiento)
    
    def mostrar_asientos_disponibles(self):
        print("\n🪑 Asientos disponibles:")
        disponibles = [asiento.numero for asiento in self.asientos if asiento.estado == "libre"]
        if disponibles:
            print(", ".join(disponibles))
        else:
            print("No hay asientos disponibles.")